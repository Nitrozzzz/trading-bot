import pandas as pd
import pytest

from fast.capital import AccessRefused, CapitalError
from fast.ig import DEMO_URL, LIVE_URL, IGClient

from .conftest import Reply


class Session:
    """Faux serveur IG : rend la réponse prévue pour (méthode réelle, chemin) et garde chaque appel."""

    def __init__(self, routes):
        self.routes, self.calls = routes, []

    def post(self, url, headers=None, json=None, timeout=None):
        return self.request("POST", url, headers=headers, json=json)

    def request(self, method, url, headers=None, params=None, json=None, timeout=None):
        path = url.removeprefix(DEMO_URL).removeprefix(LIVE_URL)
        self.calls.append({"method": method, "path": path, "headers": headers or {}, "params": params, "json": json})
        answer = self.routes[(method, path)]
        return answer.pop(0) if isinstance(answer, list) else answer


LOGIN = Reply(200, {"accounts": [{}]}, headers={"CST": "c", "X-SECURITY-TOKEN": "x"})


def client(routes, **kw):
    return IGClient("k", "id", "pw", session=Session({("POST", "/session"): LOGIN, **routes}), gap=0, pause=0, account=None, **kw)


def bar(ts, close):
    side = {"bid": close - 0.5, "ask": close + 0.5}
    return {"snapshotTimeUTC": ts, "openPrice": side, "highPrice": side, "lowPrice": side, "closePrice": side, "lastTradedVolume": 1}


def test_login_headers_and_refusal():
    c = client({})
    c.login()
    sent = c.http.calls[0]
    assert sent["headers"]["X-IG-API-KEY"] == "k" and sent["headers"]["Version"] == "2"
    assert sent["json"] == {"identifier": "id", "password": "pw"}
    refused = IGClient("k", "i", "p", session=Session({("POST", "/session"): Reply(401, {"errorCode": "error.security.invalid-details"})}), gap=0, account=None)
    with pytest.raises(AccessRefused):
        refused.login()
    quota = IGClient("k", "i", "p", session=Session({("POST", "/session"): Reply(403, {"errorCode": "error.public-api.exceeded-api-key-allowance"})}), gap=0, account=None)
    with pytest.raises(CapitalError):
        quota.login()


def test_candles_reuse_kept_bars():
    end = pd.Timestamp.now(tz="UTC").floor("30min")
    t = [end - pd.Timedelta(minutes=30 * i) for i in (3, 2, 1)]
    iso = lambda ts: f"{ts:%Y-%m-%dT%H:%M:%S}"
    c = client({("GET", "/prices/E"): [
        Reply(200, {"prices": [bar(iso(t[0]), 10), bar(iso(t[1]), 11)], "metadata": {"allowance": {"remainingAllowance": 9998}}}),
        Reply(200, {"prices": [bar(iso(t[1]), 12), bar(iso(t[2]), 13)]}),
    ]})
    first = c.candles("E", "MINUTE_30", t[0], t[1])
    assert list(first["close"]) == [10, 11] and c.allowance == {"remainingAllowance": 9998}
    second = c.candles("E", "MINUTE_30", t[0], end)
    assert list(second["close"]) == [10, 12, 13]   # la dernière bougie gardée est relue, les autres non
    prices = [x for x in c.http.calls if x["path"] == "/prices/E"]
    assert prices[1]["params"]["from"] == iso(t[1].tz_convert("Europe/Paris")) and prices[1]["params"]["pageSize"] == 0 and "max" not in prices[1]["params"]
    assert prices[0]["headers"]["Version"] == "3"


def test_candles_do_not_eat_the_weekly_allowance(tmp_path):
    """Un jour fermé au début de l'historique, un nouveau passage, une fenêtre refusée : rien n'est relu en entier pour autant, sauf le trou."""
    t = pd.date_range("2026-12-01 10:00", periods=4, freq="30min", tz="UTC")
    asked = []

    class Server(Session):
        refused = 0

        def request(self, method, url, headers=None, params=None, json=None, timeout=None):
            if method == "POST":
                return LOGIN
            if self.refused:
                self.refused -= 1
                return Reply(404, {"errorCode": "error.price-history.not-found"})
            start, end = pd.Timestamp(params["from"], tz="Europe/Paris"), pd.Timestamp(params["to"], tz="Europe/Paris")   # heure du compte
            asked.append(start)
            return Reply(payload={"prices": [bar(f"{x:%Y-%m-%dT%H:%M:%S}", 10 + i) for i, x in enumerate(t) if start <= x <= end]})

    server, night = Server({}), t[0] - pd.Timedelta(hours=9)               # le marché ouvre neuf heures après le début demandé
    new = lambda: IGClient("k", "i", "p", session=server, gap=0, account=None, pause=0, folder=tmp_path)
    first = new()
    assert len(first.candles("E", "MINUTE_30", night, t[1])) == 2
    assert len(first.candles("E", "MINUTE_30", night + pd.Timedelta(seconds=10), t[2])) == 3 and asked[-1] == t[1]
    after = new().candles("E", "MINUTE_30", night + pd.Timedelta(minutes=1), t[3])   # le passage suivant reprend les bougies gardées
    assert list(after["close"]) == [10, 11, 12, 13] and asked[-1] == t[2]
    server.refused = 1
    fresh = IGClient("k", "i", "p", session=server, gap=0, account=None, pause=0)
    assert fresh.candles("E", "MINUTE_30", night, t[3]).empty and len(fresh.candles("E", "MINUTE_30", night, t[3])) == 4


def test_names_the_bots_read_and_a_quota_shared_by_two_bots():
    c = client({
        ("GET", "/markets/E"): Reply(payload={"instrument": {"currencies": [{"code": "USD"}, {"code": "JPY", "isDefault": True}]}}),
        ("GET", "/positions"): [Reply(403, {"errorCode": "error.public-api.exceeded-account-allowance"}), Reply(payload={"positions": []})],
        ("GET", "/history/transactions"): Reply(payload={"transactions": [{"transactionType": "DEAL", "profitAndLoss": "E-1,250.50", "size": "+1"},
                                                                     {"transactionType": "WITH", "profitAndLoss": "E-20.00", "size": "-"},
                                                                     {"transactionType": "ORDRE", "profitAndLoss": "E-1.85", "size": "-0.50",
                                                                      "instrumentName": "Spot Gold ($1) converted at 0.944970264"}]}),
        ("GET", "/prices/E"): Reply(403, {"errorCode": "error.public-api.exceeded-account-historical-data-allowance"}),
    })
    c.retry_waits = (0,)
    assert c.market("E")["instrument"]["currency"] == "JPY" and c.positions() == []
    moves = c.transactions(3600)
    assert [(row["transactionType"], row["size"]) for row in moves] == [("TRADE", "-1250.50"), ("WITH", "-20.00"), ("TRADE", "-1.85")]
    assert moves[2]["instrumentName"] == "Spot Gold ($1)"
    with pytest.raises(CapitalError, match="historical-data-allowance"):   # le quota de la semaine : inutile d'attendre
        c.candles("E", "MINUTE_30", pd.Timestamp("2026-12-01", tz="UTC"), pd.Timestamp("2026-12-02", tz="UTC"))
    assert len([x for x in c.http.calls if x["path"] == "/prices/E"]) == 1


def test_open_and_close_in_demo_only():
    position = {"position": {"dealId": "D1", "direction": "BUY", "size": 2, "createdDateUTC": "2026-12-19T09:00:00"}, "market": {"epic": "E"}}
    c = client({
        ("GET", "/markets/E"): Reply(200, {"instrument": {"currencies": [{"code": "EUR"}], "valueOfOnePip": "1.00"}}),
        ("POST", "/positions/otc"): [Reply(200, {"dealReference": "R1"}), Reply(200, {"dealReference": "R2"})],
        ("GET", "/confirms/R1"): Reply(200, {"dealStatus": "ACCEPTED", "dealId": "D1", "level": 100}),
        ("GET", "/confirms/R2"): Reply(200, {"dealStatus": "ACCEPTED", "dealId": "D1", "level": 101}),
        ("GET", "/positions"): [Reply(200, {"positions": [position]}), Reply(200, {"positions": [position]}), Reply(200, {"positions": []})],
        ("GET", "/history/activity"): Reply(200, {"activities": [{"date": "2026-12-19T09:30:00", "epic": "E", "type": "POSITION", "status": "ACCEPTED",
                                                                "details": {"direction": "SELL", "size": 2, "level": 101.5}}]}),
    })
    c.settle_waits = (0,)
    assert c.open_position("E", "BUY", 2, stop_distance=50, guaranteed_stop=True)["level"] == 100
    opened = next(x for x in c.http.calls if x["path"] == "/positions/otc")
    assert opened["json"] == {"epic": "E", "expiry": "-", "direction": "BUY", "size": 2, "orderType": "MARKET", "currencyCode": "EUR",
                              "forceOpen": True, "guaranteedStop": True, "stopDistance": 50}
    closed = c.close_position("D1")
    assert closed["dealStatus"] == "ACCEPTED" and closed["level"] == 101.5 and closed["source"] == "historique"
    sent = [x for x in c.http.calls if x["path"] == "/positions/otc"][1]
    assert sent["method"] == "POST" and sent["headers"]["_method"] == "DELETE" and sent["headers"]["Version"] == "1"
    assert sent["json"] == {"dealId": "D1", "size": 2, "orderType": "MARKET", "direction": "SELL", "expiry": "-"}
    live = IGClient("k", "i", "p", base_url=LIVE_URL, session=Session({}), gap=0, account=None)
    with pytest.raises(CapitalError):
        live.open_position("E", "BUY", 1)


def test_our_names_units_and_account_time():
    """Chez IG : un code par marché, des tailles en contrats, des stops en points et des dates à l'heure du compte."""
    detail = {"instrument": {"valueOfOnePip": "100.00", "currencies": [{"code": "JPY"}]}, "snapshot": {"scalingFactor": 100},
              "dealingRules": {"minDealSize": {"value": 0.2}, "minStepDistance": {"value": 5.0}}}
    held = {"position": {"dealId": "D1", "direction": "SELL", "size": 0.2}, "market": {"epic": "CS.D.USDJPY.MINI.IP"}}
    c = client({
        ("GET", "/markets/CS.D.USDJPY.MINI.IP"): Reply(payload=detail),
        ("POST", "/positions/otc"): Reply(payload={"dealReference": "R1"}),
        ("GET", "/confirms/R1"): Reply(payload={"dealStatus": "ACCEPTED"}),
        ("GET", "/positions"): Reply(payload={"positions": [held]}),
        ("GET", "/prices/CS.D.USDJPY.MINI.IP"): Reply(payload={"prices": []}),
    })
    assert c.market("USDJPY")["dealingRules"]["minDealSize"]["value"] == 2000   # 0,2 contrat de 10 000 dollars
    c.open_position("USDJPY", "SELL", 2000, stop_distance=4.07, guaranteed_stop=True)
    sent = next(x for x in c.http.calls if x["path"] == "/positions/otc")["json"]
    assert (sent["epic"], sent["size"], sent["stopDistance"], sent["currencyCode"]) == ("CS.D.USDJPY.MINI.IP", 0.2, 405.0, "JPY")
    assert [(p["market"]["epic"], p["position"]["size"]) for p in c.positions()] == [("USDJPY", 2000)]
    c.candles("USDJPY", "MINUTE_30", pd.Timestamp("2026-07-01 08:00", tz="UTC"), pd.Timestamp("2026-07-01 09:00", tz="UTC"))
    asked = next(x for x in c.http.calls if x["path"].startswith("/prices/"))["params"]
    assert (asked["from"], asked["to"]) == ("2026-07-01T10:00:00", "2026-07-01T11:00:00")   # heure de Paris, été
    c.http.routes[("GET", "/history/activity")] = Reply(payload={"activities": []})
    c.activity(600)
    sent = next(x for x in c.http.calls if x["path"] == "/history/activity")["params"]
    assert abs(pd.Timestamp(sent["to"], tz="UTC") - pd.Timestamp.now(tz="UTC")) < pd.Timedelta(minutes=1)   # l'historique des ordres reste en UTC


def test_login_again_when_the_account_token_is_refused(monkeypatch):
    monkeypatch.setattr("fast.ig.time.sleep", lambda s: None)
    bad = Reply(401, {"errorCode": "error.security.account-token-invalid"})
    session = Session({("POST", "/session"): LOGIN, ("GET", "/accounts"): [bad, Reply(payload={"accounts": [{"accountId": "A"}]})],
                       ("GET", "/session"): Reply(payload={"accountId": "A"})})
    from fast.capital import account_tag
    c = IGClient("k", "id", "pw", session=session, gap=0, pause=0, account=account_tag("A", "k"))
    c.login_pause = 0
    c.login()
    assert c.tokens and len([x for x in session.calls if x["path"] == "/session" and x["method"] == "POST"]) == 2


def test_all_markets_reads_the_fixed_list_in_batches_under_our_names():
    from fast import ig

    assert all(ig.MARKETS[name][0] == ig.CODES[name] for name in ig.RULES)   # la liste de l'explorateur ne déplace pas un marché du bot à règles
    assert len(set(ig.CODES.values())) == len(ig.CODES)                      # un code IG, un seul nom
    asked = []

    class Server(Session):
        def request(self, method, url, headers=None, params=None, json=None, timeout=None):
            if (params or {}).get("epics"):
                codes = params["epics"].split(",")
                asked.append((len(codes), headers["Version"], params["filter"]))
                known = [c for c in codes if c != "IX.D.CAC.IMF.IP"]   # un code qu'IG ne connaît plus : omis sans erreur
                return Reply(200, {"marketDetails": [{"instrument": {"epic": c}, "snapshot": {"bid": 1.0, "offer": 1.1, "marketStatus": "TRADEABLE"}} for c in known]})
            return super().request(method, url, headers=headers, params=params, json=json)

    c = IGClient("k", "id", "pw", session=Server({("POST", "/session"): LOGIN}), gap=0, pause=0, account=None)
    rows = {row["epic"]: row for row in c.all_markets()}
    assert sum(n for n, _, _ in asked) == len(ig.MARKETS) and all(n <= 50 and version == "2" and kind == "SNAPSHOT_ONLY" for n, version, kind in asked)
    assert set(rows) == set(ig.MARKETS) - {"FR40"}
    assert rows["GOLD"] == {"bid": 1.0, "offer": 1.1, "marketStatus": "TRADEABLE", "epic": "GOLD", "instrumentType": "COMMODITIES"}   # l'or : une devise pour IG
    assert rows["BTCUSD"]["instrumentType"] == "CRYPTOCURRENCIES" and rows["WE_DE40"]["instrumentType"] == "WEEKEND"


def test_allowances_give_the_limits_of_the_key_without_the_key():
    app = {"name": "bots", "apiKey": "cle-secrete", "status": "ENABLED", "allowanceAccountOverall": 30, "allowanceAccountTrading": 100,
           "allowanceApplicationOverall": 60, "allowanceAccountHistoricalData": 10000, "concurrentSubscriptionsLimit": 40, "allowEquities": False}
    c = IGClient("k", "id", "pw", session=Session({("POST", "/session"): LOGIN, ("GET", "/operations/application"): Reply(200, [app])}), gap=0, pause=0, account=None)
    assert c.allowances() == [{k: v for k, v in app.items() if k not in ("name", "apiKey")}]


def test_crowd_reads_the_share_of_buyers_by_market_id_and_learns_the_ids_once(monkeypatch):
    from fast import ig, univers_ig

    listed = {name: ig.MARKETS[name] for name in ("DE40", "GOLD", "EURGBP", "SG25")}
    monkeypatch.setattr(ig, "MARKETS", listed)
    monkeypatch.setattr(univers_ig, "MARKETS", listed)
    details = {"marketDetails": [{"instrument": {"epic": listed["DE40"][0], "marketId": "DE30"}}, {"instrument": {"epic": listed["GOLD"][0], "marketId": "GC"}},
                                 {"instrument": {"epic": listed["EURGBP"][0], "marketId": "EURGBP"}}, {"instrument": {"epic": listed["SG25"][0]}}]}
    share = lambda market, longs, shorts: {"marketId": market, "longPositionPercentage": longs, "shortPositionPercentage": shorts}
    c = client({("GET", "/markets"): Reply(200, details),
                ("GET", "/clientsentiment"): Reply(200, {"clientSentiments": [share("DE30", 62.0, 38.0), share("GC", 77.0, 23.0), share("EURGBP", 0.0, 0.0)]})})
    c.login()
    assert c.crowd() == {"DE40": 62.0, "GOLD": 77.0} == c.crowd()        # EURGBP : aucun client compté ; SG25 : pas de marketId
    reads = [(call["path"], call["params"], call["headers"]["Version"]) for call in c.http.calls if call["method"] == "GET"]
    assert reads == [("/markets", {"epics": ",".join(code for code, _ in listed.values())}, "2")] + [("/clientsentiment", {"marketIds": "DE30,EURGBP,GC"}, "1")] * 2
    said = []
    assert univers_ig.crowd(c, said.append) == {"DE40": 62.0, "GOLD": 77.0}
    assert said[0] == "Foule : 3 marketId pour 4 marchés, 2 avec une part d'acheteurs" and "   GOLD | GC | 77.0" in said


def test_connection_left_idle_is_not_reused(monkeypatch):
    """Entre deux décisions il se passe une demi-heure : la requête suivante part sur une connexion neuve, pas celles qui se suivent."""
    now, closed = [1000.0], []
    monkeypatch.setattr("fast.ig.time.monotonic", lambda: now[0])
    c = client({("GET", "/positions"): Reply(200, {"positions": []})})
    c.http.close = lambda: closed.append(now[0])
    c.positions()
    now[0] += 5
    c.positions()
    assert closed == []
    now[0] += 1800
    c.positions()
    assert closed == [2805.0]

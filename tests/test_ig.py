import pandas as pd
import pytest

from fast.capital import AccessRefused, CapitalError
from fast.ig import DEMO_URL, LIVE_URL, IGClient


class Response:
    def __init__(self, payload, status=200, headers=None):
        self.payload, self.status_code, self.headers = payload, status, headers or {}

    def json(self):
        return self.payload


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


LOGIN = Response({"accounts": [{}]}, headers={"CST": "c", "X-SECURITY-TOKEN": "x"})


def client(routes, **kw):
    return IGClient("k", "id", "pw", session=Session({("POST", "/session"): LOGIN, **routes}), gap=0, account=None, **kw)


def bar(ts, close):
    side = {"bid": close - 0.5, "ask": close + 0.5}
    return {"snapshotTimeUTC": ts, "openPrice": side, "highPrice": side, "lowPrice": side, "closePrice": side, "lastTradedVolume": 1}


def test_login_headers_and_refusal():
    c = client({})
    c.login()
    sent = c.http.calls[0]
    assert sent["headers"]["X-IG-API-KEY"] == "k" and sent["headers"]["Version"] == "2"
    assert sent["json"] == {"identifier": "id", "password": "pw"}
    refused = IGClient("k", "i", "p", session=Session({("POST", "/session"): Response({"errorCode": "error.security.invalid-details"}, 401)}), gap=0, account=None)
    with pytest.raises(AccessRefused):
        refused.login()
    quota = IGClient("k", "i", "p", session=Session({("POST", "/session"): Response({"errorCode": "error.public-api.exceeded-api-key-allowance"}, 403)}), gap=0, account=None)
    with pytest.raises(CapitalError):
        quota.login()


def test_candles_reuse_kept_bars():
    end = pd.Timestamp.now(tz="UTC").floor("30min")
    t = [end - pd.Timedelta(minutes=30 * i) for i in (3, 2, 1)]
    iso = lambda ts: f"{ts:%Y-%m-%dT%H:%M:%S}"
    c = client({("GET", "/prices/E"): [
        Response({"prices": [bar(iso(t[0]), 10), bar(iso(t[1]), 11)], "metadata": {"allowance": {"remainingAllowance": 9998}}}),
        Response({"prices": [bar(iso(t[1]), 12), bar(iso(t[2]), 13)]}),
    ]})
    first = c.candles("E", "MINUTE_30", t[0], t[1])
    assert list(first["close"]) == [10, 11] and c.allowance == {"remainingAllowance": 9998}
    second = c.candles("E", "MINUTE_30", t[0], end)
    assert list(second["close"]) == [10, 12, 13]   # la dernière bougie gardée est relue, les autres non
    prices = [x for x in c.http.calls if x["path"] == "/prices/E"]
    assert prices[1]["params"]["from"] == iso(t[1]) and prices[1]["params"]["pageSize"] == 0 and "max" not in prices[1]["params"]
    assert prices[0]["headers"]["Version"] == "3"


def test_open_and_close_in_demo_only():
    position = {"position": {"dealId": "D1", "direction": "BUY", "size": 2, "createdDateUTC": "2026-12-19T09:00:00"}, "market": {"epic": "E"}}
    c = client({
        ("GET", "/markets/E"): Response({"instrument": {"currencies": [{"code": "EUR"}]}}),
        ("POST", "/positions/otc"): [Response({"dealReference": "R1"}), Response({"dealReference": "R2"})],
        ("GET", "/confirms/R1"): Response({"dealStatus": "ACCEPTED", "dealId": "D1", "level": 100}),
        ("GET", "/confirms/R2"): Response({"dealStatus": "ACCEPTED", "dealId": "D1", "level": 101}),
        ("GET", "/positions"): [Response({"positions": [position]}), Response({"positions": [position]}), Response({"positions": []})],
        ("GET", "/history/activity"): Response({"activities": [{"date": "2026-12-19T09:30:00", "epic": "E", "type": "POSITION", "status": "ACCEPTED",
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

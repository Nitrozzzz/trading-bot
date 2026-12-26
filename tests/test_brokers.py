import json
import time

import pytest
import requests

from bot.brokers.base import BrokerError, round_down
from bot.brokers.bitvavo import BitvavoBroker, sign
from bot.brokers.paper import PaperBroker
from bot.brokers.trading212 import Trading212Broker, _retry_delay, resolve_tickers
from bot.models import Order

from .conftest import Reply


class FakeSession:
    """Rejoue des réponses par (méthode, fin d'URL) et garde la trace des appels."""

    def __init__(self, routes):
        self.routes = routes
        self.calls = []
        self.auth = None

    def request(self, method, url, json=None, data=None, headers=None, timeout=None, params=None):
        self.calls.append({"method": method, "url": url, "json": json, "data": data, "headers": headers})
        for (m, suffix), responses in self.routes.items():
            if m == method and url.endswith(suffix):
                return responses.pop(0) if len(responses) > 1 else responses[0]
        raise AssertionError(f"appel inattendu : {method} {url}")

    def get(self, url, params=None, timeout=None):
        return self.request("GET", url, params=params)


class CutSession(FakeSession):
    """La réponse à un ordre se perd en route."""

    def request(self, method, url, **kwargs):
        if method == "POST":
            self.calls.append({"method": method, "url": url})
            raise requests.ConnectionError("coupure")
        return super().request(method, url, **kwargs)


# --- Courtier simulé ----------------------------------------------------------

def test_paper_buy_then_sell_accounts_for_fees(tmp_path):
    broker = PaperBroker("bitvavo", tmp_path / "p.json", {"BTC": 50_000.0}, 100.0, 0.0025)
    fill = broker.execute(Order("crypto", "BTC", "buy", 40.0), 50_000.0)
    assert fill.status == "filled" and fill.fee_eur == pytest.approx(0.10)
    assert broker.cash == pytest.approx(60.0)
    assert broker.account().positions["BTC"].value == pytest.approx(39.90)

    fill = broker.execute(Order("crypto", "BTC", "sell", 0.0, close=True), 50_000.0)
    assert fill.status == "filled"
    assert broker.cash == pytest.approx(60.0 + 39.90 * (1 - 0.0025))
    assert broker.account().positions == {}


def test_paper_state_survives_a_restart(tmp_path):
    path = tmp_path / "neuf" / "p.json"
    PaperBroker("t212", path, {"A": 10.0}, 100.0, 0.0).execute(Order("etf", "A", "buy", 30.0), 10.0)
    again = PaperBroker("t212", path, {"A": 12.0}, 999.0, 0.0)
    assert again.cash == pytest.approx(70.0)
    assert again.account().positions["A"].value == pytest.approx(36.0)
    with pytest.raises(KeyError, match="pas de prix pour A dans le courtier simulé t212"):   # plutôt qu'une ligne comptée à zéro
        PaperBroker("t212", path, {}, 0.0, 0.0).account()


def test_paper_cannot_spend_more_than_its_cash(tmp_path):
    broker = PaperBroker("t212", tmp_path / "p.json", {"A": 10.0}, 20.0, 0.0)
    fill = broker.execute(Order("etf", "A", "buy", 50.0), 11.0)   # le cours connu passe avant l'indication
    assert fill.value_eur == pytest.approx(20.0) and broker.cash == pytest.approx(0.0) and fill.quantity == pytest.approx(2.0)
    assert broker.execute(Order("etf", "A", "buy", 50.0), 10.0).status == "skipped"
    assert broker.execute(Order("etf", "A", "sell", 5.0), 10.0).quantity == pytest.approx(0.5)   # un allègement ne vend pas la ligne
    assert broker.account().positions["A"].quantity == pytest.approx(1.5)
    assert broker.execute(Order("etf", "B", "sell", 5.0), 10.0).status == "skipped"
    assert broker.execute(Order("etf", "B", "buy", 5.0), 0.5).quantity == pytest.approx(10.0)   # un cours sous 1 € reste un cours


@pytest.mark.parametrize("price", [0.0, -1.0])
def test_paper_refuses_an_order_without_a_price(tmp_path, price):
    broker = PaperBroker("t212", tmp_path / "p.json", {}, 20.0, 0.0)
    assert broker.execute(Order("etf", "A", "buy", 10.0), price).status == "error" and broker.cash == 20.0


# --- Bitvavo ------------------------------------------------------------------

def test_bitvavo_signature_matches_the_documented_example():
    body = '{"market":"BTC-EUR","side":"buy","price":"5000","amount":"1.23","orderType":"limit"}'
    assert sign("bitvavo", 1548172481125, "POST", "/v2/order", body) == (
        "44d022723a20973a18f7ee97398b9fdd405d2d019c8d39e24b8cc0dcb39ca016"
    )


BITVAVO_ASSETS = [{"id": "BTC", "market": "BTC-EUR"}, {"id": "ETH", "market": "ETH-EUR"}]
MARKET = {"market": "BTC-EUR", "status": "trading", "minOrderInQuoteAsset": "5", "quantityDecimals": 8}


def bitvavo(routes):
    session = FakeSession(routes)
    return BitvavoBroker("key", "secret", BITVAVO_ASSETS, 7, session=session, clock=lambda: 1700000000.0), session


def test_bitvavo_account_reads_balances_and_prices():
    broker, _ = bitvavo({
        ("GET", "/balance"): [Reply(payload=[
            {"symbol": "EUR", "available": "12.5", "inOrder": "0"},
            {"symbol": "BTC", "available": "0.001", "inOrder": "0"},
            {"symbol": "DOGE", "available": "100", "inOrder": "0"},
        ])],
        ("GET", "/ticker/price"): [Reply(payload={"market": "BTC-EUR", "price": "60000"})],
    })
    account = broker.account()
    assert account.cash == 12.5
    assert list(account.positions) == ["BTC"]  # DOGE n'est pas géré par le bot
    assert account.positions["BTC"].value == pytest.approx(60.0)


def test_bitvavo_buy_sends_a_signed_market_order_in_euros():
    broker, session = bitvavo({
        ("GET", "/markets"): [Reply(payload=[MARKET])],
        ("POST", "/order"): [Reply(payload={
            "orderId": "abc", "status": "filled", "filledAmount": "0.0005",
            "filledAmountQuote": "29.93", "feePaid": "0.07", "feeCurrency": "EUR",
        })],
    })
    fill = broker.execute(Order("crypto", "BTC", "buy", 30.004), 60_000.0)
    call = next(c for c in session.calls if c["method"] == "POST")
    body = json.loads(call["data"])
    assert body["market"] == "BTC-EUR" and body["side"] == "buy" and body["orderType"] == "market"
    assert body["amountQuote"] == "30.00" and body["operatorId"] == 7 and "amount" not in body
    assert call["headers"]["Bitvavo-Access-Signature"] == sign(
        "secret", 1700000000000, "POST", "/v2/order", call["data"]
    )
    assert fill.status == "filled" and fill.fee_eur == pytest.approx(0.07)
    assert fill.price == pytest.approx(29.93 / 0.0005)


def test_bitvavo_exit_sells_the_exact_available_amount():
    broker, session = bitvavo({
        ("GET", "/balance"): [Reply(payload=[{"symbol": "BTC", "available": "0.00123456789"}])],
        ("GET", "/ticker/price"): [Reply(payload={"price": "60000"})],
        ("GET", "/markets"): [Reply(payload=[MARKET])],
        ("POST", "/order"): [Reply(payload={"orderId": "x", "status": "filled",
                                                    "filledAmount": "0.00123456", "filledAmountQuote": "74.07"})],
    })
    broker.account()
    broker.execute(Order("crypto", "BTC", "sell", 74.0, close=True), 60_000.0)
    body = json.loads(next(c for c in session.calls if c["method"] == "POST")["data"])
    assert body["amount"] == "0.00123456" and "amountQuote" not in body


def test_bitvavo_skips_orders_under_the_market_minimum():
    broker, session = bitvavo({("GET", "/markets"): [Reply(payload=[MARKET])]})
    fill = broker.execute(Order("crypto", "BTC", "buy", 4.0), 60_000.0)
    assert fill.status == "skipped"
    assert not [c for c in session.calls if c["method"] == "POST"]


def test_bitvavo_sends_nothing_on_a_halted_market_and_an_unfilled_order_is_pending():
    order = {"orderId": "abc", "status": "new", "filledAmount": "0", "filledAmountQuote": "0"}
    for status, expected, posts in (("halted", "skipped", 0), ("trading", "pending", 1)):
        broker, session = bitvavo({("GET", "/markets"): [Reply(payload=[dict(MARKET, status=status)])], ("POST", "/order"): [Reply(payload=order)]})
        assert broker.execute(Order("crypto", "BTC", "buy", 30.0), 60_000.0).status == expected
        assert len([c for c in session.calls if c["method"] == "POST"]) == posts


def test_bitvavo_rejection_is_reported_not_retried():
    broker, session = bitvavo({
        ("GET", "/markets"): [Reply(payload=[MARKET])],
        ("POST", "/order"): [Reply(status=400, payload={"errorCode": 216, "error": "insufficient balance"})],
    })
    fill = broker.execute(Order("crypto", "BTC", "buy", 30.0), 60_000.0)
    assert fill.status == "rejected" and "insufficient" in fill.message
    assert len([c for c in session.calls if c["method"] == "POST"]) == 1


def test_bitvavo_trim_sells_an_amount_in_euros_and_reports_a_partial_fill():
    broker, session = bitvavo({
        ("GET", "/markets"): [Reply(payload=MARKET)],   # un seul marché demandé : l'API le rend parfois sans liste
        ("POST", "/order"): [Reply(payload={"orderId": "y", "status": "partiallyFilled", "feePaid": "0.0001", "feeCurrency": "BTC"})],
    })
    fill = broker.execute(Order("crypto", "BTC", "sell", 12.345), 60_000.0)
    body = json.loads(next(c for c in session.calls if c["method"] == "POST")["data"])
    assert body["side"] == "sell" and body["amountQuote"] == "12.34" and "amount" not in body and body["responseRequired"] is True
    assert (fill.status, fill.message, fill.fee_eur, fill.price, fill.broker_ref) == ("pending", "statut partiallyFilled", 0.0, 60_000.0, "y")
    assert (fill.quantity, fill.value_eur) == (0.0, 0.0)   # rien d'exécuté pour l'instant : rien de compté


def test_bitvavo_sends_nothing_when_the_order_cannot_go():
    broker, session = bitvavo({("GET", "/markets"): [Reply(payload=[dict(MARKET, status="halted")])]})
    assert broker.execute(Order("crypto", "BTC", "buy", 30.0), 60_000.0).message == "marché BTC-EUR fermé (halted)"
    assert broker.execute(Order("crypto", "SOL", "buy", 30.0), 100.0).status == "error"   # hors de la poche
    session.routes[("GET", "/markets")] = [Reply(payload=[dict(MARKET, minOrderInQuoteAsset="10")])]
    assert broker.execute(Order("crypto", "BTC", "sell", 30.0, close=True), 60_000.0).message == "aucune position à vendre"
    assert broker.execute(Order("crypto", "BTC", "buy", 7.0), 60_000.0).message == "sous le minimum de 10 EUR"   # celui du marché
    assert not [c for c in session.calls if c["method"] == "POST"]
    session.routes.update({("GET", "/balance"): [Reply(payload=[{"symbol": "ETH", "available": "2"}])],
                           ("GET", "/ticker/price"): [Reply(payload={"price": "3000"})]})
    account = broker.account()   # ni euros ni bitcoin : la suite de la poche est lue quand même
    assert account.positions["ETH"].value == 6000.0 and account.cash == 0.0


def test_bitvavo_a_lost_answer_is_an_unknown_fate_and_a_refused_read_is_an_error():
    broker, session = bitvavo({("GET", "/markets"): [Reply(payload=[MARKET])], ("GET", "/balance"): [Reply(status=403, text="clé refusée")]})
    broker.session = cut = CutSession(session.routes)
    fill = broker.execute(Order("crypto", "BTC", "buy", 30.0), 60_000.0)
    assert fill.status == "error" and "coupure" in fill.message and len([c for c in cut.calls if c["method"] == "POST"]) == 1
    with pytest.raises(BrokerError, match="GET /balance : HTTP 403 clé refusée"):
        broker.account()
    cut.routes[("GET", "/markets")] = [Reply(status=503, text="maintenance")]
    with pytest.raises(BrokerError, match="GET /markets : HTTP 503 maintenance"):
        broker.execute(Order("crypto", "BTC", "buy", 30.0), 60_000.0)


# --- Trading 212 --------------------------------------------------------------

T212_ASSETS = [
    {"id": "WORLD", "isin": "IE00B4L5Y983", "yahoo": "EUNL.DE"},
    {"id": "GOLD", "isin": "DE000A0S9GB0", "yahoo": "4GLD.DE"},
]
INSTRUMENTS = [
    {"ticker": "IWDAa_EQ", "isin": "IE00B4L5Y983", "currencyCode": "EUR"},
    {"ticker": "EUNLd_EQ", "isin": "IE00B4L5Y983", "currencyCode": "EUR"},
    {"ticker": "SWDAl_EQ", "isin": "IE00B4L5Y983", "currencyCode": "GBX"},
    {"ticker": "4GLDd_EQ", "isin": "DE000A0S9GB0", "currencyCode": "EUR"},
    {"ticker": "AAPL_US_EQ", "isin": "US0378331005", "currencyCode": "USD"},
]
SUMMARY = {"currency": "EUR", "cash": {"availableToTrade": 50.0}, "totalValue": 100.0}
POSITIONS = [
    {"instrument": {"ticker": "EUNLd_EQ", "currency": "EUR"}, "quantity": 0.5,
     "quantityAvailableForTrading": 0.5, "currentPrice": 100.0, "walletImpact": {"currentValue": 50.0}},
    {"instrument": {"ticker": "AAPL_US_EQ", "currency": "USD"}, "quantity": 1.0,
     "quantityAvailableForTrading": 1.0, "currentPrice": 200.0, "walletImpact": {"currentValue": 185.0}},
]


def t212(extra_routes=None, mode="demo"):
    routes = {
        ("GET", "/equity/metadata/instruments"): [Reply(payload=INSTRUMENTS)],
        ("GET", "/equity/account/summary"): [Reply(payload=SUMMARY)],
        ("GET", "/equity/positions"): [Reply(payload=POSITIONS)],
        ("GET", "/equity/orders"): [Reply(payload=[])],
    }
    routes.update(extra_routes or {})
    session = FakeSession(routes)
    broker = Trading212Broker("k", "s", mode, T212_ASSETS, session=session, sleep=lambda _: None)
    return broker, session


def test_t212_resolves_the_euro_line_matching_the_expected_symbol():
    assert resolve_tickers(T212_ASSETS, INSTRUMENTS) == {"WORLD": "EUNLd_EQ", "GOLD": "4GLDd_EQ"}
    # Aucune ligne ne porte le symbole attendu : le choix ne dépend pas de l'ordre de la liste.
    lines = [{"isin": "IE00B4L5Y983", "currencyCode": "EUR", "ticker": t} for t in ("Bd_EQ", "Ad_EQ", "Cd_EQ")]
    assert resolve_tickers(T212_ASSETS[:1], lines) == {"WORLD": "Ad_EQ"}
    assert resolve_tickers(T212_ASSETS[:1], lines + [dict(lines[0], ticker="EUNLx_EQ")]) == {"WORLD": "EUNLx_EQ"}


def test_t212_reads_the_instruments_again_when_an_etf_is_added(tmp_path):
    routes = {("GET", "/equity/metadata/instruments"): [Reply(payload=INSTRUMENTS)]}
    for assets, mode, calls in ((T212_ASSETS[:1], "demo", 1), (T212_ASSETS, "demo", 1), (T212_ASSETS, "demo", 0), (T212_ASSETS, "live", 1)):
        session = FakeSession(routes)
        broker = Trading212Broker("k", "s", mode, assets, tmp_path / "i.json", session=session)
        assert set(broker.tickers()) == {a["id"] for a in assets} and len(session.calls) == calls
    # La liste gardée sert 7 jours, et jamais à l'autre serveur.
    cache = json.loads((tmp_path / "i.json").read_text())
    for mode, age_days, calls in (("demo", 6.5, 0), ("demo", 7.5, 1), ("live", 0, 1)):
        (tmp_path / "i.json").write_text(json.dumps(dict(cache, mode="demo", fetched_at=time.time() - age_days * 86400)))
        session = FakeSession(routes)
        Trading212Broker("k", "s", mode, T212_ASSETS, tmp_path / "i.json", session=session).tickers()
        assert len(session.calls) == calls


def test_t212_instrument_cache_survives_a_run_killed_while_writing(tmp_path, monkeypatch):
    routes, path = {("GET", "/equity/metadata/instruments"): [Reply(payload=INSTRUMENTS)]}, tmp_path / "i.json"
    broker = lambda assets: Trading212Broker("k", "s", "demo", assets, path, session=FakeSession(routes))
    broker(T212_ASSETS[:1]).tickers()

    def killed(path, text, **kwargs):   # le processus meurt au milieu de l'écriture
        open(path, "w").write(text[:len(text) // 2])
        raise KeyboardInterrupt

    monkeypatch.setattr(type(path), "write_text", killed)
    with pytest.raises(KeyboardInterrupt):
        broker(T212_ASSETS).tickers()   # un ETF ajouté : le cache est à refaire
    monkeypatch.undo()
    assert set(broker(T212_ASSETS).tickers()) == {"WORLD", "GOLD"}


def test_t212_ticker_override_wins():
    assets = [dict(T212_ASSETS[0], t212_ticker="IWDAa_EQ"), {"id": "APPLE", "isin": "US0378331005"}, T212_ASSETS[1]]
    assert resolve_tickers(assets, INSTRUMENTS) == {"WORLD": "IWDAa_EQ", "GOLD": "4GLDd_EQ"}   # Apple n'a pas de ligne en euros


def test_t212_uses_basic_auth_and_the_right_environment():
    demo, session = t212()
    live, _ = t212(mode="live")
    assert session.auth == ("k", "s")
    assert demo.base_url == "https://demo.trading212.com/api/v0"
    assert live.base_url == "https://live.trading212.com/api/v0"


def test_t212_account_only_sees_the_bot_universe():
    broker, _ = t212()
    account = broker.account()
    assert account.cash == 50.0
    assert list(account.positions) == ["WORLD"]  # la ligne Apple ouverte à la main est ignorée
    assert account.positions["WORLD"].value == 50.0


def test_t212_values_a_line_without_wallet_figures_and_forgets_a_line_that_is_gone():
    bare = [POSITIONS[1], {"instrument": {"ticker": "4GLDd_EQ"}, "quantity": 0}, {"instrument": {"ticker": "EUNLd_EQ"}, "quantity": 0.5, "currentPrice": 90.0}]
    quoted_elsewhere = [dict(POSITIONS[0], currentPrice=110.0)]   # la valeur en euros du compte passe avant le cours de la place
    broker, session = t212({("GET", "/equity/positions"): [Reply(payload=bare), Reply(payload=quoted_elsewhere), Reply(payload=[])],
                            ("POST", "/equity/orders/market"): [Reply(payload={"id": 5, "status": "FILLED"})]})
    account = broker.account()
    assert list(account.positions) == ["WORLD"] and (account.positions["WORLD"].value, account.positions["WORLD"].price) == (45.0, 90.0)
    assert account.reserved == 0.0 and broker.execute(Order("etf", "WORLD", "sell", 18.0), 90.0).quantity == 0.2   # au cours du bot
    assert broker.account().positions["WORLD"].value == 50.0
    assert broker.account().positions == {}
    assert broker.execute(Order("etf", "WORLD", "sell", 45.0, close=True), 90.0).status == "skipped"
    assert [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == [-0.2]


def test_t212_trim_sells_part_of_what_is_free_at_the_price_of_the_line():
    held = [dict(POSITIONS[0], quantityAvailableForTrading=0.3)]
    broker, session = t212({("GET", "/equity/positions"): [Reply(payload=held)],
                            ("POST", "/equity/orders/market"): [Reply(payload={"id": 4, "status": "FILLED"})]})
    broker.account()
    fill = broker.execute(Order("etf", "WORLD", "sell", 20.0), 999.0)   # 100 € la part d'après le compte, pas 999
    assert (fill.status, fill.quantity, fill.price, fill.value_eur, fill.broker_ref) == ("filled", 0.2, 100.0, 20.0, "4")
    broker.execute(Order("etf", "WORLD", "sell", 50.0, close=True), 100.0)
    broker.execute(Order("etf", "WORLD", "sell", 45.0), 100.0)
    assert [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == [-0.2, -0.3, -0.3]   # jamais plus que le disponible


def test_t212_sends_nothing_without_a_price_an_instrument_or_a_line():
    broker, session = t212()
    assert broker.execute(Order("etf", "GOLD", "buy", 25.0), 0.0).status == "error"
    assert broker.execute(Order("etf", "GOLD", "sell", 25.0, close=True), 80.0).message == "aucune position à vendre"
    assert broker.execute(Order("etf", "GOLD", "buy", 0.004), 80.0).message == "quantité nulle après arrondi"
    broker.assets = T212_ASSETS + [{"id": "EM", "isin": "IE00BKM4GZ66", "yahoo": "IS3N.DE"}]
    assert broker.execute(Order("etf", "EM", "buy", 25.0), 30.0).message == "instrument introuvable chez Trading 212"
    assert not [c for c in session.calls if c["method"] == "POST"]


def test_t212_a_lost_answer_is_an_unknown_fate_never_a_second_order():
    broker, session = t212()
    broker.session = cut = CutSession(session.routes)
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 80.0)
    assert (fill.status, fill.quantity, fill.price) == ("error", 0.3125, 80.0) and "coupure" in fill.message
    assert len([c for c in cut.calls if c["method"] == "POST"]) == 1


def test_t212_waits_and_retries_a_read_but_never_an_order():
    busy, naps = Reply(status=429, headers={"x-ratelimit-reset": "0"}, text="trop de demandes"), []
    broker, session = t212({("GET", "/equity/account/summary"): [busy, Reply(payload=SUMMARY)],
                            ("POST", "/equity/orders/market"): [busy, Reply(payload={"id": 1, "status": "FILLED"})]})
    broker.sleep = naps.append
    assert broker.account().cash == 50.0 and naps == [1.0]
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 80.0)
    assert fill.status == "rejected" and fill.message == "HTTP 429 trop de demandes"
    assert len([c for c in session.calls if c["method"] == "POST"]) == 1
    session.routes[("GET", "/equity/account/summary")] = [busy]
    with pytest.raises(BrokerError, match="HTTP 429"):   # trois essais, deux attentes
        broker.account()
    assert naps == [1.0, 1.0, 1.0]
    assert _retry_delay(Reply()) == 5.0 and _retry_delay(Reply(headers={"x-ratelimit-reset": str(time.time() + 3600)})) == 60.0
    assert _retry_delay(Reply(headers={"x-ratelimit-reset": str(time.time() + 20)})) == pytest.approx(20.0, abs=1.0)


def test_t212_buy_sends_a_positive_quantity():
    broker, session = t212({("POST", "/equity/orders/market"): [Reply(payload={"id": 1, "status": "FILLED"})]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 80.0)
    body = next(c for c in session.calls if c["method"] == "POST")["json"]
    assert body == {"ticker": "4GLDd_EQ", "quantity": 0.3125, "extendedHours": False}
    assert fill.status == "filled" and fill.value_eur == pytest.approx(25.0)


def test_t212_exit_sends_the_full_negative_quantity():
    broker, session = t212({("POST", "/equity/orders/market"): [Reply(payload={"id": 2, "status": "FILLED"})]})
    broker.account()
    broker.execute(Order("etf", "WORLD", "sell", 50.0, close=True), 100.0)
    body = next(c for c in session.calls if c["method"] == "POST")["json"]
    assert body["ticker"] == "EUNLd_EQ" and body["quantity"] == -0.5


@pytest.mark.parametrize("free, status, sent", [(0, "skipped", []), (None, "filled", [-0.5])])
def test_t212_sells_nothing_when_no_share_is_available(free, status, sent):
    """0 : toute la ligne est dans un « pie » du propriétaire. Champ vide ou absent : la ligne entière, comme avant."""
    held = [dict(POSITIONS[0], quantityAvailableForTrading=free)]
    broker, session = t212({("GET", "/equity/positions"): [Reply(payload=held)],
                            ("POST", "/equity/orders/market"): [Reply(payload={"id": 2, "status": "FILLED"})]})
    broker.account()
    fill = broker.execute(Order("etf", "WORLD", "sell", 50.0, close=True), 100.0)
    assert fill.status == status and [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == sent


def test_t212_retries_with_fewer_decimals_only_on_precision_errors():
    broker, session = t212({("POST", "/equity/orders/market"): [
        Reply(status=400, text='{"code":"InvalidValue","clarification":"Invalid quantity precision"}'),
        Reply(payload={"id": 3, "status": "FILLED"}),
    ]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    quantities = [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"]
    assert quantities == [0.3246, 0.324]
    assert fill.status == "filled" and fill.quantity == 0.324


def test_t212_tries_each_precision_once_down_to_whole_shares():
    broker, session = t212({("POST", "/equity/orders/market"): [Reply(status=400, text="Invalid quantity precision")]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 250.0), 77.0)
    assert fill.status == "rejected" and fill.message == "HTTP 400 Invalid quantity precision"
    broker.execute(Order("etf", "GOLD", "buy", 40.0), 80.0)   # 0,5 part à toutes les précisions : un seul envoi
    assert [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == [3.2467, 3.246, 3.24, 3.2, 3.0, 0.5]
    # Sortie : la quantité exacte de la ligne d'abord, puis chaque arrondi différent, une fois.
    for held, sent in ((3.123456, [-3.123456, -3.1234, -3.123, -3.12, -3.1, -3.0]), (3.25, [-3.25, -3.2, -3.0])):
        broker, session = t212({("POST", "/equity/orders/market"): [Reply(status=400, text="Invalid quantity precision")],
                                ("GET", "/equity/positions"): [Reply(payload=[dict(POSITIONS[0], quantity=held, quantityAvailableForTrading=held)])]})
        broker.account()
        broker.execute(Order("etf", "WORLD", "sell", 50.0, close=True), 100.0)
        assert [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == sent


def test_t212_other_rejections_are_not_retried():
    broker, session = t212({("POST", "/equity/orders/market"): [
        Reply(status=400, text='{"code":"InsufficientFreeForStocksException"}'),
    ]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    assert fill.status == "rejected"
    assert len([c for c in session.calls if c["method"] == "POST"]) == 1


def test_t212_never_sends_an_order_twice_and_never_sells_more_than_the_line():
    slow = [Reply(status=429, text="Too many requests"), Reply(payload={"id": 4, "status": "FILLED"})]
    broker, session = t212({("POST", "/equity/orders/market"): slow})
    assert broker.execute(Order("etf", "GOLD", "buy", 25.0), 80.0).status == "rejected"   # un 429 sur un ordre n'est pas relancé
    broker.account()
    broker.execute(Order("etf", "WORLD", "sell", 80.0), 100.0)   # allègement de 80 € sur une ligne de 50 €
    assert [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"] == [0.3125, -0.5]


def test_t212_reads_again_when_told_to_slow_down_but_never_resends_an_order():
    broker, session = t212({
        ("GET", "/equity/account/summary"): [Reply(status=429), Reply(payload=SUMMARY)],
        ("POST", "/equity/orders/market"): [Reply(status=429, text="TooManyRequests"), Reply(payload={"id": 1, "status": "FILLED"})],
    })
    assert broker.account().cash == 50.0
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 80.0)
    assert fill.status != "filled" and len([c for c in session.calls if c["method"] == "POST"]) == 1


@pytest.mark.parametrize("waiting", [{"ticker": "4GLDd_EQ"}, {"instrument": {"ticker": "4GLDd_EQ"}}])   # les deux formes de l'API
def test_t212_sends_nothing_on_a_ticker_that_already_has_a_pending_order(waiting):
    broker, session = t212({("GET", "/equity/orders"): [Reply(payload=[waiting])]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    assert fill.status == "pending"
    assert not [c for c in session.calls if c["method"] == "POST"]


def test_t212_order_still_working_is_reported_as_pending():
    broker, _ = t212({
        ("POST", "/equity/orders/market"): [Reply(payload={"id": 9, "status": "NEW"})],
        ("GET", "/equity/orders/9"): [Reply(payload={"id": 9, "status": "NEW"})],
    })
    naps = []
    broker.sleep = naps.append
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    assert fill.status == "pending" and fill.broker_ref == "9" and naps == [1.2] * 5
    assert (fill.quantity, fill.price, fill.message) == (0.3246, 77.0, "statut NEW") and fill.value_eur == pytest.approx(24.9942)
    broker, _ = t212({("POST", "/equity/orders/market"): [Reply(payload={"id": 9, "status": "NEW"})],
                      ("GET", "/equity/orders/9"): [Reply(payload={"id": 9, "status": "FILLED"})]})
    broker.sleep = naps.append
    assert broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0).status == "filled" and len(naps) == 6   # exécuté à la première relecture


HISTORY = ("GET", "/equity/history/orders?ticker=4GLDd_EQ&limit=50")


@pytest.mark.parametrize("answer, status", [
    (Reply(payload={"items": [{"order": {"id": 9, "status": "FILLED"}}]}), "filled"),
    (Reply(payload={"items": [{"order": {"id": 8, "status": "FILLED"}}, {"order": {"id": 9, "status": "REJECTED"}}]}), "rejected"),
    (Reply(payload={"items": []}), "pending"),          # pas encore dans l'historique : sort inconnu
    (Reply(status=403, text="Scope( history:orders ) missing for API key"), "pending"),
])
def test_t212_an_order_gone_from_the_list_is_looked_up_in_the_history(answer, status):
    broker, _ = t212({
        ("POST", "/equity/orders/market"): [Reply(payload={"id": 9, "status": "NEW"})],
        ("GET", "/equity/orders/9"): [Reply(status=404)],
        HISTORY: [answer],
    })
    assert broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0).status == status


def test_t212_counts_the_cash_held_by_waiting_orders():
    cash = {"availableToTrade": 20.0, "reservedForOrders": 30.0}
    broker, _ = t212({("GET", "/equity/account/summary"): [Reply(payload=dict(SUMMARY, cash=cash))]})
    account = broker.account()
    assert (account.cash, account.reserved) == (20.0, 30.0)


def test_t212_refuses_an_account_it_cannot_value():
    for routes in ({("GET", "/equity/positions"): [Reply(payload=[{"instrument": {"ticker": "EUNLd_EQ"}, "quantity": 0.5}])]},
                   {("GET", "/equity/positions"): [Reply(payload=[{"instrument": {"ticker": "EUNLd_EQ"}, "currentPrice": 100.0}])]},
                   {("GET", "/equity/account/summary"): [Reply(payload={"currency": "EUR"})]}):
        with pytest.raises(Exception, match="illisible"):   # compté à zéro, le compte passerait pour une perte : coupe-circuit
            t212(routes)[0].account()
    # Une ligne ouverte à la main, hors du bot, ne bloque rien, même illisible.
    assert t212({("GET", "/equity/positions"): [Reply(payload=[{"instrument": {"ticker": "AAPL_US_EQ"}}])]})[0].account().positions == {}


def test_t212_refuses_an_account_not_in_euros():
    broker, _ = t212({("GET", "/equity/account/summary"): [Reply(payload=dict(SUMMARY, currency="GBP"))]})
    with pytest.raises(Exception, match="euros"):
        broker.account()


def test_round_down_never_rounds_up():
    assert round_down(0.32467, 4) == 0.3246
    assert round_down(0.3, 1) == 0.3
    assert round_down(1.999999, 2) == 1.99
    assert round_down(0.29, 2) == 0.29   # 0.29 * 100 vaut 28.999999999999996

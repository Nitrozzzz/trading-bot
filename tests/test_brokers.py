import json

import pytest

from bot.brokers.base import round_down
from bot.brokers.bitvavo import BitvavoBroker, sign
from bot.brokers.paper import PaperBroker
from bot.brokers.trading212 import Trading212Broker, resolve_tickers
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
    path = tmp_path / "p.json"
    PaperBroker("t212", path, {"A": 10.0}, 100.0, 0.0).execute(Order("etf", "A", "buy", 30.0), 10.0)
    again = PaperBroker("t212", path, {"A": 12.0}, 999.0, 0.0)
    assert again.cash == pytest.approx(70.0)
    assert again.account().positions["A"].value == pytest.approx(36.0)


def test_paper_cannot_spend_more_than_its_cash(tmp_path):
    broker = PaperBroker("t212", tmp_path / "p.json", {"A": 10.0}, 20.0, 0.0)
    fill = broker.execute(Order("etf", "A", "buy", 50.0), 10.0)
    assert fill.value_eur == pytest.approx(20.0) and broker.cash == pytest.approx(0.0)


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


def test_t212_reads_the_instruments_again_when_an_etf_is_added(tmp_path):
    routes = {("GET", "/equity/metadata/instruments"): [Reply(payload=INSTRUMENTS)]}
    for assets, mode, calls in ((T212_ASSETS[:1], "demo", 1), (T212_ASSETS, "demo", 1), (T212_ASSETS, "demo", 0), (T212_ASSETS, "live", 1)):
        session = FakeSession(routes)
        broker = Trading212Broker("k", "s", mode, assets, tmp_path / "i.json", session=session)
        assert set(broker.tickers()) == {a["id"] for a in assets} and len(session.calls) == calls


def test_t212_ticker_override_wins():
    assets = [dict(T212_ASSETS[0], t212_ticker="IWDAa_EQ")]
    assert resolve_tickers(assets, INSTRUMENTS) == {"WORLD": "IWDAa_EQ"}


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


def test_t212_sells_nothing_when_no_share_is_available():
    held = [dict(POSITIONS[0], quantityAvailableForTrading=0)]   # toute la ligne est dans un « pie » du propriétaire
    broker, session = t212({("GET", "/equity/positions"): [Reply(payload=held)],
                            ("POST", "/equity/orders/market"): [Reply(payload={"id": 2, "status": "FILLED"})]})
    broker.account()
    fill = broker.execute(Order("etf", "WORLD", "sell", 50.0, close=True), 100.0)
    assert fill.status == "skipped" and not [c for c in session.calls if c["method"] == "POST"]


def test_t212_retries_with_fewer_decimals_only_on_precision_errors():
    broker, session = t212({("POST", "/equity/orders/market"): [
        Reply(status=400, text='{"code":"InvalidValue","clarification":"Invalid quantity precision"}'),
        Reply(payload={"id": 3, "status": "FILLED"}),
    ]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    quantities = [c["json"]["quantity"] for c in session.calls if c["method"] == "POST"]
    assert quantities == [0.3246, 0.324]
    assert fill.status == "filled" and fill.quantity == 0.324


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


def test_t212_sends_nothing_on_a_ticker_that_already_has_a_pending_order():
    broker, session = t212({("GET", "/equity/orders"): [Reply(payload=[{"ticker": "4GLDd_EQ"}])]})
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    assert fill.status == "pending"
    assert not [c for c in session.calls if c["method"] == "POST"]


def test_t212_order_still_working_is_reported_as_pending():
    broker, _ = t212({
        ("POST", "/equity/orders/market"): [Reply(payload={"id": 9, "status": "NEW"})],
        ("GET", "/equity/orders/9"): [Reply(payload={"id": 9, "status": "NEW"})],
    })
    fill = broker.execute(Order("etf", "GOLD", "buy", 25.0), 77.0)
    assert fill.status == "pending" and fill.broker_ref == "9"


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


def test_t212_refuses_an_account_not_in_euros():
    broker, _ = t212({("GET", "/equity/account/summary"): [Reply(payload=dict(SUMMARY, currency="GBP"))]})
    with pytest.raises(Exception, match="euros"):
        broker.account()


def test_round_down_never_rounds_up():
    assert round_down(0.32467, 4) == 0.3246
    assert round_down(0.3, 1) == 0.3
    assert round_down(1.999999, 2) == 1.99

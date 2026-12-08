import numpy as np
import pandas as pd
import pytest

from fast import backtest, rules
from fast.fetch import bitvavo_candles


def session_bars(days=40, drift=0.0, seed=0, bars_per_day=7):
    """Séances de 7 bougies d'une heure, heure de New York."""
    rng = np.random.default_rng(seed)
    rows, index, price = [], [], 100.0
    for day in pd.bdate_range("2026-01-05", periods=days, tz="America/New_York"):
        for i in range(bars_per_day):
            open_ = price
            price = open_ * (1 + drift + rng.normal(0, 0.001))
            rows.append((open_, max(open_, price) * 1.0002, min(open_, price) * 0.9998, price, 1000))
            index.append(day + pd.Timedelta(hours=9, minutes=30) + pd.Timedelta(hours=i))
    return pd.DataFrame(rows, columns=["open", "high", "low", "close", "volume"], index=pd.DatetimeIndex(index))


def test_simulate_charges_half_the_round_trip_on_each_change():
    close = pd.Series([100.0, 101.0, 102.01, 102.01], index=pd.date_range("2026-01-05", periods=4, freq="h"))
    position = pd.Series([1.0, 1.0, 0.0, 0.0], index=close.index)
    net = backtest.simulate(close, position, 0.01)
    assert net.iloc[0] == pytest.approx(0.01 - 0.005)
    assert net.iloc[1] == pytest.approx(0.01)
    assert net.iloc[2] == pytest.approx(-0.005)
    gross = backtest.trades(close, position)
    assert len(gross) == 1 and gross.iloc[0] == pytest.approx(0.0201)


def test_rules_never_hold_overnight_on_sessions():
    bars = session_bars()
    last_of_day = pd.Series(bars.index.date, index=bars.index)
    last_of_day = last_of_day != last_of_day.shift(-1)
    for rule in (rules.noise_area, rules.first_to_last, rules.opening_range):
        position = rule(bars)
        assert (position[last_of_day] == 0).all(), rule.__name__
        assert set(position.unique()) <= {-1.0, 0.0, 1.0}


def test_noise_area_follows_a_strong_intraday_trend():
    bars = session_bars(days=40, drift=0.0)
    day = bars.index.date == bars.index.date[-1]
    trend = np.cumprod(np.full(day.sum(), 1.01))
    start = bars.loc[day, "open"].iloc[0]
    bars.loc[day, "close"] = start * trend
    bars.loc[day, "high"] = bars.loc[day, "close"]
    position = rules.noise_area(bars)
    assert (position[day].iloc[:-1] == 1.0).all()
    assert (rules.noise_area(bars.iloc[: 7 * 10]) == 0).all()  # pas assez d'historique


def test_rules_do_not_look_ahead():
    bars = session_bars(days=40, seed=3)
    cut = len(bars) - 7 * 5
    changed = bars.copy()
    changed.iloc[cut:, :4] *= 1.5
    for rule in (rules.noise_area, rules.first_to_last, rules.opening_range, rules.donchian, rules.ema_trend):
        before = rule(bars).iloc[: cut - 1]
        after = rule(changed).iloc[: cut - 1]
        pd.testing.assert_series_equal(before, after, check_names=False)


def test_first_to_last_trades_only_the_last_bar():
    bars = session_bars(days=5)
    position = rules.first_to_last(bars)
    per_day = position.groupby(bars.index.date).apply(lambda s: list(s != 0))
    assert per_day.iloc[0] == [False] * 7  # pas de veille pour le premier jour
    for flags in per_day.iloc[1:]:
        assert flags[:5] == [False] * 5 and flags[6] is False


def test_donchian_and_ema_are_long_only():
    bars = session_bars(days=60, drift=0.0005)
    for rule in (rules.donchian, rules.ema_trend):
        position = rule(bars)
        assert set(position.unique()) <= {0.0, 1.0}
        assert position.sum() > 0


def test_summary_net_falls_as_costs_rise():
    bars = session_bars(days=60, seed=5)
    row = backtest.summarize(bars, rules.opening_range(bars), {"a": 0.0, "b": 0.001})
    assert row["trades"] > 0
    assert row["net"]["b"] < row["net"]["a"]


def test_resample_builds_thirty_minute_bars():
    index = pd.date_range("2026-01-05 09:30", periods=12, freq="5min", tz="America/New_York")
    bars = pd.DataFrame(
        {"open": range(12), "high": range(1, 13), "low": range(12), "close": range(1, 13), "volume": 1.0}, index=index
    ).astype(float)
    out = backtest.resample(bars, "30min")
    assert list(out.index.strftime("%H:%M")) == ["09:30", "10:00"]
    assert out["open"].tolist() == [0.0, 6.0] and out["close"].tolist() == [6.0, 12.0]


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self.payload


class FakeSession:
    def __init__(self, pages):
        self.pages, self.calls = pages, []

    def get(self, url, params, timeout):
        self.calls.append(params)
        return FakeResponse(self.pages.pop(0) if self.pages else [])


def test_bitvavo_candles_pages_backwards_and_sorts():
    hour = 3_600_000
    newest = [[(2000 - i) * hour, "1", "2", "0.5", "1.5", "10"] for i in range(1440)]
    older = [[(560 - i) * hour, "1", "2", "0.5", "1.5", "10"] for i in range(10)]
    session = FakeSession([newest, older])
    frame = bitvavo_candles(
        "BTC-EUR", "1h", pd.Timestamp(0, unit="ms", tz="UTC"), pd.Timestamp(2001 * hour, unit="ms", tz="UTC"),
        session=session, pause=0,
    )
    assert len(frame) == 1450 and frame.index.is_monotonic_increasing
    assert session.calls[1]["end"] == 561 * hour - 1
    assert frame["close"].iloc[0] == 1.5


class CapitalResponse:
    def __init__(self, status, payload=None, headers=None):
        self.status_code, self.payload, self.headers = status, payload or {}, headers or {}

    def json(self):
        return self.payload


class CapitalSession:
    """Faux serveur Capital.com : une session, puis des prix par fenêtre."""

    def __init__(self, expire_first_get=False):
        self.logins, self.gets, self.expire = 0, [], expire_first_get

    def post(self, url, headers, json, timeout):
        assert headers["X-CAP-API-KEY"] == "key" and json["encryptedPassword"] is False
        self.logins += 1
        return CapitalResponse(200, headers={"CST": f"cst{self.logins}", "X-SECURITY-TOKEN": "tok"})

    def request(self, method, url, headers=None, params=None, json=None, timeout=None):
        assert method == "GET"
        return self.get(url, headers, params, timeout)

    def get(self, url, headers, params, timeout):
        self.gets.append((url, dict(params or {}), dict(headers)))
        if self.expire:
            self.expire = False
            return CapitalResponse(401)
        if url.endswith("/markets"):
            return CapitalResponse(200, {"markets": [{"epic": "US500X"}, {"epic": "US500"}]})
        if params["from"].startswith("2026-01-01"):
            return CapitalResponse(404, {"errorCode": "error.prices.not-found"})
        price = {"bid": 99.0, "ask": 101.0}
        return CapitalResponse(
            200,
            {"prices": [{"snapshotTimeUTC": params["from"], "openPrice": price, "highPrice": price, "lowPrice": price,
                         "closePrice": {"bid": 99.5, "ask": 100.5}, "lastTradedVolume": 7}]},
        )


def test_capital_client_logs_in_once_and_pages_by_window():
    from fast.capital import CapitalClient

    session = CapitalSession()
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    start = pd.Timestamp("2026-01-01", tz="UTC")
    frame = client.candles("US500", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 2500))
    assert session.logins == 1 and len(session.gets) == 3
    assert session.gets[0][2] == {"CST": "cst1", "X-SECURITY-TOKEN": "tok"}
    assert len(frame) == 2  # la première fenêtre est vide (404)
    assert client.misses == {"HTTP 404 error.prices.not-found": 1}
    assert frame["close"].iloc[0] == 100.0 and frame["spread"].iloc[0] == 1.0
    assert str(frame.index.tz) == "UTC"


def test_capital_client_accepts_one_sided_old_quotes():
    from fast.capital import CapitalClient

    class OneSided(CapitalSession):
        def get(self, url, headers, params, timeout):
            self.gets.append((url, dict(params or {}), dict(headers)))
            bid_only = {"bid": 50.0}
            return CapitalResponse(200, {"prices": [
                {"snapshotTimeUTC": "2015-01-02T00:00:00", "openPrice": bid_only, "highPrice": bid_only, "lowPrice": bid_only, "closePrice": bid_only},
                {"snapshotTimeUTC": "2015-01-03T00:00:00", "openPrice": {}, "highPrice": bid_only, "lowPrice": bid_only, "closePrice": bid_only},
            ]})

    client = CapitalClient("key", "me", "pw", session=OneSided(), pause=0)
    start = pd.Timestamp("2015-01-01", tz="UTC")
    frame = client.candles("GOLD", "DAY", start, start + pd.Timedelta(days=10))
    assert len(frame) == 1  # la bougie sans prix d'ouverture est écartée
    assert frame["close"].iloc[0] == 50.0 and frame["spread"].iloc[0] == 0.0


def test_capital_client_retries_reads_when_the_server_is_busy():
    from fast.capital import CapitalClient, CapitalError

    class Busy(CapitalSession):
        def __init__(self, failures):
            super().__init__()
            self.failures = failures

        def get(self, url, headers, params, timeout):
            if self.failures:
                self.failures -= 1
                self.gets.append((url, {}, {}))
                return CapitalResponse(503)
            return super().get(url, headers, params, timeout)

    session = Busy(failures=2)
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    client.retry_waits = (0, 0, 0)
    assert [m["epic"] for m in client.markets("US500")] == ["US500X", "US500"] and len(session.gets) == 3
    stuck = CapitalClient("key", "me", "pw", session=Busy(failures=99), pause=0)
    stuck.retry_waits = (0, 0)
    with pytest.raises(CapitalError):
        stuck.markets("US500")


def test_capital_client_renews_an_expired_session():
    from fast.capital import CapitalClient

    session = CapitalSession(expire_first_get=True)
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    assert [m["epic"] for m in client.markets("US500")] == ["US500X", "US500"]
    assert session.logins == 2


def test_fetch_capital_is_skipped_without_secrets(tmp_path, capsys):
    from fast.fetch import fetch_capital

    assert fetch_capital(tmp_path, {}, pd.Timestamp("2026-12-07", tz="UTC")) == 0
    assert "étape sautée" in capsys.readouterr().out
    assert list(tmp_path.iterdir()) == []


def test_capital_client_shrinks_a_window_the_server_refuses():
    from fast.capital import CapitalClient

    class Picky(CapitalSession):
        def get(self, url, headers, params, timeout):
            span = pd.Timestamp(params["to"]) - pd.Timestamp(params["from"])
            if span > pd.Timedelta(minutes=30 * 600):
                self.gets.append((url, dict(params), dict(headers)))
                return CapitalResponse(400, {"errorCode": "error.invalid.max.daterange"})
            return super().get(url, headers, params, timeout)

    session = Picky()
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    start = pd.Timestamp("2026-02-01", tz="UTC")
    frame = client.candles("US500", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 1500))
    assert client.misses == {"HTTP 400 error.invalid.max.daterange": 2}  # 900 puis 675 refusées, 506 acceptée
    assert len(frame) == 3 and frame.index.is_monotonic_increasing


# --- Bot de démo -----------------------------------------------------------

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from fast import demo

NY = ZoneInfo("America/New_York")
CFG = {"epic": "US100", "resolution": "MINUTE_30", "bar_minutes": 30, "lookback_days": 14, "size": None, "leverage": 1.0,
       "stake_eur": 150, "kill_switch_floor": 0.60, "max_daily_loss_pct": 3.0, "stop_distance_pct": 2.5, "max_notional": 1000}


def half_hour_bars(days=25, seed=1):
    rng = np.random.default_rng(seed)
    rows, index, price = [], [], 100.0
    for day in pd.bdate_range("2026-11-02", periods=days, tz="America/New_York"):
        for i in range(13):
            open_ = price
            price = open_ * (1 + rng.normal(0, 0.002))
            rows.append((open_, max(open_, price), min(open_, price), price, 10, 0.01))
            index.append(day + pd.Timedelta(hours=9, minutes=30) + pd.Timedelta(minutes=30 * i))
    return pd.DataFrame(rows, columns=["open", "high", "low", "close", "volume", "spread"], index=pd.DatetimeIndex(index))


class FakeBroker:
    def __init__(self, bars=None, price=100.0):
        self.bars, self.price, self.held, self.count, self.stops = bars, price, {}, 0, []

    def candles(self, epic, resolution, start, end):
        frame = self.bars.tz_convert("UTC")
        return frame[(frame.index >= start) & (frame.index < end)]

    def positions(self):
        return [{"position": {"dealId": k, **v}, "market": {"epic": v["epic"]}} for k, v in self.held.items()]

    def market(self, epic):
        if epic == "EURUSD":
            return {"snapshot": {"bid": 1.25, "offer": 1.25}}
        return {"dealingRules": {"minDealSize": {"value": 0.01}}, "instrument": {"currency": "USD"}}

    def open_position(self, epic, direction, size, stop_distance=None, guaranteed_stop=False):
        self.count += 1
        self.stops.append(stop_distance)
        self.held[f"d{self.count}"] = {"direction": direction, "size": size, "level": self.price, "epic": epic}
        return {"dealStatus": "ACCEPTED", "level": self.price}

    def close_position(self, deal_id):
        self.held.pop(deal_id)
        return {"dealStatus": "ACCEPTED", "level": self.price}


def test_demo_decision_matches_the_backtest_rule():
    bars = half_hour_bars()
    expected = rules.noise_area(bars)
    day = bars.index[-1].date()
    checked = 0
    for bar in bars.index[bars.index.date == day][:-1]:
        now = (bar + pd.Timedelta(minutes=30, seconds=5)).to_pydatetime()
        info = demo.decide(bars, now, CFG, expected_bar=bar)
        assert info["target"] == expected.loc[bar], bar
        checked += 1
    assert checked == 12
    last = bars.index[-1]
    assert demo.decide(bars, (last + pd.Timedelta(minutes=31)).to_pydatetime(), CFG)["target"] == 0.0


def test_demo_waits_when_the_expected_bar_is_missing():
    bars = half_hour_bars()
    bar = bars.index[-5]
    now = (bar + pd.Timedelta(minutes=30, seconds=5)).to_pydatetime()
    info = demo.decide(bars.drop(bar), now, CFG, expected_bar=bar)
    assert info["target"] is None and "pas encore publiée" in info["reason"]


def test_demo_sync_opens_flips_and_closes_only_its_own_positions(tmp_path):
    broker = FakeBroker(price=20000.0)
    broker.held["manuel"] = {"direction": "BUY", "size": 1.0, "level": 1.0, "epic": "US100"}
    state = demo.load_state(tmp_path)
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    info = {"bar": pd.Timestamp(now), "close": 20000.0, "upper": 19990.0, "lower": 19900.0, "target": 1.0}
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert list(state["deals"]) == ["d1"] and broker.stops == [500.0]
    broker.price = 20100.0
    demo.sync(broker, CFG, state, tmp_path, now, {**info, "close": 20100.0, "target": -1.0})
    assert list(state["deals"]) == ["d2"] and broker.held["d2"]["direction"] == "SELL"
    assert state["realized"] == pytest.approx(1.0)  # 100 points x 0,01
    assert state["realized_eur"] == pytest.approx(0.8)
    broker.price = 20150.0
    demo.sync(broker, CFG, state, tmp_path, now, {**info, "close": 20150.0, "target": 0.0})
    assert state["deals"] == {} and set(broker.held) == {"manuel"}
    assert state["realized"] == pytest.approx(0.5)
    journal = (tmp_path / "journal.csv").read_text(encoding="utf-8")
    assert journal.count("fermeture") == 2 and "achat" in journal and "vente" in journal


def test_demo_refuses_oversized_positions_and_halts_at_the_floor(tmp_path):
    broker = FakeBroker(price=20000.0)
    state = demo.load_state(tmp_path)
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    info = {"bar": pd.Timestamp(now), "close": 20000.0, "upper": 1.0, "lower": 0.0, "target": 1.0}
    demo.sync(broker, {**CFG, "size": 1.0}, state, tmp_path, now, info)
    assert broker.held == {}  # 20 000 de position pour un plafond de 1 000
    state["realized_eur"] = -61.0
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert state["halted"] and broker.held == {}
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert broker.held == {}


def test_demo_session_follows_the_clock_and_ends_flat(tmp_path):
    bars = half_hour_bars()
    day = bars.index[-1]
    broker = FakeBroker(bars=bars, price=float(bars["close"].iloc[-1]))
    current = {"now": datetime(day.year, day.month, day.day, 9, 50, tzinfo=NY)}
    naps = []

    def sleep(seconds):
        naps.append(seconds)
        current["now"] += timedelta(seconds=seconds)

    demo.run_session(broker, CFG, tmp_path, clock=lambda: current["now"], sleep=sleep)
    journal = pd.read_csv(tmp_path / "journal.csv")
    decisions = journal[journal["action"].isin(["rien", "achat", "vente", "attente"])]
    assert len(journal) >= 13 and broker.held == {}
    assert current["now"].time() >= demo.SESSION_CLOSE
    assert demo.load_state(tmp_path)["deals"] == {}
    assert len(decisions) >= 12


def test_demo_position_size_follows_stake_and_market_step():
    details = {"dealingRules": {"minDealSize": {"value": 0.001}, "minSizeIncrement": {"value": 0.001}}}
    assert demo.position_size(CFG, details, 26590.0, 1.17) == pytest.approx(0.006)  # 150 EUR, sans levier
    assert demo.position_size({**CFG, "leverage": 2.0}, details, 26590.0, 1.17) == pytest.approx(0.013)
    assert demo.position_size({**CFG, "stake_eur": 5}, details, 26590.0, 1.17) == pytest.approx(0.001)  # plancher du marché
    assert demo.position_size({**CFG, "size": 0.01}, details, 26590.0, 1.17) == 0.01


def test_demo_selftest_opens_and_closes_the_smallest_position(tmp_path):
    class Tradeable(FakeBroker):
        def market(self, epic):
            return {**super().market(epic), "snapshot": {"marketStatus": "TRADEABLE", "bid": 19999.0, "offer": 20001.0}}

    broker = Tradeable(price=20001.0)
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    assert demo.selftest(broker, CFG, tmp_path, now) == 0
    assert broker.held == {} and broker.stops == [500.0]
    journal = (tmp_path / "journal.csv").read_text(encoding="utf-8")
    assert "essai : achat" in journal and "essai : fermeture" in journal
    assert not (tmp_path / "demo.json").exists()  # l'essai ne touche pas aux comptes du bot


def test_demonstration_trades_another_market_and_leaves_the_bot_alone(tmp_path):
    class Tradeable(FakeBroker):
        def market(self, epic):
            return {**super().market(epic), "snapshot": {"marketStatus": "TRADEABLE", "bid": self.price - 1, "offer": self.price + 1}}

    broker = Tradeable(price=6800.0)
    broker.held["bot"] = {"direction": "BUY", "size": 0.006, "level": 26500.0, "epic": "US100"}
    clock = {"now": datetime(2026, 12, 7, 11, 40, 0, tzinfo=NY)}
    seen = []

    def sleep(seconds):
        seen.append({k: v["epic"] for k, v in broker.held.items() if k != "bot"})
        clock["now"] += pd.Timedelta(seconds=seconds)
        broker.price -= 2.0  # le cours baisse : les ordres suivants sont des ventes

    assert demo.demonstration(broker, CFG, tmp_path, datetime(2026, 12, 7, 12, 0).time(), clock=lambda: clock["now"], sleep=sleep) == 0
    assert set(broker.held) == {"bot"}  # tout est refermé, la position du bot est intacte
    assert all(epic == "US500" for held in seen for epic in held.values())
    journal = (tmp_path / "demonstration.csv").read_text(encoding="utf-8")
    assert journal.count("démonstration : achat") == 1 and journal.count("démonstration : vente") == 1
    assert journal.count("démonstration : fermeture") == 2  # 11 h 40 et 11 h 48 ; un troisième dépasserait midi
    assert not (tmp_path / "journal.csv").exists() and not (tmp_path / "demo.json").exists()
    assert clock["now"] <= datetime(2026, 12, 7, 12, 0, tzinfo=NY)


def test_demonstration_refuses_the_bot_market(tmp_path):
    with pytest.raises(demo.CapitalError):
        demo.demonstration(FakeBroker(), {**CFG, "show_epic": CFG["epic"]}, tmp_path)



def test_status_reads_without_trading_and_hides_other_markets(capsys):
    class Reader(FakeBroker):
        def activity(self, last_seconds=3600):
            return [{"dateUTC": "2026-12-07T15:23:00", "epic": "US500", "type": "POSITION", "status": "ACCEPTED",
                     "details": {"direction": "BUY", "size": 0.01, "level": 6800.0}},
                    {"dateUTC": "2026-12-07T15:19:00", "epic": "ABCD", "type": "POSITION", "status": "ACCEPTED",
                     "details": {"direction": "BUY", "size": 836, "level": 35.71}}]

        def preferences(self):
            return {"hedgingMode": False}

        def transactions(self, last_seconds=3600):
            return [{"dateUtc": "2026-12-07T15:27:50", "instrumentName": "US500", "transactionType": "TRADE", "size": "0.01", "currency": "EUR"},
                    {"dateUtc": "2026-12-07T15:21:03", "instrumentName": "ABCD", "transactionType": "TRADE", "size": "-354.02", "currency": "EUR"}]

    broker = Reader()
    broker.held["d9"] = {"direction": "BUY", "size": 0.01, "level": 6800.0, "epic": "US500"}
    broker.held["manuel"] = {"direction": "BUY", "size": 836, "level": 35.71, "epic": "ABCD"}
    assert demo.status(broker, {**CFG, "show_epic": "US500"}) == 0
    out = capsys.readouterr().out
    assert "marchés du bot : 1 (autres marchés : 1)" in out and "US500" in out and broker.count == 0
    assert "ABCD" not in out and "354" not in out and "836" not in out  # rien des trades manuels
    assert "Mode de couverture : False" in out


def _daily_closes(days=600, seed=3):
    rng = np.random.default_rng(seed)
    index = pd.bdate_range("2020-01-01", periods=days)
    up = 100 * np.cumprod(1 + 0.001 + 0.01 * rng.standard_normal(days))
    down = 100 * np.cumprod(1 - 0.001 + 0.01 * rng.standard_normal(days))
    return pd.DataFrame({"UP": up, "DOWN": down}, index=index)


def test_trend_weights_follow_the_trend_without_leverage_or_look_ahead():
    from fast import trend

    closes = _daily_closes()
    w = trend.weights(closes)
    assert (w.iloc[:252] == 0).all().all()  # pas de position avant douze mois d'historique
    assert w["UP"].iloc[-1] > 0 > w["DOWN"].iloc[-1]
    assert w.abs().sum(axis=1).max() <= 1.0 + 1e-9  # jamais plus de 100 % du capital
    assert (trend.weights(closes, long_only=True) >= 0).all().all()
    changed = closes.copy()
    changed.iloc[-1] *= 3  # le dernier jour ne peut pas changer les positions décidées avant
    assert trend.weights(changed).iloc[:-1].equals(w.iloc[:-1])


def test_trend_simulation_charges_spread_and_night_fees():
    from fast import trend

    closes = _daily_closes()
    w = trend.weights(closes)
    free = trend.simulate(closes, w, {}, None)
    spread = trend.simulate(closes, w, {"UP": 0.01, "DOWN": 0.01}, None)
    nights = trend.simulate(closes, w, {}, {"UP": (-0.0002, 0.0), "DOWN": (-0.0002, 0.0)})
    assert spread.sum() < free.sum() and nights.sum() < free.sum()
    held = w.shift(1).fillna(0.0)
    expected = (held.clip(lower=0) * 0.0002 * 365 / 252).sum().sum()  # seul l'acheteur paie ici
    assert free.sum() - nights.sum() == pytest.approx(expected)


DE40 = {**CFG, "epic": "DE40", "zone": "Europe/Paris", "open": "09:00", "last_bar": "17:00", "close": "17:30"}


def paris_bars(days=25, seed=2):
    """Bougies de 30 minutes d'une séance européenne, de 9 h à 17 h (heure de Paris)."""
    rng = np.random.default_rng(seed)
    rows, index, price = [], [], 100.0
    for day in pd.bdate_range("2026-11-02", periods=days):
        for slot in range(17):
            ts = pd.Timestamp(day.date()).tz_localize("Europe/Paris") + pd.Timedelta(hours=9, minutes=30 * slot)
            new = price * (1 + 0.004 * rng.standard_normal())
            rows.append((price, max(price, new), min(price, new), new, 1000.0, 0.02))
            index.append(ts)
            price = new
    return pd.DataFrame(rows, index=pd.DatetimeIndex(index), columns=["open", "high", "low", "close", "volume", "spread"])


def test_engine_markets_exclude_the_base_test_market(tmp_path):
    from fast import engine

    markets = engine.load_markets()
    assert markets and all(m["epic"] != demo.load_config()["epic"] for m in markets)
    assert all({"zone", "open", "last_bar", "close", "stake_eur", "stop_distance_pct"} <= set(m) for m in markets)
    bad = tmp_path / "markets.yaml"
    bad.write_text("defaults: {}\nmarkets:\n  - epic: US100\n", encoding="utf-8")
    with pytest.raises(demo.CapitalError):
        engine.load_markets(bad, base_epic="US100")


def test_engine_decision_matches_the_backtest_rule_on_a_european_session():
    from fast import engine

    bars = paris_bars()
    expected = rules.noise_area(bars)
    day = bars.index[-1].date()
    checked = 0
    for bar in bars.index[bars.index.date == day][:-1]:
        now = (bar + pd.Timedelta(minutes=30, seconds=5)).to_pydatetime()
        assert engine.decide(bars, now, DE40, expected_bar=bar)["target"] == expected.loc[bar], bar
        checked += 1
    assert checked == 16
    last = bars.index[-1]
    assert engine.decide(bars, (last + pd.Timedelta(minutes=31)).to_pydatetime(), DE40)["target"] == 0.0
    times = engine.decision_times(last.to_pydatetime(), DE40)
    assert len(times) == 17 and times[0].strftime("%H:%M") == "09:30" and times[-1].strftime("%H:%M") == "17:30"


def test_engine_session_follows_the_clock_and_ends_flat(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    broker = FakeBroker(bars=bars, price=float(bars["close"].iloc[-1]))
    paris = ZoneInfo("Europe/Paris")
    current = {"now": datetime(day.year, day.month, day.day, 8, 50, tzinfo=paris)}

    def sleep(seconds):
        current["now"] += timedelta(seconds=seconds)

    engine.run_session(broker, [DE40], tmp_path, clock=lambda: current["now"], sleep=sleep)
    journal = pd.read_csv(tmp_path / "DE40" / "journal.csv")
    assert len(journal) >= 17 and broker.held == {}
    assert set(journal["marche"]) == {"DE40"}
    assert demo.load_state(tmp_path / "DE40")["deals"] == {}
    assert current["now"].astimezone(paris).strftime("%H:%M") >= "17:30"
    assert not (tmp_path / "journal.csv").exists()  # rien dans le journal du test de base


def test_engine_stops_at_the_until_time(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    broker = FakeBroker(bars=bars, price=float(bars["close"].iloc[-1]))
    paris = ZoneInfo("Europe/Paris")
    current = {"now": datetime(day.year, day.month, day.day, 8, 50, tzinfo=paris)}

    def sleep(seconds):
        current["now"] += timedelta(seconds=seconds)

    engine.run_session(broker, [DE40], tmp_path, until=datetime(2026, 1, 1, 13, 0).time(), clock=lambda: current["now"], sleep=sleep)
    assert current["now"].astimezone(paris).strftime("%H:%M") < "13:30"


def test_events_posts_are_cleaned_and_bursts_count_once():
    from fast import events

    raw = [
        {"id": "1", "created_at": "2025-03-03T14:00:10.000Z", "content": "<p>Tariffs on China start tomorrow &amp; will be BIG!</p>"},
        {"id": "2", "created_at": "2025-03-03T14:06:00.000Z", "content": "<p>More to come on trade, stay tuned everyone.</p>"},
        {"id": "3", "created_at": "2025-03-03T15:30:00.000Z", "content": "<p>Oil prices are coming down very fast!</p>"},
        {"id": "4", "created_at": "2025-03-03T16:00:00.000Z", "content": "<p>MAGA</p>"},  # trop court
        {"id": "5", "created_at": "2024-12-01T16:00:00.000Z", "content": "<p>Avant la période étudiée, à écarter.</p>"},
    ]
    posts = events.load_posts(raw=raw)
    assert list(posts["id"]) == ["1", "3"] and list(posts["posts"]) == [2, 1]
    assert posts["text"].iloc[0] == "Tariffs on China start tomorrow & will be BIG!"
    assert str(posts["time"].dt.tz) == "UTC"


def test_events_measure_reads_before_reaction_and_after():
    from fast import events

    index = pd.date_range("2025-03-03 12:00", periods=240, freq="min", tz="UTC")
    close = pd.Series(100.0, index=index)
    post = pd.Timestamp("2025-03-03 14:00:20", tz="UTC")
    close[index >= pd.Timestamp("2025-03-03 13:55", tz="UTC")] = 100.5      # ça bouge déjà cinq minutes avant
    close[index >= pd.Timestamp("2025-03-03 14:00", tz="UTC")] = 101.5      # réaction dans la minute du post
    close[index >= pd.Timestamp("2025-03-03 14:20", tz="UTC")] = 102.0      # suite dans l'heure
    bars = pd.DataFrame({"close": close, "spread": 0.05})
    out = events.measure(pd.Series([post, pd.Timestamp("2025-03-04 03:00", tz="UTC")]), bars)
    first = out.iloc[0]
    assert first["pre5"] == pytest.approx(100.5 / 100.0 - 1)
    assert first["r1"] == pytest.approx(101.5 / 100.5 - 1)
    assert first["c5"] == pytest.approx(0.0) and first["c30"] == pytest.approx(102.0 / 101.5 - 1)
    assert first["spread"] == pytest.approx(0.05 / 101.5)
    assert out.iloc[1].isna().all()  # marché sans cotation à cette heure-là


def test_events_follow_pays_the_spread_and_needs_a_reaction():
    from fast import events

    frame = pd.DataFrame({"pre5": 0.001, "r1": [0.004, -0.004, 0.0001, 0.004, -0.004, 0.004],
                          "c5": 0.0, "c15": 0.0, "c30": 0.0, "c60": [0.002, -0.002, 0.05, 0.002, -0.002, 0.002], "spread": 0.0005})
    row = events.follow(frame, threshold=0.001)
    assert row["n"] == 5  # le petit mouvement n'est pas une réaction
    assert row["c60"] == pytest.approx(0.002) and row["net60"] == pytest.approx(0.0015)
    assert row["net15"] == pytest.approx(-0.0005) and row["win60"] == 1.0
    assert events.follow(frame, threshold=0.01) == {"n": 0}


def test_events_follow_shows_the_result_without_its_best_entry():
    from fast import events

    frame = pd.DataFrame({"pre5": 0.0, "r1": 0.004, "c5": 0.0, "c15": 0.0, "c30": 0.0,
                          "c60": [0.05, 0.0, 0.0, 0.0, 0.0, 0.0], "spread": 0.0})
    row = events.follow(frame, threshold=0.001)
    assert row["net60"] == pytest.approx(0.05 / 6) and row["sans_meilleure"] == pytest.approx(0.0)


def test_events_minute_bars_retries_a_refused_login(monkeypatch):
    from fast import capital, events

    calls = {"login": 0}

    class Client:
        def __init__(self, *keys):
            pass

        def login(self):
            calls["login"] += 1
            if calls["login"] < 3:
                raise capital.CapitalError("Connexion refusée par Capital.com (HTTP 429)")

        def candles(self, epic, resolution, start, end):
            return pd.DataFrame({"close": [1.0], "spread": [0.0]}, index=pd.DatetimeIndex(["2025-03-04 15:00"], tz="UTC"))

    monkeypatch.setattr(capital, "CapitalClient", Client)
    monkeypatch.setattr(events.time, "sleep", lambda seconds: None)
    env = {"CAPITAL_API_KEY": "k", "CAPITAL_IDENTIFIER": "i", "CAPITAL_API_PASSWORD": "p"}
    bars = events.minute_bars(env, "US500", pd.Timestamp("2025-03-04", tz="UTC"), pd.Timestamp("2025-03-05", tz="UTC"))
    assert calls["login"] == 3 and len(bars) == 1


def test_events_report_names_the_markets_it_could_not_measure():
    from fast import events

    posts = pd.DataFrame({"time": pd.to_datetime(["2025-03-04 15:00"], utc=True)})
    text = events.to_markdown([], posts)
    assert "Non mesuré" in text and "Pétrole WTI" in text


class FakeFeed:
    def __init__(self, status=200, content=b"", payload=None, headers=None):
        self.status_code, self.content, self.payload, self.headers = status, content, payload, headers or {}

    def json(self):
        return self.payload


def test_events_feed_items_reads_both_sources():
    from fast import events

    rss = b"""<?xml version="1.0"?><rss version="2.0"><channel>
      <item><title>a</title><link>https://trumpstruth.org/statuses/1</link><guid>https://trumpstruth.org/statuses/1</guid>
        <pubDate>Mon, 07 Dec 2026 15:00:10 +0000</pubDate><description>https://truthsocial.com/@realDonaldTrump/115</description></item>
      <item><title>b</title><guid>g2</guid><pubDate>Mon, 07 Dec 2026 10:01:00 -0500</pubDate></item>
    </channel></rss>"""
    items = events.feed_items("trumpstruth_rss", FakeFeed(content=rss))
    assert items == {"115": pd.Timestamp("2026-12-07 15:00:10", tz="UTC"), "g2": pd.Timestamp("2026-12-07 15:01:00", tz="UTC")}
    payload = [{"id": 115, "created_at": "2026-12-07T15:00:00.000Z"}, {"id": None, "created_at": "x"}]
    assert events.feed_items("cnn_json", FakeFeed(payload=payload)) == {"115": pd.Timestamp("2026-12-07 15:00:00", tz="UTC")}


def test_events_latency_times_new_posts_and_skips_those_already_there():
    from fast import events

    clock = {"now": pd.Timestamp("2026-12-07 15:00:00", tz="UTC")}
    calls = []

    def post(key, when):
        return {"id": key, "created_at": when}

    def get(url, timeout, headers):
        calls.append(headers)
        minute = clock["now"].minute
        if "If-None-Match" in headers and minute < 3:
            return FakeFeed(status=304)
        posts = [post("1", "2026-12-07T14:00:00Z")] + ([post("2", "2026-12-07T15:01:30Z")] if minute >= 3 else [])
        return FakeFeed(payload=posts, content=b"x", headers={"ETag": "v1"})

    def sleep(seconds):
        clock["now"] += pd.Timedelta(seconds=30)

    frame = events.latency(0.1, sources={"cnn_json": "u"}, get=get, sleep=sleep, now=lambda: clock["now"])
    assert list(frame["id"]) == ["2"]                     # le post déjà là au départ ne compte pas
    assert frame["delay_s"].iloc[0] == 90                 # publié à 15:01:30, vu à 15:03:00
    assert calls[0] == events.AGENT and calls[1]["If-None-Match"] == "v1"
    text = events.latency_markdown(frame, 0.1, pd.Timestamp("2026-12-07 15:00", tz="UTC"))
    assert "| cnn_json | 1 | 1.5 min | 1.5 min | 1.5 min | 100 % | 100 % |" in text
    empty = events.latency(0.01, sources={"cnn_json": "u"}, get=lambda *a, **k: FakeFeed(status=500), sleep=sleep, now=lambda: clock["now"])
    assert empty.empty and "rien à mesurer" in events.latency_markdown(empty, 0.01, clock["now"])


def test_events_latency_report_adds_up_every_listening(tmp_path, monkeypatch):
    from fast import events

    monkeypatch.setattr(events, "DATA", tmp_path)
    monkeypatch.setattr(events, "OUT_LATENCY", tmp_path / "retard.md")
    runs = iter([
        pd.DataFrame({"source": ["rss"], "id": ["1"], "created_at": [pd.Timestamp("2026-12-08 12:00", tz="UTC")],
                      "first_seen": [pd.Timestamp("2026-12-08 12:01", tz="UTC")], "delay_s": [60.0]}),
        pd.DataFrame({"source": ["rss"], "id": ["2"], "created_at": [pd.Timestamp("2026-12-08 15:00", tz="UTC")],
                      "first_seen": [pd.Timestamp("2026-12-08 15:04", tz="UTC")], "delay_s": [240.0]}),
    ])
    monkeypatch.setattr(events, "latency", lambda hours: next(runs))
    events.run_latency(1.0)
    events.run_latency(1.0)
    assert "| rss | 2 | 1.0 min | 2.5 min | 4.0 min | 50 % | 100 % |" in (tmp_path / "retard.md").read_text(encoding="utf-8")

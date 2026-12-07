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

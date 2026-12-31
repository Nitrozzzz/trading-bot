import numpy as np
import pandas as pd
import pytest
import requests

from fast import backtest, rules
from fast.fetch import bitvavo_candles

from .conftest import Clock, Reply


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
    for rule in (rules.noise_area, rules.first_to_last, rules.range_breakout):
        position = rule(bars)
        assert (position[last_of_day] == 0).all(), rule.__name__
        assert set(position.unique()) <= {-1.0, 0.0, 1.0}


def test_an_early_close_does_not_blind_the_next_sessions():
    bars = session_bars(days=40)
    short = bars.index.date == sorted(set(bars.index.date))[20]
    bars = bars.drop(bars.index[short][4:])                                   # séance écourtée, comme le 24 décembre
    bounds = rules.noise_bounds(bars)
    seen = pd.Series(bars.index.date, index=bars.index).rank(method="dense")
    assert bounds[seen <= 14].isna().all().all() and bounds[seen > 14].notna().all().all()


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
    for rule in (rules.noise_area, rules.first_to_last, rules.range_breakout, *backtest.CRYPTO_RULES.values()):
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
    close, held = bars["close"].to_numpy().reshape(5, 7), position.to_numpy().reshape(5, 7)
    assert list(held[1:, 5]) == list(np.sign(close[1:, 0] / close[:-1, 6] - 1)) and held[1:, 5].any()   # le sens de la première bougie, mesuré depuis la veille


def hand_bars(days):
    """Bougies de 30 minutes à partir de 9 h (Paris), une liste de clôtures par jour, ouverture du jour à 100."""
    index = [pd.Timestamp(f"2026-12-{n:02d} 09:00", tz="Europe/Paris") + pd.Timedelta(minutes=30 * i) for n, day in enumerate(days, 1) for i in range(len(day))]
    closes = [float(close) for day in days for close in day]
    return pd.DataFrame({"open": 100.0, "high": closes, "low": closes, "close": closes}, index=pd.DatetimeIndex(index))


def test_range_breakout_follows_the_first_exit_of_the_opening_range_once_a_day():
    bars = hand_bars([[100, 101, 101.5, 99, 98.9, 102, 100],   # sortie par le haut, coupée sous la plage, puis plus rien ce jour-là
                      [100, 99, 98.5, 100, 101, 98, 97],       # sortie par le bas, gardée jusqu'au bout
                      [100, 102],                              # séance de deux bougies
                      [100, 98, 101.2, 97, 100]])              # vendeur, coupé au-dessus de la plage
    first = bars.index[[0, 7, 14, 16]]
    bars.loc[first, "high"], bars.loc[first, "low"] = 101.0, 99.0   # plage d'ouverture de 99 à 101 : ses bords n'en sortent pas
    assert list(rules.range_breakout(bars)) == [0, 0, 1, 1, 0, 0, 0] + [0, 0, -1, -1, -1, -1, 0] + [0, 0] + [0, -1, 0, 0, 0]
    live = rules.range_breakout(bars, flat_last=False)   # le bot en direct coupe lui-même en fin de séance
    assert list(live) == [0, 0, 1, 1, 0, 0, 0] + [0, 0, -1, -1, -1, -1, -1] + [0, 1] + [0, -1, 0, 0, 0]


def test_open_drive_keeps_all_day_the_side_of_the_opening_gap():
    bars = hand_bars([[100, 101, 102], [103, 90, 80], [79, 85], [85, 90, 95]])   # ouvertures : en hausse, en baisse, puis au cours de la veille
    assert list(rules.open_drive(bars)) == [0, 0, 0] + [1, 1, 0] + [0, 0] + [0, 0, 0]
    assert list(rules.open_drive(bars, flat_last=False)) == [0, 0, 0] + [1, 1, 1] + [-1, -1] + [0, 0, 0]


def test_noise_zone_comes_from_the_days_before_and_each_exit_cuts_where_it_says():
    calm = [[101] * 5 + [100], [101] * 5 + [102]]   # deux séances à 1 % de leur ouverture : le lendemain, zone de 100 x 0,99 à 102 x 1,01

    def held(closes, rule=rules.noise_area_exit, **options):
        return list(rule(hand_bars([*calm, closes, [100] * 6]), 2, **options))[12:12 + len(closes)]

    bounds = rules.noise_bounds(hand_bars([*calm, [100] * 6]), 2)
    assert bounds.iloc[:12].isna().all().all() and np.allclose(bounds.iloc[12:], [103.02, 99.0])
    up, down = [104, 102, 100, 104, 100, 100], [98, 99.5, 98, 102, 104, 100]
    for rule in (rules.noise_area, rules.noise_area_exit):
        assert held(up, rule) == [1, 0, 0, 1, 0, 0] and held(down, rule) == [-1, 0, -1, 0, 1, 0]
        edges = [104, bounds["upper"].iloc[13], 98, bounds["lower"].iloc[15], 100, 100]
        assert held(edges, rule) == [1, 0, -1, 0, 0, 0]   # sur la frontière, le cours est dans la zone
    assert held(up, confirm=2) == [1, 1, 0, 1, 1, 0] and held(down, confirm=2) == [-1, -1, -1, -1, 1, 0]
    assert held(up, hold=True) == [1, 1, 1, 1, 1, 0] and held(down, hold=True) == [-1, -1, -1, -1, 1, 0]
    assert held(up, margin=0.5) == [1, 1, 0, 1, 0, 0] and held(down, margin=0.5) == [-1, -1, -1, 0, 1, 0]   # coupé à mi-largeur : 101,01
    assert held([104, 100, 102, 100, 100, 100], confirm=2, margin=0.5) == [1, 1, 1, 1, 0, 0]   # deux bougies de suite, pas deux en tout
    # Le bot en direct (sans coupure du soir) : une heure jamais vue n'a pas de zone, et le lendemain repart de zéro.
    late = hand_bars([*calm, [*up, 100], [100] * 6])
    assert list(rules.noise_area_exit(late, 2, hold=True, flat_overnight=False))[12:] == [1] * 6 + [0] + [0] * 6
    assert list(rules.noise_area_exit(hand_bars([*calm, up, [100] * 6]), 2, hold=True, flat_overnight=False))[12:] == [1] * 6 + [0] * 6
    assert list(rules.noise_area(late, 2, flat_overnight=False))[12:] == [1, 0, 0, 1, 0, 0] + [0] + [0] * 6


def test_research_rules_enter_and_leave_where_their_description_says():
    closes = [100, 100, 100, 101, 103, 104, 102.5, 102.5, 102, 102.5, 103, 103, 103]
    # Canal de 3 bougies, sortie sur 2 : achat au-dessus de 100, sortie sous 103, vente sous 102,5, retournement au-dessus de 102,5.
    held = [0, 0, 0, 1, 1, 1, 0, 0, -1, -1, 1, 1, 1]
    assert list(rules.channel(hand_bars([closes]), entry=3, exit_=2)) == held
    assert list(rules.channel(hand_bars([[200 - close for close in closes]]), entry=3, exit_=2)) == [-side for side in held]   # et en miroir
    # Moyenne courte (le cours) contre moyenne de 3 bougies : 100, 101, 102,5, 104,25, 102,125, 102,5625.
    assert list(rules.ema_cross(hand_bars([[100, 102, 104, 106, 100, 103]]), fast=1, slow=3)) == [0, 0, 0, 1, -1, 1]
    # Bande d'un écart-type sur 3 bougies : vente de la pointe à 100,3, achat du creux à 97, vente du rebond à 100, sorties à la moyenne.
    closes = [100, 100, 100.3, 100, 100, 100, 97, 97.5, 100, 103, 101, 100]
    assert list(rules.band_fade(hand_bars([closes]), window=3, width=1.0)) == [0, 0, -1, 0, 0, 0, 1, 1, -1, -1, 0, 0]
    # Ouverture au-dessus de la clôture de la veille (99) : achat sur l'avant-dernière bougie, pas sur une séance de deux bougies.
    assert list(rules.first_to_last(hand_bars([[100, 101, 99], [100, 101, 102], [103, 100]]))) == [0, 0, 0] + [0, 1, 0] + [0, 0]


def test_donchian_and_ema_are_long_only():
    bars = session_bars(days=60, drift=0.0005)
    for rule in backtest.CRYPTO_RULES.values():
        position = rule(bars)
        assert set(position.unique()) <= {0.0, 1.0}
        assert position.sum() > 0


def test_summary_net_falls_as_costs_rise():
    bars = session_bars(days=60, seed=5)
    row = backtest.summarize(bars, rules.range_breakout(bars), {"a": 0.0, "b": 0.001})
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


class FakeSession:
    def __init__(self, pages):
        self.pages, self.calls = pages, []

    def get(self, url, params, timeout):
        self.calls.append(params)
        return Reply(payload=self.pages.pop(0) if self.pages else [])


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


class CapitalSession:
    """Faux serveur Capital.com : une session, puis des prix par fenêtre."""

    def __init__(self, expire_first_get=False):
        self.logins, self.gets, self.expire = 0, [], expire_first_get

    def post(self, url, headers, json, timeout):
        assert headers["X-CAP-API-KEY"] == "key" and json["encryptedPassword"] is False
        self.logins += 1
        return Reply(200, headers={"CST": f"cst{self.logins}", "X-SECURITY-TOKEN": "tok"})

    def request(self, method, url, headers=None, params=None, json=None, timeout=None):
        assert method == "GET"
        return self.get(url, headers, params, timeout)

    def get(self, url, headers, params, timeout):
        self.gets.append((url, dict(params or {}), dict(headers)))
        if self.expire:
            self.expire = False
            return Reply(401)
        if url.endswith("/markets"):
            return Reply(200, {"markets": [{"epic": "US500X"}, {"epic": "US500"}]})
        if params["from"].startswith("2026-01-01"):
            return Reply(404, {"errorCode": "error.prices.not-found"})
        price = {"bid": 99.0, "ask": 101.0}
        return Reply(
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
    now = pd.Timestamp.now(tz="UTC").floor("s")
    client.candles("US500", "MINUTE_30", now - pd.Timedelta(hours=1), now + pd.Timedelta(days=1))
    assert pd.Timestamp(session.gets[-1][1]["to"], tz="UTC") < now   # le serveur refuse une fin dans le futur : quelques secondes de marge


def test_capital_client_accepts_one_sided_old_quotes():
    from fast.capital import CapitalClient

    class OneSided(CapitalSession):
        def get(self, url, headers, params, timeout):
            self.gets.append((url, dict(params or {}), dict(headers)))
            bid_only = {"bid": 50.0}
            return Reply(200, {"prices": [
                {"snapshotTimeUTC": "2015-01-02T00:00:00", "openPrice": bid_only, "highPrice": bid_only, "lowPrice": bid_only, "closePrice": bid_only},
                {"snapshotTimeUTC": "2015-01-03T00:00:00", "openPrice": {}, "highPrice": bid_only, "lowPrice": bid_only, "closePrice": bid_only},
                *({"snapshotTimeUTC": f"2015-01-0{day}T00:00:00", **{f"{k}Price": bid_only for k in ("open", "high", "low", "close")}} for day in (4, 5, 6)),
            ]})

    client = CapitalClient("key", "me", "pw", session=OneSided(), pause=0)
    start = pd.Timestamp("2015-01-01", tz="UTC")
    frame = client.candles("GOLD", "DAY", start, start + pd.Timedelta(days=10))
    assert len(frame) == 4  # la bougie sans prix d'ouverture est écartée, pas les suivantes ; un écart nul n'est pas un acheteur au-dessus du vendeur
    assert frame["close"].iloc[0] == 50.0 and frame["spread"].iloc[0] == 0.0


def test_capital_client_retries_reads_when_the_server_is_busy():
    from fast.capital import CapitalClient, CapitalError

    class Busy(CapitalSession):
        def __init__(self, failures, status=503):
            super().__init__()
            self.failures, self.status = failures, status

        def get(self, url, headers, params, timeout):
            if self.failures:
                self.failures -= 1
                self.gets.append((url, {}, {}))
                return Reply(self.status)
            return super().get(url, headers, params, timeout)

    session = Busy(failures=2)
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    client.retry_waits = (0, 0, 0)
    assert [m["epic"] for m in client.markets("US500")] == ["US500X", "US500"] and len(session.gets) == 3
    stuck = CapitalClient("key", "me", "pw", session=Busy(failures=99), pause=0)
    stuck.retry_waits = (0, 0)
    with pytest.raises(CapitalError):
        stuck.markets("US500")
    for status in (429, 500, 502, 504):   # refus de cadence et autres pannes passagères : relus aussi
        client = CapitalClient("key", "me", "pw", session=Busy(failures=1, status=status), pause=0)
        client.retry_waits = (0,)
        assert len(client.markets("US500")) == 2 and len(client.http.gets) == 2


def test_capital_client_renews_an_expired_session():
    from fast.capital import CapitalClient

    session = CapitalSession(expire_first_get=True)
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    assert [m["epic"] for m in client.markets("US500")] == ["US500X", "US500"]
    assert session.logins == 2


def test_capital_client_shrinks_a_window_the_server_refuses():
    from fast.capital import CapitalClient

    class Picky(CapitalSession):
        def get(self, url, headers, params, timeout):
            span = pd.Timestamp(params["to"]) - pd.Timestamp(params["from"])
            if span > pd.Timedelta(minutes=30 * 600):
                self.gets.append((url, dict(params), dict(headers)))
                return Reply(400, {"errorCode": "error.invalid.max.daterange"})
            return super().get(url, headers, params, timeout)

    session = Picky()
    client = CapitalClient("key", "me", "pw", session=session, pause=0)
    start = pd.Timestamp("2026-02-01", tz="UTC")
    frame = client.candles("US500", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 1500))
    assert client.misses == {"HTTP 400 error.invalid.max.daterange": 2}  # 900 puis 675 refusées, 506 acceptée
    assert len(frame) == 3 and frame.index.is_monotonic_increasing

    class Deaf(CapitalSession):
        def get(self, url, headers, params, timeout):
            return Reply(400, {"errorCode": "error.invalid.max.daterange"})

    deaf = CapitalClient("key", "me", "pw", session=Deaf(), pause=0)
    assert deaf.candles("US500", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 200)).empty and deaf.window_bars == 89   # ne rétrécit pas sans fin


def test_capital_client_rereads_candles_whose_two_price_sides_are_shifted():
    from fast.capital import CapitalClient, CapitalError

    start = pd.Timestamp("2026-02-01", tz="UTC")
    closes = [100.0 + 3 * ((i * 7) % 5) for i in range(40)]   # des clôtures qui montent et qui descendent

    def answer(shift):
        # Vu le 14 décembre 2026 : l'acheteur de chaque bougie rendu avec le vendeur de sa voisine.
        sides = lambda i: {"bid": closes[i] - 0.5, "ask": closes[min(i + shift, 39)] + 0.5}
        return {"prices": [{"snapshotTimeUTC": f"{start + pd.Timedelta(minutes=30 * i):%Y-%m-%dT%H:%M:%S}", "lastTradedVolume": 1,
                            **{f"{k}Price": sides(i) for k in ("open", "high", "low", "close")}} for i in range(40)]}

    class Shifty(CapitalSession):
        def __init__(self, bad):
            super().__init__()
            self.bad = bad

        def get(self, url, headers, params, timeout):
            self.gets.append((url, dict(params), dict(headers)))
            self.bad -= 1
            return Reply(200, answer(1 if self.bad >= 0 else 0))

    client = CapitalClient("key", "me", "pw", session=Shifty(bad=2), pause=0)
    client.shift_waits = (0, 0, 0)
    frame = client.candles("DE40", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 40))
    assert list(frame["close"]) == closes and client.shifted == 2 and (frame["spread"] == 1.0).all()
    stuck = CapitalClient("key", "me", "pw", session=Shifty(bad=99), pause=0)
    stuck.shift_waits = (0, 0, 0)
    with pytest.raises(CapitalError, match="acheteur au-dessus du vendeur"):
        stuck.candles("DE40", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 40))
    assert stuck.shifted == 4   # la lecture et trois relectures
    # Vieil historique journalier : l'acheteur y dépasse souvent le vendeur, la réponse est gardée sans relecture.
    archive = CapitalClient("key", "me", "pw", session=Shifty(bad=99), pause=0)
    assert len(archive.candles("DE40", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 40), old=True)) == 40 and archive.shifted == 0
    # Un instant : seules les fenêtres qui finissent avant lui sont tenues pour vieilles (téléchargement d'un long historique).
    end = start + pd.Timedelta(minutes=30 * 40)
    assert len(archive.candles("DE40", "MINUTE_30", start, end, old=end)) == 40 and archive.shifted == 0
    archive.shift_waits = (0,)
    with pytest.raises(CapitalError, match="acheteur au-dessus du vendeur"):
        archive.candles("DE40", "MINUTE_30", start, end, old=end - pd.Timedelta(minutes=30))

    # Une bougie isolée à l'écart négatif existe dans l'historique (2 sur 10 000) : elle ne fait pas écarter la réponse.
    one = answer(0)
    one["prices"][7]["closePrice"] = {"bid": 101.0, "ask": 100.0}

    class Glitch(CapitalSession):
        def get(self, url, headers, params, timeout):
            return Reply(200, one)

    calm = CapitalClient("key", "me", "pw", session=Glitch(), pause=0)
    assert len(calm.candles("DE40", "MINUTE_30", start, start + pd.Timedelta(minutes=30 * 40))) == 40 and calm.shifted == 0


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


def test_demo_keeps_a_position_it_could_not_close_and_one_already_on_the_right_side(tmp_path):
    class Stuck(FakeBroker):
        def positions(self):
            return [{**p, "position": {**p["position"], "stopLevel": 20500.0}} for p in super().positions()]

        def close_position(self, deal_id):
            return {"dealStatus": "REJECTED", "level": 20100.0, "rejectReason": "marché fermé"}

    broker, state = Stuck(price=20000.0), demo.load_state(tmp_path)
    broker.held["jumeau"] = {"direction": "SELL", "size": 0.01, "level": 1.0, "epic": "US100"}   # même sens et même taille, mais ouverte avant : pas au bot
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    info = {"bar": None, "close": 20000.0, "upper": 20010.126, "lower": 19990.126, "target": -1.0}
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert list(state["deals"]) == ["d1"]
    demo.sync(broker, CFG, state, tmp_path, now, {**info, "target": 1.0})
    assert list(state["deals"]) == ["d1"] and broker.count == 1 and state["realized"] == 0.0   # fermeture refusée : ni soldée, ni doublée d'un achat
    del broker.held["d1"]                                                # puis le stop garanti est servi
    demo.sync(broker, CFG, state, tmp_path, now, {**info, "target": 0.0})
    assert state["realized"] == -5.0 and set(broker.held) == {"jumeau"}
    journal = (tmp_path / "journal.csv").read_text(encoding="utf-8")
    assert ",20010.13,19990.13," in journal and "fermeture refusée,0.01,,,marché fermé" in journal

    broker, state = FakeBroker(price=20000.0), demo.load_state(tmp_path / "flatten")
    demo.sync(broker, CFG, state, tmp_path / "flatten", now, info)
    demo.sync(broker, CFG, state, tmp_path / "flatten", now, info)
    assert broker.count == 1                                             # vendeur pour une cible vendeuse : rien à faire
    broker.price = 20100.0
    demo.close_all(broker, CFG, state, tmp_path / "flatten", now, {"bar": None, "target": 0.0}, note="fermeture demandée")   # fast.engine --mode flatten
    assert demo.load_state(tmp_path / "flatten")["realized"] == -1.0 and not demo.engaged(demo.load_state(tmp_path / "flatten"))


def test_demo_refuses_oversized_positions_and_halts_at_the_floor(tmp_path):
    broker = FakeBroker(price=20000.0)
    state = demo.load_state(tmp_path)
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    info = {"bar": pd.Timestamp(now), "close": 20000.0, "upper": 1.0, "lower": 0.0, "target": 1.0}
    demo.sync(broker, {**CFG, "size": 1.0}, state, tmp_path, now, info)
    assert broker.held == {}  # 20 000 de position pour un plafond de 1 000
    state["realized_eur"] = -60.0   # le plancher : 40 % de la mise de 150 €
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert state["halted"] and broker.held == {}
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert broker.held == {}
    journal = (tmp_path / "journal.csv").read_text(encoding="utf-8")
    assert "au-dessus du plafond" in journal and "arrêt,,,,coupe-circuit : perte cumulée de 60.00 €" in journal


def test_demo_opens_nothing_more_after_the_daily_loss_until_the_next_day(tmp_path):
    broker, state = FakeBroker(price=20595.0), demo.load_state(tmp_path)
    at = lambda day, price, target: (datetime(2026, 12, day, 11, 0, 5, tzinfo=NY), {"bar": None, "close": price, "target": target})
    demo.sync(broker, CFG, state, tmp_path, *at(7, 20595.0, 1.0))
    broker.price = 20000.0
    demo.sync(broker, CFG, state, tmp_path, *at(7, 20000.0, -1.0))
    assert state["day_pnl"] == -5.95 and broker.count == 2   # limite du jour : 3 % d'une position de 200, soit 6
    broker.price = 20005.0
    demo.sync(broker, CFG, state, tmp_path, *at(7, 20005.0, 0.0))
    demo.sync(broker, CFG, state, tmp_path, *at(7, 20000.0, 1.0))
    assert state["day_pnl"] == -6.0 and broker.count == 2    # limite atteinte : plus d'ouverture ce jour-là
    assert "perte maximale du jour atteinte" in (tmp_path / "journal.csv").read_text(encoding="utf-8")
    demo.sync(broker, CFG, state, tmp_path, *at(8, 20000.0, 1.0))
    assert state["day_pnl"] == 0.0 and broker.count == 3     # le lendemain le compte du jour repart de zéro


def test_demo_finds_the_position_of_an_order_whose_answer_is_late_or_lost(tmp_path):
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)
    info = {"bar": pd.Timestamp(now), "close": 20000.0, "target": 1.0}

    class Late(FakeBroker):
        def open_position(self, *args):
            super().open_position(*args)
            return {"dealStatus": "INCONNU"}

    class Lost(FakeBroker):
        def open_position(self, *args):
            super().open_position(*args)
            raise requests.exceptions.ReadTimeout("réponse perdue")

    broker, state = Late(price=20000.0), demo.load_state(tmp_path / "tard")
    demo.sync(broker, CFG, state, tmp_path / "tard", now, info)
    assert list(state["deals"]) == ["d1"] and not demo.engaged({**state, "deals": {}})

    broker = Lost(price=20000.0)
    with pytest.raises(requests.exceptions.ReadTimeout):
        demo.sync(broker, CFG, demo.load_state(tmp_path), tmp_path, now, info)
    broker.held["manuel"] = {"direction": "BUY", "size": 1.0, "level": 1.0, "epic": "US100"}   # pas la taille demandée : pas au bot
    state = demo.load_state(tmp_path)                                      # le passage suivant repart du fichier
    assert state["deals"] == {} and demo.engaged(state)
    demo.sync(broker, CFG, state, tmp_path, now, info)
    assert list(state["deals"]) == ["d1"] and broker.count == 1            # reprise, pas doublée
    assert list(demo.load_state(tmp_path)["deals"]) == ["d1"]              # et écrite, même sans ordre à passer
    demo.sync(broker, CFG, state, tmp_path, now, {**info, "target": 0.0})
    assert set(broker.held) == {"manuel"} and not demo.engaged(state)

    class Refused(FakeBroker):
        def open_position(self, *args):
            return {"dealStatus": "REJECTED", "rejectReason": "trop petit"}

    state = demo.load_state(tmp_path / "refus")
    demo.sync(Refused(price=20000.0), CFG, state, tmp_path / "refus", now, info)
    assert not demo.engaged(state)
    assert "ouverture refusée,0.01,,,trop petit" in (tmp_path / "refus" / "journal.csv").read_text(encoding="utf-8")

    class Dropped(FakeBroker):
        def open_position(self, *args):
            raise requests.exceptions.ConnectionError("ordre jamais parti")

    broker, state = Dropped(price=20000.0), demo.load_state(tmp_path / "perdu")
    with pytest.raises(requests.exceptions.ConnectionError):
        demo.sync(broker, CFG, state, tmp_path / "perdu", now, info)
    assert demo.engaged(state)
    demo.sync(broker, CFG, state, tmp_path / "perdu", now, {**info, "target": None})
    assert not demo.engaged(demo.load_state(tmp_path / "perdu"))           # rien d'ouvert à la décision suivante : l'ordre est oublié
    state["deals"]["main"] = {"direction": "BUY", "size": 0.01, "level": 1.0, "fx": 1.25}   # position sans stop connu, fermée à la main
    demo.sync(broker, CFG, state, tmp_path / "perdu", now, {**info, "target": None})
    assert state["deals"] == {} and state["realized"] == 0.0 and "fermée hors du bot" in (tmp_path / "perdu" / "journal.csv").read_text(encoding="utf-8")


def test_demo_counts_a_touched_stop_until_the_floor(tmp_path):
    class Stops(FakeBroker):
        def positions(self):
            return [{**p, "position": {**p["position"], "stopLevel": 97.5}} for p in super().positions()]

    broker, state = Stops(price=100.0), demo.load_state(tmp_path)
    cfg = {**CFG, "size": 10.0, "stake_eur": 100, "kill_switch_floor": 0.7}   # arrêt à 30 € de perte cumulée ; 20 € par stop
    for day in (7, 8, 9):
        now = datetime(2026, 12, day, 11, 0, 5, tzinfo=NY)
        info = {"bar": None, "close": 100.0}
        demo.sync(broker, cfg, state, tmp_path, now, {**info, "target": 1.0})
        broker.held.clear()                                                # le courtier a servi le stop garanti
        demo.sync(broker, cfg, state, tmp_path, now, {**info, "target": 0.0})
    assert state["realized_eur"] == -40.0 and state["halted"] and broker.count == 2

    class Cut(Stops):
        def close_position(self, deal_id):
            super().close_position(deal_id)
            raise requests.exceptions.ReadTimeout("réponse perdue")

    broker, state = Cut(price=100.0), demo.load_state(tmp_path / "coupe")
    demo.sync(broker, cfg, state, tmp_path / "coupe", now, {**info, "target": 1.0})
    with pytest.raises(requests.exceptions.ReadTimeout):
        demo.sync(broker, cfg, state, tmp_path / "coupe", now, {**info, "target": 0.0})
    state = demo.load_state(tmp_path / "coupe")
    demo.sync(broker, cfg, state, tmp_path / "coupe", now, {**info, "target": 0.0})
    assert state["deals"] == {} and state["realized_eur"] == 0.0           # fermée par le bot, réponse perdue : pas un stop

    class NoPrice(Stops):
        def close_position(self, deal_id):
            return {**super().close_position(deal_id), "level": None}

    broker, state = NoPrice(price=100.0), demo.load_state(tmp_path / "sans-prix")
    for target in (1.0, 0.0, 0.0):
        demo.sync(broker, cfg, state, tmp_path / "sans-prix", now, {**info, "target": target})
    assert state["deals"] == {} and state["realized_eur"] == 0.0           # fermée, prix non rendu : pas un stop non plus

    class Down(Stops):
        def close_position(self, deal_id):
            raise requests.exceptions.ConnectionError("coupure")

    broker, state = Down(price=100.0), demo.load_state(tmp_path / "panne")
    demo.sync(broker, cfg, state, tmp_path / "panne", now, {**info, "target": 1.0})
    with pytest.raises(requests.exceptions.ConnectionError):
        demo.sync(broker, cfg, state, tmp_path / "panne", now, {**info, "target": 0.0})
    demo.sync(broker, cfg, state, tmp_path / "panne", now, {**info, "target": 1.0})   # encore ouverte : la règle la garde
    broker.held.clear()                                                    # puis le courtier sert son stop garanti
    demo.sync(broker, cfg, state, tmp_path / "panne", now, {**info, "target": 0.0})
    assert state["realized_eur"] == -20.0                                  # un vrai stop : compté


def test_demo_opens_nothing_without_an_exchange_rate_and_keeps_a_small_stop(tmp_path):
    now = datetime(2026, 12, 7, 11, 0, 5, tzinfo=NY)

    class NoRate(FakeBroker):
        def market(self, epic):
            return {} if epic == "EURUSD" else super().market(epic)

    broker = NoRate(price=100.0)
    with pytest.raises(demo.CapitalError, match="EURUSD illisible"):
        demo.sync(broker, CFG, demo.load_state(tmp_path), tmp_path, now, {"bar": None, "close": 100.0, "target": 1.0})
    assert broker.held == {}
    broker = FakeBroker(price=1.08)
    demo.sync(broker, CFG, demo.load_state(tmp_path), tmp_path, now, {"bar": None, "close": 1.08, "target": 1.0})
    assert broker.stops == [0.027]

    class Euro(FakeBroker):   # marché coté en euros : pas de taux à lire, la mise n'est pas convertie
        def market(self, epic):
            return {"dealingRules": {"minDealSize": {"value": 0.1}}, "instrument": {"currency": "EUR"}} if epic == "DE40" else {}

    broker, state = Euro(price=100.0), demo.load_state(tmp_path / "euro")
    demo.sync(broker, {**CFG, "epic": "DE40"}, state, tmp_path / "euro", now, {"bar": None, "close": 100.0, "target": 1.0})
    assert broker.held["d1"]["size"] == 1.5 and state["deals"]["d1"]["fx"] == 1.0


def test_demo_position_size_follows_stake_and_market_step():
    details = {"dealingRules": {"minDealSize": {"value": 0.001}, "minSizeIncrement": {"value": 0.001}}}
    assert demo.position_size(CFG, details, 26590.0, 1.17) == pytest.approx(0.006)  # 150 EUR, sans levier
    assert demo.position_size({**CFG, "leverage": 2.0}, details, 26590.0, 1.17) == pytest.approx(0.013)
    assert demo.position_size({**CFG, "stake_eur": 5}, details, 26590.0, 1.17) == pytest.approx(0.001)  # plancher du marché
    assert demo.position_size({**CFG, "size": 0.01}, details, 26590.0, 1.17) == 0.01
    assert demo.position_size({k: v for k, v in CFG.items() if k != "leverage"}, details, 26590.0, 1.17) == pytest.approx(0.006)  # levier non écrit : aucun
    details["dealingRules"]["minDealSize"]["value"] = 0.004
    assert demo.position_size(CFG, details, 26590.0, 1.17) == pytest.approx(0.006)  # arrondie au pas du marché, pas à sa taille minimale
    hundredths = {"dealingRules": {"minDealSize": {"value": 0.01}}}
    assert demo.position_size({**CFG, "stake_eur": 57}, hundredths, 100.0, 1.0) == 0.57  # 0,57 / 0,01 vaut 56,99999 en machine : 57 pas quand même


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
    assert (np.flatnonzero(w.diff().abs().sum(axis=1)) % trend.REBALANCE == 0).all()   # tenues cinq jours : rien ne bouge entre deux décisions


def test_trend_simulation_charges_spread_and_night_fees():
    from fast import trend

    closes = _daily_closes()
    w = trend.weights(closes)
    free = trend.simulate(closes, w, {}, None)
    spread = trend.simulate(closes, w, {"UP": 0.01, "DOWN": 0.01}, None)
    nights = trend.simulate(closes, w, {}, {"UP": (-0.0002, 0.0), "DOWN": (-0.0002, 0.0)})
    assert spread.sum() < free.sum() and nights.sum() < free.sum()
    held = w.shift(1).fillna(0.0)
    nights_passed = closes.index.to_series().diff().dt.days.fillna(0)  # une nuit par jour ouvré, trois le week-end
    expected = held.clip(lower=0).mul(nights_passed, axis=0).sum().sum() * 0.0002  # seul l'acheteur paie ici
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


def test_engine_markets_took_over_the_base_test_market(tmp_path):
    from fast import engine

    markets = engine.load_markets()
    # Choix de Ben du 14 décembre 2026 : l'US Tech 100 avec la règle du test de base. Il voulait 2 000 € comme les autres ;
    # chez IG le plus petit contrat sur indice pèse environ 14 000 € (26 décembre 2026).
    us100 = next(m for m in markets if m["epic"] == "US100")
    assert (us100["rule"], us100["exit"], us100["stake_eur"] * us100["leverage"]) == ("noise_area", "zone", 14000)
    assert all({"zone", "open", "last_bar", "close", "stake_eur", "stop_distance_pct"} <= set(m) for m in markets)
    assert all(m["rule"] in engine.RULES for m in markets)
    dated = tmp_path / "dated.yaml"
    dated.write_text("defaults: {}\nmarkets:\n  - epic: GOLD\n    start: 2026-12-11\n  - epic: DE40\n", encoding="utf-8")
    from datetime import date
    assert [m["epic"] for m in engine.load_markets(dated, today=date(2026, 12, 10))] == ["DE40"]
    assert [m["epic"] for m in engine.load_markets(dated, today=date(2026, 12, 11))] == ["GOLD", "DE40"]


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
    waiting = engine.decide(bars.drop(bar), now, DE40, expected_bar=bar)
    assert waiting["target"] is None and "pas encore publiée" in waiting["reason"]
    last = bars.index[-1]
    assert engine.decide(bars, (last + pd.Timedelta(minutes=31)).to_pydatetime(), DE40)["target"] == 0.0
    times = engine.decision_times(last.to_pydatetime(), DE40)
    assert len(times) == 17 and times[0].strftime("%H:%M") == "09:30" and times[-1].strftime("%H:%M") == "17:30"


def test_engine_other_rules_match_their_backtest_bar_by_bar(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1].date()
    for name, expected in (("open_drive", rules.open_drive(bars)), ("range_breakout", rules.range_breakout(bars))):
        market = {**DE40, "rule": name}
        targets = []
        for bar in bars.index[bars.index.date == day][:-1]:
            now = (bar + pd.Timedelta(minutes=30, seconds=5)).to_pydatetime()
            targets.append(engine.decide(bars, now, market, expected_bar=bar)["target"])
            assert targets[-1] == expected.loc[bar], (name, bar)
        assert any(targets), name                                          # la règle a bien pris position ce jour-là
        last = bars.index[-1]
        assert engine.decide(bars, (last + pd.Timedelta(minutes=31)).to_pydatetime(), market)["target"] == 0.0
    bad = tmp_path / "markets.yaml"
    bad.write_text("defaults: {}\nmarkets:\n  - epic: GOLD\n    rule: boule_de_cristal\n", encoding="utf-8")
    with pytest.raises(demo.CapitalError):
        engine.load_markets(bad)


def test_engine_refuses_to_decide_on_a_history_with_holes():
    """Le 11 décembre 2026, l'or s'est retourné quatre fois : la règle ne recevait pas les repères que le courtier rend après coup."""
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1].date()
    today = bars.index[bars.index.date == day]
    first, bar = today[0], today[6]
    now = (bar + pd.Timedelta(minutes=30, seconds=5)).to_pydatetime()
    drive = {**DE40, "rule": "open_drive"}
    previous = float(bars["close"][bars.index.date < day].iloc[-1])
    bars.loc[first, "close"], bars.loc[today[1], "close"] = previous * 0.999, previous * 1.002   # ouverture en baisse, deuxième bougie au-dessus de la veille
    assert engine.decide(bars, now, drive, expected_bar=bar)["target"] == -1.0
    holed = bars.drop(first)
    assert rules.open_drive(holed[holed.index <= bar], flat_last=False).iloc[-1] == 1.0     # sans la première bougie, la règle dit l'inverse
    info = engine.decide(holed, now, drive, expected_bar=bar)
    assert info["target"] is None and info["reason"] == "bougies manquantes aujourd'hui : 09:00 (1 sur 7)"
    assert "aujourd'hui 09:30 à 12:00 (6 bougies" in info["vu"]
    for name in ("noise_area", "range_breakout"):
        assert engine.decide(bars.drop(today[3]), now, {**DE40, "rule": name}, expected_bar=bar)["target"] is None, name
    late = bars.drop(today[:5])                                                              # il ne reste que les dernières bougies du jour
    assert "5 sur 7" in engine.decide(late, now, drive, expected_bar=bar)["reason"]

    days = sorted(set(bars.index.date))
    lost = bars[(bars.index.date < days[3]) | (bars.index.date > days[14])]                 # une fenêtre entière de l'historique perdue
    for name in ("noise_area", "open_drive", "range_breakout"):
        assert engine.decide(lost, now, {**DE40, "rule": name}, expected_bar=bar)["reason"] == "historique troué : 13 séances reçues pour 25 jours ouvrés", name

    eve = bars.index[bars.index.date == days[-2]]
    holed = bars.drop(eve[5:7])                                                              # deux bougies absentes au milieu de la veille
    assert engine.decide(holed, now, drive, expected_bar=bar)["reason"].startswith("séance précédente trouée (")
    assert engine.decide(bars.drop(eve[:4]), now, drive, expected_bar=bar)["reason"].startswith("séance précédente trouée (")   # ou son début
    assert engine.decide(holed, now, {**DE40, "rule": "range_breakout"}, expected_bar=bar)["target"] is not None   # cette règle ne dépend pas de la veille
    assert engine.decide(holed, now, DE40, expected_bar=bar)["target"] is not None
    early = bars.drop(eve[-4:])                                                              # veille écourtée (jour de fête) : repère valable, comme dans le backtest
    assert engine.decide(early, now, drive, expected_bar=bar)["target"] == rules.open_drive(early[early.index <= bar], flat_last=False).iloc[-1]
    old = bars[~np.isin(bars.index.date, days[-5:-1])]                                       # quatre séances de suite absentes : la « veille » a une semaine
    assert engine.decide(old, now, drive, expected_bar=bar)["reason"].startswith("séance précédente trop ancienne (")
    assert engine.missing(bars[bars.index <= bar], now, drive) == ""


def test_engine_reads_again_when_bars_are_missing_and_keeps_its_position(tmp_path, capsys):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    today = bars.index[bars.index.date == day.date()]
    paris = ZoneInfo("Europe/Paris")
    drive = {**DE40, "rule": "open_drive"}
    moment = (today[4] + pd.Timedelta(minutes=30)).to_pydatetime()

    class Flaky(FakeBroker):
        """Le début de la séance manque dans les `holes` premières lectures."""
        def __init__(self, holes, **kwargs):
            super().__init__(**kwargs)
            self.holes, self.reads = holes, 0

        def candles(self, epic, resolution, start, end):
            self.reads += 1
            frame = super().candles(epic, resolution, start, end)
            return frame.drop(today[:3].tz_convert("UTC")) if self.reads <= self.holes else frame

    def run(holes, folder):
        broker = Flaky(holes, bars=bars, price=float(bars["close"].iloc[-1]))
        current = Clock(moment + timedelta(seconds=5))
        engine.step(broker, drive, folder, moment, current, current.sleep)
        return broker, current, pd.read_csv(folder / "journal.csv").fillna("")

    steady, _, clean = run(0, tmp_path / "net")
    assert clean["action"].iloc[-1] in ("achat", "vente") and len(steady.held) == 1
    capsys.readouterr()
    broker, current, journal = run(1, tmp_path / "relu")                  # trou passager : la deuxième lecture est la bonne
    assert current.naps == 1 and broker.reads == 2
    assert list(journal["action"]) == list(clean["action"]) and list(journal["cible"]) == list(clean["cible"])
    assert "bougies reçues : 25 séances, aujourd'hui 09:00 à 11:00 (5 bougies" in capsys.readouterr().out

    folder = tmp_path / "tenu"
    broker, current, journal = run(99, folder)                             # trou qui dure : aucun ordre
    assert current.naps == 8 and broker.held == {} and list(journal["action"]) == ["attente"]
    assert journal["note"].iloc[0] == "bougies manquantes aujourd'hui : 09:00, 09:30, 10:00 (3 sur 5)"
    assert "bougies manquantes aujourd'hui" in capsys.readouterr().out

    class Refusing(FakeBroker):
        """Le courtier refuse une fenêtre de la première lecture : le client la compte et la rend vide."""
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.misses, self.window_bars, self.reads = {}, 900, 0

        def candles(self, epic, resolution, start, end):
            self.reads += 1
            if self.reads == 1:
                self.misses["HTTP 400 error.invalid.daterange"] = 1
            return super().candles(epic, resolution, start, end)

    refusing = Refusing(bars=bars, price=float(bars["close"].iloc[-1]))
    clock = Clock(moment + timedelta(seconds=5))
    engine.step(refusing, drive, tmp_path / "refus", moment, clock, clock.sleep)
    assert clock.naps == 1 and refusing.reads == 2                      # lecture refaite, décision prise sur la seconde
    assert list(pd.read_csv(tmp_path / "refus" / "journal.csv")["action"]) == list(clean["action"])
    assert "réponses vides : {'HTTP 400 error.invalid.daterange': 1}" in capsys.readouterr().out

    held, _, _ = run(0, tmp_path / "position")                             # le bot tient une position…
    state = demo.load_state(tmp_path / "position")
    assert len(state["deals"]) == 1
    held.bars = bars[bars.index.date < day.date()]                         # … et le courtier ne rend plus aucune bougie du jour
    later = (today[5] + pd.Timedelta(minutes=30)).to_pydatetime()
    clock = Clock(later + timedelta(seconds=5))
    engine.step(held, drive, tmp_path / "position", later, clock, clock.sleep)
    journal = pd.read_csv(tmp_path / "position" / "journal.csv").fillna("")
    assert journal["action"].iloc[-1] == "attente" and journal["note"].iloc[-1] == "cours du jour illisibles, position gardée"
    assert len(held.held) == 1                                             # position gardée, pas fermée sur un historique vide
    close = datetime.combine(day.date(), datetime(2026, 1, 1, 17, 30).time(), tzinfo=paris)
    clock = Clock(close + timedelta(seconds=5))
    engine.step(held, drive, tmp_path / "position", close, clock, clock.sleep)
    assert held.held == {}                                                 # la clôture de la séance ferme quand même tout


def test_engine_session_follows_the_clock_and_ends_flat(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    broker = FakeBroker(bars=bars, price=float(bars["close"].iloc[-1]))
    paris = ZoneInfo("Europe/Paris")
    current = Clock(datetime(day.year, day.month, day.day, 8, 50, tzinfo=paris))
    engine.run_session(broker, [DE40], tmp_path, clock=current, sleep=current.sleep)
    journal = pd.read_csv(tmp_path / "DE40" / "journal.csv")
    assert len(journal) >= 17 and broker.held == {}
    assert set(journal["marche"]) == {"DE40"}
    assert demo.load_state(tmp_path / "DE40")["deals"] == {}
    assert current.now.astimezone(paris).strftime("%H:%M") >= "17:30"
    assert not (tmp_path / "journal.csv").exists()  # rien dans le journal du test de base


def test_engine_survives_a_network_cut_and_insists_at_the_close(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    paris = ZoneInfo("Europe/Paris")
    holding = {**DE40, "exit": "fin_de_seance"}

    def run(folder, down, markets=(holding,)):
        current = {"now": datetime(day.year, day.month, day.day, 8, 50, tzinfo=paris)}

        class Down(FakeBroker):
            def positions(self):
                if any(start <= current["now"].strftime("%H:%M:%S") < end for start, end in down):
                    raise requests.exceptions.ReadTimeout("coupure")
                return super().positions()

            def candles(self, *args):
                self.positions()
                return super().candles(*args)

        broker = Down(bars=bars, price=float(bars["close"].iloc[-1]))
        engine.run_session(broker, list(markets), folder, clock=lambda: current["now"],
                           sleep=lambda seconds: current.update(now=current["now"] + timedelta(seconds=seconds)))
        return broker, pd.read_csv(folder / "DE40" / "journal.csv")

    steady, clean = run(tmp_path / "net", ())
    assert steady.count > 0 and steady.held == {}
    broker, journal = run(tmp_path / "matin", [("11:00:00", "11:00:12")])  # une lecture coupée : relue dix secondes après
    assert list(journal["action"]) == list(clean["action"]) and broker.held == {}
    broker, journal = run(tmp_path / "cloche", [("17:30:00", "17:33:00")])   # coupure à la clôture : le bot insiste
    assert broker.held == {} and list(journal["action"].tail(2)) == ["erreur", "fermeture"]
    other = {**holding, "epic": "AAA"}                                     # un premier marché qui insiste ne fait pas sauter la clôture du second
    broker, _ = run(tmp_path / "deux", [("17:30:00", "17:37:00")], (other, holding))
    assert broker.held == {}


def test_engine_closes_early_on_the_eve_of_a_holiday():
    from datetime import date
    from fast import engine, news

    close = lambda day: {m["epic"]: m["close"] for m in engine.load_markets(today=day)}
    assert close(date(2026, 12, 24)) == {"DE40": "17:30", "USDJPY": "17:00", "GOLD": "13:30", "US100": "13:00"}
    assert close(date(2027, 1, 18))["GOLD"] == "14:00" and close(date(2027, 1, 18))["US100"] == close(date(2027, 1, 19))["GOLD"] == "16:00"
    assert news.session_window(news.load_config(), datetime(2026, 12, 24, 10, 0, tzinfo=NY))[2].hour == 13


def test_engine_stops_at_the_until_time(tmp_path):
    from fast import engine

    bars = paris_bars()
    day = bars.index[-1]
    broker = FakeBroker(bars=bars, price=float(bars["close"].iloc[-1]))
    paris = ZoneInfo("Europe/Paris")
    current = Clock(datetime(day.year, day.month, day.day, 8, 50, tzinfo=paris))
    engine.run_session(broker, [DE40], tmp_path, until=datetime(2026, 1, 1, 13, 0).time(), clock=current, sleep=current.sleep)
    assert current.now.astimezone(paris).strftime("%H:%M") < "13:30"


NEWS = {"epic": "US500", "feed": "u", "poll_seconds": 30, "burst_minutes": 15, "min_text": 20, "entry_after_seconds": 120,
        "max_delay_seconds": 300, "reaction_pct": 0.039, "hold_minutes": 60, "open": "09:30", "close": "16:00", "size": None,
        "stake_eur": 150, "leverage": 1.0, "kill_switch_floor": 0.60, "max_daily_loss_pct": 3.0, "stop_distance_pct": 2.5,
        "guaranteed_stop": True, "max_notional": 1000}
NEWS_TEXT = "Tariffs on China are going up, effective immediately"


class NewsBroker(FakeBroker):
    """Marché plat à 100, sauf pendant les périodes de `moves` (début, fin, prix), heures de New York."""

    def __init__(self, current, moves):
        day = pd.Timestamp("2026-12-08 09:00", tz="America/New_York")
        index = pd.date_range(day, periods=420, freq="min")
        bars = pd.DataFrame({"open": 100.0, "high": 100.0, "low": 100.0, "close": 100.0, "volume": 1, "spread": 0.0}, index=index)
        super().__init__(bars=bars)
        self.current, self.moves = current, moves

    def quote(self):
        clock = self.current.now.strftime("%H:%M")
        return next((price for start, end, price in self.moves if start <= clock < end), 100.0)

    def market(self, epic):
        if epic == "EURUSD":
            return {"snapshot": {"bid": 1.25, "offer": 1.25}}
        price = self.quote()
        return {"dealingRules": {"minDealSize": {"value": 0.01}}, "instrument": {"currency": "USD"},
                "snapshot": {"bid": price, "offer": price, "marketStatus": "TRADEABLE"}}

    def open_position(self, epic, direction, size, stop_distance=None, guaranteed_stop=False):
        self.price = self.quote()
        return super().open_position(epic, direction, size, stop_distance, guaranteed_stop)

    def close_position(self, deal_id):
        self.price = self.quote()
        return super().close_position(deal_id)


def news_feed(current, posts, lag=40):
    """Source factice : un post y apparaît `lag` secondes après sa publication."""
    def get(url, timeout, headers):
        now = pd.Timestamp(current.now).tz_convert("UTC")
        items = "".join(
            f"<item><guid>https://truthsocial.com/@realDonaldTrump/{key}</guid><description>{text}</description>"
            f"<pubDate>{pd.Timestamp(when, tz='America/New_York').tz_convert('UTC'):%a, %d %b %Y %H:%M:%S} +0000</pubDate></item>"
            for key, when, text, wait in posts if now >= pd.Timestamp(when, tz="America/New_York") + pd.Timedelta(seconds=lag if wait is None else wait))
        return Reply(content=f"<rss><channel>{items}</channel></rss>".encode())
    return get


def news_run(tmp_path, posts, moves, start="10:00", until=None):
    from fast import news

    hour, minute = map(int, start.split(":"))
    current = Clock(datetime(2026, 12, 8, hour, minute, tzinfo=NY))
    broker = NewsBroker(current, moves)
    news.run_session(broker, NEWS, tmp_path, until=until, clock=current, sleep=current.sleep, get=news_feed(current, posts))
    seen = pd.read_csv(tmp_path / "posts.csv") if (tmp_path / "posts.csv").exists() else pd.DataFrame(columns=["decision"])
    return broker, current, seen


def test_news_feed_posts_are_read_cleaned_and_sorted():
    from fast import news

    rss = b"""<rss><channel>
      <item><title>no date</title><guid>g0</guid></item>
      <item><title>Short</title><link>https://trumpstruth.org/statuses/2</link>
        <description>&lt;p&gt;Second   post &amp;amp; more&lt;/p&gt; https://truthsocial.com/@realDonaldTrump/posts/22</description>
        <pubDate>Tue, 08 Dec 2026 15:05:00 +0000</pubDate></item>
      <item><title>First post, the long title</title><guid>g1</guid><pubDate>Tue, 08 Dec 2026 10:01:00 -0500</pubDate></item>
    </channel></rss>"""
    posts = news.feed_posts(rss)
    assert [p["id"] for p in posts] == ["g1", "22"]
    assert posts[0]["time"] == pd.Timestamp("2026-12-08 15:01", tz="UTC") and posts[0]["text"] == "First post, the long title"
    assert posts[1]["text"].startswith("Second post & more")
    labels = b"""<rss><channel>
      <item><title>Image post from December 8, 2026</title><guid>i1</guid><pubDate>Tue, 08 Dec 2026 18:44:53 +0000</pubDate></item>
      <item><title>Post from December 8, 2026</title><description>Post from December 8, 2026</description><guid>i2</guid>
        <pubDate>Tue, 08 Dec 2026 18:45:00 +0000</pubDate></item>
      <item><title>Post from December 8, 2026</title><description>https://www.foxnews.com/politics/some-article</description><guid>i3</guid>
        <pubDate>Tue, 08 Dec 2026 18:46:00 +0000</pubDate></item>
    </channel></rss>"""
    assert [p["text"] for p in news.feed_posts(labels)] == ["", "", "https://www.foxnews.com/politics/some-article"]  # un lien seul compte, comme dans l'étude
    quoting = b"""<rss><channel><item><description>As I said: https://truthsocial.com/@realDonaldTrump/111 TARIFFS</description>
      <pubDate>Mon, 07 Dec 2026 15:00:10 +0000</pubDate><link>https://truthsocial.com/@realDonaldTrump/222</link></item></channel></rss>"""
    assert [p["id"] for p in news.feed_posts(quoting)] == ["222"]   # le post lui-même, pas celui qu'il cite


def test_orders_are_refused_outside_the_demo_server():
    from fast.capital import CapitalClient, CapitalError

    real = CapitalClient("key", "me", "pw", base_url="https://api-capital.backend-capital.com", session=object())
    with pytest.raises(CapitalError, match="démonstration"):
        real.open_position("US500", "BUY", 1)
    with pytest.raises(CapitalError, match="démonstration"):
        real.close_position("D1")


def test_news_config_refuses_a_market_another_bot_holds(tmp_path):
    from fast import news
    from fast.capital import CapitalError

    assert news.load_config()["epic"] == "US500"
    path = tmp_path / "news.yaml"
    path.write_text("epic: US100\n", encoding="utf-8")
    with pytest.raises(CapitalError):
        news.load_config(path)
    path.write_text("epic: DE40\n", encoding="utf-8")
    with pytest.raises(CapitalError):
        news.load_config(path)


def test_news_session_follows_a_reaction_for_an_hour_and_ends_flat(tmp_path):
    posts = [
        ("1", "2026-12-08 08:00:00", NEWS_TEXT, None),   # ancien : déjà là à la première lecture
        ("2", "2026-12-08 10:09:40", NEWS_TEXT, None),   # le marché a monté : achat à 10:11
        ("3", "2026-12-08 10:15:00", NEWS_TEXT, None),   # moins de 15 minutes après le précédent
        ("4", "2026-12-08 10:40:00", NEWS_TEXT, None),   # le bot est déjà en position
        ("5", "2026-12-08 12:00:10", NEWS_TEXT, None),   # le marché n'a pas bougé
        ("6", "2026-12-08 12:30:00", "MAGA!", None),     # trop court : écarté comme dans l'étude
        ("7", "2026-12-08 13:00:00", NEWS_TEXT, 900),    # vu un quart d'heure après
        ("8", "2026-12-08 15:30:00", NEWS_TEXT, None),   # plus d'entrée dans la dernière heure
    ]
    broker, current, seen = news_run(tmp_path, posts, moves=[("10:09", "11:00", 100.1), ("11:00", "11:30", 100.6), ("15:29", "16:00", 99.0)])
    assert list(seen["decision"]) == ["achat", "rafale : même événement", "déjà en position", "pas de réaction", "vu trop tard", "hors horaires"]
    assert seen["reaction_pct"].iloc[0] == pytest.approx(0.1) and seen["retard_s"].iloc[0] == 80  # entrée à 10:11:00
    journal = pd.read_csv(tmp_path / "journal.csv")
    assert list(journal["action"]) == ["achat", "fermeture"]
    assert journal["heure_utc"].iloc[0].endswith("15:11:00") and journal["heure_utc"].iloc[1].endswith("16:11:00")
    assert journal["cible"].iloc[0] == 1.0 and journal["note"].iloc[0] == "post 2, réaction +0.100 %"
    assert journal["resultat"].iloc[1] == pytest.approx(0.94, abs=0.011)  # 1,87 contrat (150 € sans levier), de 100,1 à 100,6
    assert broker.held == {} and demo.load_state(tmp_path)["deals"] == {}
    assert current.now.strftime("%H:%M:%S") == "16:00:00"
    assert not (tmp_path / "v2").exists()


def test_news_session_sells_a_fall_and_hands_the_position_to_the_next_run(tmp_path):
    from fast import news

    posts = [("9", "2026-12-08 12:20:10", NEWS_TEXT, None)]
    broker, current, seen = news_run(tmp_path, posts, moves=[("12:20", "16:00", 99.9)], start="12:00", until=datetime(2026, 1, 1, 12, 45).time())
    assert list(seen["decision"]) == ["vente"] and len(broker.held) == 1   # la position reste ouverte au passage de relais
    assert current.now.strftime("%H:%M") == "12:45"
    memo = news.load_memo(tmp_path)
    assert memo["exit_at"].startswith("2026-12-08T13:22") and memo["seen"] == ["9"]

    news.run_session(broker, NEWS, tmp_path, clock=current, sleep=current.sleep, get=news_feed(current, posts))
    journal = pd.read_csv(tmp_path / "journal.csv")
    assert list(journal["action"]) == ["vente", "fermeture"] and journal["heure_utc"].iloc[1][11:16] == "18:22"
    assert journal["cible"].iloc[0] == -1.0
    assert broker.held == {} and news.load_memo(tmp_path)["exit_at"] is None
    assert len(pd.read_csv(tmp_path / "posts.csv")) == 1   # le post déjà traité n'est pas repris

    current = Clock(datetime(2026, 12, 8, 12, 0, tzinfo=NY))

    def killed(seconds):   # passage tué en plein vol par la limite de durée : rien ne s'écrit après
        if current.now.strftime("%H:%M") == "12:30":
            raise KeyboardInterrupt
        current.sleep(seconds)
    with pytest.raises(KeyboardInterrupt):
        news.run_session(NewsBroker(current, [("12:20", "16:00", 99.9)]), NEWS, tmp_path / "tué", clock=current, sleep=killed, get=news_feed(current, posts))
    assert news.load_memo(tmp_path / "tué")["exit_at"].startswith("2026-12-08T13:22")   # le passage suivant saura quand sortir
    news.save_memo(tmp_path, {"seen": [str(n) for n in range(401)]})
    assert news.load_memo(tmp_path)["seen"] == [str(n) for n in range(1, 401)]   # les 400 derniers


def test_news_session_survives_a_source_that_fails_and_closes_at_the_bell(tmp_path):
    from fast import news

    current = Clock(datetime(2026, 12, 8, 14, 50, tzinfo=NY))
    broker = NewsBroker(current, moves=[("14:55", "16:00", 100.2)])
    feed = news_feed(current, [("10", "2026-12-08 14:58:10", NEWS_TEXT, None)])   # entrée à 15:00, sortie prévue à la cloche

    def get(url, timeout, headers):
        if current.now.strftime("%H:%M") in ("14:51", "14:52"):
            return Reply(status=503)
        return feed(url, timeout, headers)
    news.run_session(broker, NEWS, tmp_path, clock=current, sleep=current.sleep, get=get)
    journal = pd.read_csv(tmp_path / "journal.csv")
    assert list(journal["action"]) == ["achat", "fermeture"] and journal["heure_utc"].iloc[1][11:16] == "21:00"
    assert broker.held == {} and news.load_memo(tmp_path)["exit_at"] is None
    news.run_session(broker, NEWS, tmp_path, clock=lambda: datetime(2026, 12, 12, 10, 0, tzinfo=NY), sleep=current.sleep, get=get)  # samedi
    assert len(pd.read_csv(tmp_path / "journal.csv")) == 2


def test_news_insists_at_the_bell_as_long_as_the_rule_bot(tmp_path):
    from fast import news

    current = Clock(datetime(2026, 12, 8, 14, 50, tzinfo=NY))

    class Cut(NewsBroker):
        def positions(self):
            if "16:00" <= f"{current.now:%H:%M}" < "16:07":   # sept minutes sans réseau : le cinquième essai, à 16 h 07 min 30, ferme
                raise ConnectionError("coupure")
            return super().positions()

    broker = Cut(current, moves=[("14:55", "16:10", 100.2)])
    news.run_session(broker, NEWS, tmp_path, clock=current, sleep=current.sleep, get=news_feed(current, [("10", "2026-12-08 14:58:10", NEWS_TEXT, None)]))
    assert broker.held == {} and news.load_memo(tmp_path)["exit_at"] is None


def test_news_keeps_every_post_and_closes_a_position_whose_order_got_no_answer(tmp_path, monkeypatch):
    import sys

    class Cut(NewsBroker):
        def open_position(self, *args):
            super().open_position(*args)
            raise requests.exceptions.ReadTimeout("réponse perdue")

    monkeypatch.setattr(sys.modules[__name__], "NewsBroker", Cut)
    # Deux posts dans la même lecture : l'erreur sur le premier ne fait pas perdre le second.
    posts = [("1", "2026-12-08 11:12:00", NEWS_TEXT, None), ("2", "2026-12-08 11:12:20", NEWS_TEXT, 20)]
    broker, _, seen = news_run(tmp_path, posts, moves=[("11:12", "16:00", 100.2)])
    assert list(seen["decision"]) == ["erreur : ReadTimeout", "rafale : même événement"]
    journal = pd.read_csv(tmp_path / "journal.csv")
    assert broker.held == {} and list(journal["action"]) == ["fermeture"] and journal["heure_utc"].iloc[0][11:16] == "17:14"   # une heure après

    class Lost(NewsBroker):
        def open_position(self, *args):
            raise requests.exceptions.ConnectionError("ordre jamais arrivé")

    monkeypatch.setattr(sys.modules[__name__], "NewsBroker", Lost)
    posts = [("1", "2026-12-08 11:12:00", NEWS_TEXT, None), ("2", "2026-12-08 11:40:00", NEWS_TEXT, None)]
    _, _, seen = news_run(tmp_path / "perdu", posts, moves=[("11:12", "16:00", 100.2)])
    assert list(seen["decision"]) == ["erreur : ConnectionError"] * 2   # un ordre perdu n'empêche pas de suivre le post suivant


def test_news_session_applies_the_limits_of_the_study_to_the_second(tmp_path, monkeypatch):
    import sys

    class Moody(NewsBroker):
        """Marché suspendu entre 11:00 et midi, et qui refuse les ordres."""

        def market(self, epic):
            details = super().market(epic)
            if epic != "EURUSD" and self.current.now.hour == 11:
                details["snapshot"]["marketStatus"] = "SUSPENDED"
            return details

        def open_position(self, *args):
            return {"dealStatus": "REJECTED", "rejectReason": "marché saturé"}

    monkeypatch.setattr(sys.modules[__name__], "NewsBroker", Moody)
    monkeypatch.setitem(NEWS, "reaction_pct", (100.5 / 100.0 - 1) * 100)
    posts = [
        ("1", "2026-12-08 09:28:10", "Tariffs on China up!", None),   # vingt caractères : assez ; entrée à 09:30:00, dès l'ouverture
        ("2", "2026-12-08 10:00:00", NEWS_TEXT, 300),    # vu cinq minutes après, pas plus : encore suivi
        ("3", "2026-12-08 10:00:00", NEWS_TEXT, 300),    # au même instant que le précédent : même événement
        ("4", "2026-12-08 10:15:00", NEWS_TEXT, None),   # quinze minutes pleines après : un autre événement
        ("5", "2026-12-08 11:00:10", NEWS_TEXT, None),   # marché suspendu
        ("6", "2026-12-08 12:00:10", NEWS_TEXT, None),   # réaction égale au seuil : pas suivie
        ("7", "2026-12-08 13:00:10", NEWS_TEXT, None),   # réaction au-dessus du seuil, ordre refusé
    ]
    broker, _, seen = news_run(tmp_path, posts, moves=[("12:00", "12:10", 100.5), ("13:00", "13:10", 100.6)], start="09:20",
                               until=datetime(2026, 1, 1, 13, 30).time())
    assert list(seen["decision"]) == ["pas de réaction", "pas de réaction", "rafale : même événement", "pas de réaction",
                                      "marché fermé (SUSPENDED)", "pas de réaction", "ordre non passé"]
    assert list(seen["retard_s"]) == [110, 300, 300, 120, 110, 110, 110] and broker.held == {}
    assert (tmp_path / "journal.csv").read_text(encoding="utf-8").count("ouverture refusée") == 1


def test_news_reaction_starts_from_the_last_minute_closed_before_the_post(tmp_path):
    from fast import news

    current = Clock(datetime(2026, 12, 8, 10, 12, tzinfo=NY))
    broker = NewsBroker(current, moves=[("10:00", "16:00", 100.5)])
    post = pd.Timestamp("2026-12-08 15:10:30", tz="UTC")
    minute, full = post.floor("min"), broker.bars
    full.loc[minute - pd.Timedelta(minutes=2), "close"] = 99.0
    full.loc[minute - pd.Timedelta(minutes=1), "close"] = 100.25
    full.loc[minute:, "close"] = 100.5   # la minute du post a déjà bougé : elle ne sert pas de départ
    info = news.reaction(broker, NEWS, post, current.now)
    assert info == {"before": 100.25, "price": 100.5, "spread": 0.0, "r1": pytest.approx(100.5 / 100.25 - 1)}

    def without(minutes):   # marché sans cotation pendant ces minutes, juste avant celle du post
        return full[(full.index < minute - pd.Timedelta(minutes=minutes)) | (full.index >= minute)]
    broker.bars = without(2)
    assert news.reaction(broker, NEWS, post, current.now)["before"] == 100.0   # dernière bougie trois minutes avant : encore bonne
    for broker.bars in (without(3), without(600)):
        assert news.reaction(broker, NEWS, post, current.now) == {"reason": "marché sans cotation avant le post"}
    broker.bars = full
    for snap, reason in [({"bid": 100.4, "offer": 100.6, "marketStatus": "CLOSED"}, "marché fermé (CLOSED)"), ({"bid": 100.4, "offer": None}, "marché sans cotation")]:
        broker.market = lambda epic, snap=snap: {"snapshot": snap}
        assert news.reaction(broker, NEWS, post, current.now) == {"reason": reason}
    broker.market = lambda epic: {"snapshot": {"bid": 99.75, "offer": 100.25}}
    assert news.snapshot(broker, NEWS) == {"price": 100.0, "spread": 0.005}

    news.record(tmp_path, {"id": "7", "time": post, "text": "x" * 130}, current.now, "achat", {"before": 100.25, "price": 100.5, "spread": 0.00123456, "r1": 0.00249377})
    row = pd.read_csv(tmp_path / "posts.csv").iloc[0]
    assert (row["reaction_pct"], row["ecart_pct"], row["retard_s"], len(row["texte"])) == (0.2494, 0.1235, 90, 120)


def test_news_run_that_could_do_nothing_fails(tmp_path, monkeypatch):
    import sys
    from fast import news

    current = Clock(datetime(2026, 12, 8, 15, 50, tzinfo=NY))
    with pytest.raises(SystemExit, match="Aucune lecture"):                 # source en panne du début à la fin
        news.run_session(NewsBroker(current, []), NEWS, tmp_path, clock=current, sleep=current.sleep, get=lambda *a, **k: Reply(status=503))

    late = Clock(datetime(2026, 12, 8, 16, 30, tzinfo=NY))                  # lancé après la cloche, sans position : rien à lire, pas un échec
    news.run_session(NewsBroker(late, []), NEWS, tmp_path / "tard", clock=late, sleep=late.sleep, get=lambda *a, **k: Reply(status=503))

    class Stuck(NewsBroker):
        def close_position(self, deal_id):
            return {"dealStatus": "REJECTED", "level": None}

    current = Clock(datetime(2026, 12, 8, 14, 50, tzinfo=NY))
    broker = Stuck(current, moves=[("14:55", "16:00", 100.2)])
    with pytest.raises(SystemExit, match="encore ouverte"):                 # la cloche a sonné, la fermeture est refusée à chaque essai
        news.run_session(broker, NEWS, tmp_path, clock=current, sleep=current.sleep, get=news_feed(current, [("10", "2026-12-08 14:58:10", NEWS_TEXT, None)]))
    monkeypatch.setattr(news, "client_from_env", lambda: broker)
    monkeypatch.setattr(news, "load_config", lambda: NEWS)
    monkeypatch.setattr(sys, "argv", ["news", "--mode", "flatten", "--state-dir", str(tmp_path)])
    assert news.main() == 1 and len(broker.held) == 1                       # flatten sans effet : pas un succès non plus


def test_news_reads_again_a_feed_it_could_not_parse():
    from fast import news

    cache = {}
    with pytest.raises(Exception):
        news.read_feed(NEWS, cache, lambda *a, **k: Reply(content=b"<rss><chan", headers={"ETag": "x"}))
    assert cache == {}
    empty, asked = b"<rss><channel></channel></rss>", []
    replies = [Reply(content=empty, headers={"ETag": "x", "Last-Modified": "hier"}), Reply(status=304), Reply(content=empty, headers={"ETag": "y"})]

    def get(url, timeout, headers):
        asked.append((timeout, headers))
        return replies[len(asked) - 1]
    assert [news.read_feed(NEWS, cache, get) for _ in replies] == [[], [], []]
    unchanged = {**news.AGENT, "If-None-Match": "x", "If-Modified-Since": "hier"}
    assert asked == [(30, news.AGENT), (30, unchanged), (30, unchanged)]   # une source inchangée (HTTP 304) est redemandée de la même façon
    assert cache == {"If-None-Match": "y"}   # les en-têtes de la dernière réponse, eux seuls


def test_sessions_started_hours_too_early_stop_at_once(tmp_path):
    from fast import engine, news

    slept = []
    midnight_ny = datetime(2026, 12, 10, 0, 3, tzinfo=NY)   # ce que le planificateur de GitHub a fait le 10 décembre 2026
    news.run_session(NewsBroker(Clock(midnight_ny), []), NEWS, tmp_path, clock=lambda: midnight_ny, sleep=slept.append,
                     get=lambda *a, **k: Reply(status=500))
    midnight_paris = datetime(2026, 12, 10, 0, 21, tzinfo=ZoneInfo("Europe/Paris"))
    engine.run_session(FakeBroker(bars=paris_bars()), [DE40], tmp_path, clock=lambda: midnight_paris, sleep=slept.append)
    assert slept == [] and not any(tmp_path.iterdir())


# --- Tour des marchés ---

def all_hours_bars(days=80, seed=5, drift=0.0):
    """Marché coté de 18 h à 17 h à New York, bougies de 30 minutes en UTC."""
    rng = np.random.default_rng(seed)
    rows, index, price = [], [], 2000.0
    for day in pd.bdate_range("2025-09-01", periods=days, tz="America/New_York"):
        start = day - pd.Timedelta(hours=6)   # 18 h la veille
        for i in range(46):
            open_ = price
            price = open_ * (1 + drift + rng.normal(0, 0.0015))
            rows.append((open_, max(open_, price) * 1.0001, min(open_, price) * 0.9999, price, 0.4))
            index.append((start + pd.Timedelta(minutes=30 * i)).tz_convert("UTC"))
    return pd.DataFrame(rows, columns=["open", "high", "low", "close", "spread"], index=pd.DatetimeIndex(index))


def test_scan_clock_keeps_a_trading_day_inside_one_date():
    from fast import scan

    bars = scan.clock(all_hours_bars(days=6))
    per_day = bars.groupby(bars.index.date).size()
    assert len(per_day) == 6 and (per_day == 46).all()                     # 18 h à 16 h 30, d'un seul tenant
    assert bars.index[0].strftime("%H:%M") == "00:00" and bars.index[45].strftime("%H:%M") == "22:30"


def test_scan_session_rules_are_flat_when_the_session_ends():
    from fast import scan

    bars = all_hours_bars().tz_convert("America/New_York").between_time("09:30", "15:30")
    last = pd.Series(bars.index.date, index=bars.index)
    last = last != last.shift(-1)
    for label, rule in scan.SESSION_RULES.items():
        position = rule(bars)
        assert set(position.unique()) <= {-1.0, 0.0, 1.0} and (position[last] == 0).all(), label
        assert rule(bars.iloc[:400]).iloc[:380].equals(position.iloc[:380]), label     # rien ne dépend de la suite
    drive = rules.open_drive(bars)
    first_day = bars.index.date == bars.index.date[0]
    assert (drive[first_day] == 0).all()                                   # pas de clôture précédente le premier jour
    second = bars[bars.index.date == sorted(set(bars.index.date))[1]]
    expected = np.sign(second["close"].iloc[0] / bars[first_day]["close"].iloc[-1] - 1)
    assert (drive[second.index[:-1]] == expected).all()


def test_scan_two_way_rules_take_both_sides_without_looking_ahead():
    from fast import scan

    bars = scan.clock(all_hours_bars())
    for rule in (rules.channel, rules.ema_cross, rules.band_fade):
        position = rule(bars)
        assert set(position.unique()) <= {-1.0, 0.0, 1.0} and (position > 0).any() and (position < 0).any()
        assert rule(bars.iloc[:1500]).equals(position.iloc[:1500])
    rising = scan.clock(all_hours_bars(drift=0.001))
    assert rules.channel(rising).iloc[-1] == 1.0 and rules.ema_cross(rising).iloc[-1] == 1.0
    assert (rules.band_fade(rising) <= 0).all()                             # contre une hausse continue : jamais acheteur


def test_scan_simulation_pays_the_quoted_spread_and_the_nights():
    from fast import scan

    bars = scan.clock(all_hours_bars(days=6))                              # du lundi au lundi suivant
    held = pd.Series(1.0, index=bars.index)
    free = scan.simulate(bars, held, 0.0)
    assert free.sum() == pytest.approx(bars["close"].pct_change().sum())
    paid = scan.simulate(bars, held, 1.0)
    assert free.sum() - paid.sum() == pytest.approx(0.4 / bars["close"].iloc[0] / 2)   # une seule entrée
    nights = scan.simulate(bars, held, 0.0, rates=(-0.02, 0.01))
    assert free.sum() - nights.sum() == pytest.approx(0.0002 * 7)          # sept nuits de calendrier, week-end compris
    short = scan.simulate(bars, -held, 0.0, rates=(-0.02, 0.01))
    assert short.sum() + free.sum() == pytest.approx(0.0001 * 7)           # le vendeur est payé
    flat_at_night = held.where(bars.index.strftime("%H:%M") != "22:30", 0.0)
    assert scan.night_carry(flat_at_night, (-0.02, 0.01)).abs().sum() == 0
    once = pd.Series(0.0, index=bars.index)
    once.iloc[5] = 1.0                                                     # décidée à la clôture de la bougie 5 : elle gagne la suivante, pas la sienne
    assert scan.simulate(bars, once, 0.0).sum() == pytest.approx(bars["close"].iloc[6] / bars["close"].iloc[5] - 1)


def test_scan_alpha_ignores_a_gain_that_only_follows_the_market():
    from fast import scan

    rng = np.random.default_rng(7)
    days = pd.bdate_range("2025-01-01", periods=300)
    market = pd.Series(0.0005 + 0.01 * rng.standard_normal(300), index=days)
    rider = market * 0.8 + 0.0002 * np.tile([1.0, -1.0], 150)              # suit le marché, sans rien de plus
    skilled = 0.002 + 0.004 * rng.standard_normal(300)                     # gagne quel que soit le sens du marché
    assert abs(scan.alpha_t(rider, market)) < 2 < scan.alpha_t(pd.Series(skilled, index=days), market)
    assert scan.t_stat(pd.Series(skilled, index=days)) > 2


def test_scan_selects_on_the_first_period_only_and_reports_the_control(tmp_path, monkeypatch):
    from fast import scan

    session_dir, data_dir = tmp_path / "univers", tmp_path / "tour"
    session_dir.mkdir(), data_dir.mkdir()
    raw = all_hours_bars(days=200)
    frame = raw.copy()
    frame.index = frame.index.strftime("%Y-%m-%d %H:%M")
    frame.to_csv(data_dir / "GOLD.csv.gz")
    us = raw.tz_convert("America/New_York").between_time("09:30", "15:30").tz_convert("UTC")
    us.assign(volume=1).to_csv(session_dir / "US500.csv")
    results = scan.run(data_dir, session_dir, only=["GOLD", "US500"])
    gold = [r for r in results if r["epic"] == "GOLD"]
    assert {r["session"] for r in gold} == {"Asie", "Londres", "New York", "jour et nuit"}
    assert len(gold) == 3 * len(scan.SESSION_RULES) + len(scan.SWING_RULES)
    assert len([r for r in results if r["epic"] == "US500"]) == len(scan.SESSION_RULES) + len(scan.SWING_RULES)
    one = results[0]
    assert one["sel_days"] > 0 and one["ctl_days"] > 0                     # les cours enjambent le 1er janvier 2026
    assert one["sel_net"] + one["ctl_net"] == pytest.approx(one["daily"].sum())
    lucky = {**one, "sel_t": 3.0, "sel_alpha_t": 3.0, "sel_net2": 0.01}
    unlucky = {**one, "sel_t": 3.0, "sel_alpha_t": 3.0, "sel_net2": -0.01, "ctl_net": 9.0}   # un bon contrôle ne rattrape rien
    assert scan.selected([lucky, unlucky]) == [lucky]
    near = {**one, "sel_t": 1.7, "sel_alpha_t": 1.6, "sel_net2": 0.01}
    assert scan.watched([lucky, unlucky, near]) == [near]                  # sous la barre, montré à part
    book = scan.together([lucky, near])
    assert book["rules"] == 2 and book["ctl_net"] == pytest.approx(2 * one["ctl_net"])   # une position de même taille chacune
    assert book["ctl_fall"] <= 0 and book["ctl_worst_day"] <= 0
    text = scan.to_markdown(results)
    assert "2026" in text and all(label in text for label in scan.SESSION_RULES)
    assert len(scan.table(results)) == len(results)


def test_scan_only_never_shrinks_the_published_report(tmp_path, monkeypatch):
    from fast import scan

    asked = []
    monkeypatch.setattr(scan, "run", lambda data_dir, **limits: asked.append(limits) or [])
    monkeypatch.setattr("sys.argv", ["scan", "--only", "GOLD", "--data", str(tmp_path)])
    assert scan.main() == 1 and asked == [{}]      # --only ne vaut que pour le téléchargement : la mesure porte sur tous les marchés


# --- Choix du compte ----------------------------------------------------------

class AccountSession:
    """Faux serveur avec deux comptes : A, ouvert par défaut, et B."""

    def __init__(self, sticky=False):
        self.active, self.sticky, self.calls = "A", sticky, []

    def post(self, url, headers, json, timeout):
        self.active = "A"
        return Reply(200, {"currentAccountId": "A"}, {"CST": "cst", "X-SECURITY-TOKEN": "tok"})

    def request(self, method, url, headers=None, params=None, json=None, timeout=None):
        path = url.split("/api/v1")[1]
        self.calls.append((method, path))
        if (method, path) == ("GET", "/accounts"):
            return Reply(200, {"accounts": [{"accountId": "A", "preferred": True, "currency": "EUR", "accountType": "CFD", "status": "ENABLED"},
                                                      {"accountId": "B", "preferred": False, "currency": "EUR", "accountType": "CFD", "status": "ENABLED"}]})
        if (method, path) == ("PUT", "/session"):
            assert json["accountId"] != self.active   # pas de bascule inutile
            if not self.sticky:
                self.active = json["accountId"]
            return Reply(200, {"dealingEnabled": True})
        if (method, path) == ("GET", "/session"):
            return Reply(200, {"accountId": self.active})
        raise AssertionError((method, path))


def test_capital_client_moves_to_the_chosen_account_and_checks_it():
    from fast.capital import CapitalClient, CapitalError, account_tag

    server = AccountSession()
    client = CapitalClient("key", "id", "pw", session=server, account=account_tag("B", "key"))
    client.login()
    assert server.active == "B" and ("PUT", "/session") in server.calls
    assert client.active_account() == account_tag("B", "key")
    assert client.account_tags() == [{"empreinte": account_tag(name, "key"), "par_defaut": name == "A", "devise": "EUR", "type": "CFD", "etat": "ENABLED"}
                                     for name in "AB"]  # rien d'autre : ni identifiant ni solde

    class Renewing(AccountSession):   # la bascule renouvelle les jetons de la session
        def request(self, method, url, headers=None, **more):
            reply, self.sent = super().request(method, url, headers=headers, **more), dict(headers)
            if method == "PUT":
                reply.headers = {"CST": "cst-B", "X-SECURITY-TOKEN": "tok-B"}
            return reply

    moved = CapitalClient("key", "id", "pw", session=Renewing(), account=account_tag("B", "key"))
    moved.login()
    assert moved.tokens == {"CST": "cst-B", "X-SECURITY-TOKEN": "tok-B"} == moved.http.sent   # la vérification qui suit la bascule les porte déjà

    # Le compte par défaut est déjà le bon : pas de bascule.
    same = AccountSession()
    CapitalClient("key", "id", "pw", session=same, account=account_tag("A", "key")).login()
    assert same.active == "A" and ("PUT", "/session") not in same.calls

    # Sans compte choisi, rien de plus qu'une connexion.
    plain = AccountSession()
    CapitalClient("key", "id", "pw", session=plain, account=None).login()
    assert plain.calls == []

    # La bascule n'a pas pris, ou le compte n'existe pas : pas de session, donc aucun ordre possible.
    for broken, tag in ((AccountSession(sticky=True), account_tag("B", "key")), (AccountSession(), account_tag("C", "key"))):
        stuck = CapitalClient("key", "id", "pw", session=broken, account=tag)
        with pytest.raises(CapitalError):
            stuck.login()
        assert stuck.tokens == {}


def test_the_public_account_tag_cannot_be_recomputed_without_the_api_key():
    from hashlib import sha256
    from fast.capital import account_tag

    assert account_tag("A", "key") != account_tag("A", "other key") and account_tag("A", "key") != "cpt-" + sha256(b"A").hexdigest()[:12]


def test_account_file_names_the_account_of_every_bot(tmp_path, monkeypatch):
    from fast import capital

    assert capital.chosen_account(tmp_path / "absent.yaml") is None
    (tmp_path / "compte.yaml").write_text("account: cpt-abc\n", encoding="utf-8")
    assert capital.chosen_account(tmp_path / "compte.yaml") == "cpt-abc"
    monkeypatch.setattr(capital, "ACCOUNT_FILE", tmp_path / "compte.yaml")
    assert capital.CapitalClient("key", "id", "pw").account == "cpt-abc"
    assert capital.CapitalClient("key", "id", "pw", account=None).account is None


# --- Bot explorateur ----------------------------------------------------------

from datetime import time as clock_time

EXPLORE_START = datetime(2026, 12, 10, 10, 0, tzinfo=ZoneInfo("Europe/Paris"))


def market_row(epic, mid, spread_pct=0.01, kind="INDICES", status="TRADEABLE", change=0.0, high=None, low=None):
    half = mid * spread_pct / 200
    return {"epic": epic, "instrumentType": kind, "bid": mid - half, "offer": mid + half, "marketStatus": status,
            "percentageChange": change, "high": high, "low": low}


def explore_config(**changes):
    from fast import explore

    cfg = explore.load_config()
    # Réglages du rodage et interrupteurs du fichier réel : passagers, pas ceux que les tests jugent.
    cfg.update({"orders_until": None, "paper_classes": ["WEEKEND"], "orders": False, "shared_account": False} | changes)
    return cfg


def quiet_tape(explore, epic="US100", minutes=45, spread_pct=0.01, **row):
    """Un marché qui oscille de 0,01 % pendant 45 minutes : de quoi connaître son mouvement habituel."""
    tape = explore.Tape([5, 15, 60], warmup=30, memory=200)
    for i in range(minutes):
        mid = 100.0 * (1 + 0.0001 * (i % 2))
        tape.add(explore.quote(market_row(epic, mid, spread_pct, **row)), EXPLORE_START + timedelta(minutes=i))
    return tape


def test_explore_config_describes_each_idea_in_both_directions():
    from fast import explore

    cfg = explore.load_config()
    sides = {}
    for idea in cfg["ideas"]:
        key = tuple(sorted((k, str(v)) for k, v in idea.items() if k not in ("name", "side")))   # str : une idée peut porter une liste de marchés
        sides.setdefault(key, set()).add(idea["side"])
    assert all(found == {"follow", "fade"} for found in sides.values())
    from fast.capital import chosen_account
    rule_bots = chosen_account(explore.ROOT / "compte.yaml")
    # Un compte propre à l'explorateur, le partage déclaré de celui des bots à règles (IG, un seul compte démo CFD), ou pas d'ordre du tout.
    assert rule_bots and cfg["account"] != rule_bots and (cfg["account"] or cfg["shared_account"] or not cfg["orders"])
    assert cfg["position_eur"] <= 500 and cfg["max_positions"] * cfg["position_eur"] <= 10000 and cfg["max_stop_pct"] <= 90
    assert cfg["max_per_class"] * 5 >= cfg["max_positions"]
    assert cfg["max_daily_loss_eur"] == float("inf")   # 26 décembre 2026, Ben : plus de perte maximale en démo, il remettra des fonds
    # Depuis le 10 décembre 2026 (demande de Ben) : plus de plafond d'écart, les marchés chers sont tradés et jugés à part.
    assert cfg["max_spread_pct"] == float("inf") and cfg["review"]["cost_split_pct"] == 0.5
    # Depuis le 12 décembre 2026 (choix de Ben) : les marchés chers restent notés, les ordres réels s'arrêtent à 0,5 % d'écart.
    assert cfg["orders_max_spread_pct"] == cfg["review"]["cost_split_pct"]
    assert cfg["max_daily_loss_eur"] > 0 and cfg["max_orders_per_day"] <= 1000 and cfg["stop_pct"] > 0


def test_explore_judges_a_move_against_the_usual_one():
    from fast import explore

    cfg = explore.load_config()
    tape = quiet_tape(explore)
    now = EXPLORE_START + timedelta(minutes=45)
    calm = tape.add(explore.quote(market_row("US100", 100.01)), now)
    assert abs(calm["moves"][5][1]) < 4 and not explore.triggers(cfg["ideas"], explore.quote(market_row("US100", 100.01)), calm, 3)

    jump = explore.quote(market_row("US100", 100.5))
    seen = tape.add(jump, now + timedelta(minutes=1))
    assert seen["moves"][5][1] > 20 and 60 not in seen["moves"]   # pas encore une heure de recul : rien à juger sur 60 minutes
    found = {s["idea"]: s for s in explore.triggers(cfg["ideas"], jump, seen, 3)}
    assert found["elan-5"]["direction"] == 1 and found["retour-5"]["direction"] == -1 and found["elan-5"]["hold"] == 30
    assert "elan-60" not in found

    # Le même saut sur un marché cher à trader ne paie pas trois fois l'écart : aucune idée ne part.
    wide = quiet_tape(explore, spread_pct=0.2)
    costly = explore.quote(market_row("US100", 100.5, 0.2))
    assert not explore.triggers(cfg["ideas"], costly, wide.add(costly, now + timedelta(minutes=1)), 3)


def test_explore_does_not_measure_a_move_across_a_close_and_sees_the_reopening():
    from fast import explore

    cfg = explore.load_config()
    tape = quiet_tape(explore, epic="AAPL", kind="SHARES")
    now = EXPLORE_START + timedelta(minutes=45)
    assert tape.add(explore.quote(market_row("AAPL", 100.0, kind="SHARES", status="CLOSED")), now) == {"moves": {}, "broke": None, "reopened": False}
    back = explore.quote(market_row("AAPL", 104.0, kind="SHARES", change=4.0))
    seen = tape.add(back, now + timedelta(minutes=1))
    assert seen["reopened"] and seen["moves"] == {}   # le saut de 4 % n'est pas un mouvement de 5 minutes
    found = {s["idea"]: s["direction"] for s in explore.triggers(cfg["ideas"], back, seen, 3)}
    assert found == {"ecart-suivi": 1, "ecart-retour": -1}
    small = explore.quote(market_row("MSFT", 101.0, kind="SHARES", change=1.0))
    assert not explore.triggers(cfg["ideas"], small, {"moves": {}, "broke": None, "reopened": True}, 3)
    # Un marché vu ouvert dès la première lecture n'est pas une réouverture.
    assert not explore.Tape([5]).add(back, now)["reopened"]


def test_explore_breakout_needs_a_record_that_held_two_hours():
    from fast import explore

    cfg = explore.load_config()
    tape = explore.Tape([5])
    first = explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES", high=101.0, low=99.0))
    assert tape.add(first, EXPLORE_START)["broke"] is None
    early = explore.quote(market_row("GOLD", 101.2, kind="COMMODITIES"))
    seen = tape.add(early, EXPLORE_START + timedelta(minutes=30))
    assert seen["broke"][0] == 1 and not [s for s in explore.triggers(cfg["ideas"], early, seen, 3) if "cassure" in s["idea"]]
    late = explore.quote(market_row("GOLD", 101.5, kind="COMMODITIES"))
    seen = tape.add(late, EXPLORE_START + timedelta(minutes=151))
    found = {s["idea"]: s["direction"] for s in explore.triggers(cfg["ideas"], late, seen, 3) if "cassure" in s["idea"]}
    assert found == {"cassure": 1, "fausse-cassure": -1}
    low = explore.quote(market_row("GOLD", 98.5, kind="COMMODITIES"))
    seen = tape.add(low, EXPLORE_START + timedelta(minutes=152))
    assert {s["idea"]: s["direction"] for s in explore.triggers(cfg["ideas"], low, seen, 3) if "cassure" in s["idea"]} == {"cassure": -1, "fausse-cassure": 1}
    # nuit du passage à l'heure d'été : de 1 h 05 à 3 h 06 il ne s'écoule que 61 minutes
    night, tape = datetime(2027, 3, 28, 1, 5, tzinfo=explore.PARIS), explore.Tape([5])
    tape.add(explore.quote(market_row("BTCUSD", 100.0, kind="CRYPTOCURRENCIES", high=101.0, low=99.0)), night)
    assert tape.add(explore.quote(market_row("BTCUSD", 101.2, kind="CRYPTOCURRENCIES")), night.replace(hour=3, minute=6))["broke"][1] == 61


def test_explore_trade_pays_the_spread_and_leaves_after_its_hold(tmp_path):
    from fast import explore

    cfg = explore_config(ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}])
    tape, book = quiet_tape(explore), {}
    now = EXPLORE_START + timedelta(minutes=45)
    rows = [market_row("ETF1", 50.0, kind="ETF"), {"epic": "VIDE", "instrumentType": "INDICES"}, market_row("US100", 100.5, 0.02)]
    counts = explore.cycle(cfg, tape, book, rows, now, tmp_path)
    assert counts == {"marches": 1, "ouverts": 1, "sorties": 0, "entrees": 1, "ordres": 0}   # une classe non suivie ou une ligne sans cours n'est pas lue, la suite l'est
    trade = book[("elan-5", "US100")]
    assert trade["entree"] == pytest.approx(100.5 * 1.0001) and trade["direction"] == 1
    # Tant que la durée n'est pas écoulée, le trade reste, et la même idée ne rentre pas deux fois sur ce marché.
    explore.cycle(cfg, tape, book, [market_row("US100", 101.2, 0.02)], now + timedelta(minutes=1), tmp_path)
    assert list(book) == [("elan-5", "US100")] and not list(tmp_path.glob("trades-*.csv"))
    counts = explore.cycle(cfg, tape, book, [market_row("US100", 101.0, 0.02)], now + timedelta(minutes=30), tmp_path)
    assert counts["sorties"] == 1 and not book
    # Cotation figée (achat = vente) : ni entrée, ni faux mouvement quand la vraie cotation revient.
    still, idle = quiet_tape(explore), {}
    counts = explore.cycle(cfg, still, idle, [market_row("US100", 97.0, 0.0)], now, tmp_path / "fige")
    assert counts["entrees"] == 0 and counts["marches"] == 0
    assert explore.cycle(cfg, still, idle, [market_row("US100", 100.0, 0.02)], now + timedelta(minutes=1), tmp_path / "fige")["entrees"] == 0
    assert explore.quote({"epic": "X", "bid": 0.0, "offer": 0.01}) is None                                    # un prix acheteur nul n'est pas une cotation
    assert explore.quote({"epic": "EURGBP", "bid": 0.8599, "offer": 0.8601})["mid"] == pytest.approx(0.86)    # un marché coté sous 1 en est une
    row = pd.read_csv(tmp_path / "trades-2026-12-10.csv").iloc[0]
    assert row["sens"] == "achat" and row["idee"] == "elan-5" and row["reel"] == 0
    assert row["resultat_pct"] == pytest.approx((101.0 * 0.9999 / (100.5 * 1.0001) - 1) * 100, abs=1e-3)
    assert row["brut_pct"] == pytest.approx((101.0 / 100.5 - 1) * 100, abs=1e-3) and row["brut_pct"] > row["resultat_pct"]


def test_explore_short_trade_and_market_closed_at_the_exit(tmp_path):
    from fast import explore

    cfg = explore_config(ideas=[{"name": "retour-5", "kind": "move", "window": 5, "z": 4.0, "side": "fade", "hold": 30}])
    tape, book = quiet_tape(explore, epic="AAPL", kind="SHARES"), {}
    now = EXPLORE_START + timedelta(minutes=45)
    explore.cycle(cfg, tape, book, [market_row("AAPL", 100.5, 0.02, kind="SHARES")], now, tmp_path)
    assert book[("retour-5", "AAPL")]["direction"] == -1 and book[("retour-5", "AAPL")]["entree"] == pytest.approx(100.5 * 0.9999)
    closed = [market_row("AAPL", 100.2, 0.02, kind="SHARES", status="CLOSED")]
    explore.cycle(cfg, tape, book, closed, now + timedelta(minutes=31), tmp_path)
    assert book   # marché fermé à l'heure de sortie : on attend un quart d'heure
    explore.cycle(cfg, tape, book, closed, now + timedelta(minutes=46), tmp_path)
    row = pd.read_csv(tmp_path / "trades-2026-12-10.csv").iloc[0]
    assert not book and row["sens"] == "vente" and "dernier cours" in row["note"]
    assert row["resultat_pct"] == pytest.approx((1 - 100.5 * 1.0001 / (100.5 * 0.9999)) * 100, abs=1e-3)   # sorti au dernier cours vu : l'écart est perdu


def test_explore_keeps_the_strongest_signals_of_each_idea_and_class(tmp_path):
    from fast import explore

    cfg = explore_config(per_cycle=2, ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}])
    tape = explore.Tape([5], warmup=30)
    names = [f"S{i}" for i in range(4)]
    for i in range(45):
        for name in names + ["DE40"]:
            kind = "INDICES" if name == "DE40" else "SHARES"
            tape.add(explore.quote(market_row(name, 100.0 * (1 + 0.0001 * (i % 2)), kind=kind)), EXPLORE_START + timedelta(minutes=i))
    rows = [market_row(name, 100.0 + 0.3 * (k + 1), kind="SHARES") for k, name in enumerate(names)] + [market_row("DE40", 100.4)]
    book = {}
    explore.cycle(cfg, tape, book, rows, EXPLORE_START + timedelta(minutes=45), tmp_path)
    assert sorted(epic for _, epic in book) == ["DE40", "S2", "S3"]   # deux actions au plus, les plus fortes, et l'indice à part


def test_explore_spread_cap_keeps_every_idea_out_of_a_market_that_costs_too_much(tmp_path):
    from fast import explore

    ideas = [{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30},
             {"name": "cloche", "kind": "clock", "at": "10:45", "side": "follow", "hold": 30, "markets": ["US100"]}]
    now, rows = EXPLORE_START + timedelta(minutes=45), [market_row("US100", 103.0, 0.4)]
    at_cap = explore.quote(rows[0])["spread"] * 100
    enter = lambda cap: explore.cycle(explore_config(ideas=ideas, max_spread_pct=cap), quiet_tape(explore, spread_pct=0.4), {}, rows, now, tmp_path)
    assert enter(at_cap)["entrees"] == 2   # au plafond (max_spread_pct, vide aujourd'hui), le marché est encore suivi
    assert enter(0.39) == {"marches": 1, "ouverts": 1, "sorties": 0, "entrees": 0, "ordres": 0}   # au-dessus : ni l'idée de mouvement, ni celle d'horloge


def test_explore_trade_that_must_wait_never_holds_back_the_exit_of_the_others(tmp_path):
    from fast import explore

    class Stuck:
        """Compte qui refuse toute fermeture."""

        def positions(self):
            return [{"position": {"dealId": deal}, "market": {"epic": "X"}} for deal in ("d1", "d2", "d3")]

        def close_position(self, deal_id):
            return {"dealStatus": "REJECTED", "rejectReason": "marché saturé"}

    now = EXPLORE_START + timedelta(hours=1)

    def trade(epic, late, way=1, **more):
        """Trade de 30 minutes sur ce marché, dû depuis `late` minutes."""
        opened = now - timedelta(minutes=30 + late)
        return explore.open_trade({"idea": "elan-5", "direction": way, "strength": 5.0, "move": 0.004, "hold": 30}, explore.quote(market_row(epic, 100.0, 0.02)), opened) | more

    real = {"reel": True, "taille": 2.0, "prix_reel": 100.0, "fx": 1.25, "stop_reel": 97.0}
    trades = [trade("SHUT", 1, deal="d1", **real),                                                         # position réelle, marché fermé : elle attend
              trade("ASKED", 1, deal="d2", fermeture_apres=(now + timedelta(minutes=3)).isoformat(), **real),   # fermeture refusée il y a deux minutes
              trade("REFUSED", 1, deal="d3", **real),                                                      # fermeture refusée à l'instant
              trade("PAUSE", 1),                                                                           # sur le papier, marché fermé depuis peu
              trade("GONE", 20), trade("GONE2", 20, way=-1),                                               # marché fermé, jamais vu dans ce passage
              trade("VANISHED", 1, deal="d9", fermeture_demandee=True, **real),                            # fermeture demandée, position partie depuis
              trade("LATE", 31), trade("EDGE", 30), trade("OPEN", 1)]                                      # marché ouvert : ils sortent
    book = {("elan-5", t["marche"]): t for t in trades}
    rows = [market_row("SHUT", 100.0, 0.02, status="CLOSED"), market_row("ASKED", 100.0, 0.02), market_row("REFUSED", 100.0, 0.02),
            market_row("PAUSE", 100.0, 0.02, status="CLOSED"), market_row("VANISHED", 101.0, 0.02), market_row("LATE", 101.0, 0.02),
            market_row("EDGE", 101.0, 0.02), market_row("OPEN", 101.0, 0.02)]
    desk = {"client": Stuck(), "tally": {"jour": "2026-12-10", "ordres": 3, "resultat_eur": 0.0}, "scores": {}, "closing_only": True}
    counts = explore.cycle(explore_config(ideas=[]), explore.Tape([5]), book, rows, now, tmp_path, desk=desk, say=lambda *parts: None)
    assert counts["sorties"] == 6 and [epic for _, epic in book] == ["SHUT", "ASKED", "REFUSED", "PAUSE"]
    out = explore.load_trades(tmp_path).fillna("").set_index("marche")
    assert list(out.loc[["LATE", "EDGE", "OPEN"], "note"]) == ["sortie en retard", "", ""]   # en retard : plus d'une demi-heure après l'heure prévue
    # Jamais vu ouvert dans ce passage : sorti à son prix d'entrée, l'écart payé, dans un sens comme dans l'autre.
    assert out.loc[["GONE", "GONE2"], ["note", "brut_pct", "resultat_pct"]].values.tolist() == [["marché fermé : sans cours", 0.0, -0.02]] * 2
    # Position partie après une demande de fermeture, sans prix connu : le trade est noté, sans résultat réel, et le total du jour ne bouge pas.
    assert out.loc["VANISHED", ["note", "resultat_eur"]].tolist() == ["position disparue : stop touché ou fermée à la main", ""] and desk["tally"]["resultat_eur"] == 0.0


def test_explore_level_trade_steps_out_exactly_at_its_levels():
    from fast import explore

    level = {"direction": 1, "entree": 100.0, "risque": 1.0, "stop": 99.0, "objectif": 103.0}
    at = lambda bid: {"bid": bid, "offer": bid + 0.1, "mid": bid + 0.05}
    assert explore.step_out(dict(level), at(99.0))[1] == "stop" and explore.step_out(dict(level), at(103.0))[1] == "objectif"   # touché suffit
    moved, sold = dict(level), dict(level)
    assert explore.step_out(moved, at(101.0)) is None and moved["stop"] == 100.0           # à +1 fois le risque, le stop passe au prix d'entrée
    assert explore.step_out(sold, at(102.0)) is None and sold["vendu"] == [2 / 3, 102.0]   # à +2 fois, les deux tiers sont vendus


class ExploreBroker:
    """Faux serveur : un marché calme qui saute à la 46e lecture, puis ne bouge plus."""

    def __init__(self):
        self.reads = 0

    def all_markets(self):
        self.reads += 1
        if self.reads == 20:
            raise RuntimeError("panne passagère")
        mid = 100.0 * (1 + 0.0001 * (self.reads % 2)) if self.reads <= 45 else 100.5
        return [market_row("US100", mid, 0.02)]


def explore_run(tmp_path, broker, start, until=None, **changes):
    from fast import explore

    cfg = explore_config(ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}], **changes)
    current = Clock(start)
    explore.run_session(broker, cfg, tmp_path, until, clock=current, sleep=current.sleep)
    return current.now


def test_explore_session_hands_open_trades_to_the_next_run_and_never_closes_for_the_night(tmp_path, capsys):
    from fast import explore

    broker = ExploreBroker()
    explore_run(tmp_path, broker, EXPLORE_START, until=EXPLORE_START.replace(hour=10, minute=50))
    assert broker.reads == 50 and "panne passagère" in capsys.readouterr().out   # une lecture ratée n'arrête rien
    assert list(explore.load_book(tmp_path)) == [("elan-5", "US100")] and not list(tmp_path.glob("trades-*.csv"))
    assert (tmp_path / "usuel.csv").exists()

    # Le passage suivant reprend le trade, connaît déjà le mouvement habituel, et sort à l'heure prévue.
    explore_run(tmp_path, broker, EXPLORE_START.replace(hour=10, minute=52), until=EXPLORE_START.replace(hour=11, minute=30))
    out = capsys.readouterr().out
    assert "1 trades ouverts repris, mouvement habituel connu pour 1 marchés" in out
    trades = explore.load_trades(tmp_path)
    assert len(trades) == 1 and not explore.load_book(tmp_path)
    assert trades["fermeture_utc"].iloc[0] == "2026-12-10 10:15:00" and trades["note"].isna().all()

    # Depuis le 12 décembre 2026 il n'y a plus de fermeture du soir : un trade ouvert à 22 h sort à son heure, 22 h 30,
    # dans le passage de nuit, et un trade ouvert juste avant le relais passe au passage suivant sans être touché.
    late = tmp_path / "soir"
    trade = lambda minute: explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30},
                                              explore.quote(market_row("US100", 100.0, 0.02)), EXPLORE_START.replace(hour=22, minute=minute))
    explore.save_book(late, {("elan-5", "US100"): trade(0)})
    ended = explore_run(late, ExploreBroker(), EXPLORE_START.replace(hour=22, minute=5))
    assert ended.strftime("%d %H:%M") == "11 03:00" and "relais à 03:00" in capsys.readouterr().out
    closed = explore.load_trades(late)
    assert list(closed["fermeture_utc"]) == ["2026-12-10 21:30:00", "2026-12-10 22:20:00"] and closed["note"].isna().all()   # le second : le saut de la 46e lecture
    assert not explore.load_book(late)
    kept = tmp_path / "relais"
    explore.save_book(kept, {("elan-5", "US100"): trade(0)})
    explore_run(kept, ExploreBroker(), EXPLORE_START.replace(hour=22, minute=1), until=EXPLORE_START.replace(hour=22, minute=10))
    assert list(explore.load_book(kept)) == [("elan-5", "US100")] and not list(kept.glob("trades-*.csv"))


def test_explore_runs_day_night_and_weekend_from_relay_to_relay(tmp_path, capsys):
    from fast import explore

    paris = ZoneInfo("Europe/Paris")
    cfg = explore.load_config()
    at = lambda day, hour, minute: datetime(2026, 12, day, hour, minute, tzinfo=paris)
    relay = lambda now: explore.next_relay(now, cfg).strftime("%d %H:%M")
    assert cfg["relays"] == ["03:00", "08:00", "13:00", "18:00", "22:10"]
    assert [relay(at(12, h, m)) for h, m in ((9, 30), (12, 49), (12, 55), (13, 0), (22, 5), (23, 59))] == \
        ["12 13:00", "12 13:00", "12 18:00", "12 18:00", "13 03:00", "13 03:00"]   # lancé juste avant un relais : jusqu'au suivant
    moment, longest = at(12, 0, 0), timedelta(0)
    for _ in range(24 * 60):                                                        # aucun passage ne dépasse la durée d'un job
        longest = max(longest, explore.next_relay(moment, cfg) - moment)
        moment += timedelta(minutes=1)
    assert longest <= timedelta(minutes=310) < timedelta(minutes=explore.MAX_RUN_MINUTES)
    for bad in (["08:00", "20:00"], [], ["08:00"]):
        broken = tmp_path / "explore.yaml"
        broken.write_text(explore.CONFIG.read_text(encoding="utf-8").replace('relays: ["03:00", "08:00", "13:00", "18:00", "22:10"]', f"relays: {bad}"), encoding="utf-8")
        with pytest.raises(ValueError):
            explore.load_config(broken)

    # Un samedi matin, puis en pleine nuit : le passage lit les marchés et s'arrête au relais.
    broker = ExploreBroker()
    assert explore_run(tmp_path / "samedi", broker, at(12, 10, 0)).strftime("%a %H:%M") == "Sat 13:00" and broker.reads == 180
    night = ExploreBroker()
    assert explore_run(tmp_path / "nuit", night, at(14, 3, 1)).strftime("%H:%M") == "08:00" and night.reads == 299
    out = capsys.readouterr().out
    assert "Départ à 10:00, relais à 13:00" in out and "Week-end" not in out and "trop tôt" not in out

    # Un relais mal réglé ne fait jamais dépasser la durée d'un job.
    long = ExploreBroker()
    stuck = explore_run(tmp_path / "long", long, at(14, 8, 0), relays=["08:00"])
    assert stuck - at(14, 8, 0) == timedelta(minutes=explore.MAX_RUN_MINUTES)


def test_explore_run_that_could_read_nothing_fails(tmp_path):
    class Down(ExploreBroker):
        def all_markets(self):
            self.reads += 1
            raise RuntimeError("HTTP 503")

    broker = Down()
    with pytest.raises(SystemExit, match="Aucune lecture"):   # 30 lectures ratées, aucune réussie : pas un succès
        explore_run(tmp_path, broker, EXPLORE_START, until=EXPLORE_START.replace(minute=30))
    assert broker.reads == 30 and (tmp_path / "ouverts.json").exists()   # l'état est enregistré avant l'échec


def test_explore_review_counts_a_quarter_hour_as_one_try(tmp_path):
    from fast import explore

    cfg = explore.load_config()
    rows = []
    for k in range(40):   # 40 quarts d'heure, 5 trades chacun : 200 trades mais 40 essais
        opened = pd.Timestamp("2026-12-10 09:00", tz="UTC") + pd.Timedelta(minutes=15 * k)
        for j in range(5):
            rows.append({"ouverture_utc": opened + pd.Timedelta(minutes=j), "marche": f"S{j}", "classe": "SHARES", "idee": "elan-5",
                         "resultat_pct": -0.10 + 0.02 * (k % 3), "brut_pct": 0.0, "ecart_pct": 0.08, "reel": 0})
            rows.append({"ouverture_utc": opened + pd.Timedelta(minutes=j), "marche": f"S{j}", "classe": "SHARES", "idee": "retour-5",
                         "resultat_pct": 0.005 + (0.1 if k % 2 else -0.1), "brut_pct": 0.0, "ecart_pct": 0.08, "reel": 0})
    for j in range(10):
        rows.append({"ouverture_utc": pd.Timestamp("2026-12-10 10:00", tz="UTC") + pd.Timedelta(minutes=j), "marche": "GOLD", "classe": "COMMODITIES",
                     "idee": "cassure", "resultat_pct": 0.5, "brut_pct": 0.52, "ecart_pct": 0.02, "reel": 0})
    trades = pd.DataFrame(rows)
    result = explore.review(trades, cfg)
    by_idea = {r["idee"]: r for r in result["ideas"]}
    assert by_idea["elan-5"]["trades"] == 200 and by_idea["elan-5"]["groupes"] == 40
    assert by_idea["elan-5"]["verdict"] == "à couper" and by_idea["elan-5"]["t"] < -2
    assert by_idea["retour-5"]["verdict"] == "rien de net"
    assert by_idea["cassure"]["verdict"] == "trop tôt"   # dix trades gagnants dans le même quart d'heure : un seul essai
    assert {(r["idee"], r["classe"]) for r in result["cells"]} == {("elan-5", "SHARES"), ("retour-5", "SHARES"), ("cassure", "COMMODITIES")}
    # « Par jour » compte en jours de Paris, comme le reste du rapport : 23 h 30 UTC, c'est déjà le lendemain
    late = trades.iloc[:1].assign(ouverture_utc=pd.Timestamp("2026-12-10 23:30", tz="UTC"))
    assert [d["jour"] for d in explore.review(late, cfg)["days"]] == ["2026-12-11"]
    text = explore.to_markdown(result, trades, cfg)
    assert "| elan-5 | 200 | 40 | -0,08" in text and "à couper" in text and "par hasard" in text and "cotation figée" not in text
    # Trades pris sur une cotation figée (écart nul) : écartés des tableaux, comptés à part, l'ordre réel gardé avec les ordres réels.
    frozen = pd.DataFrame([{**rows[0], "resultat_pct": -80.0, "brut_pct": -40.0, "ecart_pct": 0.0, "reel": reel, "resultat_reel_pct": -5.0,
                            "resultat_eur": -8.0} for reel in (0, 0, 1)])
    mixed = pd.concat([trades, frozen], ignore_index=True)
    apart = explore.review(mixed, cfg)
    assert apart["figes"] == 3 and {r["idee"]: r["trades"] for r in apart["ideas"]}["elan-5"] == 200
    assert [(r["ordres"], r["total_eur"]) for r in apart["real"]] == [(1, -8.0)]
    assert "3 de ces trades ont été pris sur une cotation figée" in explore.to_markdown(apart, mixed, cfg)
    assert "Aucun trade" in explore.to_markdown(explore.review(explore.load_trades(tmp_path), cfg), explore.load_trades(tmp_path), cfg)


def test_capital_client_retries_a_login_refused_for_pace(monkeypatch):
    from fast import capital

    class Busy:
        def __init__(self, refusals):
            self.refusals, self.posts = refusals, 0

        def post(self, url, headers, json, timeout):
            self.posts += 1
            if self.posts <= self.refusals:
                return Reply(429)
            return Reply(200, headers={"CST": "cst", "X-SECURITY-TOKEN": "tok"})

    waits = []
    monkeypatch.setattr(capital.time, "sleep", waits.append)
    server = Busy(2)
    client = capital.CapitalClient("key", "id", "pw", session=server, account=None)
    client.login()
    assert server.posts == 3 and waits == [1.5, 3] and client.tokens["CST"] == "cst"
    with pytest.raises(capital.CapitalError):
        capital.CapitalClient("key", "id", "pw", session=Busy(9), account=None).login()

    class Refused:
        def post(self, url, headers, json, timeout):
            return Reply(403, {"errorCode": "error.motif-du-courtier"})

    # Un refus définitif arrête le programme : il traverse les `except Exception` des boucles, personne n'insiste.
    with pytest.raises(capital.AccessRefused, match=r"HTTP 403 error\.motif-du-courtier"):
        try:
            capital.CapitalClient("key", "id", "pw", session=Refused(), account=None).login()
        except Exception:
            pytest.fail("un refus définitif ne doit pas être rattrapé comme une erreur ordinaire")


def test_a_login_that_keeps_failing_is_left_alone_for_a_while(monkeypatch):
    from fast import capital

    clock = {"t": 1000.0}
    monkeypatch.setattr(capital.time, "sleep", lambda seconds: clock.update(t=clock["t"] + seconds))
    monkeypatch.setattr(capital.time, "monotonic", lambda: clock["t"])
    posts = []

    class Busy:
        def post(self, *args, **kwargs):
            posts.append(clock["t"])
            return Reply(429)

    client = capital.CapitalClient("key", "id", "pw", session=Busy(), account=None)
    while clock["t"] < 1600:   # dix minutes d'un bot qui insiste toutes les dix secondes
        with pytest.raises(capital.CapitalError):
            client.positions()
        clock["t"] += 10
    assert max(sum(0 <= t - start < 300 for t in posts) for start in posts) <= 20   # ce que le courtier admet en cinq minutes
    lost = capital.CapitalClient("key", "id", "pw", session=AccountSession(), account="cpt-inconnu")
    before = clock["t"]
    for _ in range(3):
        with pytest.raises(capital.CapitalError):
            lost.positions()
    assert clock["t"] - before >= 120   # une minute entre deux connexions


def test_shared_work_stops_the_program_when_the_broker_refuses_the_account():
    from fast import capital

    class Closed:
        def post(self, *args, **kwargs):
            return Reply(401)

    clients = [capital.CapitalClient("key", "id", "pw", session=Closed(), account=None) for _ in range(2)]
    with pytest.raises(capital.AccessRefused):   # et non « rien ne reste à faire »
        capital.shared(clients, ["A", "B", "C"], lambda client, epic: client.market(epic), stagger=0)


def test_a_state_being_written_is_never_left_half_done(tmp_path, monkeypatch):
    from pathlib import Path
    from fast.files import read_json, write_json

    write_json(tmp_path / "demo.json", {"deals": {"d1": 1}})
    monkeypatch.setattr(Path, "replace", lambda *args: (_ for _ in ()).throw(KeyboardInterrupt()))
    with pytest.raises(KeyboardInterrupt):
        write_json(tmp_path / "demo.json", {"deals": {}})
    assert read_json(tmp_path / "demo.json") == {"deals": {"d1": 1}}


def test_downloaded_bars_and_reports_are_written_and_a_source_that_fails_is_counted(tmp_path, capsys):
    from fast.files import publish, read_bars, save_bars

    frame = pd.DataFrame({"close": [200.0, 201.0], "spread": [0.5, 0.5]}, index=pd.date_range("2026-12-01", periods=2, freq="h", tz="UTC"))
    path = tmp_path / "cours" / "DE40.csv.gz"
    assert save_bars(path, lambda: frame) == 0
    saved = read_bars(path)
    assert list(saved.index) == list(frame.index) and saved.to_dict("list") == frame.to_dict("list")
    assert capsys.readouterr().out == "DE40: 2 bougies, du 2026-12-01 00:00:00+00:00 au 2026-12-01 01:00:00+00:00, écart achat-vente médian 0.2494 %\n"
    assert save_bars(path, lambda: frame.iloc[:0]) == 1 and save_bars(path, lambda: 1 / 0) == 1   # une source vide ou en panne : un échec chacune
    assert capsys.readouterr().out == "DE40: aucune donnée\nDE40: échec (division by zero)\n" and len(read_bars(path)) == 2   # le fichier d'avant reste
    publish(tmp_path / "rapports" / "R.md", "texte", tmp_path / "tableaux" / "t.csv", pd.DataFrame({"net": [0.123456]}))
    assert (tmp_path / "rapports" / "R.md").read_text(encoding="utf-8") == "texte" and (tmp_path / "tableaux" / "t.csv").read_text(encoding="utf-8") == "net\n0.1235\n"
    publish(tmp_path / "R.md", "texte", tmp_path / "vide.csv", pd.DataFrame())
    assert not (tmp_path / "vide.csv").exists() and capsys.readouterr().out == "texte\ntexte\n"   # pas de tableau vide


def test_explore_keeps_real_orders_out_of_the_weekend():
    """IG ne donne pas les horaires de ses marchés : une position réelle ne s'ouvre pas si sa sortie tombe marché fermé."""
    from fast import explore

    at = lambda day, hour, minute=0: datetime(2026, 12, day, hour, minute, tzinfo=explore.PARIS)   # le 10 décembre 2026 est un jeudi
    shut = lambda *when, minutes, kind="CURRENCIES": explore.closed_within(kind, at(*when), minutes)
    assert not shut(10, 15, minutes=60) and not shut(10, 15, minutes=24 * 60)
    assert not shut(11, 20, 44, minutes=75) and shut(11, 20, 46, minutes=75)             # sortie à 22 h 01 le vendredi
    assert not shut(11, 20, 45, minutes=75)                                              # la fermeture tombe juste au bout du délai : le trade sort à temps
    assert shut(11, 22, 30, minutes=5) and shut(12, 12, minutes=5) and shut(13, 23, 30, minutes=5)
    assert not shut(14, 0, 5, minutes=60)                                                # lundi
    assert explore.closed_within("INDICES", datetime(2026, 12, 12, 11, 0, tzinfo=ZoneInfo("UTC")), 5)   # l'heure compte à Paris, d'où qu'elle vienne
    # Les cryptos cotent le week-end, sauf du vendredi 23 h au samedi 9 h.
    crypto = lambda *when, minutes: shut(*when, minutes=minutes, kind="CRYPTOCURRENCIES")
    assert not crypto(11, 22, 30, minutes=5) and crypto(11, 22, 30, minutes=45) and crypto(12, 8, 0, minutes=5)
    assert not crypto(12, 9, 0, minutes=600) and not crypto(13, 12, minutes=5) and not crypto(10, 15, minutes=60)


class ExploreDesk:
    """Faux compte de l'explorateur, de la forme que rend le client IG : sert les ordres un peu plus mal que le prix coté."""

    def __init__(self, account="cpt-explorateur", slip=0.0005):
        self.account, self.slip, self.held, self.orders, self.count, self.price, self.reads, self.available = account, slip, {}, [], 0, {}, [], 10000.0

    def funds(self):
        return self.available

    def market(self, epic):
        self.reads.append(epic)
        # IG donne avec le marché le taux de sa devise pour un euro ; ici la couronne (VOLVO) n'en a pas.
        return {"instrument": {"currency": "SEK" if epic == "VOLVO" else "USD", "currencies": [{"code": "USD", "baseExchangeRate": 1.25}],
                               "controlledRiskAllowed": epic != "NOSTOP", "openingHours": None},
                "snapshot": {"scalingFactor": 1},
                "dealingRules": {"minDealSize": {"value": 0.01}, "minSizeIncrement": {"value": 0.01},
                                 "minControlledRiskStopDistance": {"unit": "PERCENTAGE", "value": 20.0 if epic == "FARSTOP" else 0.5}}}

    def positions(self):
        return [{"position": {"dealId": k, **v}, "market": {"epic": v["epic"]}} for k, v in self.held.items()]

    def open_position(self, epic, direction, size, stop_distance=None, guaranteed_stop=False, stop_level=None):
        self.count += 1
        level = self.price[epic] * (1 + self.slip if direction == "BUY" else 1 - self.slip)
        self.orders.append({"epic": epic, "direction": direction, "size": size, "stop_distance": stop_distance, "guaranteed": guaranteed_stop})
        self.held[f"d{self.count}"] = {"direction": direction, "size": size, "level": level, "epic": epic,
                                       "stopLevel": level - (stop_distance if direction == "BUY" else -stop_distance)}
        return {"dealStatus": "ACCEPTED", "level": level}

    def close_position(self, deal_id):
        held = self.held.pop(deal_id)
        return {"dealStatus": "ACCEPTED", "level": self.price[held["epic"]] * (1 - self.slip if held["direction"] == "BUY" else 1 + self.slip)}


def explore_desk(tmp_path, scores=None, **changes):
    import random

    from fast import explore

    cfg = explore_config(orders=True, account="cpt-explorateur", **changes)
    broker = ExploreDesk()
    desk = {"client": broker, "scores": scores or {}, "tally": explore.load_desk(tmp_path), "rng": random.Random(1), "rules": {}}
    return explore, cfg, broker, desk


def test_explore_sends_a_noted_trade_as_a_real_order_with_a_guaranteed_stop(tmp_path):
    explore, cfg, broker, desk = explore_desk(tmp_path, ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}])
    tape, book = quiet_tape(explore), {}
    now = EXPLORE_START + timedelta(minutes=45)
    broker.price["US100"] = 100.5
    counts = explore.cycle(cfg, tape, book, [market_row("US100", 100.5, 0.02) | {"tickSize": 0.1}], now, tmp_path, desk=desk)
    assert counts["ordres"] == 1 and desk["tally"]["ordres"] == 1
    order = broker.orders[0]
    assert order["direction"] == "BUY" and order["guaranteed"] and order["stop_distance"] == pytest.approx(100.5 * 0.03)
    assert order["size"] == pytest.approx(200 * 1.25 / 100.5, abs=0.01)   # 200 € au cours du moment, en dollars
    trade = book[("elan-5", "US100")]
    assert trade["reel"] and trade["prix_reel"] == pytest.approx(100.5 * 1.0005)

    # Marché fermé à l'heure de sortie : une position réelle attend la réouverture, elle ne sort pas sur un cours fictif.
    shut = [market_row("US100", 101.0, 0.02, status="CLOSED")]
    explore.cycle(cfg, tape, book, shut, now + timedelta(minutes=60), tmp_path, desk=desk)
    assert book and broker.held
    broker.price["US100"] = 101.0
    explore.cycle(cfg, tape, book, [market_row("US100", 101.0, 0.02)], now + timedelta(minutes=61), tmp_path, desk=desk)
    row = explore.load_trades(tmp_path).iloc[0]
    assert not book and not broker.held and row["reel"] == 1
    assert row["resultat_reel_pct"] == pytest.approx((101.0 * 0.9995 / (100.5 * 1.0005) - 1) * 100, abs=1e-3)
    assert row["resultat_reel_pct"] < row["resultat_pct"]   # servi moins bien que noté : c'est l'écart d'exécution
    # Position rendue sans son niveau de stop : le stop compté est celui qui a été demandé, 3 % au-dessus pour une vente.
    served = broker.open_position
    broker.open_position = lambda *args, **kwargs: (served(*args, **kwargs), broker.held[f"d{broker.count}"].pop("stopLevel"))[0]
    q = explore.quote(market_row("US100", 101.0, 0.02))
    trade = explore.open_trade({"idea": "elan-5", "direction": -1, "strength": 5.0, "move": 0.4, "hold": 30}, q, now)
    assert explore.place(broker, cfg, trade, q, now, {}) == "" and trade["stop_reel"] == pytest.approx(trade["prix_reel"] * 1.03)
    assert row["resultat_eur"] == pytest.approx(row["taille"] * (101.0 * 0.9995 - 100.5 * 1.0005) / 1.25, abs=1e-3)
    assert desk["tally"]["resultat_eur"] == pytest.approx(row["resultat_eur"]) and explore.load_desk(tmp_path)["ordres"] == 1
    result = explore.review(explore.load_trades(tmp_path), cfg)
    assert result["real"][0]["ordres"] == 1 and "Écart d'exécution" in explore.to_markdown(result, explore.load_trades(tmp_path), cfg)


def test_explore_order_takes_its_stop_its_size_and_its_refusals_from_what_the_broker_requires(tmp_path, monkeypatch):
    class Strict(ExploreDesk):
        """Courtier dont chaque marché a ses exigences : stop garanti minimal, taille minimale. Il peut perdre un ordre, ou la lecture du compte."""
        rules = {"PCT5": {"minControlledRiskStopDistance": {"unit": "PERCENTAGE", "value": 5.0}},
                 "PCT6": {"minControlledRiskStopDistance": {"unit": "PERCENTAGE", "value": 6.0}},
                 "BIG": {"minDealSize": {"value": 15.0}}, "HUGE": {"minDealSize": {"value": 15.5}}}
        looks = cuts = down = 0

        def market(self, epic):
            details = super().market(epic)
            details["dealingRules"].update(self.rules.get(epic, {}))
            return details

        def positions(self):
            self.looks += 1
            if self.down:
                self.down -= 1
                raise ConnectionError("coupure")
            return super().positions()

        def open_position(self, epic, *args, **options):
            self.down = self.cuts   # lectures du compte qui échouent après l'ordre
            if epic == "CUT":
                raise ConnectionError("coupure")
            return super().open_position(epic, *args, **options)

    explore, cfg, _, desk = explore_desk(tmp_path, max_stop_pct=5.0 * 1.1, max_notional_eur=600.0)
    broker, naps = Strict(), []
    monkeypatch.setattr(explore.time, "sleep", naps.append)

    def order(epic, hold=30, now=EXPLORE_START):
        """Un trade noté à 50, puis son ordre : la raison du refus (vide si l'ordre est passé) et le trade."""
        broker.price[epic] = 50.0
        q = explore.quote(market_row(epic, 50.0, 0.02))
        trade = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": hold}, q, now)
        return explore.place(broker, cfg, trade, q, now, desk["rules"]), trade

    assert order("US100")[0] == "" and broker.looks == 2   # le compte est lu avant l'ordre et après, pas plus : 30 lectures par minute pour tous les bots
    # Stop garanti minimal du marché, en % : 10 % plus loin, tant que le plafond max_stop_pct n'est pas dépassé.
    assert order("PCT5")[0] == "" and broker.orders[-1]["stop_distance"] == pytest.approx(50.0 * 0.055)
    assert order("PCT6")[0] == "stop garanti minimal de 6 %"
    # Taille minimale : jusqu'à max_notional_eur (600 €) l'ordre part à cette taille, au-delà non.
    assert order("BIG")[0] == "" and broker.orders[-1]["size"] == 15.0 and order("HUGE")[0] == "taille minimale trop grosse"
    # Vendredi 21 h, une heure avant la fermeture : un trade de 45 minutes sort à temps avec le quart d'heure de marge, pas un trade de 46.
    friday = datetime(2026, 12, 11, 21, 0, tzinfo=explore.PARIS)
    assert order("US100", hold=46, now=friday)[0] == "le marché ferme pour le week-end avant la sortie" and order("US100", hold=45, now=friday)[0] == ""
    # Ordre jamais arrivé : le refus porte la raison de la coupure, et rien n'est pris pour sa position.
    sent = len(broker.orders)
    refusal, trade = order("CUT")
    assert refusal == "ordre refusé : ConnectionError coupure" and not trade["reel"] and len(broker.orders) == sent
    # Compte illisible après l'ordre : relu trois fois en une minute, puis l'erreur remonte.
    broker.cuts = 3
    refusal, trade = order("GOLD")
    assert refusal == "" and trade["reel"] and naps == [5, 15, 40]
    broker.cuts = 4
    with pytest.raises(ConnectionError):
        order("GOLD")
    assert naps == [5, 15, 40] * 2


def test_explore_orders_take_one_position_per_market_and_skip_what_the_review_cut(tmp_path):
    ideas = [{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30},
             {"name": "retour-5", "kind": "move", "window": 5, "z": 4.0, "side": "fade", "hold": 30}]
    scores = {"elan-5|INDICES": {"groupes": 40, "t": -3.0, "verdict": "à couper"}, "retour-5|INDICES": {"groupes": 40, "t": 1.0, "verdict": "rien de net"},
              "retour-5|SHARES": {"groupes": 12, "t": 1.5, "verdict": "trop tôt"}, "elan-5|SHARES": {"groupes": 12, "t": -0.5, "verdict": "trop tôt"}}
    explore, cfg, broker, desk = explore_desk(tmp_path, scores, ideas=ideas, max_stop_pct=10.0)
    tape = explore.Tape([5], warmup=30)
    names = {"US100": "INDICES", "AAPL": "SHARES", "NOSTOP": "SHARES", "FARSTOP": "SHARES", "VOLVO": "SHARES"}
    for i in range(45):
        for name, kind in names.items():
            tape.add(explore.quote(market_row(name, 100.0 * (1 + 0.0001 * (i % 2)), kind=kind)), EXPLORE_START + timedelta(minutes=i))
    broker.price = {name: 100.5 for name in names}
    book, now = {}, EXPLORE_START + timedelta(minutes=45)
    cfg["orders_per_cycle"] = 10
    explore.cycle(cfg, tape, book, [market_row(name, 100.5, kind=kind) for name, kind in names.items()], now, tmp_path, desk=desk)
    assert len(book) == 10   # les dix trades sont notés
    real = {(t["idee"], t["marche"]) for t in book.values() if t.get("reel")}
    # US100 : l'idée coupée n'a pas d'ordre, l'autre oui. AAPL : une seule position, pour l'idée au meilleur bilan.
    # Pas d'ordre sans stop garanti, avec un stop garanti trop loin, ou dans une devise sans taux.
    assert real == {("retour-5", "US100"), ("retour-5", "AAPL")}
    assert [o["direction"] for o in broker.orders] == ["SELL", "SELL"] and all(t["stop_reel"] > 100.5 for t in book.values() if t.get("reel"))

    # Garde-fou du jour, quand il est réglé : après la perte maximale, plus d'ordre.
    cfg["max_daily_loss_eur"] = 300.0
    desk["tally"]["resultat_eur"], broker.price["GOLD"] = -cfg["max_daily_loss_eur"], 100.0
    fresh = [explore.open_trade({"idea": "retour-5", "direction": 1, "strength": 5, "move": 0.004, "hold": 30}, explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES")), now)]
    assert explore.send_orders(cfg, desk, {}, fresh, {"GOLD": explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES"))}, now) == 0
    assert len(broker.orders) == 2   # c'est le garde-fou qui retient l'ordre : le courtier, lui, l'aurait pris
    # Le lendemain la première lecture remet les compteurs à zéro : l'ordre passe.
    explore.cycle(cfg, tape, {}, [], now + timedelta(days=1), tmp_path, desk=desk)
    assert explore.send_orders(cfg, desk, {}, fresh, {"GOLD": explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES"))}, now + timedelta(days=1)) == 1
    assert desk["tally"] == {"jour": "2026-12-11", "ordres": 1, "resultat_eur": 0.0} and broker.orders[-1]["direction"] == "BUY"


def test_explore_orders_stop_at_each_cap_and_go_first_to_the_ideas_with_a_proven_record(tmp_path):
    import random

    scores = {"elan-5|INDICES": {"groupes": 40, "t": 3.0}, "elan-5|SHARES": {"groupes": 40, "t": 2.0}, "elan-5|COMMODITIES": {"groupes": 40, "t": 1.0},
              "bon|CURRENCIES": {"groupes": 5, "t": 1.0}, "mauvais|CURRENCIES": {"groupes": 5, "t": -1.0}, "neuf|CURRENCIES": {"groupes": 4, "t": 9.0},
              "tiede|CRYPTOCURRENCIES": {"groupes": 5, "t": 0.5}, "neuf|CRYPTOCURRENCIES": {"groupes": 4, "t": 9.0}}
    explore, cfg, broker, desk = explore_desk(tmp_path, scores, max_positions=2, max_per_class=1, orders_per_cycle=10)
    quotes = {}

    def noted(epic, kind="INDICES", idea="elan-5", spread=0.02):
        quotes[epic], broker.price[epic] = explore.quote(market_row(epic, 100.0, spread, kind=kind)), 100.0
        return explore.open_trade({"idea": idea, "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30}, quotes[epic], EXPLORE_START)

    def sent(fresh):
        """Les trades de cette lecture partis en ordres réels, sur un compte vide."""
        broker.held.clear()
        count = explore.send_orders(cfg, desk, {(t["idee"], t["marche"]): t for t in fresh}, fresh, quotes, EXPLORE_START)
        real = sorted((t["idee"], t["marche"]) for t in fresh if t["reel"])
        assert count == len(real)
        return real

    # Une position par classe d'actifs et deux en tout : les deux classes au meilleur bilan, pas la troisième.
    real = sent([noted("A1"), noted("A2"), noted("B1", "SHARES"), noted("C1", "COMMODITIES")])
    assert len(real) == 2 and real[0][1] in ("A1", "A2") and real[1] == ("elan-5", "B1")
    # Le dernier ordre permis ce jour-là part, pas le suivant.
    desk["tally"]["ordres"] = cfg["max_orders_per_day"] - 1
    assert len(sent([noted("A1"), noted("B1", "SHARES")])) == 1 and desk["tally"]["ordres"] == cfg["max_orders_per_day"]
    assert sent([noted("A1")]) == []
    desk["tally"]["ordres"], cfg["max_positions"], cfg["max_per_class"] = 0, 5, 5
    # À 0,50 % d'écart l'ordre part encore. Au-dessus, le trade reste noté sur le papier.
    assert sent([noted("A1", spread=0.5), noted("A2", spread=0.51)]) == [("elan-5", "A1")]
    # Courtier illisible pour un marché : pas d'ordre sur celui-là, rien ne casse, et l'ordre déjà passé reste.
    read = broker.market
    broker.market = lambda epic: 1 / 0 if epic == "EURX" else read(epic)
    assert sent([noted("EURX", "CURRENCIES", "bon"), noted("A1")]) == [("elan-5", "A1")]
    # Plusieurs idées sur un marché : l'ordre va au meilleur bilan prouvé (cinq groupes au moins), quel que soit le tirage qui départage les autres.
    for seed in range(5):
        desk["rng"] = random.Random(seed)
        assert sent([noted("GBPUSD", "CURRENCIES", idea) for idea in ("neuf", "mauvais", "bon")]) == [("bon", "GBPUSD")]
        assert sent([noted("BTCUSD", "CRYPTOCURRENCIES", idea) for idea in ("neuf", "tiede")]) == [("tiede", "BTCUSD")]


def test_explore_never_orders_on_the_account_of_the_rule_bots(tmp_path, monkeypatch, capsys):
    from fast import capital, explore

    cfg = explore_config(orders=True, account="cpt-explorateur", shared_account=False)
    assert explore.open_desk(ExploreDesk("cpt-explorateur"), cfg, tmp_path)["skip"] == set()   # son propre compte : aucun marché réservé
    assert explore.open_desk(ExploreDesk("cpt-autre"), cfg, tmp_path) is None          # la session n'est pas sur le compte de l'explorateur
    assert explore.open_desk(ExploreDesk("cpt-explorateur"), {**cfg, "orders": False}, tmp_path) is None
    # Ordres coupés avec une position réelle encore ouverte : de quoi la fermer, rien de plus. Une position inconnue est signalée.
    left = ExploreDesk("cpt-explorateur")
    left.held = {"d1": {"direction": "BUY", "size": 1, "level": 100.0, "epic": "US100"}, "d9": {"direction": "BUY", "size": 1, "level": 5.0, "epic": "GOLD"}}
    closing = explore.open_desk(left, {**cfg, "orders": False}, tmp_path, {("elan-5", "US100"): {"reel": True, "deal": "d1"}})
    assert closing["closing_only"] and "1 positions ouvertes sur le compte ne viennent pas du journal de l'explorateur" in capsys.readouterr().out
    blind = ExploreDesk("cpt-explorateur")
    blind.positions = lambda: 1 / 0   # compte illisible au départ : le passage commence quand même
    assert explore.open_desk(blind, cfg, tmp_path) is not None and "positions du compte illisibles : ZeroDivisionError" in capsys.readouterr().out
    (tmp_path / "compte.yaml").write_text("account: cpt-explorateur\n", encoding="utf-8")
    monkeypatch.setattr(capital, "ACCOUNT_FILE", tmp_path / "compte.yaml")
    assert explore.open_desk(ExploreDesk("cpt-explorateur"), cfg, tmp_path) is None    # même compte que les bots à règles, partage non déclaré
    assert explore.selftest(ExploreDesk("cpt-explorateur"), cfg, ["US100"]) == 1
    assert "Essai refusé" in capsys.readouterr().out


def test_explore_shares_the_account_of_the_rule_bots_without_touching_their_markets(tmp_path, capsys):
    """Chez IG, un seul compte démo CFD : l'explorateur y passe ses ordres hors des marchés des bots à règles, leur laisse
    les deux minutes qui suivent chaque demi-heure, et n'ouvre rien quand les fonds passent sous la réserve."""
    from fast import demo, explore

    cfg = explore_config(orders=True, account=None, shared_account=True, orders_skip=["US500"], paper_classes=["WEEKEND"], reserve_eur=3000, orders_until=None)
    broker = ExploreDesk("cpt-des-regles")
    desk = explore.open_desk(broker, cfg, tmp_path)
    assert desk["skip"] == demo.engine_epics() | {"US500"} >= {"DE40", "US100", "GOLD", "USDJPY"} and not desk["closing_only"]
    broker.price = {"EURGBP": 100.0, "GOLD": 100.0, "US500": 100.0, "WE_GOLD": 100.0}
    kinds = {"EURGBP": "CURRENCIES", "GOLD": "COMMODITIES", "US500": "INDICES", "WE_GOLD": "WEEKEND"}
    quotes = {name: explore.quote(market_row(name, 100.0, 0.02, kind=kind)) for name, kind in kinds.items()}
    fresh = lambda now: [explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5, "move": 0.05, "hold": 30}, quotes[name], now) for name in kinds]
    cfg["orders_per_cycle"] = 9
    assert [m for m in range(60) if explore.rule_minute(EXPLORE_START + timedelta(minutes=m))] == [0, 1, 29, 30, 31, 59]
    for minute, sent in ((0, []), (29, []), (31, []), (59, []), (2, ["EURGBP"])):   # la minute d'avant et les deux d'après chaque demi-heure : au bot à règles
        broker.orders.clear(), broker.held.clear()
        now = EXPLORE_START + timedelta(minutes=minute)
        assert explore.send_orders(cfg, desk, {}, fresh(now), quotes, now) == len(sent) and [o["epic"] for o in broker.orders] == sent, minute
    cfg["orders_until"] = "2026-12-10 10:02"                         # heure de Paris : à partir de là, plus d'ordre ouvert
    assert explore.send_orders(cfg, desk, {}, fresh(now), quotes, now) == 0 and len(broker.orders) == 1
    cfg["orders_until"] = datetime(2026, 12, 10, 10, 2)                # une date écrite sans guillemets dans le fichier arrive ainsi
    assert explore.send_orders(cfg, desk, {}, fresh(now), quotes, now) == 0
    cfg["orders_until"] = None
    # Une sortie due pendant les minutes du bot à règles attend : une fermeture coûte six lectures du compte ou plus.
    tape, book = explore.Tape([5]), {}
    trade = fresh(now)[0]
    assert explore.place(broker, cfg, trade, quotes["EURGBP"], now, {}) == "" and len(broker.held) == 2
    book[("elan-5", "EURGBP")] = trade
    rows = [market_row("EURGBP", 100.0, 0.02, kind="CURRENCIES")]
    assert explore.cycle(cfg, tape, book, rows, EXPLORE_START + timedelta(minutes=59), tmp_path, desk=desk)["sorties"] == 0 and len(broker.held) == 2
    assert explore.cycle(cfg, tape, book, rows, EXPLORE_START + timedelta(minutes=62), tmp_path, desk=desk)["sorties"] == 1 and len(broker.held) == 1
    # L'explorateur ne ferme que sa position, reconnue à son numéro : celle du bot à règles reste sur le compte.
    broker.held["regle"] = {"direction": "BUY", "size": 1, "level": 100.0, "epic": "GOLD"}
    mine = next(deal for deal in broker.held if deal != "regle")
    assert explore.settle(broker, {"deal": mine, "marche": "EURGBP"}) and list(broker.held) == ["regle"]
    capsys.readouterr()
    # Fonds passés sous la réserve pendant le relais (le bot à règles a pris sa marge) : relus avant chaque ordre, plus rien n'est ouvert.
    broker.available, broker.orders = 2999.0, []
    assert explore.send_orders(cfg, desk, {}, fresh(now), quotes, now) == 0 and not broker.orders and desk["closing_only"]
    assert explore.open_desk(broker, cfg, tmp_path)["closing_only"] and "2999" not in capsys.readouterr().out   # le solde n'est jamais affiché
    broker.funds = lambda: None
    assert explore.open_desk(broker, cfg, tmp_path)["closing_only"]
    broker.funds = lambda: 10000.0
    # Ordre refusé par le courtier : c'est l'essai de la minute (pas de second marché tenté), et ce marché attend une demi-heure.
    quotes["EURCHF"], broker.price["EURCHF"] = explore.quote(market_row("EURCHF", 100.0, 0.02, kind="CURRENCIES")), 100.0
    two = lambda at: [explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.4, "hold": 30}, quotes[m], at) for m in ("EURGBP", "EURCHF")]
    desk["closing_only"], desk["rng"], broker.held, broker.calls = False, type("Fixe", (), {"random": lambda self: 0.0})(), {}, 0
    def refusing(epic, *args, **kwargs):
        broker.calls += 1
        return {"dealStatus": "REJECTED", "rejectReason": "MARKET_OFFLINE"}
    accepting, broker.open_position = broker.open_position, refusing
    assert explore.send_orders(cfg, desk, {}, two(now), quotes, now) == 0 and broker.calls == 1 and "MARKET_OFFLINE" in capsys.readouterr().out
    broker.open_position = accepting
    later = now + timedelta(minutes=5)
    assert explore.send_orders(cfg, desk, {}, two(later), quotes, later) == 1 and broker.orders[-1]["epic"] == "EURCHF"
    broker.held = {}
    later = now + timedelta(minutes=35)
    assert explore.send_orders(cfg, desk, {}, two(later)[:1], quotes, later) == 1 and broker.orders[-1]["epic"] == "EURGBP"
    broker.held = {}
    # Position que ni le journal ni les bots à règles ne suivent (réponse d'un ordre perdue) : nommée au départ du relais.
    broker.held = {"regle": {"direction": "BUY", "size": 1, "level": 100.0, "epic": "GOLD"}, "perdue": {"direction": "BUY", "size": 1, "level": 100.0, "epic": "EURCHF"}}
    capsys.readouterr()
    explore.open_desk(broker, cfg, tmp_path)
    out = capsys.readouterr().out
    assert "2 positions ouvertes" in out and "À fermer à la main, personne ne les suit : EURCHF" in out
    broker.held = {}
    # Protections : elles jugent le compte entier, elles restent aux bots à règles sur un compte partagé.
    assert explore.open_desk(broker, cfg, tmp_path)["guard"] is None
    # Partage retiré alors qu'une position réelle est encore ouverte : de quoi la fermer, rien de plus.
    left = explore.open_desk(broker, {**cfg, "shared_account": False}, tmp_path, {("elan-5", "EURGBP"): {"reel": True, "deal": "d1"}})
    assert left["closing_only"] and left["skip"] == set() and explore.open_desk(broker, {**cfg, "shared_account": False}, tmp_path) is None
    # L'essai d'ordres suit les mêmes règles : ni marché d'un bot à règles, ni classe gardée sur le papier, ni après la fin des ordres.
    broker.all_markets = lambda: [market_row("GOLD", 100.0, 0.02, kind="COMMODITIES"), market_row("WE_GOLD", 100.0, 0.02, kind="WEEKEND")]
    broker.orders = []
    capsys.readouterr()
    assert explore.selftest(broker, cfg, ["GOLD", "WE_GOLD"], pause=lambda s: None) == 0
    out = capsys.readouterr().out
    assert "GOLD : marché d'un bot à règles, pas d'essai" in out and "WE_GOLD : classe gardée sur le papier" in out and not broker.orders
    assert explore.selftest(broker, cfg | {"orders_until": "2026-12-10 10:02"}, ["WE_GOLD"], pause=lambda s: None) == 1


def test_explore_selftest_opens_and_closes_without_touching_the_journal(tmp_path, capsys, monkeypatch):
    from fast import explore

    monkeypatch.setattr(explore, "closed_within", lambda kind, now, minutes: False)   # l'essai lit l'heure qu'il est : pas un week-end ici
    cfg = explore_config(orders=False, account="cpt-explorateur", shared_account=False)
    broker = ExploreDesk()
    broker.price = {"US100": 100.0, "NOSTOP": 50.0}
    broker.all_markets = lambda: [market_row("US100", 100.0, 0.02), market_row("NOSTOP", 50.0, kind="SHARES"), market_row("AAPL", 10.0, kind="SHARES", status="CLOSED"),
                                  market_row("EURX", 1.0, kind="CURRENCIES")]
    read = broker.market
    broker.market = lambda epic: 1 / 0 if epic == "EURX" else read(epic)   # règles d'un marché illisibles : l'essai passe aux suivants
    assert explore.selftest(broker, cfg, ["EURX", "US100", "NOSTOP", "AAPL", "ABSENT"], pause=lambda s: None) == 0
    out = capsys.readouterr().out
    assert "EURX : pas d'ordre, ZeroDivisionError" in out and (broker.orders[0]["direction"], broker.orders[0]["stop_distance"]) == ("BUY", pytest.approx(3.0))
    assert "US100 : achat de" in out and "US100 : fermeture {'level'" in out and "NOSTOP : pas d'ordre, pas de stop garanti" in out
    assert "AAPL : marché fermé" in out and "ABSENT : marché fermé ou sans cotation" in out
    assert not broker.held and len(broker.orders) == 1

    class Sticky(ExploreDesk):
        def close_position(self, deal_id):
            return {"dealStatus": "REJECTED", "rejectReason": "marché fermé"}

    sticky, pauses = Sticky(), []
    sticky.price, sticky.all_markets = {"US100": 100.0}, lambda: [market_row("US100", 100.0, 0.02)]
    assert explore.selftest(sticky, cfg, ["US100"], pause=pauses.append) == 1 and pauses == [2, 2, 2]   # trois demandes, puis l'essai est compté raté
    assert "US100 : fermeture RATÉE, position encore ouverte" in capsys.readouterr().out and len(sticky.held) == 1


def test_explore_journal_started_with_fewer_columns_is_kept(tmp_path):
    from fast import explore

    path = tmp_path / "trades-2026-12-10.csv"
    path.write_text("ouverture_utc,fermeture_utc,marche,classe,idee,sens,force,mouvement_pct,ecart_pct,entree,sortie,brut_pct,resultat_pct,reel,note\n"
                    "2026-12-10 11:30:00,2026-12-10 12:00:00,EURUSD,CURRENCIES,elan-5,achat,5.1,0.08,0.01,1.08,1.081,0.09,0.08,0,\n", encoding="utf-8")
    trade = explore.open_trade({"idea": "elan-5", "direction": -1, "strength": 5.0, "move": -0.004, "hold": 30},
                               explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES")), EXPLORE_START)
    explore.close_trade(trade, explore.quote(market_row("GOLD", 99.0, kind="COMMODITIES")), EXPLORE_START + timedelta(minutes=30), tmp_path)
    trades = explore.load_trades(tmp_path)
    assert list(trades["marche"]) == ["EURUSD", "GOLD"] and list(trades.columns) == explore.TRADE_FIELDS
    assert trades["resultat_pct"].iloc[0] == 0.08 and trades["resultat_pct"].iloc[1] > 0.9


def replay_markets():
    """Trois jours de cours à la minute : un indice calme qui saute le deuxième jour, une action qui rouvre 4 % plus haut."""
    from fast import lab

    index_rows, share_rows = [], []
    for d, day in enumerate(pd.date_range("2026-12-08", periods=3, freq="D", tz="UTC")):
        for i in range(6 * 60, 22 * 60):
            stamp = day + pd.Timedelta(minutes=i)
            mid = 100.0 * (1 + 0.0001 * (i % 2))
            if d == 1 and i >= 10 * 60:
                mid += 0.5            # saut à 10 h UTC le deuxième jour, puis plus rien
            index_rows.append((stamp, mid, 0.02))
            if 14 * 60 + 30 <= i < 21 * 60:
                share_rows.append((stamp, (50.0 if d == 0 else 52.0) * (1 + 0.0001 * (i % 2)), 0.05))
    frame = lambda rows: pd.DataFrame(rows, columns=["ts", "close", "spread"]).set_index("ts")
    return {"US100": lab.market(frame(index_rows), "INDICES"), "AAPL": lab.market(frame(share_rows), "SHARES")}


def test_replay_runs_the_explorer_minute_by_minute_on_history(tmp_path):
    from fast import explore, replay

    cfg = explore.load_config()
    markets = replay_markets()
    assert markets["US100"]["minute"][1] - markets["US100"]["minute"][0] == 1
    trades = replay.run(markets, cfg, progress=lambda *_: None)
    jump = trades[(trades["marche"] == "US100") & (trades["idee"] == "elan-5")]
    assert len(jump) == 1 and jump["sens"].iloc[0] == "achat" and jump["ouverture_utc"].iloc[0] == pd.Timestamp("2026-12-09 10:00", tz="UTC")
    assert jump["resultat_pct"].iloc[0] == pytest.approx(-0.02, abs=0.011)   # le saut ne continue pas : l'écart est perdu
    # L'action rouvre 4 % au-dessus de sa clôture de la veille, le deuxième jour seulement.
    gaps = trades[trades["idee"].isin(["ecart-suivi", "ecart-retour"])]
    assert set(gaps["marche"]) == {"AAPL"} and sorted(gaps["sens"]) == ["achat", "vente"]
    assert (gaps["ouverture_utc"] == pd.Timestamp("2026-12-09 14:30", tz="UTC")).all() and (gaps["mouvement_pct"].round(1) == 4.0).all()
    # Tout est sorti le soir, rien ne passe la nuit.
    assert (pd.to_datetime(trades["fermeture_utc"], utc=True).dt.tz_convert("Europe/Paris").dt.time <= clock_time(22, 10)).all()
    assert (trades["reel"] == 0).all()

    table = replay.halves(trades, cfg)
    assert {"net_debut_pct", "net_fin_pct", "t", "verdict"} <= set(table.columns) and len(table) >= 3
    text = replay.to_markdown(trades, table, markets, cfg)
    assert "2 marchés (AAPL, US100)" in text and "| elan-5, indices | 1 |" in text and "deux moitiés" in text
    assert "Aucun trade" in replay.to_markdown(trades.iloc[0:0], table.iloc[0:0], markets, cfg)
    assert replay.run({}, cfg).empty


def test_replay_picks_contexts_on_the_first_half_and_checks_them_on_the_second():
    from fast import explore, replay

    cfg = replay.config()
    assert cfg["max_spread_pct"] == 0.5 and replay.config(dear=True)["max_spread_pct"] == float("inf")   # marchés chers : pas de plafond
    rows = []
    for k in range(84):   # 84 quarts d'heure sur deux jours : 42 par moitié de période
        opened = pd.Timestamp("2026-12-08 08:00" if k < 42 else "2026-12-09 08:00", tz="UTC") + pd.Timedelta(minutes=15 * (k % 42))
        wobble = 0.03 * (k % 3 - 1)
        base = {"ouverture_utc": opened, "marche": "US100", "classe": "INDICES", "ecart_pct": 0.02, "reel": 0, "sens": "achat", "brut_pct": 0.0}
        # elan-5 gagne contre le jour sur les deux moitiés ; elan-15 ne gagne dans le sens du jour que sur la première.
        rows.append(base | {"idee": "elan-5", "jour_pct": -1.0, "resultat_pct": 0.10 + wobble})
        rows.append(base | {"idee": "elan-15", "jour_pct": 1.0, "resultat_pct": (0.10 if k < 42 else -0.10) + wobble})
    trades = pd.DataFrame(rows)
    lessons = replay.lesson_table(trades, cfg)
    cells = {(r["idee"], r["question"], r["contexte"]): r for r in lessons.to_dict("records")}
    kept, lost = cells[("elan-5", "jour", "contre le jour")], cells[("elan-15", "jour", "dans le sens du jour")]
    assert (kept["verdict_debut"], kept["verdict_fin"]) == ("à confirmer", "à confirmer") and kept["net_fin_pct"] == pytest.approx(0.10)
    assert (lost["verdict_debut"], lost["verdict_fin"]) == ("à confirmer", "à couper") and lost["net_pct"] == pytest.approx(0.0)
    assert lost["cout"] == "courant" and list(lessons.columns[:4]) == explore.LESSON_KEY
    lines = "\n".join(replay.lesson_lines(trades, lessons, cfg))
    # Chaque idée gagne aussi dans sa tranche d'écart ; ses moments de la journée n'ont pas 30 essais par moitié, ils ne sont pas jugés.
    assert "## Erreurs : ce que les trades perdants ont en commun" in lines and "| 0,05 % au plus | 168 | 42 (25 %) | 42 | 0 (0 % des perdants) |" in lines
    assert "Sur 4 cases jugées, 4 sont choisies, pour environ 0,1 attendues par hasard. 2 gagnent encore nettement" in lines
    assert "| elan-5 | sens du jour : contre le jour | 84 | 0,020 % | +0,100 % |" in lines and lines.count("| tient |") == 2 and lines.count("| ne tient pas |") == 2
    assert "## Erreurs" in replay.to_markdown(trades.assign(fermeture_utc=trades["ouverture_utc"]), replay.halves(trades, cfg), {"US100": {}}, cfg, lessons)
    assert replay.lesson_lines(trades, lessons.iloc[0:0], cfg) == [] and replay.lesson_table(trades.iloc[0:0], cfg).empty


def test_replay_fetch_keeps_minute_closes_and_asset_classes(tmp_path, capsys):
    from fast import replay
    from fast.capital import CapitalError

    class History:
        def market(self, epic):
            if epic == "ABSENT":
                raise CapitalError("GET /api/v1/markets/ABSENT : HTTP 404")
            return {"instrument": {"type": "INDICES"}}

        def candles(self, epic, resolution, start, end, old):
            assert resolution == "MINUTE" and end - start > pd.Timedelta(days=55) and old == end - pd.Timedelta(days=2)
            index = pd.date_range(end - pd.Timedelta(minutes=5), periods=5, freq="min")
            return pd.DataFrame({"open": 1.0, "high": 1.0, "low": 1.0, "close": [100.0, 100.1, 100.2, 100.1, 100.0], "volume": 0.0, "spread": 0.02}, index=index)

    replay.fetch(History(), tmp_path, pd.Timestamp("2026-12-10 12:00", tz="UTC"), 2, ["US100", "ABSENT"])
    markets = replay.load(tmp_path)
    assert list(markets) == ["US100"] and markets["US100"]["kind"] == "INDICES" and list(markets["US100"]["mid"]) == [100.0, 100.1, 100.2, 100.1, 100.0]
    assert "ABSENT : GET" in capsys.readouterr().out
    # Un deuxième passage le même jour ne retélécharge pas ce qui est déjà là.
    replay.fetch(None, tmp_path, pd.Timestamp("2026-12-10 13:00", tz="UTC"), 2, ["US100"])
    assert "US100 : déjà là" in capsys.readouterr().out


def test_replay_fetch_tops_up_a_file_shares_the_work_and_stops_on_budget(tmp_path, capsys):
    from fast import replay

    class History:
        def __init__(self):
            self.asked = []

        def market(self, epic):
            return {"instrument": {"type": "SHARES"}}

        def candles(self, epic, resolution, start, end, old):
            self.asked.append((epic, start))
            index = pd.date_range(end - pd.Timedelta(minutes=3), periods=3, freq="min")
            return pd.DataFrame({"open": 1.0, "high": 2.0, "low": 0.5, "close": [10.0, 10.1, 10.2], "volume": 7.0, "spread": 0.02}, index=index)

    first, second = History(), History()
    day = pd.Timestamp("2026-12-10 12:00", tz="UTC")
    replay.fetch([first, second], tmp_path, day, 2, ["AAA", "BBB", "CCC", "DDD"], stagger=0)
    assert sorted(epic for epic, _ in first.asked + second.asked) == ["AAA", "BBB", "CCC", "DDD"]   # chaque marché une seule fois
    kept = pd.read_csv(tmp_path / "AAA.csv.gz", index_col=0, parse_dates=True)
    assert list(kept.columns) == replay.KEPT and kept["volume"].iloc[0] == 7.0 and len(kept) == 3
    # Trois jours plus tard : seule la fin manquante est demandée, et elle s'ajoute à ce qui était là.
    later, third = day + pd.Timedelta(days=3), History()
    replay.fetch(third, tmp_path, later, 2, ["AAA"])
    assert third.asked == [("AAA", kept.index[-1])]
    assert len(pd.read_csv(tmp_path / "AAA.csv.gz", index_col=0)) == 6 and len(replay.load(tmp_path)["AAA"]["mid"]) == 6
    # Un fichier d'avant (clôture et écart seulement) est repris en entier.
    kept[["close", "spread"]].to_csv(tmp_path / "BBB.csv.gz", compression="gzip")
    replay.fetch(third, tmp_path, later, 2, ["BBB"])
    assert third.asked[-1] == ("BBB", (later - pd.DateOffset(months=2)).floor("D"))
    # Temps imparti écoulé : rien n'est commencé, et le journal dit ce qui reste.
    capsys.readouterr()
    replay.fetch(third, tmp_path, later + pd.Timedelta(days=9), 2, ["AAA", "EEE"], budget_minutes=-1)
    assert len(third.asked) == 2 and "2 marchés restent à télécharger (AAA, EEE)" in capsys.readouterr().out


def test_explore_ranks_the_day_leaders_of_each_class_once_per_hour(tmp_path):
    from fast import explore

    ideas = [{"name": "meneurs", "kind": "rank", "every": 60, "top": 2, "min_pct": 1.0, "side": "follow", "hold": 60},
             {"name": "rattrapage", "kind": "rank", "every": 60, "top": 2, "min_pct": 1.0, "side": "fade", "hold": 60}]
    cfg = explore_config(ideas=ideas, per_cycle=10, max_spread_pct=0.5)
    changes = {"A": 5.0, "B": 3.0, "C": 1.5, "D": 0.4, "E": -2.0, "F": -0.5}
    rows = [market_row(name, 100.0, kind="SHARES", change=change) for name, change in changes.items()]
    rows += [market_row("GOLD", 100.0, kind="COMMODITIES", change=2.0), market_row("WIDE", 100.0, 0.6, kind="SHARES", change=9.0),
             market_row("SHUT", 100.0, kind="SHARES", status="CLOSED", change=8.0)]
    tape, book = explore.Tape([5]), {}
    at = lambda hour, minute: EXPLORE_START.replace(hour=hour, minute=minute)
    explore.cycle(cfg, tape, book, rows, at(10, 20), tmp_path)
    explore.cycle(cfg, tape, book, rows, at(10, 59), tmp_path)
    assert not book   # le premier relevé d'un passage ne compte pas, et rien ne part en cours d'heure
    explore.cycle(cfg, tape, book, rows, at(11, 0), tmp_path)
    taken = {(idea, epic): trade["direction"] for (idea, epic), trade in book.items()}
    # Actions : les deux plus fortes hausses (A, B) et la seule baisse d'au moins 1 % (E). Un marché fermé ou trop
    # cher à trader n'entre pas au classement. Chaque classe a le sien : l'or est seul dans les matières premières.
    assert taken == {("meneurs", "A"): 1, ("meneurs", "B"): 1, ("meneurs", "E"): -1, ("meneurs", "GOLD"): 1,
                     ("rattrapage", "A"): -1, ("rattrapage", "B"): -1, ("rattrapage", "E"): 1, ("rattrapage", "GOLD"): -1}
    explore.cycle(cfg, tape, book, rows, at(11, 1), tmp_path)
    assert len(book) == 8   # une fois par heure


def test_explore_without_a_spread_cap_trades_dear_markets_and_judges_them_apart(tmp_path):
    from fast import explore, replay

    move = {"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}
    cfg = explore_config(per_cycle=1, ideas=[move])
    assert explore.tier(0.5, cfg) == "courant" and explore.tier(0.51, cfg) == "cher"
    tape = explore.Tape([5], warmup=30)
    spreads = {"CHEAP1": 0.01, "CHEAP2": 0.01, "DEAR1": 2.0, "DEAR2": 2.0, "DEAR3": 2.0}
    for i in range(45):
        for name, spread in spreads.items():
            tape.add(explore.quote(market_row(name, 100.0 * (1 + 0.0001 * (i % 2)), spread, kind="SHARES")), EXPLORE_START + timedelta(minutes=i))
    # Les marchés chers bougent de 8 %, 9 % et 4 % : le dernier ne vaut pas trois fois son écart de 2 %.
    jumps = {"CHEAP1": 100.3, "CHEAP2": 100.6, "DEAR1": 108.0, "DEAR2": 109.0, "DEAR3": 104.0}
    rows = [market_row(name, jumps[name], spreads[name], kind="SHARES") for name in spreads]
    book, now = {}, EXPLORE_START + timedelta(minutes=45)
    capped, capped_book = explore_config(per_cycle=1, ideas=[move], max_spread_pct=0.5), {}
    explore.cycle(capped, explore.Tape([5]), capped_book, rows, now, tmp_path / "plafond")
    explore.cycle(cfg, tape, book, rows, now, tmp_path)
    # Un signal par idée, classe et tranche de coût : le marché courant retenu est le même qu'avec le plafond,
    # le marché cher le plus fort s'ajoute sans prendre sa place.
    assert sorted(epic for _, epic in book) == ["CHEAP2", "DEAR2"]
    assert book[("elan-5", "DEAR2")]["ecart_pct"] == pytest.approx(2.0, abs=0.01)
    still = [market_row(name, jumps[name], spreads[name], kind="SHARES") for name in spreads]
    explore.cycle(cfg, tape, book, still, now + timedelta(minutes=31), tmp_path)
    trades = explore.load_trades(tmp_path)
    dear = trades[trades["marche"] == "DEAR2"].iloc[0]
    assert dear["resultat_pct"] == pytest.approx(-2.0, abs=0.05) and dear["brut_pct"] == pytest.approx(0.0, abs=1e-6)   # l'écart est payé

    # Revue : un bilan par tranche. Une idée coupée sur les marchés chers reste entière sur les marchés courants.
    rows = []
    for k in range(40):
        opened = pd.Timestamp("2026-12-10 09:00", tz="UTC") + pd.Timedelta(minutes=15 * k)
        rows.append({"ouverture_utc": opened, "marche": "CHEAP1", "classe": "SHARES", "idee": "elan-5",
                     "resultat_pct": 0.02 + (0.1 if k % 2 else -0.1), "brut_pct": 0.03, "ecart_pct": 0.01, "reel": 0})
        rows.append({"ouverture_utc": opened, "marche": "DEAR1", "classe": "SHARES", "idee": "elan-5",
                     "resultat_pct": -2.0 + 0.1 * (k % 3), "brut_pct": 0.0, "ecart_pct": 2.0, "reel": 0})
    journal = pd.DataFrame(rows)
    result = explore.review(journal, cfg)
    cells = {(r["cout"], r["idee"], r["classe"]): r["verdict"] for r in result["cells"]}
    assert cells == {("courant", "elan-5", "SHARES"): "rien de net", ("cher", "elan-5", "SHARES"): "à couper"}
    assert [r["cout"] for r in result["ideas"]] == ["courant", "cher"] and result["ideas"][0]["trades"] == 40
    text = explore.to_markdown(result, journal, cfg)
    assert "## Par idée\n" in text and "## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs" in text and "Deux bilans séparés" in text
    table = replay.halves(journal, cfg)   # le rejeu aussi tient deux bilans, et ses moitiés portent sur les mêmes trades que son net
    assert list(table["cout"]) == ["courant", "cher"] and list(table["trades"]) == [40, 40]
    assert table["net_pct"].tolist() == pytest.approx(((table["net_debut_pct"] + table["net_fin_pct"]) / 2).tolist())
    (tmp_path / "revue").mkdir()
    journal.assign(ouverture_utc=journal["ouverture_utc"].astype(str)).to_csv(tmp_path / "revue" / "trades-2026-12-10.csv", index=False)
    explore.write_review(cfg, tmp_path / "revue", tmp_path / "revue.md")
    scores = explore.load_scores(tmp_path / "revue")
    assert scores["elan-5|SHARES"]["verdict"] == "rien de net" and scores["elan-5|SHARES|cher"]["verdict"] == "à couper"

    # Ordres réels : la case coupée est celle des marchés chers, pas celle des marchés courants.
    explore, cfg, broker, desk = explore_desk(tmp_path / "ordres", scores, ideas=[move], orders_per_cycle=1, orders_max_spread_pct=float("inf"))
    broker.price = {"CHEAP2": 100.6, "DEAR2": 109.0}
    quotes = {name: explore.quote(market_row(name, broker.price[name], spreads[name], kind="SHARES")) for name in broker.price}
    signal = lambda name: {"idea": "elan-5", "direction": 1, "strength": 5, "move": 0.05, "hold": 30}
    fresh = [explore.open_trade(signal(name), quotes[name], now) for name in ("DEAR2", "CHEAP2")]
    assert explore.send_orders(cfg, desk, {}, fresh, quotes, now) == 1 and [o["epic"] for o in broker.orders] == ["CHEAP2"]

    # Plafond d'écart des ordres réels (choix de Ben du 12 décembre 2026) : sans verdict sur sa case, un marché cher partait
    # en ordre réel ; avec le plafond de 0,5 %, il reste noté sur le papier et le marché courant part seul.
    for cap, expected in ((float("inf"), ["DEAR2", "CHEAP2"]), (0.5, ["CHEAP2"])):
        explore, cfg, broker, desk = explore_desk(tmp_path / f"plafond-{cap}", {}, ideas=[move], orders_per_cycle=3, orders_max_spread_pct=cap)
        broker.price = {"CHEAP2": 100.6, "DEAR2": 109.0}
        fresh = [explore.open_trade(signal(name), quotes[name], now) for name in ("DEAR2", "CHEAP2")]
        assert fresh[0]["ecart_pct"] > 0.5 >= fresh[1]["ecart_pct"]
        explore.send_orders(cfg, desk, {}, fresh, quotes, now)
        assert sorted(o["epic"] for o in broker.orders) == sorted(expected), cap
        assert [t["marche"] for t in fresh if t.get("reel")] == [name for name in ("DEAR2", "CHEAP2") if name in expected]
    assert explore.load_config()["orders_max_spread_pct"] == 0.5

    # Cotation figée (achat = vente) : rien ne dit à quel prix l'ordre serait servi, le trade reste sur le papier.
    explore, cfg, broker, desk = explore_desk(tmp_path / "fige", {}, ideas=[move], per_cycle=1)
    assert explore.quote(market_row("CHEAP2", 100.6, 0.0, kind="SHARES")) is None   # la lecture l'écarte déjà ; l'ordre a sa propre garde
    frozen = {**explore.quote(market_row("CHEAP2", 100.6, kind="SHARES")), "bid": 100.6, "offer": 100.6, "spread": 0.0}
    fresh = [explore.open_trade(signal("CHEAP2"), frozen, now)]
    assert fresh[0]["ecart_pct"] == 0 and explore.send_orders(cfg, desk, {}, fresh, {"CHEAP2": frozen}, now) == 0 and not broker.orders

    # Le rejeu sur l'historique reste sur les marchés courants.
    assert replay.config()["max_spread_pct"] == 0.5 and "dépasse 0,5 %" in replay.to_markdown(
        journal.assign(fermeture_utc=journal["ouverture_utc"]), replay.halves(journal, replay.config()), {"CHEAP1": {}}, replay.config())


def test_explore_counts_a_vanished_position_at_its_guaranteed_stop(tmp_path):
    explore, cfg, broker, desk = explore_desk(tmp_path, ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}])
    tape, book = quiet_tape(explore), {}
    now = EXPLORE_START + timedelta(minutes=45)
    broker.price["US100"] = 100.5
    explore.cycle(cfg, tape, book, [market_row("US100", 100.5, 0.02) | {"tickSize": 0.1}], now, tmp_path, desk=desk)
    trade = book[("elan-5", "US100")]
    assert trade["reel"] and trade["stop_reel"] == pytest.approx(trade["prix_reel"] - broker.orders[0]["stop_distance"])
    broker.held.clear()   # le stop garanti a été touché : la position n'est plus sur le compte
    explore.cycle(cfg, tape, book, [market_row("US100", 96.0, 0.02)], now + timedelta(minutes=31), tmp_path, desk=desk)
    row = explore.load_trades(tmp_path).iloc[0]
    assert not book and "stop garanti" in row["note"] and row["prix_reel_sortie"] == pytest.approx(trade["stop_reel"])
    assert row["resultat_reel_pct"] == pytest.approx(-3.05, abs=0.1) and row["resultat_eur"] == pytest.approx(-6.1, abs=0.2)
    assert desk["tally"]["resultat_eur"] == pytest.approx(row["resultat_eur"])   # la perte entre dans le garde-fou du jour
    # Un trade ouvert avant ce réglage n'a pas son stop en mémoire : noté comme avant, sans résultat réel.
    assert explore.settle(broker, {"deal": "absent", "marche": "US100"}) == {"note": "position disparue : stop touché ou fermée à la main"}


def test_explore_checks_the_reserve_of_the_account_without_showing_the_balance(capsys):
    from fast import capital, explore

    cfg = explore_config(reserve_eur=3000)
    client = capital.CapitalClient("key", "id", "pw", account=None)
    answers = {"/api/v1/session": {"accountId": "222"},
               "/api/v1/accounts": {"accounts": [{"accountId": "111", "balance": {"available": 950.0}}, {"accountId": "222", "balance": {"available": 10873.42}}]}}
    client._get = lambda path, params=None: answers[path]
    assert client.funds() == 10873.42   # le compte de la session, pas le premier de la liste
    assert explore.room(client, cfg) and "au-dessus de la réserve de 3000 €" in capsys.readouterr().out
    answers["/api/v1/session"] = {"accountId": "111"}
    assert not explore.room(client, cfg)
    answers["/api/v1/accounts"]["accounts"][0]["balance"]["available"] = 3000.0   # juste la réserve : elle suffit
    assert explore.room(client, cfg)
    answers["/api/v1/accounts"] = {"accounts": [{"accountId": "111", "balance": {}}]}
    assert client.funds() is None and not explore.room(client, cfg)
    client._get = lambda path, params=None: (_ for _ in ()).throw(capital.CapitalError("HTTP 500"))
    assert not explore.room(client, cfg)
    out = capsys.readouterr().out
    assert "illisibles (CapitalError)" in out and "950" not in out and "10873" not in out


def idea_bars(moves, per_day=4):
    """Des journées de quatre bougies : la première ouvre à `move` % de la clôture de la veille."""
    rows, price = [], 100.0
    for k, move in enumerate(moves):
        day = pd.Timestamp("2025-01-01 09:30") + pd.Timedelta(days=k)
        price *= 1 + move / 100
        for j in range(per_day):
            rows.append({"t": day + pd.Timedelta(minutes=30 * j), "open": price, "high": price, "low": price, "close": price, "spread": 0.01})
    return pd.DataFrame(rows).set_index("t")


def test_ideas_keep_the_busy_days_only_and_size_on_past_volatility():
    from fast import ideas, rules

    moves = [0.1 if k % 2 else -0.1 for k in range(60)] + [0.1, 2.0, -0.1, -3.0, 0.1]
    bars = idea_bars(moves)
    base, busy = rules.first_to_last(bars), ideas.first_to_last_volatile(bars)
    days = pd.Series(bars.index.date, index=bars.index)
    traded = sorted(set(days[busy != 0]))
    big = [pd.Timestamp("2025-01-01").date() + pd.Timedelta(days=61), pd.Timestamp("2025-01-01").date() + pd.Timedelta(days=63)]
    assert all(day in traded for day in big)                      # les deux jours à 2 % et 3 % sont gardés
    assert (busy[busy != 0] == base[busy != 0]).all() and (busy != 0).sum() < (base != 0).sum()
    assert busy[days.isin(big).to_numpy()].abs().sum() == 2 and set(busy[days.isin(big).to_numpy()][busy != 0]) == {1.0, -1.0}

    calm = idea_bars([0.1 if k % 2 else -0.1 for k in range(60)] + [3.0 if k % 2 else -3.0 for k in range(30)])
    weights = ideas.volatility_weights(calm)
    assert weights.iloc[:20].eq(1.0).all()                        # pas encore de mesure : taille normale
    assert weights.iloc[59] == pytest.approx(1.0, abs=0.05) and weights.iloc[-1] < 0.3   # marché agité : taille réduite
    shaken = calm.copy()
    shaken.iloc[-4:, shaken.columns.get_loc("close")] *= 1.5     # le dernier jour ne change pas son propre poids
    assert ideas.volatility_weights(shaken).iloc[-1] == weights.iloc[-1]
    shaken = calm.copy()
    shaken.iloc[160:164, shaken.columns.get_loc("close")] *= 1.5     # un jour calme, au poids loin des bornes : même chose, seule la suite change
    assert ideas.volatility_weights(shaken).iloc[40] == weights.iloc[40] and ideas.volatility_weights(shaken).iloc[41] != weights.iloc[41]
    text = ideas.to_markdown({"momentum": [{"epic": "US500", "variante": "jours agités", "trades": 254, "win_rate": 0.46, "sel_year": -0.03,
                                            "sel_t": -1.7, "ctl_year": -0.031, "ctl_t": -1.6, "fall": -0.092}], "sizing": []})
    assert "| US500 | jours agités | 254 | 46 % | -3,0 % | -1,7 | -3,1 % | -1,6 | -9,2 % |" in text and "fast/RESULTATS-sorties.md" in text


# --- Audit d'un compte : seuls les marchés nommés sont montrés ---

class AuditClient:
    def __init__(self):
        self.closed = []
        self.open = [{"position": {"dealId": "00000000-0001-aaaaaaaa", "direction": "SELL", "size": 3.5, "level": 61.39, "stopLevel": 63.2,
                                   "createdDateUTC": "2026-12-10T20:56:10"}, "market": {"epic": "ON"}},
                     {"position": {"dealId": "00000000-0002-bbbbbbbb", "direction": "BUY", "size": 1, "level": 10.0}, "market": {"epic": "SECRET"}}]

    def positions(self):
        return [p for p in self.open if p["position"]["dealId"] not in self.closed]

    def activity(self, seconds):
        return [{"dateUTC": "2026-12-10T20:56:10", "epic": "ON", "type": "POSITION", "status": "ACCEPTED", "source": "USER", "dealId": "00000000-0001-aaaaaaaa",
                 "details": {"direction": "SELL", "size": 3.5, "level": 61.39, "actions": [{"actionType": "POSITION_OPENED", "affectedDealId": "00000000-0001-aaaaaaaa"}]}},
                {"dateUTC": "2026-12-10T10:00:00", "epic": "SECRET", "type": "POSITION", "status": "ACCEPTED", "details": {}}]

    def transactions(self, seconds):
        return [{"dateUtc": "2026-12-10T20:56:10", "instrumentName": "ON au comptant (1€)", "transactionType": "TRADE", "size": "-1.20", "currency": "EUR"},
                {"dateUtc": "2026-12-10T20:56:10", "instrumentName": "ON", "transactionType": "DEPOSIT", "size": "10000", "currency": "EUR"},
                {"dateUtc": "2026-12-10T10:00:00", "instrumentName": "SECRET", "transactionType": "TRADE", "size": "5", "currency": "EUR"}]

    def close_position(self, deal_id):
        self.closed.append(deal_id)
        return {"dealStatus": "ACCEPTED", "level": 61.0, "affectedDeals": [{"dealId": deal_id, "status": "FULLY_CLOSED"}]}


def test_audit_shows_only_the_named_markets():
    from fast import audit
    lines = []
    say = lambda *parts: lines.append(" ".join(str(p) for p in parts))
    counts = audit.report(AuditClient(), {"ON"}, 24, say)
    text = "\n".join(lines)
    assert counts == {"positions": 1, "ordres": 1, "resultats": 1}
    assert "autres marchés : 1" in text and "SECRET" not in text and "10000" not in text
    assert "aaaaaaaa" in text and "00000000-0001" not in text      # numéro d'ordre abrégé


def test_audit_closes_only_the_named_markets(monkeypatch):
    import sys
    from fast import audit
    client = AuditClient()
    assert audit.close(client, {"ON"}, lambda *parts: None) == 0
    assert client.closed == ["00000000-0001-aaaaaaaa"]
    # Lancé par le workflow : une fermeture qui échoue se voit au code de sortie.
    monkeypatch.setattr(sys, "argv", ["audit", "--account", "regles", "--epics", "ON", "--close"])
    for stuck in (False, True):
        account = AuditClient()
        account.active_account = lambda: "cpt-test"
        if stuck:
            account.close_position = lambda deal_id: (_ for _ in ()).throw(RuntimeError("HTTP 503"))
        monkeypatch.setattr(audit, "client_from_env", lambda account=None, found=account: found)
        assert audit.main() == int(stuck)


def test_audit_and_protections_read_the_shared_account_when_the_explorer_has_none(monkeypatch):
    import sys
    from types import SimpleNamespace
    from fast import audit, capital, guard

    monkeypatch.setattr(audit.explore, "load_config", lambda: {"account": None, "shared_account": True})
    assert audit.account_for("explorateur") == audit.account_for("regles") == capital.chosen_account()
    monkeypatch.setattr(audit.explore, "load_config", lambda: {"account": "cpt-a-lui"})
    assert audit.account_for("explorateur") == "cpt-a-lui" and audit.account_for("regles") == capital.chosen_account()
    # La lecture des protections (python -m fast.guard) : même compte, et la mémoire que le bot à règles tient chez IG.
    seen = {}
    monkeypatch.setattr(guard.yaml, "safe_load", lambda text: {"account": None})
    monkeypatch.setattr(guard, "load_config", lambda: {"mode": "observe"})
    monkeypatch.setattr(guard, "client_from_env", lambda account: seen.update(account=account) or SimpleNamespace(active_account=lambda: "cpt-test"))
    monkeypatch.setattr(guard, "Guard", lambda cfg, client, state_dir: seen.update(dossier=state_dir.name) or SimpleNamespace())
    monkeypatch.setattr(guard, "report", lambda watch, now: None)
    for name in ("explorateur", "regles"):
        monkeypatch.setattr(sys, "argv", ["guard", "--account", name])
        assert guard.main() == 0 and seen == {"account": capital.chosen_account(), "dossier": "ig"}


# --- Fermeture : seul le compte fait foi (confirmations fausses du 10 décembre 2026) ---

class ClosingServer:
    """Faux serveur : la confirmation d'une fermeture décrit toujours la position encore ouverte.
    gone_after : nombre de lectures du compte avant que la position le quitte (None : jamais, fermeture rejetée)."""

    def __init__(self, gone_after, history=True):
        self.gone_after, self.history, self.reads, self.deleted = gone_after, history, 0, False

    def post(self, url, headers, json, timeout):
        return Reply(200, headers={"CST": "cst", "X-SECURITY-TOKEN": "tok"})

    def request(self, method, url, headers=None, params=None, json=None, timeout=None):
        held = {"position": {"dealId": "d1", "direction": "SELL", "size": 0.077, "level": 25794.6, "createdDateUTC": "2026-12-10T12:30:08.484"},
                "market": {"epic": "DE40"}}
        if method == "DELETE":
            self.deleted = True
            return Reply(200, {"dealReference": "p_d1"})
        if "/confirms/" in url:
            return Reply(200, {"dealStatus": "ACCEPTED", "status": "OPEN", "level": 25794.6})
        if url.endswith("/positions"):
            if self.deleted:
                self.reads += 1
            gone = self.deleted and self.gone_after is not None and self.reads > self.gone_after
            return Reply(200, {"positions": [] if gone else [held]})
        if url.endswith("/history/activity"):
            rows = [{"dateUTC": "2026-12-10T12:30:08.484", "epic": "DE40", "type": "POSITION", "status": "ACCEPTED",
                     "details": {"direction": "SELL", "size": 0.077, "level": 25794.6}},
                    {"dateUTC": "2026-12-10T09:00:00.000", "epic": "DE40", "type": "POSITION", "status": "ACCEPTED",
                     "details": {"direction": "BUY", "size": 0.077, "level": 1.0}},          # fermeture d'une position plus ancienne
                    {"dateUTC": "2026-12-10T13:30:09.568", "epic": "DE40", "type": "WORKING_ORDER", "status": "EXECUTED",
                     "details": {"direction": "BUY", "size": 0.077, "level": 0}}]
            if self.history:
                rows.append({"dateUTC": "2026-12-10T13:30:09.568", "epic": "DE40", "type": "POSITION", "status": "ACCEPTED",
                             "details": {"direction": "BUY", "size": 0.077, "level": 25841.1}})
            return Reply(200, {"activities": rows})
        raise AssertionError(url)


def closing_client(server):
    from fast.capital import CapitalClient
    client = CapitalClient("key", "me", "pw", session=server, pause=0, account=None)
    client.settle_waits = (0, 0, 0)
    return client


def test_a_close_keeps_its_result_when_the_network_drops_on_the_order_history():
    class Cut(ClosingServer):
        cuts = 1

        def request(self, method, url, **more):
            if url.endswith("/history/activity") and self.cuts:
                self.cuts -= 1
                raise requests.exceptions.ConnectionError("coupure")
            return super().request(method, url, **more)

    confirm = closing_client(Cut(gone_after=0)).close_position("d1")            # une lecture coupée : l'historique est relu
    assert confirm["dealStatus"] == "ACCEPTED" and confirm["level"] == 25841.1 and confirm["source"] == "historique"
    Cut.cuts = 99                                                               # coupé jusqu'au bout : la confirmation, comme pour une erreur HTTP
    confirm = closing_client(Cut(gone_after=0)).close_position("d1")
    assert confirm["dealStatus"] == "ACCEPTED" and confirm["level"] == 25794.6 and confirm["source"] == "confirmation"


def test_a_slow_close_is_priced_from_the_order_history_not_from_the_confirmation():
    confirm = closing_client(ClosingServer(gone_after=2)).close_position("d1")
    assert confirm["dealStatus"] == "ACCEPTED" and confirm["level"] == 25841.1 and confirm["source"] == "historique"


def test_a_rejected_close_is_not_taken_for_done():
    confirm = closing_client(ClosingServer(gone_after=None)).close_position("d1")
    assert confirm["dealStatus"] == "REJECTED" and confirm["level"] is None and "encore ouverte" in confirm["rejectReason"]


def test_a_close_missing_from_the_history_falls_back_on_the_confirmation():
    confirm = closing_client(ClosingServer(gone_after=0, history=False)).close_position("d1")
    assert confirm["dealStatus"] == "ACCEPTED" and confirm["level"] == 25794.6 and confirm["source"] == "confirmation"
    good = {"dateUTC": "2026-12-10T13:30:09.568", "epic": "DE40", "type": "POSITION", "status": "ACCEPTED", "details": {"direction": "BUY", "size": 0.077, "level": 25841.1}}
    no_size, no_price = {**good, "details": {"direction": "BUY"}}, {**good, "details": {"direction": "BUY", "size": 0.077}}

    class History(ClosingServer):   # l'historique rend ces lignes, ou tombe en panne
        def request(self, method, url, **more):
            if not url.endswith("/history/activity"):
                return super().request(method, url, **more)
            return Reply(200, {"activities": self.history}) if self.history else Reply(500)

    for rows, source, level in (([no_size, good], "historique", 25841.1), ([no_price], "confirmation", 25794.6), (None, "confirmation", 25794.6)):
        client = closing_client(History(gone_after=0, history=rows))
        client.retry_waits = ()
        confirm = client.close_position("d1")
        assert (confirm["dealStatus"], confirm["source"], confirm["level"]) == ("ACCEPTED", source, level)


def test_capital_orders_carry_their_stop_wait_for_a_late_confirmation_and_never_leave_the_demo_server(monkeypatch):
    from fast import capital

    class Orders:
        """Faux serveur : garde le corps de chaque ordre, et ne confirme qu'après `late` demandes sans réponse."""

        def __init__(self):
            self.bodies, self.asked, self.late = [], 0, 2

        def post(self, url, headers, json, timeout):
            return Reply(200, headers={"CST": "cst", "X-SECURITY-TOKEN": "tok"})

        def request(self, method, url, headers=None, params=None, json=None, timeout=None):
            if method == "POST":
                self.bodies.append(json)
                return Reply(200, {"dealReference": "o_1"})
            self.asked += 1
            return Reply(200, {"dealStatus": "ACCEPTED", "level": 100.0}) if self.asked > self.late else Reply(404, {"errorCode": "error.not-found.dealReference"})

    naps = []
    monkeypatch.setattr(capital.time, "sleep", naps.append)
    server = Orders()
    client = capital.CapitalClient("key", "me", "pw", session=server, pause=0, account=None)
    assert client.open_position("DE40", "SELL", 0.5, guaranteed_stop=True, stop_level=25_750.0) == {"dealStatus": "ACCEPTED", "level": 100.0}
    assert server.bodies == [{"epic": "DE40", "direction": "SELL", "size": 0.5, "stopLevel": 25_750.0, "guaranteedStop": True}] and naps == [0.5, 0.5]
    client.open_position("DE40", "BUY", 0.5, stop_distance=50.0)
    assert server.bodies[1] == {"epic": "DE40", "direction": "BUY", "size": 0.5, "stopDistance": 50.0}
    server.asked, server.late = 0, 99   # la confirmation ne vient pas : cinq demandes, puis c'est au bot de lire le compte
    assert client.open_position("DE40", "BUY", 0.5) == {"dealStatus": "INCONNU", "dealReference": "o_1"} and server.asked == 5
    # Sur un serveur réel, ni ouverture ni fermeture : refusées avant toute requête (cette fausse session n'en accepte aucune).
    real = capital.CapitalClient("key", "me", "pw", base_url="https://api-capital.backend-capital.com", session=object(), account=None)
    for send in (lambda: real.open_position("DE40", "BUY", 0.5), lambda: real.close_position("d1")):
        with pytest.raises(capital.CapitalError, match="serveur de démonstration"):
            send()


def test_an_answer_without_the_list_of_positions_is_not_an_empty_account(tmp_path):
    from fast.capital import CapitalError

    class Broken(ClosingServer):
        def request(self, method, url, **kwargs):
            return Reply(200, {"errorCode": "error.service.unavailable"})

    state = demo.load_state(tmp_path)
    state["deals"]["d1"] = {"direction": "SELL", "size": 0.077, "level": 25794.6, "fx": 1.0, "stop": 26439.5}
    with pytest.raises(CapitalError):
        demo.sync(closing_client(Broken(None)), {**CFG, "epic": "DE40"}, state, tmp_path, datetime(2026, 12, 10, 14, 0, tzinfo=NY), {"bar": None, "target": None})
    assert list(state["deals"]) == ["d1"] and state["realized"] == 0.0   # ni stop compté, ni position oubliée


# --- Explorateur : cotation fausse, fermeture refusée ---

def test_a_quote_unrelated_to_the_previous_one_is_ignored_until_confirmed():
    from fast import explore
    tape = explore.Tape([5])
    q = lambda mid, **more: {"epic": "MSM", "mid": mid, "low": None, "high": None, **more}
    assert tape.sane(q(114.0)) and tape.sane(q(115.0))
    assert not tape.sane(q(1.81))                       # une ligne fausse du flux
    assert tape.sane(q(114.5)) and "MSM" not in tape.doubt
    assert not tape.sane(q(60.0)) and not tape.sane(q(60.1))
    tape.series["MSM"] = [("avant", 114.5)]
    assert tape.sane(q(60.2)) and tape.ref["MSM"] == 60.2    # vu trois lectures de suite : un vrai saut
    assert "MSM" not in tape.series                          # aucun mouvement ne se mesure à travers le saut
    assert not tape.sane({"epic": "NEW", "mid": 1.81, "low": 110.0, "high": 116.0})   # première lecture : jugée sur les extrêmes du jour
    assert tape.sane({"epic": "OK", "mid": 112.0, "low": 110.0, "high": 116.0})


def test_a_refused_close_keeps_the_trade_open_and_is_not_asked_again_every_minute(tmp_path):
    class Refusing:
        def __init__(self):
            self.asked, self.accept = 0, False

        def positions(self):
            return [] if self.accept and self.asked > 2 else [{"position": {"dealId": "d1"}, "market": {"epic": "ON"}}]

        def close_position(self, deal_id):
            self.asked += 1
            if self.accept:
                return {"dealStatus": "ACCEPTED", "level": 62.0, "source": "historique"}
            return {"dealStatus": "REJECTED", "level": None, "rejectReason": "position encore ouverte après la demande de fermeture"}

    from fast import explore
    cfg = explore.load_config()
    client, start = Refusing(), datetime(2026, 12, 10, 21, 0, tzinfo=explore.PARIS)
    row = {"epic": "ON", "instrumentType": "SHARES", "bid": 61.9, "offer": 62.1, "marketStatus": "TRADEABLE"}
    trade = {"marche": "ON", "classe": "SHARES", "idee": "elan-5", "direction": -1, "force": 4.0, "mouvement_pct": -1.0, "ecart_pct": 0.3,
             "entree": 61.4, "milieu": 61.5, "ouverture": start.isoformat(), "sortie_prevue": (start + timedelta(minutes=5)).isoformat(),
             "reel": True, "deal": "d1", "taille": 3.5, "prix_reel": 61.39, "fx": 1.08, "stop_reel": 66.6}
    book, tape = {("elan-5", "ON"): trade}, explore.Tape([5])
    desk = {"client": client, "tally": {"jour": "2026-12-10", "ordres": 1, "resultat_eur": 0.0}, "scores": {}, "closing_only": True}
    quiet = lambda *parts: None
    for minute in (6, 7, 8):                     # fermeture refusée : une seule demande en trois lectures
        explore.cycle(cfg, tape, book, [row], start + timedelta(minutes=minute), tmp_path, desk=desk, say=quiet)
    assert client.asked == 1 and ("elan-5", "ON") in book and desk["tally"]["resultat_eur"] == 0.0
    explore.cycle(cfg, tape, book, [row], start + timedelta(minutes=9), tmp_path, final=True, desk=desk, say=quiet)
    assert client.asked == 2 and ("elan-5", "ON") in book           # fin de séance : on redemande, et le trade attend le lendemain
    client.accept = True
    explore.cycle(cfg, tape, book, [row], start + timedelta(minutes=20), tmp_path, desk=desk, say=quiet)
    assert not book and desk["tally"]["resultat_eur"] < 0           # vente à 61,39 rachetée à 62,0
    # nuit du retour à l'heure d'hiver : refus à 2 h 56 (heure d'été), on redemande cinq minutes après, pas une heure plus tard
    desk["client"], night = Refusing(), datetime(2027, 10, 31, 0, 50, tzinfo=explore.UTC)
    book = {("elan-5", "ON"): {**trade, "ouverture": night.isoformat(), "sortie_prevue": (night + timedelta(minutes=5)).isoformat()}}
    for minute in (6, 12):
        explore.cycle(cfg, tape, book, [row], (night + timedelta(minutes=minute)).astimezone(explore.PARIS), tmp_path, desk=desk, say=quiet)
    assert desk["client"].asked == 2


# --- Promotion vers le compte Règles : contrôle de chaque soir ---

def promotion_trades(days=16, per_day=20, net=0.30, real_every=5, kind="INDICES", idea="cassure", spread=0.02):
    """Une case régulière : per_day trades par jour, un par quart d'heure, tous gagnants d'un net proche de `net`."""
    rows = []
    for d in range(days):
        for i in range(per_day):
            opened = pd.Timestamp("2026-12-01 09:00", tz="UTC") + pd.Timedelta(days=d, minutes=15 * i)
            result = net + 0.05 * ((i + d) % 3 - 1)
            real = int(i % real_every == 0)
            rows.append({"ouverture_utc": opened, "marche": "US500", "classe": kind, "idee": idea, "ecart_pct": spread, "brut_pct": result + spread,
                         "resultat_pct": result, "reel": real, "resultat_reel_pct": result - 0.01 if real else float("nan"),
                         "resultat_eur": 2 * result if real else float("nan")})
    return pd.DataFrame(rows)


def test_promotion_check_says_what_each_cell_fulfils_and_what_is_missing():
    from fast import explore
    cfg, rules = explore.load_config(), explore.load_promotion()
    assert rules["min_trades"] == 300 and rules["min_t"] == 3.0      # critères du 10 décembre, à ne pas retoucher
    good = promotion_trades()
    short = promotion_trades(days=1, idea="elan-5", kind="SHARES", real_every=99)
    cells = explore.promotion_check(pd.concat([good, short], ignore_index=True), cfg, rules, {})
    first, second = cells
    assert (first["idee"], first["classe"], first["cout"]) == ("cassure", "INDICES", "courant")
    assert first["remplies"] == first["conditions"] == 9 and first["manque"] == []
    assert second["idee"] == "elan-5" and second["remplies"] < 9
    assert "20 trades sur 300" in second["manque"] and "1 jour sur 15" in second["manque"] and "1 ordre réel sur 30" in second["manque"]
    cut = explore.promotion_check(good, cfg, rules, {("cassure", "INDICES"): "à couper"})[0]
    assert cut["remplies"] == 8 and cut["manque"] == ["à couper dans le rejeu sur l'historique"]
    losing_real = good.assign(resultat_reel_pct=good["resultat_reel_pct"] - 1.0)
    assert "résultat servi négatif" in explore.promotion_check(losing_real, cfg, rules, {})[0]["manque"]
    one_day = good.assign(resultat_pct=[5.0 if t.day == 1 else -0.01 for t in good["ouverture_utc"]])
    assert "négatif sans son meilleur jour" in explore.promotion_check(one_day, cfg, rules, {})[0]["manque"]


def test_review_report_has_the_promotion_section(tmp_path):
    from fast import explore
    cfg, rules = explore.load_config(), explore.load_promotion()
    trades = promotion_trades(days=2)
    text = explore.to_markdown(explore.review(trades, cfg, rules, {}), trades, cfg)
    assert "## Promotion vers le compte Règles" in text and "Aucune case ne les remplit. Les plus proches :" in text
    assert "| cassure, indices |" in text and "2 jours sur 15" in text
    done = promotion_trades()
    text = explore.to_markdown(explore.review(done, cfg, rules, {}), done, cfg)
    assert "Cases qui remplissent toutes les conditions : cassure, indices." in text
    assert "## Promotion" not in explore.to_markdown(explore.review(done, cfg), done, cfg)     # sans critères, pas de section


# --- Zone de bruit : sorties plus larges (demande de Ben du 10 décembre) ---

def test_noise_area_exit_defaults_to_the_rule_in_place_and_wider_exits_hold_longer():
    bars = half_hour_bars()
    base = rules.noise_area(bars)
    assert (rules.noise_area_exit(bars) == base).all()
    two, held = rules.noise_area_exit(bars, confirm=2), rules.noise_area_exit(bars, hold=True)
    last = pd.Series(bars.index.date, index=bars.index) != pd.Series(bars.index.date, index=bars.index).shift(-1)
    assert (held[last] == 0).all() and (two[last] == 0).all()                 # tout est fermé le soir
    assert (held != 0).sum() >= (two != 0).sum() >= (base != 0).sum()         # une sortie plus large garde plus longtemps
    assert ((base != 0) <= (held != 0)).all()                                 # et ne sort jamais plus tôt que la règle en place
    entries = lambda pos: ((pos != 0) & (pos.shift(1).fillna(0) == 0)).sum()
    assert entries(held) <= entries(base)                                     # moins d'allers-retours


def test_engine_exit_setting_keeps_the_rule_in_place_by_default_and_refuses_an_unknown_exit(tmp_path):
    from datetime import date
    from fast import engine
    bars = half_hour_bars()
    market = {"lookback_days": 14}
    in_place = rules.noise_area(bars, 14, flat_overnight=False)
    assert (engine.RULES["noise_area"](bars, market) == in_place).all()
    assert (engine.RULES["noise_area"](bars, {**market, "exit": "zone"}) == in_place).all()
    held = engine.RULES["noise_area"](bars, {**market, "exit": "fin_de_seance"})
    assert (held != 0).sum() > (in_place != 0).sum()
    chosen = {m["epic"]: m.get("exit") for m in engine.load_markets(today=date.max) if m["rule"] == "noise_area"}
    assert chosen == {"DE40": "fin_de_seance", "US100": "zone"}   # choix de Ben : le 11 décembre 2026 pour l'Allemagne 40, le 14 pour l'US Tech 100
    path = tmp_path / "markets.yaml"
    path.write_text("defaults: {rule: noise_area}\nmarkets:\n  - {epic: DE40, exit: nimporte}\n", encoding="utf-8")
    with pytest.raises(engine.CapitalError):
        engine.load_markets(path)


# --- Sorties comparées et limite par groupe, sur les trades du rejeu ---

def exit_market():
    """Quatre heures de cours calmes autour de 100, puis une baisse de 0,5 % en dix minutes et une remontée à 101."""
    minutes = np.arange(0, 400)
    mid = np.where(minutes < 300, 100 + 0.01 * ((minutes % 2) * 2 - 1), 0.0).astype(float)
    mid[300] = 100.0
    mid[301:311] = 100.0 - 0.05 * np.arange(1, 11)
    mid[311:331] = 99.5 + 0.075 * np.arange(1, 21)
    mid[331:] = 101.0 + 0.05 * np.arange(1, 70)
    return {"minute": minutes.astype(np.int64), "mid": mid, "spread": np.full(len(minutes), 0.02), "kind": "INDICES"}


def exit_trade(way="achat", idea="elan-5"):
    stamp = lambda minute: pd.Timestamp(minute * 60, unit="s", tz="UTC")
    return {"ouverture_utc": stamp(300), "fermeture_utc": stamp(330).strftime("%Y-%m-%d %H:%M:%S"), "marche": "US500", "classe": "INDICES",
            "idee": idea, "sens": way, "entree": 100.01 if way == "achat" else 99.99, "resultat_pct": 0.98 if way == "achat" else -1.02}


def test_exits_are_compared_on_the_same_entry():
    from fast import exits
    market = exit_market()
    sigma = exits.usual_move(market, 300, 30)
    assert 0.0005 < sigma < 0.002                              # environ 0,1 % sur 30 minutes
    out = exits.outcomes(exit_trade(), market, 30, day_end=10_000)
    assert out["heure fixe"] == pytest.approx((100.99 / 100.01 - 1) * 100)          # sortie à la minute 330, au prix acheteur
    assert out["stop fixe"] < -0.1 and out["stop suiveur"] == out["stop fixe"]      # coupé pendant la baisse, avant la remontée
    assert out["objectif 2, stop 1"] == out["stop fixe"]
    assert 0.05 < out["objectif"] < out["heure fixe"]                               # encaissé tôt pendant la remontée
    assert out["moitié à l'objectif"] == pytest.approx((out["objectif"] + out["heure fixe"]) / 2)
    assert out["durée doublée"] > out["heure fixe"]                                  # le cours monte encore après la sortie prévue
    short = exits.outcomes(exit_trade("vente"), market, 30, day_end=10_000)
    assert short["heure fixe"] == pytest.approx((1 - 101.01 / 99.99) * 100)
    assert short["objectif"] > 0 and short["stop fixe"] > short["heure fixe"]       # la vente gagne d'abord, puis le stop limite la perte
    assert short["stop suiveur"] > 0 > short["stop fixe"]                           # le suiveur part de son meilleur niveau : il garde une part du gain
    assert short["objectif 2, stop 1"] > short["objectif"]                          # deux mouvements habituels : encaissé plus bas dans la baisse
    assert exits.outcomes(exit_trade(), market, 30, day_end=330)["durée doublée"] == out["heure fixe"]   # jamais au-delà de la fermeture du soir
    assert exits.outcomes(exit_trade(), {**market, "minute": market["minute"] + 290}, 30, 10_000) is None    # pas quatre heures de cours avant


def test_exit_table_and_group_cap(tmp_path):
    from fast import exits, explore
    cfg = explore.load_config()
    market = exit_market()
    trades = pd.DataFrame([exit_trade(), exit_trade("vente", "retour-5")])
    compared = exits.compare_exits(trades, {"US500": market}, cfg)
    assert list(compared["idee"]) == ["elan-5", "retour-5"] and set(exits.VARIANTS) <= set(compared.columns)
    table = exits.exits_table(compared)
    assert [r["idee"] for r in table] == ["elan-5", "retour-5", "toutes les idées"] and table[-1]["trades"] == 2
    # Trois quarts d'heure, trois essais : le t est celui de l'écart avec l'heure fixe (+0,1, +0,3, +0,2), pas celui du résultat.
    spaced = pd.DataFrame({"idee": "a", "ouverture_utc": pd.date_range("2026-12-10 10:00", periods=3, freq="15min", tz="UTC"),
                           **{v: [1.0, 2.0, 3.0] for v in exits.VARIANTS}, "stop fixe": [1.1, 2.3, 3.2]})
    assert exits.exits_table(spaced)[0]["ecart_t"]["stop fixe"] == pytest.approx(0.2 / 0.1 * 3 ** 0.5)
    # Quatre achats de suivi en même temps sur quatre indices américains : la limite à 1 n'en garde qu'un.
    book = pd.DataFrame([{**exit_trade(), "marche": epic, "resultat_pct": gain}
                         for epic, gain in (("US500", -1.0), ("US100", -1.0), ("US30", -1.0), ("RTY", -1.0))]
                        + [{**exit_trade(), "marche": "DE40", "resultat_pct": 0.5}])
    caps = {(r["carnet"], r["limite"]): r for r in exits.group_caps(book, cfg)}
    assert caps[("idées de suivi", None)]["trades"] == 5 and caps[("idées de suivi", 1)]["trades"] == 2
    assert caps[("idées de suivi", 2)]["trades"] == 3 and caps[("idées de suivi", 1)]["pire_jour"] == pytest.approx(-0.5)
    opposite = pd.DataFrame([{**exit_trade(), "marche": "USDJPY"}, {**exit_trade(), "marche": "EURUSD"}])
    assert exits.group_caps(opposite, cfg, caps=(1,))[0]["trades"] == 2           # acheter USDJPY et EURUSD : deux paris opposés sur le dollar
    text = exits.to_markdown(trades, compared, table, exits.group_caps(book, cfg))
    assert "## Sorties comparées sur les mêmes entrées" in text and "## Limite par groupe de marchés liés" in text and "toutes les idées" in text



def test_replay_load_skips_files_that_are_not_prices(tmp_path):
    from fast import replay
    stamps = pd.date_range("2026-12-01 10:00", periods=3, freq="min", tz="UTC")
    pd.DataFrame({"close": [1.0, 1.1, 1.2], "spread": [0.01] * 3}, index=stamps).to_csv(tmp_path / "US500.csv.gz", compression="gzip")
    pd.DataFrame({"idee": ["elan-5"], "marche": ["US500"]}).to_csv(tmp_path / "trades.csv.gz", index=False, compression="gzip")
    (tmp_path / "classes.json").write_text('{"US500": "INDICES"}', encoding="utf-8")
    assert list(replay.load(tmp_path)) == ["US500"]


# --- Annonces macro américaines ---

def test_macro_calendar_and_reaction_trades():
    from datetime import date
    from fast import ideas
    assert {name: sum(day <= ideas.MACRO_PAST for day in days) for name, (_, days) in ideas.MACRO.items()} == {"inflation": 35, "emploi": 35, "Fed": 24}
    assert {name: sum(day.year == 2027 for day in days) for name, (_, days) in ideas.MACRO.items()} == {"inflation": 12, "emploi": 12, "Fed": 7}
    assert date(2025, 11, 13) not in ideas.MACRO["inflation"][1] and date(2025, 10, 24) in ideas.MACRO["inflation"][1]   # fermeture de 2025
    assert all(day.weekday() < 5 for _, days in ideas.MACRO.values() for day in days)
    # Marché coté jour et nuit : la bougie de 8 h 30 monte de 1 %, la position suit de 9 h à 16 h.
    stamps = pd.date_range("2026-03-11 08:00", "2026-03-11 16:00", freq="30min", tz="America/New_York")
    close = pd.Series(100.0, index=stamps)
    close[stamps >= pd.Timestamp("2026-03-11 08:30", tz="America/New_York")] = 101.0
    close[stamps >= pd.Timestamp("2026-03-11 15:30", tz="America/New_York")] = 103.02
    frame = pd.DataFrame({"open": close.shift(1).fillna(100.0), "close": close, "spread": 0.0})
    gains = ideas.reaction_trades(frame, [date(2026, 3, 11), date(2026, 3, 12)], "08:30")
    assert list(gains.index) == [pd.Timestamp("2026-03-11")] and gains.iloc[0] == pytest.approx(0.02)
    paid = ideas.reaction_trades(frame.assign(spread=1.01), [date(2026, 3, 11)], "08:30")
    assert paid.iloc[0] == pytest.approx(0.02 - (1.01 / 101.0 + 1.01 / 103.02) / 2)
    # Marché fermé à 8 h 30 : la réaction se lit sur la première bougie de la séance, depuis la clôture de la veille.
    eve = pd.DataFrame({"open": [100.0], "close": [100.0], "spread": [0.0]}, index=[pd.Timestamp("2026-03-10 15:30", tz="America/New_York")])
    cash = pd.concat([eve, frame[frame.index >= pd.Timestamp("2026-03-11 09:30", tz="America/New_York")].assign(open=101.0)])
    assert ideas.reaction_trades(cash, [date(2026, 3, 11)], "08:30").iloc[0] == pytest.approx(0.02)
    down = frame.assign(close=200.0 - frame["close"], open=200.0 - frame["open"])
    assert ideas.reaction_trades(down, [date(2026, 3, 11)], "08:30").iloc[0] > 0      # une baisse se suit à la vente


# --- Protections pour l'argent réel (fast/guard.py) ---------------------------

import json

PROTECTIONS = {"mode": "on", "max_daily_loss_pct": 2.0, "max_weekly_loss_pct": 5.0, "max_drawdown_pct": 15.0, "max_leverage": 2.0,
               "max_market_pct": 100.0, "max_group_pct": 150.0, "macro_before_minutes": 15, "macro_after_minutes": 30,
               "max_spread_ratio": 3.0, "frozen_minutes": 10, "max_slippage_pct": 0.10, "slippage_strikes": 3, "max_orders_per_day": 100}
QUIET = datetime(2026, 12, 8, 11, 0, tzinfo=ZoneInfo("Europe/Paris"))   # un mardi sans annonce


class GuardBroker:
    """Faux compte pour les protections : sa valeur, ce qu'il a encaissé depuis minuit, ses positions."""

    def __init__(self, value=10_000.0, open_pnl=0.0, cashed=(), held=()):
        self.value, self.open_pnl, self.cashed, self.held, self.reads, self.asked = value, open_pnl, list(cashed), list(held), 0, None

    def account_value(self):
        self.reads += 1
        return {"valeur": self.value, "latent": self.open_pnl}

    def transactions(self, start, end):
        # Comme le courtier : les cent dernières lignes de la tranche demandée, pas une de plus.
        self.asked = self.asked or (start, end)
        day, span = self.asked[0], (self.asked[1] - self.asked[0]) / max(len(self.cashed), 1)   # étalées sur la première tranche demandée
        rows = [{"transactionType": kind, "size": amount, "at": day + span * i} for i, (kind, amount) in enumerate(self.cashed)]
        return [row for row in rows if start <= row["at"] <= end][-100:]

    def positions(self):
        return [{"position": {"direction": way, "size": size, "level": level, "currency": currency}, "market": {"epic": epic, "bid": level, "offer": level}}
                for epic, way, size, level, currency in self.held]

    def market(self, epic):
        rates = {"EURUSD": 1.25, "EURJPY": 187.5}
        if epic not in rates:
            raise RuntimeError("paire inconnue")
        return {"snapshot": {"bid": rates[epic], "offer": rates[epic]}}


def protections(tmp_path, broker=None, now=QUIET, **changes):
    from fast import guard

    said = []
    watch = guard.Guard({**PROTECTIONS, **changes}, broker or GuardBroker(), tmp_path, clock=lambda: now, say=said.append)
    return guard, watch, said


def order(epic="DE40", way=1, eur=2000.0, **more):
    return {"epic": epic, "direction": way, "notional_eur": eur, **more}


def test_protections_are_off_in_demo_and_read_nothing(tmp_path):
    from fast import guard
    from fast.ig import IGClient

    assert guard.load_config()["mode"] in ("off", "observe")          # le fichier du dépôt : jamais « on » sans l'accord de Ben
    quiet = tmp_path / "coupe.yaml"
    quiet.write_text('mode: "off"', encoding="utf-8")
    assert guard.start(None, tmp_path / "etat", path=quiet) is None and not (tmp_path / "etat").exists()
    off = guard.Guard({**PROTECTIONS, "mode": "off"}, None, tmp_path / "etat")   # aucun compte : rien ne doit être lu
    assert off.entry(order()) == "" and off.filled("DE40", 1, 100.0, 101.0) is None and not (tmp_path / "etat").exists()
    path = tmp_path / "protections.yaml"
    for text, mode in (("mode: on", "on"), ("mode: off", "off"), ('mode: "observe"', "observe"), ("max_leverage: 2", "off")):
        path.write_text(text, encoding="utf-8")
        assert guard.load_config(path)["mode"] == mode                # YAML lit on et off comme vrai et faux
    assert guard.load_config(path)["max_daily_loss_pct"] is None      # un seuil absent coupe sa protection
    for text in ("mode: parfois", "mode: on\nmax_leverage: -1", "mode: on\nmax_orders_per_day: beaucoup"):
        path.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError):
            guard.load_config(path)
    path.write_text("mode: observe", encoding="utf-8")
    said = []
    assert guard.start(GuardBroker(), tmp_path, say=said.append, path=path).cfg["mode"] == "observe" and "rien n'est bloqué" in said[0]
    # Sur le serveur réel, un bot ne démarre pas tant que les protections ne sont pas en mode « on ».
    real = GuardBroker()
    real.base_url = "https://api-capital.backend-capital.com"
    for text in ("mode: observe", "mode: off"):
        path.write_text(text, encoding="utf-8")
        with pytest.raises(guard.CapitalError, match="Serveur réel"):
            guard.start(real, tmp_path, path=path)
    path.write_text("mode: on", encoding="utf-8")
    assert guard.start(real, tmp_path, say=said.append, path=path).cfg["mode"] == "on"
    path.write_text("mode: off", encoding="utf-8")
    assert guard.start(IGClient("k", "i", "p", account=None), tmp_path, path=path) is None   # la démo d'IG n'est pas un serveur réel


def test_protections_stop_new_entries_after_the_daily_and_the_weekly_loss(tmp_path):
    # 150 € perdus sur des trades fermés, 10 € de frais de nuit, 40 € de perte latente : 200 € sur un compte parti de 10 000 €.
    broker = GuardBroker(value=9_800.0, open_pnl=-40.0, cashed=[("TRADE", -150.0), ("SWAP", -10.0), ("DEPOSIT", 5_000.0), ("TRADE", None)])   # une ligne sans montant ne compte pas
    guard, watch, _ = protections(tmp_path, broker)
    assert watch.entry(order()) == "compte à -2.00 % sur la journée, limite de -2 %"
    assert broker.asked == (QUIET.replace(hour=0), QUIET)              # les résultats encaissés depuis minuit, heure de Paris
    # Un compte très actif : 250 trades fermés à -1 €. Le courtier n'en rend que 100 par réponse, tous doivent compter.
    busy = GuardBroker(value=9_750.0, cashed=[("TRADE", -1.0)] * 250)
    assert protections(tmp_path / "actif", busy)[1].entry(order()) == "compte à -2.50 % sur la journée, limite de -2 %"
    watch.entry(order(), QUIET + timedelta(seconds=59))
    assert broker.reads == 1                                           # le compte n'est relu qu'une fois par minute
    watch.entry(order(), QUIET + timedelta(seconds=60))
    assert broker.reads == 2
    text = (tmp_path / guard.LEDGER).read_text(encoding="utf-8")
    assert guard.load_ledger(tmp_path)["jours"]["2026-12-08"]["resultat_pct"] == -2.0
    assert "9800" not in text and "10000" not in text and "200" not in text   # aucun montant dans le dépôt, seulement des pourcentages

    calm = GuardBroker(value=9_890.0, cashed=[("TRADE", -110.0)])      # -1,1 % aujourd'hui : sous la limite du jour
    (tmp_path / guard.LEDGER).write_text(json.dumps({"jours": {"2026-12-04": {"resultat_pct": -9.0}, "2026-12-07": {"resultat_pct": -2.0},
                                                               "2026-12-08": {"resultat_pct": -2.0, "clos": True}}}), encoding="utf-8")
    wednesday = QUIET + timedelta(days=1, hours=3)                     # mercredi 9, 14 h : hors de la fenêtre de la Fed (20 h)
    _, week, _ = protections(tmp_path, calm, now=wednesday, max_drawdown_pct=None)
    assert week.week_pct(wednesday, -1.1) == pytest.approx(((0.98 * 0.98 * 0.989) - 1) * 100)   # le vendredi d'avant ne compte pas
    assert week.entry(order()).startswith("compte à -5.02 % sur la semaine, limite de -5 %")
    assert guard.load_ledger(tmp_path)["jours"]["2026-12-09"]["resultat_pct"] == -1.1
    _, loose, _ = protections(tmp_path, calm, now=wednesday, max_drawdown_pct=None, max_weekly_loss_pct=None)
    assert loose.entry(order()) == ""


def test_protections_count_a_loss_cashed_after_the_last_reading_of_the_day(tmp_path):
    monday, tuesday = datetime(2026, 12, 14, 10, 0, tzinfo=ZoneInfo("Europe/Paris")), datetime(2026, 12, 15, 10, 0, tzinfo=ZoneInfo("Europe/Paris"))
    # La dernière perte tombe après la dernière lecture de lundi.
    cashed = [(monday.replace(hour=0, minute=30), -20.0), (monday - timedelta(hours=1), -30.0), (monday + timedelta(hours=7), -360.0)]
    (tmp_path / "protections.json").write_text(json.dumps({"jours": {"2026-12-11": {"resultat_pct": 1.0, "clos": True}}}), encoding="utf-8")   # un jour plus ancien, déjà recompté

    class Dated(GuardBroker):
        def transactions(self, start, end):
            return [{"transactionType": "TRADE", "size": amount} for at, amount in cashed if start <= at <= end]

    _, watch, _ = protections(tmp_path, Dated(value=9_950.0), now=monday, max_weekly_loss_pct=3.0)
    assert watch.entry(order(eur=100.0)) == ""
    guard, watch, _ = protections(tmp_path, Dated(value=9_590.0), now=tuesday, max_weekly_loss_pct=3.0)
    assert watch.entry(order(eur=100.0)) == "compte à -4.10 % sur la semaine, limite de -3 %"
    assert guard.load_ledger(tmp_path)["jours"]["2026-12-14"]["resultat_pct"] == -4.1


def test_protections_read_the_account_once_when_it_fails_and_give_up_on_a_history_that_stays_full(tmp_path):
    class Down(GuardBroker):
        def account_value(self):
            self.reads += 1
            raise RuntimeError("compte illisible")

    guard, blind, _ = protections(tmp_path, Down())
    assert [reason for _, reason in blind.verdicts(order(), QUIET)][-6:] == ["protection illisible (RuntimeError)"] * 6
    assert blind.client.reads == 1                                     # six protections lisent le compte : une seule demande au courtier

    class Refused(GuardBroker):
        def account_value(self):
            raise guard.CapitalError("GET /accounts : HTTP 403 error.public-api.exceeded-account-allowance")

    _, watching, said = protections(tmp_path / "refus", Refused(), mode="observe")
    assert watching.entry(order()) == "" and len(said) == 1
    assert said[0].count("protection illisible") == 1 and "HTTP 403 error.public-api.exceeded-account-allowance" in said[0]

    class Full(GuardBroker):   # un serveur qui rend cent lignes pour toute tranche qui touche le début (0) ou la fin (1) de la journée
        calls = 0

        def transactions(self, start, end):
            self.calls += 1
            self.asked = self.asked or (start, end)
            return [{"transactionType": "TRADE", "size": -1.0, "n": n} for n in range(100)] if (start, end)[self.side] == self.asked[self.side] else []

    for side, calls in ((0, 8), (1, 15)):
        Full.side = side
        _, watch, _ = protections(tmp_path, Full())
        with pytest.raises(guard.CapitalError, match="sept découpes"):
            watch.account(QUIET)
        assert watch.client.calls == calls                             # la tranche est coupée en deux sept fois, pas plus

    class Moved(GuardBroker):   # une vente dont le marché a monté depuis l'entrée, et une position sans cotation
        def positions(self):
            return [{"position": {"direction": "SELL", "size": 0.4, "level": 20_000.0, "currency": "EUR"}, "market": {"epic": "DE40", "bid": 22_490.0, "offer": 22_510.0}},
                    {"position": {"direction": "BUY", "size": 2.0, "level": 100.0, "currency": "EUR"}, "market": {"epic": "FR40"}}]

    _, watch, _ = protections(tmp_path, Moved())
    assert watch.account(QUIET)["positions"] == [{"epic": "DE40", "direction": -1, "eur": 9_000.0}, {"epic": "FR40", "direction": 1, "eur": 200.0}]
    assert watch.entry(order("DE40", 1, 1_500.0)) == ""                # un achat réduit la vente en cours
    assert watch.entry(order("DE40", -1, 1_500.0)) == "DE40 à 105 % du compte avec cet ordre, limite de 100 %"


def test_protections_circuit_breaker_stays_tripped_until_someone_resets_it(tmp_path):
    from fast import guard

    days = {"2026-12-01": 10.0, "2026-12-02": -8.0, "2026-12-03": -6.0, "2026-12-04": 0.0}
    (tmp_path / guard.LEDGER).write_text(json.dumps({"jours": {day: {"resultat_pct": pct, "clos": True} for day, pct in days.items()}}), encoding="utf-8")
    broker = GuardBroker(value=9_900.0, cashed=[("TRADE", -100.0)])    # -1 % aujourd'hui
    _, watch, _ = protections(tmp_path, broker, max_weekly_loss_pct=None)
    fall = (1 - 1.10 * 0.92 * 0.94 * 0.99 / 1.10) * 100
    assert watch.drawdown_pct(QUIET, -1.0) == pytest.approx(fall) and fall < 15
    assert watch.entry(order()) == ""
    broker.value, broker.cashed = 9_750.0, [("TRADE", -250.0)]         # -2,5 % : 0,92 x 0,94 x 0,975, soit 15,7 % sous le plus haut
    _, watch, _ = protections(tmp_path, broker, max_weekly_loss_pct=None, max_daily_loss_pct=None)
    assert watch.entry(order()).startswith("compte à 15.7 % sous son plus haut, coupe-circuit à 15 %")
    assert guard.load_ledger(tmp_path)["arret"].startswith("2026-12-08 11:00 : compte à 15.7 %")
    # Le lendemain le compte va mieux et la limite a même été retirée : le coupe-circuit reste déclenché.
    later = QUIET + timedelta(days=1, hours=3)
    _, after, _ = protections(tmp_path, GuardBroker(), now=later, max_drawdown_pct=None, max_weekly_loss_pct=None)
    assert "coupe-circuit déclenché" in after.entry(order()) and "relance à la main" in after.entry(order())
    ledger = json.loads((tmp_path / guard.LEDGER).read_text(encoding="utf-8"))
    (tmp_path / guard.LEDGER).write_text(json.dumps({**ledger, "arret": ""}), encoding="utf-8")   # la relance à la main
    _, reset, _ = protections(tmp_path, GuardBroker(), now=later, max_drawdown_pct=None, max_weekly_loss_pct=None)
    assert reset.entry(order()) == ""


def test_protections_cap_leverage_one_market_and_a_group_of_related_markets(tmp_path):
    held = [("US500", "BUY", 1.8, 6_250.0, "USD")]                     # 1,8 x 6 250 $ à 1,25 $ l'euro : 9 000 €
    guard, watch, _ = protections(tmp_path, GuardBroker(held=held))
    assert watch.entry(order("US100", 1, 7_000.0)) == "groupe « indices américains » à 160 % du compte avec cet ordre, limite de 150 %"
    assert watch.entry(order("US100", -1, 7_000.0)) == ""              # une vente réduit le pari commun du groupe
    assert watch.entry(order("US100", 1, 6_000.0)) == ""               # 150 % tout juste
    assert watch.entry(order("US500", 1, 1_000.0)) == ""               # 100 % du compte sur un marché, tout juste
    assert watch.entry(order("GOLD", 1, 11_000.0)).startswith("GOLD à 110 %")   # levier de 2 tout juste : seule la taille par marché refuse
    # Dans le groupe du dollar, acheter une paire en « ...USD » c'est vendre du dollar ; partout ailleurs un achat pèse pour un.
    assert all(sign == (-1 if name == "dollar" and epic.endswith("USD") else 1) for name, members in guard.GROUPS.items() for epic, sign in members.items())
    assert watch.entry(order("US500", 1, 1_500.0)) == "US500 à 105 % du compte avec cet ordre, limite de 100 %"
    assert watch.entry(order("GOLD", 1, 11_500.0)) == "positions à 2.05 fois le compte avec cet ordre, levier maximal de 2"
    # Le dollar : acheter EURUSD, c'est en vendre. La position en yens est convertie au cours de l'euro-yen.
    _, dollar, _ = protections(tmp_path, GuardBroker(held=[("USDJPY", "BUY", 11_250.0, 150.0, "JPY")]))
    assert dollar.account(QUIET)["positions"] == [{"epic": "USDJPY", "direction": 1, "eur": 9_000.0}]
    lines = []
    guard.report(dollar, QUIET, say=lines.append)
    assert len(lines) == 13 and all("laisse passer" in line for line in lines[:12])
    assert "1 positions ouvertes dont 1 dans un groupe" in lines[12] and "9000" not in "".join(lines) and "10000" not in "".join(lines)
    assert dollar.entry(order("EURUSD", 1, 7_000.0)) == "" and "groupe « dollar » à 160 %" in dollar.entry(order("EURUSD", -1, 7_000.0))
    # Une devise sans taux de change : l'exposition est illisible. Le mode « on » refuse, le mode « observe » ne bloque rien.
    strange = [("VOLVO", "BUY", 10.0, 300.0, "SEK")]
    _, blind, _ = protections(tmp_path, GuardBroker(held=strange))
    assert blind.entry(order()) == "protection illisible (RuntimeError)"
    guard, seen, said = protections(tmp_path / "observation", GuardBroker(held=strange), mode="observe")
    assert seen.entry(order()) == "" and "observation, ordre non bloqué" in said[0] and "protection illisible" in said[0]
    assert seen.entry(order()) == "" and seen.entry(order("GOLD")) == "" and len(said) == 1   # le même motif n'est annoncé qu'une fois
    day = guard.load_ledger(tmp_path / "observation")["jours"]["2026-12-08"]
    assert (day["demandes"], day["refus"]) == (3, 3) and day["par_protection"]["levier"] == 3 and "annonces macro" not in day["par_protection"]
    (tmp_path / "observation" / guard.LEDGER).write_text("{illisible", encoding="utf-8")
    config = tmp_path / "observation.yaml"
    config.write_text("mode: observe", encoding="utf-8")
    assert guard.start(GuardBroker(), tmp_path / "observation", say=said.append, path=config) is None and "mémoire illisible" in said[-1]
    config.write_text("mode: on", encoding="utf-8")
    with pytest.raises(ValueError):   # en mode « on », une mémoire illisible arrête le bot : le coupe-circuit y est peut-être déclenché
        guard.start(GuardBroker(), tmp_path / "observation", say=said.append, path=config)


def test_protections_avoid_macro_announcements_wide_spreads_and_frozen_quotes(tmp_path):
    paris = ZoneInfo("Europe/Paris")
    cpi = datetime(2026, 12, 10, 14, 30, tzinfo=paris)                 # inflation américaine du 10 décembre 2026, 8 h 30 à New York
    for minutes, refused in ((-16, False), (-15, True), (0, True), (30, True), (31, False)):
        _, watch, _ = protections(tmp_path, now=cpi + timedelta(minutes=minutes))
        assert (watch.entry(order()) == "annonce macro américaine à 14 h 30") is refused
    from fast import guard
    _, stale, _ = protections(tmp_path, now=guard.macro_moments()[-1] + timedelta(days=guard.CALENDAR_GRACE_DAYS, minutes=1))   # 45 jours après la dernière annonce connue
    assert "calendrier des annonces macro périmé" in stale.entry(order())
    _, without, _ = protections(tmp_path, now=cpi, macro_before_minutes=None, macro_after_minutes=None)
    assert without.entry(order()) == ""
    for side, minutes, refused in (("before", -1, False), ("before", 10, True), ("after", 1, False), ("after", -10, True)):   # un seul côté réglé
        _, half, _ = protections(tmp_path, now=cpi + timedelta(minutes=minutes), **{f"macro_{side}_minutes": None})
        assert bool(half.entry(order())) is refused
    last = guard.macro_moments()[-1]                                   # le calendrier est tenu pour bon 45 jours après sa dernière annonce
    assert protections(tmp_path, now=last + timedelta(days=45))[1].entry(order()) == ""
    assert "périmé" in protections(tmp_path, now=last + timedelta(days=45, minutes=1))[1].entry(order())

    _, watch, _ = protections(tmp_path)
    quotes = lambda mid, spread: {"DE40": {"epic": "DE40", "mid": mid, "spread": spread / 100}}
    for minute in range(4):
        watch.watch(quotes(25_000.0 + minute, 0.02), QUIET + timedelta(minutes=minute))
    assert watch.entry(order(spread_pct=0.50, mid=25_010.0), QUIET + timedelta(minutes=4)) == ""   # trop peu de lectures pour juger
    assert watch.entry(order(spread_pct=0.50, mid=25_010.0), QUIET + timedelta(minutes=4)) == "écart achat-vente de 0.500 %, 25.0 fois l'habituel"   # cinq : assez
    assert len(watch.spreads["DE40"]) == 5                             # une lecture par instant, même demandée deux fois
    assert guard.load_ledger(tmp_path)["ecarts"] == {}                 # explorateur : rien de gardé, il relit tout chaque minute
    watch.watch(quotes(25_011.0, 0.02), QUIET + timedelta(minutes=5))
    assert watch.entry(order(spread_pct=0.05, mid=25_012.0), QUIET + timedelta(minutes=6)) == ""
    assert watch.entry(order(spread_pct=0.20, mid=25_013.0), QUIET + timedelta(minutes=7)).startswith("écart achat-vente de 0.200 %")
    for minute in range(8, 20):                                        # le cours ne bouge plus
        watch.watch(quotes(25_020.0, 0.02), QUIET + timedelta(minutes=minute))
    assert watch.entry(order(spread_pct=0.02, mid=25_020.0), QUIET + timedelta(minutes=17, seconds=59)) == ""
    assert watch.entry(order(spread_pct=0.02, mid=25_020.0), QUIET + timedelta(minutes=18)) == "cours figé depuis 10 min"
    assert watch.entry(order(spread_pct=0.02, mid=25_020.0), QUIET + timedelta(minutes=20)) == "cours figé depuis 12 min"
    watch.watch(quotes(25_021.0, 0.02), QUIET + timedelta(minutes=21))
    assert watch.entry(order(spread_pct=0.02, mid=25_021.0), QUIET + timedelta(minutes=22)) == ""
    # Bot à règles : il ne lit un marché qu'à ses décisions, sa mémoire des écarts passe donc d'un passage au suivant.
    for minute in range(5):
        slow = protections(tmp_path / "regles")[1]
        assert slow.entry(order(spread_pct=0.25, mid=100.0 + minute), QUIET + timedelta(minutes=30 * minute)) == ""
    slow = protections(tmp_path / "regles")[1]
    assert slow.entry(order(spread_pct=0.75, mid=110.0), QUIET + timedelta(hours=3)) == ""   # trois fois l'habituel tout juste
    assert slow.entry(order(spread_pct=0.76, mid=111.0), QUIET + timedelta(hours=4)).startswith("écart achat-vente de 0.760 %")
    never = protections(tmp_path / "nul")[1]                            # écart habituel nul : rien à comparer
    for minute in range(6):
        assert never.entry(order(spread_pct=0.5 * (minute == 5), mid=100.0 + minute), QUIET + timedelta(minutes=minute)) == ""
    # nuit du passage à l'heure d'été : de 1 h 59 à 3 h 00 il s'écoule une minute, pas soixante et une
    _, watch, _ = protections(tmp_path, macro_before_minutes=None, macro_after_minutes=None)
    night = datetime(2027, 3, 28, 1, 59, tzinfo=paris)
    watch.watch(quotes(25_000.0, 0.02), night)
    assert watch.entry(order(spread_pct=0.02, mid=25_000.0), night.replace(hour=3, minute=0)) == ""


def test_protections_count_orders_and_orders_served_far_from_the_decided_price(tmp_path):
    guard, watch, said = protections(tmp_path, max_orders_per_day=5)
    watch.filled("DE40", 1, 100.0, 100.05)                             # 0,05 % : toléré
    watch.filled("DE40", -1, 100.0, 100.3)                             # une vente servie plus haut : tant mieux
    watch.filled("DE40", 1, 100.0, 100.2)
    watch.filled("DE40", -1, 100.0, 99.8)
    assert watch.entry(order()) == "" and len(said) == 2
    watch.filled("DE40", 1, 100.0, 100.11)
    assert watch.entry(order()) == "5 ordres aujourd'hui, plafond de 5"
    _, loose, _ = protections(tmp_path, max_orders_per_day=None)
    assert loose.entry(order()) == "3 ordres servis aujourd'hui à plus de 0.1 % du prix décidé"
    assert guard.load_ledger(tmp_path)["jours"]["2026-12-08"] == {
        "resultat_pct": 0.0, "ordres": 5, "ecarts_hors_norme": 3, "demandes": 3, "refus": 2, "par_protection": {"ordres du jour": 1, "écart d'exécution": 2}}
    _, next_day, _ = protections(tmp_path, now=QUIET + timedelta(days=1, hours=3), max_orders_per_day=5)
    assert next_day.entry(order()) == ""                               # les compteurs repartent chaque jour


def test_protections_in_doubt_refuse_when_on_and_never_stop_a_bot(tmp_path):
    nameless = {"direction": 1, "notional_eur": 100.0}                 # un ordre mal décrit : impossible à juger
    guard, strict, _ = protections(tmp_path)
    assert strict.entry(nameless) == "protections illisibles (KeyError)"
    _, seen, said = protections(tmp_path / "observation", mode="observe")
    assert seen.entry(nameless) == ""                                  # l'observation ne bloque jamais rien
    seen.watch({"DE40": {"epic": "DE40"}}, QUIET)                      # une cotation incomplète
    assert said[-1] == "protections : cotations illisibles (KeyError)"
    seen.save = lambda: 1 / 0                                          # une mémoire impossible à écrire
    assert seen.filled("DE40", 1, 100.0, 100.0) is None and said[-1] == "protections : ordre non compté (ZeroDivisionError)"
    lines = []
    guard.report(protections(tmp_path / "panne", object())[1], QUIET, say=lines.append)   # un compte illisible : la lecture le dit et va au bout
    assert len(lines) == 13 and lines[-1].startswith("   compte illisible : AttributeError")
    path = tmp_path / "protections.yaml"
    path.write_text("mode: on\nmacro_after_minutes: 0", encoding="utf-8")
    assert guard.load_config(path)["macro_after_minutes"] == 0         # zéro est un seuil comme un autre


def test_engine_with_protections_opens_nothing_they_refuse_and_keeps_what_is_held(tmp_path):
    from fast import engine

    class Watch:
        cfg = {"mode": "on"}

        def __init__(self, refusal):
            self.refusal, self.asked, self.fills = refusal, [], []

        def entry(self, wanted):
            self.asked.append(wanted)
            return self.refusal

        def filled(self, *fill):
            self.fills.append(fill)

    class Broker(FakeBroker):
        def market(self, epic):
            return super().market(epic) if epic == "EURUSD" else super().market(epic) | {"snapshot": {"bid": 99.99, "offer": 100.01}}

    info = {"target": 1.0, "bar": None, "close": 100.0, "reason": ""}
    broker, state = Broker(), demo.load_state(tmp_path)
    refused = engine.guarded(broker, DE40, state, info, Watch("levier maximal"))
    assert refused["target"] == 0.0 and refused["reason"] == "protections : levier maximal"
    watch = Watch("")
    assert engine.guarded(broker, DE40, state, info, watch) == info
    assert watch.asked[0]["epic"] == "DE40" and watch.asked[0]["direction"] == 1.0 and watch.asked[0]["spread_pct"] == pytest.approx(0.02)
    assert watch.asked[0]["notional_eur"] == engine.planned_size(broker, DE40)["position_eur"] > 0
    # Une position déjà ouverte dans le même sens n'est pas une nouvelle entrée : les protections ne sont pas consultées.
    broker.held["d1"] = {"direction": "BUY", "size": 1.0, "level": 100.0, "epic": "DE40"}
    state["deals"]["d1"] = {"direction": "BUY", "size": 1.0, "level": 100.0}
    strict = Watch("perte du jour")
    assert engine.guarded(broker, DE40, state, info, strict) == info and strict.asked == []
    assert engine.guarded(broker, DE40, state, {**info, "target": -1.0}, strict)["target"] == 0.0   # retournement refusé : la position sort, rien ne rouvre
    assert engine.guarded(broker, DE40, state, {**info, "target": 0.0}, strict)["target"] == 0.0 and len(strict.asked) == 1

    # Dans une séance : refus partout, aucun ordre ne part et le journal dit pourquoi.
    bars = paris_bars()
    day = bars.index[-1]
    live = Broker(bars=bars, price=float(bars["close"].iloc[-1]))
    current = Clock(datetime(day.year, day.month, day.day, 8, 50, tzinfo=ZoneInfo("Europe/Paris")))
    start = current.now
    engine.run_session(live, [DE40], tmp_path / "refus", clock=current, sleep=current.sleep, watch=Watch("perte du jour"))
    notes = pd.read_csv(tmp_path / "refus" / "DE40" / "journal.csv")["note"].astype(str)
    assert live.count == 0 and notes.str.contains("protections : perte du jour").any()
    # Les mêmes protections qui laissent passer : les ordres partent, et chacun leur est signalé avec son prix décidé et son prix servi.
    current.now, free, lenient = start, Broker(bars=bars, price=live.price), Watch("")
    engine.run_session(free, [DE40], tmp_path / "libre", clock=current, sleep=current.sleep, watch=lenient)
    journal = pd.read_csv(tmp_path / "libre" / "DE40" / "journal.csv")
    opened = journal[journal["action"].isin(["achat", "vente"])]
    assert free.count == len(opened) == len(lenient.fills) > 0 and free.held == {}
    epic, way, decided, served = lenient.fills[0]
    assert (epic, way, served) == ("DE40", 1.0 if opened["action"].iloc[0] == "achat" else -1.0, free.price) and decided == pytest.approx(opened["cours"].iloc[0])


def test_explore_with_protections_sends_only_what_they_let_through(tmp_path, capsys):
    class Watch:
        def __init__(self, refusal):
            self.refusal, self.asked, self.fills, self.seen = refusal, [], [], 0

        def entry(self, wanted, now):
            self.asked.append(wanted)
            return self.refusal

        def filled(self, *fill):
            self.fills.append(fill)

        def watch(self, quotes, now):
            self.seen += len(quotes)

    ideas = [{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}]
    now = EXPLORE_START + timedelta(minutes=45)
    explore, cfg, broker, desk = explore_desk(tmp_path / "refus", ideas=ideas)
    desk["guard"] = Watch("perte du jour")
    broker.price["US100"] = 100.5
    counts = explore.cycle(cfg, quiet_tape(explore), {}, [market_row("US100", 100.5, 0.02)], now, tmp_path / "refus", desk=desk)
    assert counts["entrees"] == 1 and counts["ordres"] == 0 and broker.orders == []     # le trade reste noté, l'ordre ne part pas
    assert "pas d'ordre elan-5 US100 : protections : perte du jour" in capsys.readouterr().out and desk["guard"].seen == 1

    explore, cfg, broker, desk = explore_desk(tmp_path / "libre", ideas=ideas)
    desk["guard"] = Watch("")
    broker.price["US100"] = 100.5
    book = {}
    counts = explore.cycle(cfg, quiet_tape(explore), book, [market_row("US100", 100.5, 0.02)], now, tmp_path / "libre", desk=desk)
    assert counts["ordres"] == 1 and len(broker.orders) == 1
    asked, trade = desk["guard"].asked[0], book[("elan-5", "US100")]
    assert asked == {"epic": "US100", "direction": 1, "notional_eur": 200, "spread_pct": pytest.approx(0.02), "mid": pytest.approx(100.5)}
    assert desk["guard"].fills == [("US100", 1, trade["entree"], trade["prix_reel"], now)]   # prix noté contre prix servi


def test_capital_client_reads_the_account_value_of_its_own_session():
    from fast import capital

    client = capital.CapitalClient("key", "id", "pw", account=None)
    answers = {"/api/v1/session": {"accountId": "222"},
               "/api/v1/accounts": {"accounts": [{"accountId": "111", "balance": {"balance": 950.0, "profitLoss": 0.0}},
                                                 {"accountId": "222", "balance": {"balance": 92.89, "deposit": 90.38, "profitLoss": 2.51, "available": 64.66}}]}}
    client._get = lambda path, params=None: answers[path]
    assert client.account_value() == {"valeur": 92.89, "latent": 2.51} and client.funds() == 64.66
    answers["/api/v1/accounts"] = {"accounts": [{"accountId": "222", "balance": {}}]}
    assert client.account_value() is None
    answers["/api/v1/accounts"] = {"accounts": [{"accountId": "222", "balance": {"balance": 100.0}}]}
    assert client.account_value() == {"valeur": 100.0, "latent": 0.0}
    answers["/api/v1/accounts"] = {"accounts": [{"accountId": "111", "balance": {"balance": 950.0}}]}   # le compte de la session n'est pas dans la liste
    assert client.account_value() is None and client.funds() is None
    # Mouvements d'argent : la tranche demandée part en UTC, et sans tranche une journée au plus.
    asked = []
    client._get = lambda path, params=None: asked.append((path, params)) or {"transactions": [{"size": "1"}]}
    paris = ZoneInfo("Europe/Paris")
    assert client.transactions(start=datetime(2026, 12, 8, tzinfo=paris), end=datetime(2026, 12, 8, 11, tzinfo=paris)) == [{"size": "1"}]
    assert asked[-1] == ("/api/v1/history/transactions", {"from": "2026-12-07T23:00:00", "to": "2026-12-08T10:00:00"})
    client.transactions(), client.transactions(7 * 86400)
    assert [params for _, params in asked[1:]] == [{"lastPeriod": 3600}, {"lastPeriod": 86400}]


def test_capital_client_needs_the_three_keys_of_the_environment(monkeypatch):
    from fast import capital

    for key in capital.ENV_KEYS:
        monkeypatch.setenv(key, key.lower())
    client = capital.client_from_env(account=None, pause=0)
    assert (client.api_key, client.identifier, client.password, client.pause) == ("capital_api_key", "capital_identifier", "capital_api_password", 0)
    monkeypatch.delenv("CAPITAL_API_PASSWORD")
    with pytest.raises(SystemExit, match="absente"):
        capital.client_from_env()


def test_observation_lets_every_order_through_even_when_the_account_cannot_be_read(tmp_path):
    from fast import guard

    ideas = [{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}]
    now = EXPLORE_START + timedelta(minutes=45)
    sent = {}
    for name in ("sans", "observe"):
        explore, cfg, broker, desk = explore_desk(tmp_path / name, ideas=ideas)
        said = []
        if name == "observe":   # ce faux compte ne sait pas donner sa valeur : toutes les protections du compte sont illisibles
            desk["guard"] = guard.Guard({**PROTECTIONS, "mode": "observe"}, broker, tmp_path / name, say=said.append)
        broker.price["US100"] = 100.5
        tape, book = quiet_tape(explore), {}
        explore.cycle(cfg, tape, book, [market_row("US100", 100.5, 0.02)], now, tmp_path / name, desk=desk)
        broker.price["US100"] = 101.0
        explore.cycle(cfg, tape, book, [market_row("US100", 101.0, 0.02)], now + timedelta(minutes=31), tmp_path / name, desk=desk)
        sent[name] = (broker.orders, explore.load_trades(tmp_path / name).fillna("").to_dict("records"))
    assert sent["observe"] == sent["sans"] and len(sent["sans"][0]) == 1 and len(sent["sans"][1]) == 1
    day = guard.load_ledger(tmp_path / "observe")["jours"]["2026-12-10"]
    assert day["ordres"] == 1 and day["demandes"] == 1 and day["refus"] == 1 and day["par_protection"]["perte du jour"] == 1
    assert len(said) == 1 and "ordre non bloqué" in said[0] and "protection illisible (AttributeError)" in said[0]

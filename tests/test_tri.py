"""Explorateur « Tri » (fast/tri.py) : séances fabriquées, résultats connus d'avance."""

import numpy as np
import pandas as pd

from fast import tri


def session_bars(days: int, seed: int = 0, drift_after_big_open: float = 0.0, volume_boost_every: int = 0) -> pd.DataFrame:
    """Bougies de 30 minutes d'une action américaine, séance seule (13 bougies de 9 h 30 à 15 h 30 à New York).
    Avec `volume_boost_every`, une séance sur n a une première demi-heure à gros volume et forte hausse, puis
    continue de monter de `drift_after_big_open` jusqu'à la clôture."""
    rng = np.random.default_rng(seed)
    rows, price = [], 100.0
    for d, day in enumerate(pd.bdate_range("2025-01-06", periods=days)):
        hot = bool(volume_boost_every) and d % volume_boost_every == volume_boost_every - 1
        price *= 1 + rng.normal(0, 0.004)              # écart de la nuit
        for slot in range(13):
            start = (day + pd.Timedelta(hours=9, minutes=30 + 30 * slot)).tz_localize("America/New_York").tz_convert("UTC")
            move = rng.normal(0, 0.002)
            if hot:
                move = 0.02 if slot == 0 else drift_after_big_open / 12 + rng.normal(0, 0.0005)
            close = price * (1 + move)
            rows.append((start, price, max(price, close) * 1.0005, min(price, close) * 0.9995, close, 5000.0 if hot and slot == 0 else 1000.0, 0.05))
            price = close
    return pd.DataFrame(rows, columns=["ts", *tri.KEPT]).set_index("ts")


def test_sessions_know_only_what_the_first_half_hour_shows():
    bars = session_bars(40, seed=1)
    days = tri.sessions(bars, "USD")
    day = days.index[-1]
    local = bars.tz_convert("America/New_York")
    today = local[local.index.normalize().tz_localize(None) == day]
    before = local[local.index.normalize().tz_localize(None) < day]
    assert np.isclose(days.loc[day, "open"], today["open"].iloc[0]) and np.isclose(days.loc[day, "first"], today["close"].iloc[0])
    assert np.isclose(days.loc[day, "gap"], today["open"].iloc[0] / before["close"].iloc[-1] - 1)
    assert np.isclose(days.loc[day, "rvol"], 1.0)                       # volume constant : pile l'habituel
    assert np.isclose(days.loc[day, "close"], today["close"].iloc[-1]) and np.isclose(days.loc[day, "later"], today["close"].iloc[4])
    assert np.isclose(days.loc[day, "spread"], 0.05 / today["close"].iloc[0])
    # Une séance trouée est écartée, et un écart achat-vente négatif du flux est remis à zéro.
    holed = bars.drop(bars.index[-10:-6]).assign(spread=-0.01)
    cut = tri.sessions(holed, "USD")
    assert day not in cut.index and (cut["spread"] == 0).all()
    assert tri.sessions(bars.iloc[:26], "USD") is None                   # trop peu de séances pour un volume habituel


def test_breakouts_follow_the_range_with_stop_and_target():
    top, bottom = np.array([102.0] * 6), np.array([100.0] * 6)           # milieu 101 : risque 1, objectif à 103 (ou 99 à la baisse)
    highs = np.array([[101.5, 102.5, 103.2, 103.0], [101.5, 102.5, 102.6, 102.4], [102.5, 102.4, 103.5, 103.0],
                      [101.0, 101.5, 101.8, 101.9], [102.5, 101.0, 100.5, 100.2], [101.0, 100.5, 99.5, 98.5]])
    lows = np.array([[100.5, 101.2, 102.1, 102.5], [100.5, 101.5, 100.8, 101.5], [101.5, 101.8, 100.9, 102.0],
                     [100.2, 100.5, 100.9, 101.0], [99.5, 100.2, 99.9, 99.8], [100.2, 99.5, 98.9, 98.0]])
    closes = np.array([[101.0, 102.3, 103.1, 102.8], [101.0, 102.2, 101.2, 102.0], [102.2, 102.0, 103.0, 102.9],
                       [100.8, 101.2, 101.5, 101.6], [100.0, 100.4, 100.0, 100.1], [100.5, 99.8, 99.0, 98.2]])
    spreads = np.full(highs.shape, 0.002)
    result, cost, open_ended = tri.breakouts(top, bottom, highs, lows, closes, spreads)
    assert np.isclose(result[0], 103 / 102 - 1) and np.isclose(open_ended[0], 102.8 / 102 - 1)      # objectif touché ; sans objectif : clôture
    assert np.isclose(result[1], 101 / 102 - 1) and np.isclose(open_ended[1], 101 / 102 - 1)        # stop
    assert np.isclose(result[2], 101 / 102 - 1)                                                     # stop et objectif dans la même demi-heure : le stop d'abord
    assert np.isnan(result[3]) and np.isnan(cost[3])                                                # jamais sorti de la plage
    assert np.isclose(result[4], 101 / 102 - 1) and np.isclose(open_ended[4], 101 / 102 - 1)        # les deux côtés cassés dans la même demi-heure : stoppé au milieu
    assert np.isclose(result[5], 1 - 99 / 100) and np.isclose(open_ended[5], 1 - 98.2 / 100)        # cassure par le bas, objectif à 99
    assert np.isclose(cost[0], 0.002)


def test_pick_keeps_the_cheapest_long_listed_stocks(tmp_path):
    index = pd.date_range("2025-01-01", periods=300, freq="B", tz="UTC")
    make = lambda price, spread, volume=100.0, n=300: pd.DataFrame(
        {"open": price, "high": price, "low": price, "close": price, "volume": volume, "spread": spread}, index=index[:n])
    for epic, frame in {"TIGHT": make(50.0, 0.02), "WIDE": make(50.0, 0.20), "DEAR": make(50.0, 0.40), "PENNY": make(1.0, 0.0001),
                        "NEW": make(50.0, 0.01, n=100), "QUIET": make(50.0, 0.01, volume=0.0)}.items():
        tri.save(frame, tmp_path / f"{epic}.csv.gz")
    assert tri.pick(tmp_path, 10) == ["TIGHT", "WIDE"]      # DEAR dépasse 0,5 % d'écart, PENNY est sous 3, NEW trop récente, QUIET sans volume
    assert tri.pick(tmp_path, 1) == ["TIGHT"]


def test_fetch_resumes_where_it_stopped(tmp_path, capsys):
    asked = []

    class Feed:
        def all_markets(self):
            return [{"epic": "AAA", "instrumentType": "SHARES"}, {"epic": "BBB", "instrumentType": "SHARES"}, {"epic": "GOLD", "instrumentType": "COMMODITIES"}]

        def market(self, epic):
            return {"instrument": {"name": epic, "currency": "USD" if epic == "AAA" else "SEK", "type": "SHARES"}}

        def candles(self, epic, resolution, start, end):
            asked.append((epic, resolution))
            n = 300 if resolution == "DAY" else 5
            index = pd.date_range(end - pd.Timedelta(days=n), periods=n, freq="D" if resolution == "DAY" else "30min")
            return pd.DataFrame({"open": 10.0, "high": 10.0, "low": 10.0, "close": 10.0, "volume": 5.0, "spread": 0.01}, index=index)

    now = pd.Timestamp("2026-12-12 12:00", tz="UTC")
    tri.fetch([Feed()], tmp_path, now, top=5, months=2, budget_minutes=-1)       # pas de temps : rien n'est téléchargé
    assert asked == [] and "2 restent" in capsys.readouterr().out
    tri.fetch([Feed(), Feed()], tmp_path, now, top=5, months=2, stagger=0)
    assert sorted(asked) == [("AAA", "DAY"), ("AAA", "MINUTE_30"), ("BBB", "DAY")]   # BBB : devise sans séance connue, pas de 30 minutes
    assert list(tri.load(tmp_path)) == ["AAA"] and tri.load(tmp_path)["AAA"][1] == "USD"
    tri.fetch([Feed()], tmp_path, now, top=5, months=2)
    assert len(asked) == 3                                                         # tout est déjà là : rien n'est redemandé


def test_shared_retries_a_network_failure_and_gives_up_on_a_refusal(capsys):
    from fast.capital import CapitalError
    seen = []

    def work(client, job):
        seen.append(job)
        if job == "coupure" and seen.count(job) < 3:
            raise ConnectionError("réseau")
        if job == "refus":
            raise CapitalError("HTTP 404")

    assert tri.shared(["client"], ["coupure", "refus", "bon"], work, retry_wait=0) == []
    assert seen == ["coupure", "coupure", "coupure", "refus", "bon"]
    out = capsys.readouterr().out
    assert "essai 2 sur 3" in out and "refus : HTTP 404" in out


def test_study_finds_a_planted_edge_on_sorted_stocks_and_not_elsewhere():
    stocks = {f"HOT{i}": (session_bars(260, seed=i, drift_after_big_open=0.012, volume_boost_every=6 + i), "USD") for i in range(4)}
    stocks |= {f"DULL{i}": (session_bars(260, seed=10 + i), "USD") for i in range(8)}
    days = tri.table(stocks)
    result, info = tri.study(days)
    assert info["stocks"] == 12 and info["currencies"] == {"USD": 12} and info["first"] < info["cut"] < info["last"]
    row = lambda sort, way, side, top=5: result[(result["tri"] == sort) & (result["facon"] == way) & (result["sens"] == side)
                                                & (result["gardees"] == top)].iloc[0]
    follow = "sens de la première demi-heure, jusqu'à la clôture"
    found = row("volume", follow, "suivre")
    assert found["confirmee"] and found["brut_pct"] > 0.8 and found["sel_gain_tri"] > 0.5 and found["ctl_gain_tri"] > 0.5
    plain = row("aucun", follow, "suivre", top=0)
    assert not plain["retenue"] and abs(plain["brut_pct"]) < 0.3
    assert not row("volume", follow, "contre")["retenue"]
    assert result[(result["facon"].str.startswith("cassure")) & (result["sens"] == "contre")].empty
    text = tri.to_markdown(result, info, days)
    assert "12 actions" in text and "| volume anormal | 5 | suivre |" in text and "repère" in text and "—" not in text
    assert "Aucune séance" in tri.to_markdown(result.iloc[0:0], info, days)

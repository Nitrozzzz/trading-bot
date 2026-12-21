import numpy as np
import pandas as pd
import pytest

from fast import fvg, orb

SPREAD = 0.02
OPEN = "2026-10-19 13:30"   # 9 h 30 à New York (heure d'été)


def session(closes, start=OPEN, spread=SPREAD, flip=None, wick=0.0):
    """Une séance à la minute à partir de ses clôtures : chaque bougie ouvre à la clôture d'avant."""
    closes = np.asarray(closes, float)
    opens = np.r_[closes[0], closes[:-1]]
    high, low = np.maximum(opens, closes) + wick, np.minimum(opens, closes) - wick
    if flip:
        opens, closes, high, low = flip - opens, flip - closes, flip - low, flip - high
    index = pd.date_range(start, periods=len(closes), freq="min", tz="UTC")
    return pd.DataFrame({"open": opens, "high": high, "low": low, "close": closes, "spread": spread}, index=index)


def day(after, minutes=390):
    """Plage de 99 à 101 sur les 15 premières minutes, puis `after`, puis le cours ne bouge plus jusqu'à 16 h."""
    opening = [100, 101, 100, 99, 100] * 3
    path = opening + list(after)
    return path + [path[-1]] * (minutes - len(path))


def video(trades, sens="achat"):
    return trades[(trades["idee"] == orb.VIDEO_RULE) & (trades["sens"] == sens)]


def run(bars, plan=orb.STOCKS, **kwargs):
    return orb.trades_of(bars, 1, plan, "TEST", "SHARES", **kwargs)


def test_buys_the_first_five_minute_close_above_the_range_with_stop_at_the_middle_and_target_at_one_risk():
    # Bougie de 9 h 45 : clôture à 100,8, dans la plage. Bougie de 9 h 50 : clôture à 102, au-dessus. Puis la hausse.
    after = [100.2, 100.4, 100.6, 100.7, 100.8, 101.0, 101.4, 101.6, 101.8, 102.0, 102.5, 103.0, 104.5, 104.0]
    trades, skipped = run(session(day(after)))
    trade = video(trades).iloc[0]
    assert skipped == 0 and len(video(trades)) == 1
    assert (trade["bas"], trade["haut"]) == (99.0, 101.0)
    assert trade["ouverture_utc"] == pd.Timestamp("2026-10-19 13:55", tz="UTC")     # 9 h 55 à New York
    assert trade["cloture"] == pytest.approx(102.0)
    assert trade["entree"] == pytest.approx(102.0 + SPREAD / 2)                      # achat au prix vendeur
    assert trade["stop"] == pytest.approx(100.0)                                     # milieu de la plage
    assert trade["objectif"] == pytest.approx(104.0)                                 # 102 + (102 - 100)
    assert trade["issue"] == "objectif" and trade["sortie"] == pytest.approx(104.0)
    assert trade["resultat_pct"] == pytest.approx((104.0 - 102.01) / 102.01 * 100)
    assert trade["r"] == pytest.approx((104.0 - 102.01) / 2.0)


def test_leaves_at_the_stop_when_the_price_falls_back_to_the_middle_of_the_range():
    after = [101.5] * 4 + [102.0] + [101.0, 100.5, 99.9, 99.0]
    trade = video(run(session(day(after)))[0]).iloc[0]
    assert trade["issue"] == "stop" and trade["sortie"] == pytest.approx(100.0)
    assert trade["r"] == pytest.approx((100.0 - 102.01) / 2.0)                       # un peu plus qu'un risque : l'écart est payé


def test_a_candle_that_opens_under_the_stop_leaves_at_its_open_not_at_the_stop():
    bars = session(day([101.5] * 4 + [102.0, 101.9]))
    gap = bars.index[21]
    bars.loc[gap, ["open", "high", "low", "close"]] = [99.5, 99.6, 99.4, 99.5]
    trade = video(run(bars)[0]).iloc[0]
    assert trade["issue"] == "stop" and trade["sortie"] == pytest.approx(99.5 - SPREAD / 2)


def test_everything_is_closed_five_minutes_before_the_end_of_the_session():
    after = [101.5] * 4 + [102.0] + [102.5] * 365 + [103.0] * 5     # la hausse des 5 dernières minutes arrive trop tard
    trades, _ = run(session(day(after)))
    trade = video(trades).iloc[0]
    assert trade["issue"] == "fin de séance"
    assert trade["fermeture_utc"] == pd.Timestamp("2026-10-19 19:55", tz="UTC")      # 15 h 55 à New York
    assert trade["sortie"] == pytest.approx(102.5 - SPREAD / 2)                      # vente au prix acheteur
    # Les deux versions ne diffèrent que par l'objectif : ici aucune ne l'a touché.
    assert set(trades[trades["sens"] == "achat"]["issue"]) == {"fin de séance"}


def test_the_version_without_target_keeps_the_position_past_the_target():
    after = [101.5] * 4 + [102.0, 103.0, 104.5, 106.0]
    trades, _ = run(session(day(after)))
    kept = trades[(trades["idee"] != orb.VIDEO_RULE) & (trades["sens"] == "achat")].iloc[0]
    assert video(trades).iloc[0]["issue"] == "objectif"
    assert kept["issue"] == "fin de séance" and kept["sortie"] == pytest.approx(106.0 - SPREAD / 2)


def test_a_wick_above_the_range_is_not_a_signal_only_a_five_minute_close_is():
    after = [100.5, 101.8, 100.5, 100.4, 100.3] * 6       # dépasse 101 dans la bougie, clôture dessous
    assert run(session(day(after)))[0].empty


def test_no_entry_on_a_candle_that_closes_at_the_closing_time():
    quiet = day([100.5] * 370)                # la plage tient jusqu'à 15 h 50
    quiet[-10:] = [100.5, 100.6, 100.8, 101.0, 102.0] + [102.0] * 5     # la bougie de 15 h 50 clôture au-dessus, à 15 h 55
    assert run(session(quiet))[0].empty


def test_the_sale_is_the_mirror_of_the_purchase():
    after = [100.2, 100.4, 100.6, 100.7, 100.8, 101.0, 101.4, 101.6, 101.8, 102.0, 102.5, 103.0, 104.5, 104.0]
    up = video(run(session(day(after)))[0]).iloc[0]
    down = video(run(session(day(after), flip=200.0))[0], "vente").iloc[0]
    assert down["issue"] == up["issue"] == "objectif"
    assert down["entree"] == pytest.approx(200.0 - up["entree"])                     # vente au prix acheteur
    assert down["stop"] == pytest.approx(100.0) and down["objectif"] == pytest.approx(96.0)
    assert down["r"] == pytest.approx(up["r"])
    assert video(run(session(day(after), flip=200.0))[0]).empty                      # aucune clôture au-dessus de la plage


def test_no_trade_when_the_opening_range_is_mostly_missing():
    bars = session(day([101.5] * 4 + [102.0, 104.5]))
    assert run(bars.drop(bars.index[3:15]))[0].empty       # 3 minutes sur 15
    assert run(bars.drop(bars.index[0:3]))[0].empty        # la séance commence à 9 h 33
    assert len(video(run(bars.drop(bars.index[5:8]))[0])) == 1


def test_a_signal_with_a_stop_closer_than_three_spreads_is_dropped_and_counted():
    after = [101.5] * 4 + [102.0, 104.5]
    trades, skipped = run(session(day(after), spread=0.8))     # risque de 2 pour un écart de 0,8
    assert trades.empty and skipped == 1


def test_the_entry_does_not_depend_on_what_happens_afterwards():
    after = [101.5] * 4 + [102.0, 102.5, 103.0, 104.5]
    full = video(run(session(day(after)))[0]).iloc[0]
    cut = video(run(session(day(after)).iloc[:21])[0]).iloc[0]       # les cours s'arrêtent une minute après l'entrée
    assert (cut["ouverture_utc"], cut["entree"], cut["stop"], cut["objectif"]) == (full["ouverture_utc"], full["entree"], full["stop"], full["objectif"])


def test_sessions_follow_local_time_through_the_winter_clock_change():
    after = [101.5] * 4 + [102.0, 104.5]
    winter = run(session(day(after), start="2026-12-07 14:30"))[0]         # 9 h 30 à New York, heure d'hiver
    assert video(winter).iloc[0]["ouverture_utc"] == pd.Timestamp("2026-12-07 14:50", tz="UTC")
    assert run(session(day(after), start="2026-12-07 13:30"))[0].empty      # 8 h 30 : la séance trouvée commence trop tard


def test_round_the_clock_markets_are_played_on_three_sessions_and_indices_on_their_exchange():
    assert [name for name, *_ in orb.sessions("EURUSD", "CURRENCIES")] == ["Asie", "Londres", "New York"]
    assert orb.sessions("TSLA", "SHARES") == orb.STOCKS
    assert orb.sessions("DE40", "INDICES") == [("Europe", orb.PARIS, "09:00", "17:30")]
    assert orb.sessions("INCONNU", "INDICES") == []


def test_half_hour_version_uses_the_first_bar_as_the_range_and_closes_with_the_last_bar():
    # 13 bougies de 30 minutes, de 9 h 30 à 15 h 30 à New York.
    rows = [(100, 101, 99, 100.5), (100.5, 102.2, 100.4, 102.0), (102.0, 103.0, 101.8, 102.8)] + [(102.8, 103.2, 102.6, 103.0)] * 10
    index = pd.date_range("2026-10-19 13:30", periods=len(rows), freq="30min", tz="UTC")
    bars = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index).assign(spread=SPREAD)
    plan = orb.half_hour_plan("TSLA")
    assert plan == [("New York", orb.NY, "09:30", "16:00")]
    trades, _ = orb.trades_of(bars, 30, plan, "TSLA", "SHARES", range_min=30, step=30, flat_before=0)
    trade = video(trades).iloc[0]
    assert trade["ouverture_utc"] == pd.Timestamp("2026-10-19 14:30", tz="UTC")     # clôture de la bougie de 10 h
    assert trade["stop"] == pytest.approx(100.0) and trade["objectif"] == pytest.approx(104.0)
    assert trade["issue"] == "fin de séance" and trade["fermeture_utc"] == pd.Timestamp("2026-10-19 20:00", tz="UTC")
    assert [name for name, *_ in orb.half_hour_plan("GOLD")] == ["Asie", "Londres", "New York"]


def test_report_tells_the_rule_and_reads_trades_by_day():
    after = [101.5] * 4 + [102.0, 104.5]
    days = pd.bdate_range("2026-09-07", periods=40)      # 40 séances, toutes en heure d'été à New York
    parts = [run(session(day(after if i % 2 else [101.5] * 4 + [102.0, 99.0]), start=f"{d:%Y-%m-%d} 13:30"))[0] for i, d in enumerate(days)]
    trades = pd.concat(parts, ignore_index=True)
    review = {"bucket_minutes": 15, "min_groups": 30, "cut_t": -2.0, "keep_t": 2.0}
    text = orb.to_markdown(pd.DataFrame(), trades, None, review, {"minute": 1, "ecartes_minute": 0})
    assert "plage d'ouverture" in text and "Action par action" in text and "| TEST | 40 | 40 |" in text
    table = pd.DataFrame(fvg.table(trades, ["idee", "sens", "classe"], review, fvg.halves(trades)[0], orb.measure))
    row = table[(table["idee"] == orb.VIDEO_RULE) & (table["sens"] == "achat")].iloc[0]
    assert row["trades"] == 40 and row["groupes"] == 40 and row["gagnants"] == pytest.approx(0.5)


def test_the_t_reads_each_day_as_one_trial_on_the_sum_of_its_trades():
    stamps = pd.to_datetime(["2026-10-05 14:00", "2026-10-05 15:00", "2026-10-06 14:00", "2026-10-07 14:00"], utc=True)
    trades = pd.DataFrame({"ouverture_utc": stamps, "resultat_pct": [1.0, 1.0, -1.0, 0.5], "brut_pct": [1.1, 1.1, -0.9, 0.6],
                           "ecart_pct": 0.1, "r": [1.0, 1.0, -1.0, 0.5]})
    review = {"bucket_minutes": 15, "min_groups": 3, "cut_t": -2.0, "keep_t": 2.0}
    row = orb.measure(trades, review, pd.Timestamp("2026-10-06 12:00", tz="UTC"))
    daily = np.array([2.0, -1.0, 0.5])                           # trois jours, pas quatre essais
    assert row["trades"] == 4 and row["groupes"] == 3
    assert row["t"] == pytest.approx(daily.mean() / (daily.std(ddof=1) / np.sqrt(3)))
    assert row["net_pct"] == pytest.approx(0.375) and row["verdict"] == "rien de net"
    assert (row["net_debut_pct"], row["net_fin_pct"]) == (pytest.approx(1.0), pytest.approx(-0.25))
    assert orb.measure(trades, {**review, "min_groups": 30}, stamps[0])["verdict"] == "trop tôt"

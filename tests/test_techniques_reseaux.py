"""La famille « reseaux » : séance de bourse à l'heure locale, VWAP ancré, trou de 9 h 30, Supertrend et bougies de
4 heures, Ichimoku, cassure d'une action meneuse (demi-vente, stop au prix d'entrée), Holy Grail (réentrée, version
Pineify), bandes VWAP."""

import dataclasses

import numpy as np
import pandas as pd

from fast import traders
from fast.techniques import indicators as ind
from fast.techniques import reseaux
from tests.test_techniques import changed, market, prices, settled
from tests.test_techniques_cassures import mirror
from tests.test_techniques_nuit import at, flat, local, only

NY = reseaux.NY


def put(b, when, rows, zone=NY):
    """Pose des bougies (ouverture, haut, bas, clôture) à partir de cette heure ; rend la place de la première."""
    i = at(b, when, zone)
    for k, row in enumerate(rows):
        b.o[i + k], b.h[i + k], b.l[i + k], b.c[i + k] = row
    return i


def daily(rows, epic="NVDA", kind="SHARES"):
    index = pd.bdate_range("2025-03-03", periods=len(rows), tz="UTC")
    frame = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index, dtype=float).assign(spread=0.0)
    return traders.bars_of(frame, epic, kind, 1440)


# --- La séance de bourse et son VWAP ----------------------------------------------------

def test_the_cash_session_follows_local_time_and_can_stop_before_the_close():
    b = flat("US100", 1, "2026-10-26", "2026-11-07")                          # New York passe à l'heure d'hiver le 1er novembre
    s, spots = reseaux.cash(b)
    assert len(s) == 10 * 390 and (b.tmin[spots] == s.tmin).all()
    assert set(t[4:] for t in local(s, np.flatnonzero(s.first))) == {"09:30"} and set(t[4:] for t in local(s, np.flatnonzero(s.last))) == {"15:59"}
    early, _ = reseaux.cash(b, early=1)
    assert set(t[4:] for t in local(early, np.flatnonzero(early.last))) == {"15:58"}         # fermée à 15 h 59
    five, _ = reseaux.cash(flat("US100", 5, "2026-11-02", "2026-11-07"), early=5)
    assert len(five) == 5 * 77 and set(t[4:] for t in local(five, np.flatnonzero(five.last))) == {"15:50"}
    german, _ = reseaux.cash(flat("DE40", 1, "2026-10-19", "2026-10-31"))     # l'Europe change d'heure le 25 octobre
    assert len(german) == 10 * 510 and set(t[4:] for t in local(german, np.flatnonzero(german.last), "Europe/Berlin")) == {"17:29"}
    half = flat("US100", 30, "2026-11-02", "2026-11-07")
    assert reseaux.cash(half)[0] is half                                      # déjà découpées en séances


def test_the_cash_session_skips_the_days_the_exchange_is_closed():
    b = flat("US100", 1, "2026-11-25", "2026-11-28")                          # jeudi 26 novembre 2026 : Thanksgiving, le courtier cote quand même
    s, spots = reseaux.cash(b)
    assert len(s) == 2 * 390 and set(t[:3] for t in local(s, np.arange(len(s)))) == {"Wed", "Fri"} and (b.tmin[spots] == s.tmin).all()
    half = flat("US100", 30, "2026-11-25", "2026-11-28")
    for k in "ohlc":
        getattr(half, k)[:] = 100 + np.arange(len(half))                      # toujours au-dessus du VWAP : un achat par séance
    assert len(half) == 3 * 13 and len(reseaux.cash(half)[0]) == 2 * 13
    plan = reseaux.vwap_trend(half)
    assert local(half, np.flatnonzero(plan["buy_open"]))[::11] == ["Wed 10:30", "Fri 10:30"] and local(half, np.flatnonzero(plan["last"])) == ["Wed 15:30", "Fri 15:30"]
    german = flat("DE40", 30, "2026-11-25", "2026-11-28")
    assert reseaux.cash(german)[0] is german                                  # Francfort ouvre ce jour-là...
    assert len(reseaux.cash(flat("DE40", 30, "2026-04-02", "2026-04-08"))[0]) == 2 * 17   # ...mais ferme le vendredi saint et le lundi de Pâques


def test_spread_puts_a_session_plan_back_on_every_bar():
    plan = reseaux.spread({"buy_open": np.array([True, False]), "stop_long": np.array([1.0, 2.0]), "target_r": 4.0}, np.array([1, 3]), 5)
    assert list(plan["buy_open"]) == [False, True, False, False, False] and plan["target_r"] == 4.0
    assert np.array_equal(plan["stop_long"], [np.nan, 1.0, np.nan, 2.0, np.nan], equal_nan=True)


def test_vwap_restarts_each_day_weighs_by_volume_and_reads_nothing_ahead():
    index = pd.DatetimeIndex(["2026-11-02 14:30", "2026-11-02 15:00", "2026-11-02 15:30", "2026-11-03 14:30", "2026-11-03 15:00"], tz="UTC")
    frame = pd.DataFrame({"open": [10, 10, 10, 20, 20], "high": [12, 14, 13, 22, 26], "low": [9, 10, 8, 18, 22], "close": [12, 12, 9, 20, 24],
                          "spread": 0.0, "volume": [1, 3, 2, 5, 5]}, index=index, dtype=float)
    s = traders.bars_of(frame, "US100", "INDICES", 30, np.array([1, 1, 1, 2, 2]))
    line, sd = reseaux.vwap(s)                                                # cours typiques : 11, 12, 10 puis 20, 24
    assert np.allclose(line, [11, 47 / 4, 67 / 6, 20, 22])
    assert np.allclose(sd, [0, (553 / 4 - (47 / 4) ** 2) ** 0.5, (753 / 6 - (67 / 6) ** 2) ** 0.5, 0, 2])
    same, _ = reseaux.vwap(s, weighted=False)
    assert np.allclose(same, [11, 11.5, 11, 20, 22])
    assert np.allclose(reseaux.vwap(dataclasses.replace(s, v=np.full(5, np.nan)))[0], same)   # pas de volume : chaque bougie pèse autant
    later = dataclasses.replace(s, h=np.array([12, 14, 99, 22, 26.0]), c=np.array([12, 12, 9, 20, 99.0]))
    assert np.allclose(reseaux.vwap(later)[0][[0, 1, 3]], [11, 47 / 4, 20])       # une bougie ne change que la suite de sa journée


def test_vwap_trend_skips_the_first_bar_turns_at_the_next_open_and_ends_flat():
    b = flat("US100", 30, "2026-11-02", "2026-11-04")
    i = at(b, "2026-11-02 09:30")
    for k, close in enumerate([101, 102, 103, 104, 100, 99, 98, 97, 96, 95, 94, 93, 92]):   # VWAP : 101, 101,5, 102, 102,5, 102...
        b.o[i + k] = b.h[i + k] = b.l[i + k] = b.c[i + k] = close
    book = traders.play(b, reseaux.vwap_trend(b))
    # 9 h 30 sautée ; 10 h clôture au-dessus : achat à 10 h 30 ; 11 h 30 clôture dessous : retournée à 12 h ; à plat à 16 h
    assert local(b, book["entry"]) == ["Mon 10:30", "Mon 12:00"] and local(b, book["exit"]) == ["Mon 12:00", "Mon 15:30"]
    assert list(book["way"]) == [1, -1] and list(book["price_in"]) == [103, 99] and list(book["price_out"]) == [99, 92]
    assert list(book["out"] - book["minute"]) == [90, 240]
    for k, close in enumerate([100, 104, 104, 104, 104, 103, 103, 90, 90, 90, 90, 90, 90]):  # VWAP de midi : 619 / 6, soit 103,17
        b.o[i + k] = b.h[i + k] = b.l[i + k] = b.c[i + k] = close
    assert local(b, traders.play(b, reseaux.vwap_trend(b))["exit"][:1]) == ["Mon 12:30"]    # 103 clôture sous le VWAP : retournée
    kept = traders.play(b, reseaux.vwap_trend(b, band=0.01))                 # à moins de 1 % du VWAP : l'achat est gardé jusqu'à la chute
    assert local(b, kept["entry"]) == ["Mon 10:30", "Mon 13:30"] and list(kept["way"]) == [1, -1]
    m = mirror(b)                                                            # le miroir : la vente est gardée de même, jusqu'à la hausse
    sold = traders.play(m, reseaux.vwap_trend(m, band=0.01))
    assert local(m, sold["entry"]) == ["Mon 10:30", "Mon 13:30"] and list(sold["way"]) == [-1, 1]


def test_vwap_trend_on_minute_bars_waits_a_minute_and_is_flat_at_one_to_four():
    b = flat("US100", 1, "2026-11-02", "2026-11-04")
    i, z = at(b, "2026-11-02 09:30"), at(b, "2026-11-02 16:10")
    for k in "ohlc":
        getattr(b, k)[i:z] = 100 + 0.01 * np.arange(z - i)                    # hausse régulière : toujours au-dessus du VWAP
    book = traders.play(b, reseaux.vwap_trend(b))
    assert local(b, book["entry"]) == ["Mon 09:32"] and local(b, book["exit"]) == ["Mon 15:58"]   # signal de 9 h 31, vendu à 15 h 59
    assert int(book["out"][0]) == int(b.tend[at(b, "2026-11-02 15:58")]) and list(book["why"]) == ["fin de séance"]


def fade_day():
    """Trois séances de 30 minutes ; le troisième jour, une bougie de rejet sur la bande basse à 11 h."""
    b = flat("US500", 30, "2026-11-02", "2026-11-05")
    i = put(b, "2026-11-04 09:30", [(100, 100.5, 99.5, 100), (100, 100.5, 99.5, 100), (100, 100.5, 99.5, 100),
                                    (99.1, 99.6, 98.4, 99.3),                 # mèche basse 0,7, corps 0,2, clôture en hausse
                                    (99.3, 99.9, 99.2, 99.8)])
    for k in "ohlc":
        getattr(b, k)[i + 5:i + 13] = 99.8
    return b, i


def test_vwap_fade_buys_a_rejection_candle_on_the_lower_band_and_aims_at_the_vwap():
    b, i = fade_day()
    line, sd = reseaux.vwap(b)
    assert np.isclose(line[i + 3], (300 + 99.1) / 4) and b.l[i + 3] <= line[i + 3] - 2 * sd[i + 3]
    plan = reseaux.vwap_fade(b)
    assert list(np.flatnonzero(plan["buy_open"])) == [i + 4] and not plan["sell_open"].any()
    assert np.isclose(plan["stop_long"][i + 4], 98.4 - ind.atr(b.h, b.l, b.c, 14)[i + 3]) and np.isclose(plan["target_long"][i + 4], line[i + 3])
    book = traders.play(b, plan)
    assert list(book["price_in"]) == [99.3] and np.allclose(book["price_out"], line[i + 3]) and list(book["why"]) == ["objectif"]
    m = mirror(b)                                                             # le miroir : rejet sur la bande haute, vente à l'ouverture suivante
    sold = reseaux.vwap_fade(m)
    assert list(np.flatnonzero(sold["sell_open"])) == [i + 4] and not sold["buy_open"].any()
    assert np.isclose(sold["stop_short"][i + 4], 200 - plan["stop_long"][i + 4]) and np.isclose(sold["target_short"][i + 4], 200 - line[i + 3])
    short = traders.play(m, sold)
    assert list(short["way"]) == [-1.0] and np.allclose(short["price_out"], 200 - line[i + 3]) and list(short["why"]) == ["objectif"]
    b.c[i + 3] = 99.0                                                         # clôture en baisse : plus de rejet
    assert not reseaux.vwap_fade(b)["buy_open"].any()
    first, i = fade_day()
    put(first, "2026-11-04 09:30", [(98.9, 101, 98, 99)])                     # mèche basse, clôture en hausse sous le VWAP (99,33)...
    assert first.c[i] < reseaux.vwap(first)[0][i] and not reseaux.vwap_fade(first)["buy_open"][i + 1]   # ...mais dans la première demi-heure


def test_the_usual_vwap_fade_rests_a_limit_on_the_band_known_at_the_open():
    b, i = fade_day()
    put(b, "2026-11-04 10:00", [(100, 101.5, 99.9, 100.6), (100.6, 100.8, 100.0, 100.2), (100.2, 100.3, 99.6, 99.7), (99.7, 100.6, 99.65, 100.5)])
    line, sd = reseaux.vwap(b)
    plan = reseaux.vwap_fade(b, rule="usual")
    assert np.isnan(plan["buy_limit"][i]) and np.isclose(plan["buy_limit"][i + 3], (line - 2 * sd)[i + 2])
    assert np.isclose(plan["stop_long"][i + 3], (line - 3 * sd)[i + 2]) and np.isclose(plan["sell_limit"][i + 3], (line + 2 * sd)[i + 2])
    assert np.isclose(plan["stop_short"][i + 3], (line + 3 * sd)[i + 2])
    book = traders.play(b, plan)                                              # 11 h descend sur la bande basse ; 11 h 30 rejoint le VWAP connu à l'entrée
    assert list(book["entry"][:1]) == [i + 3] and np.isclose(book["price_in"][0], (line - 2 * sd)[i + 2])
    assert list(book["exit"][:1]) == [i + 4] and np.isclose(book["price_out"][0], line[i + 2])


# --- Le trou de 9 h 30 ------------------------------------------------------------------

def gap_day(third=(100.8, 101.0, 100.6, 100.9), when="2026-11-02 09:31"):
    """Une séance d'une minute : trois bougies à partir de `when` (la troisième au choix), un retour à 100,3 à 10 h 30,
    puis une envolée à 13 h."""
    b = flat("US100", 1, "2026-11-02", "2026-11-04", spread=0.01)
    i = put(b, when, [(100, 100.2, 99.9, 100.1), (100.1, 100.9, 100.0, 100.8), third])
    end = at(b, "2026-11-02 15:59") + 1
    for k in "ohlc":
        getattr(b, k)[i + 3:end] = third[3]
    j = put(b, "2026-11-02 10:30", [(third[3], third[3], 100.3, 100.5)])
    for k in "ohlc":
        getattr(b, k)[j + 1:end] = 100.5
    j = put(b, "2026-11-02 13:00", [(100.5, 102.5, 100.5, 102.4)])
    for k in "ohlc":
        getattr(b, k)[j + 1:end] = 102.4
    return b, i


def test_the_open_gap_is_bought_at_its_middle_with_the_stop_under_the_middle_candle():
    b, i = gap_day()                                                          # haut de la première 100,2, bas de la troisième 100,6
    plan = reseaux.open_gap(b)
    assert np.isnan(plan["buy_limit"][i + 2]) and np.isclose(plan["buy_limit"][i + 3], 100.4) and plan["stop_long"][i + 3] == 100.0
    assert np.isnan(plan["sell_limit"]).all() and plan["target_r"] == 4.0 and plan["max_per_day"] == 1
    live = np.flatnonzero(~np.isnan(plan["buy_limit"]))
    assert local(b, live[[0, -1]]) == ["Mon 09:34", "Mon 15:59"]              # l'ordre reste posé jusqu'à la fin de la séance, pas le lendemain
    book = traders.play(b, plan)
    assert local(b, book["entry"]) == ["Mon 10:30"] and local(b, book["exit"]) == ["Mon 13:00"]
    assert np.allclose(book["price_in"], 100.4) and np.allclose(book["price_out"], 100.4 + 4 * 0.4) and list(book["why"]) == ["objectif"]


def test_the_open_gap_needs_the_first_half_hour_the_direction_of_the_open_and_unbroken_candles():
    late, _ = gap_day(when="2026-11-02 09:58")                                # la troisième bougie ferme à 10 h 01
    assert np.isnan(reseaux.open_gap(late)["buy_limit"]).all()
    b, i = gap_day()
    b.o[at(b, "2026-11-02 09:30")] = 101.5                                    # le cours est sous l'ouverture de 9 h 30 : un trou haussier ne compte pas
    assert np.isnan(reseaux.open_gap(b)["buy_limit"]).all()
    b, i = gap_day()
    keep = np.ones(len(b), dtype=bool)
    keep[i + 1] = False                                                       # une minute manque entre les trois bougies
    cut = only(b, keep)
    assert np.isnan(reseaux.open_gap(cut)["buy_limit"]).all()
    down, i = gap_day()
    for k in "ohlc":
        getattr(down, k)[:] = 200 - getattr(down, k)
    down.h[:], down.l[:] = down.l.copy(), down.h.copy()                       # le miroir : trou baissier sous l'ouverture
    plan = reseaux.open_gap(down)
    assert np.isclose(plan["sell_limit"][i + 3], 99.6) and plan["stop_short"][i + 3] == 100.0 and np.isnan(plan["buy_limit"]).all()
    book = traders.play(down, plan)
    assert list(book["way"]) == [-1] and np.allclose(book["price_out"], 99.6 - 4 * 0.4)


def test_only_the_first_gap_of_the_day_counts():
    b, i = gap_day()
    put(b, "2026-11-02 09:40", [(100.9, 101.0, 100.8, 100.9), (100.9, 101.9, 100.9, 101.8), (101.8, 102.0, 101.5, 101.9)])   # second trou, plus haut
    plan = reseaux.open_gap(b)
    assert set(np.round(plan["buy_limit"][~np.isnan(plan["buy_limit"])], 6)) == {100.4}


# --- Supertrend et Ichimoku -------------------------------------------------------------

def test_supertrend_ratchets_its_lines_and_turns_on_a_close_beyond_the_previous_one():
    h = np.array([10, 11, 12, 13, 14, 15, 12, 10, 9, 13, 16.0])
    l, c = h - 2, h - 1
    # ATR(2) : 2 jusqu'à la bougie 5, puis 3, 3, 2,5, 3,75. Ligne basse montée à 12 à la bougie 5 : la clôture de 11 à la
    # bougie 6 retourne à la baisse. Ligne haute descendue à 10,5 à la bougie 8 : la clôture de 12 à la bougie 9 retourne.
    assert list(reseaux.supertrend(h, l, c, 2, 1.0)) == [0, 1, 1, 1, 1, 1, -1, -1, -1, 1, 1]
    index = pd.bdate_range("2025-03-03", periods=len(h), tz="UTC")
    frame = pd.DataFrame({"open": c, "high": h, "low": l, "close": c, "spread": 0.0}, index=index)
    b = traders.bars_of(frame, "GOLD", "COMMODITIES", 1440)
    side = reseaux.supertrend(b.h, b.l, b.c)
    plan = reseaux.supertrend_flip(b)
    assert np.array_equal(plan["buy_open"], ind.shift((side > 0) & (ind.shift(side) < 0))) and plan["exit_short_open"] is plan["buy_open"]


def test_four_hour_bars_are_rebuilt_on_the_asked_grid_and_orders_wait_for_the_next_one():
    g = flat("GOLD", 30, "2026-11-02", "2026-11-05")                          # commence lundi à minuit UTC
    g.h[:], g.c[:] = 100 + np.arange(len(g)), 100 + 0.5 * np.arange(len(g))
    h, l, c, place = reseaux.wide(g, 4)
    assert list(h[:3]) == [107, 115, 123] and list(c[:3]) == [103.5, 107.5, 111.5] and (l == 100).all()
    signal = np.zeros(len(c), dtype=bool)
    signal[2] = True                                                          # lu à la clôture de la bougie de 8 h à 12 h
    assert local(g, np.flatnonzero(place(signal)), "UTC") == ["Mon 12:00"]
    h, l, c, place = reseaux.wide(g, 4, 120)                                  # calées sur 22 h : 2 h, 6 h, 10 h...
    signal = np.zeros(len(c), dtype=bool)
    signal[2] = True
    assert list(h[:3]) == [103, 111, 119] and local(g, np.flatnonzero(place(signal)), "UTC") == ["Mon 10:00"]
    assert reseaux.wide(g)[3] is ind.shift and reseaux.wide(g)[0] is g.h      # sans regroupement : la bougie suivante


def test_ichimoku_lines_look_back_only_and_the_three_signals_must_agree():
    o, h, l, c, _ = prices(200, 5)
    tenkan, kijun, a, z, past = reseaux.ichimoku_lines(h, l, c)
    mid = lambda n, i: (h[i - n + 1:i + 1].max() + l[i - n + 1:i + 1].min()) / 2
    i = 150
    assert np.isclose(tenkan[i], mid(9, i)) and np.isclose(kijun[i], mid(26, i)) and past[i] == c[i - 26]
    assert np.isclose(a[i], (mid(9, i - 26) + mid(26, i - 26)) / 2) and np.isclose(z[i], mid(52, i - 26))
    assert np.isnan(z[76]) and not np.isnan(z[77])                            # 52 bougies, puis 26 de décalage
    closes = [100 + i for i in range(100)] + [199 - 2 * i for i in range(1, 60)]
    b = daily([(x, x + 1, x - 1, x) for x in closes], "EURUSD", "CURRENCIES")
    book = traders.play(b, reseaux.ichimoku(b))
    # vendu sur le signal inverse ; la vente qui suit, encore ouverte à la fin des cours, est comptée au dernier cours
    assert list(book["entry"]) == [78, 118] and list(book["exit"]) == [118, len(b) - 1] and list(book["way"]) == [1, -1]
    plan = reseaux.ichimoku(b)
    assert plan["sell_open"][118] and plan["exit_long_open"] is plan["sell_open"]                       # et retourné
    early = traders.play(b, reseaux.ichimoku(b, leave="kijun"))
    assert list(early["entry"][:1]) == [78] and list(early["exit"][:1]) == [106]                        # première clôture sous Kijun : 105
    sold = traders.play(mirror(b, 300.0), reseaux.ichimoku(mirror(b, 300.0), leave="kijun"))            # le miroir : la vente sort au-dessus de Kijun
    assert list(sold["entry"][:1]) == [78] and list(sold["exit"][:1]) == [106] and sold["way"][0] == -1


# --- Cassure d'une action meneuse -------------------------------------------------------

def story(after, calm=70):
    rows = [(100, 101, 99, 100)] * calm
    rows += [(100 + 4 * i, 105 + 4 * i, 99 + 4 * i, 104 + 4 * i) for i in range(10)]               # +40 % en dix jours, sommet à 141
    rows += [(138, 139, 136 + 0.1 * (i // 5), 138 + 0.1 * (i // 5)) for i in range(12)]            # douze jours serrés, creux en hausse
    return rows + after


RUN = [(138.5, 146, 138, 145), (145, 150, 144, 149), (149, 153, 148, 152), (152, 156, 151, 155), (155, 158, 154, 157), (157, 158, 150, 151)]


def test_the_leader_breakout_sells_half_after_three_days_then_trails_under_the_average():
    b = daily(story(RUN + [(151, 152, 144, 145), (145, 146, 141.5, 142), (142, 143, 141.5, 142)]))
    book = reseaux.leader(b)                                                  # jour 92 : achat stop au sommet de 141, stop un ATR dessous
    assert list(book["entry"]) == [92, 92] and list(book["price_in"]) == [141, 141]
    assert list(book["exit"]) == [95, 98] and list(book["price_out"]) == [155, 145]                 # moitié au 3e jour ; reste sous la moyenne 10 jours
    assert np.allclose(book["gross"], [0.5 * (155 / 141 - 1), 0.5 * (145 / 141 - 1)])
    slow = reseaux.leader(b, ma=20)
    assert list(slow["exit"]) == [95, 99] and list(slow["price_out"]) == [155, 142]                 # la moyenne 20 jours cède un jour plus tard
    assert ind.sma(b.c, 10)[98] > 145 > ind.sma(b.c, 20)[98] and ind.sma(b.c, 20)[99] > 142


def test_the_leader_breakout_moves_the_stop_to_the_entry_price_and_respects_the_first_stop():
    b = daily(story(RUN + [(151, 152, 140, 150), (150, 151, 149, 150)]))
    book = reseaux.leader(b)
    assert list(book["exit"]) == [95, 98] and list(book["price_out"]) == [155, 141]                 # le reste sort au prix d'entrée
    atr = ind.atr(b.h, b.l, b.c, 14)[91]
    hit = daily(story([(138.5, 146, 137, 145), (145, 150, 144, 149)]))        # le jour de l'entrée descend à plus d'un ATR sous 141
    book = reseaux.leader(hit)
    assert list(book["exit"]) == [92] and np.allclose(book["price_out"], 141 - atr)
    gap = daily(story([(143, 146, 142, 145), (139, 141, 138, 140), (140, 141, 139, 140)]))          # ouverture au-dessus du sommet, puis sous le stop
    book = reseaux.leader(gap)
    assert list(book["price_in"]) == [143] and list(book["price_out"]) == [139] and list(book["exit"]) == [93]


def test_the_leader_breakout_needs_the_run_up_the_two_week_base_and_the_index_when_asked():
    weak = [(o, h, l, c) if i < 70 else (o * 0.9, h * 0.9, l * 0.9, c * 0.9) for i, (o, h, l, c) in enumerate(story(RUN))]
    weak = weak[:70] + [(100 + 2.4 * i, 103 + 2.4 * i, 99 + 2.4 * i, 102.4 + 2.4 * i) for i in range(10)] + weak[80:]   # +24 % seulement
    assert reseaux.leader(daily(weak)) is None
    short = story(RUN)
    del short[80:86]                                                          # six jours de consolidation seulement
    assert reseaux.leader(daily(short)) is None
    b = daily(story(RUN + [(151, 152, 144, 145)] * 2, calm=150))
    rising = daily([(x, x + 1, x - 1, x) for x in np.linspace(100, 200, len(b))], "US500", "INDICES")
    falling = daily([(x, x + 1, x - 1, x) for x in np.linspace(200, 100, len(b))], "US500", "INDICES")
    assert list(reseaux.breakout({"NVDA": b, "US500": rising}, filtered=True)["NVDA"]["entry"]) == [172, 172]
    assert reseaux.breakout({"NVDA": b, "US500": falling}, filtered=True)["NVDA"] is None
    assert list(reseaux.breakout({"NVDA": b, "US500": falling})["NVDA"]["entry"]) == [172, 172]
    assert reseaux.breakout({"NVDA": b}, filtered=True) == {}                 # pas d'indice : pas de filtre possible, rien n'est joué


def test_the_leader_breakout_wants_the_rise_before_the_base_not_a_rebound_under_an_old_high():
    fall = [(142 - 4 * i, 143 - 4 * i, 137 - 4 * i, 138 - 4 * i) for i in range(1, 11)]             # chute jusqu'à 97
    after = story(RUN + [(151, 152, 144, 145)] * 2, calm=0)                    # remontée à 141, douze jours serrés, puis la cassure
    hole = daily([(142, 143, 141, 142)] * 40 + fall + after)                   # l'ancien sommet (143) précède le creux : un rebond
    assert ind.highest(hole.h, 42)[71] == 143 and hole.c[71] >= 1.3 * ind.lowest(hole.l, 63)[71] and hole.h[72] > 143
    assert reseaux.leader(hole) is None
    base = reseaux.leader(daily([(130, 131, 129, 130)] * 40 + fall + after))   # ici le sommet (141) vient après le creux
    assert list(base["entry"][:1]) == [72] and list(base["price_in"][:1]) == [141]


def test_on_half_hour_bars_the_breakout_waits_for_the_first_hour_and_stops_at_the_low_of_the_day():
    rows = story(RUN[:1] + [(145, 146, 144, 145)] * 4 + [(141, 146, 139.9, 141)])
    b = flat("NVDA", 30, "2026-06-01", "2026-12-01")
    first = np.flatnonzero(b.first)
    assert len(first) >= len(rows)
    for (o, h, l, c), i in zip(rows, first):                                  # chaque jour : treize bougies à la clôture, extrêmes du jour
        b.o[i:i + 13], b.h[i:i + 13], b.l[i:i + 13], b.c[i:i + 13] = c, h, l, c
    i = first[92]                                                             # le jour de la cassure, bougie par bougie
    day = [(139.6, 140, 139.5, 139.9), (139.9, 142, 139.8, 141.5), (141.5, 143, 141.2, 142.5)] + [(142.5, 146, 142, 145)] * 10
    for k, row in enumerate(day):
        b.o[i + k], b.h[i + k], b.l[i + k], b.c[i + k] = row
    keep = b.day <= b.day[first[len(rows) - 1]]
    b = only(b, keep)
    book = reseaux.leader(b)
    # sommet à 141, mais la première heure monte à 142 : achat à 142 dans la bougie de 10 h 30 ; stop au bas du jour, 139,5
    assert local(b, book["entry"][:1]) == [local(b, [i + 2])[0]] and local(b, [i + 2])[0].endswith("10:30") and list(book["price_in"]) == [142, 142]
    assert list(book["exit"]) == [first[95] + 12, first[97]] and list(book["price_out"]) == [145, 141]   # moitié au 3e jour ; reste à l'ouverture sous le prix d'entrée
    b.l[i + 5] = 139.4                                                        # le bas du jour cède à midi
    book = reseaux.leader(b)
    assert list(book["exit"]) == [i + 5] and list(book["price_out"]) == [139.5]


def test_at_the_swings_of_a_real_share_the_breakout_trades_and_reads_nothing_ahead():
    """Les cours fabriqués des tests génériques bougent de 1,2 % par jour : jamais +30 % en trois mois, donc aucun
    trade et rien de vérifié. Ici 4 % par jour, l'ordre de grandeur de nos actions les plus vives."""
    half = market("NVDA", 30, "2025-12-01", "2026-12-01", 0)
    trades = [0, 0, 0, 0]
    for seed in range(6):
        b = daily(list(zip(*prices(850, seed, vol=0.04)[:4])))
        index = daily(list(zip(*prices(850, 50 + seed)[:4])), "US500", "INDICES")
        fine = dataclasses.replace(half, **dict(zip("ohlc", prices(len(half), seed, vol=0.04 / 13 ** 0.5))))
        for n, (bars, params) in enumerate(((b, {}), (b, {"ma": 20}), (b, {"market": index}), (fine, {}))):
            book = reseaux.leader(bars, **params)
            trades[n] += 0 if book is None else len(book["entry"])
            for cut in (len(bars) // 2, 3 * len(bars) // 4, len(bars) - 30):
                limit = int(bars.tmin[cut])
                assert settled(book, limit) == settled(reseaux.leader(changed(bars, cut, seed + cut), **params), limit)
    assert all(trades), trades                                                # chaque réglage, et les bougies de 30 minutes


# --- Holy Grail -------------------------------------------------------------------------

GRAIL = [(104, 105, 103, 104),
         (104, 108, 104, 107),     # 1 : l'ADX passe 30 et monte, bougie au-dessus de la moyenne (100) : armé
         (107, 110, 106, 109),     # 2 : plus haut 110, l'objectif
         (109, 109, 101, 102),     # 3 : bas à 101, pas de contact
         (102, 103, 99, 101),      # 4 : contact ; demain, achat stop à 103
         (101, 102, 98, 100)]      # 5 : pas servi ; l'ordre descend à 102
ADX = [25, 31, 33, 32, 31, 30.5]


def grail(fn, rows, adx, ema=100.0, spread=0.0, side=1):
    o, h, l, c = (side * np.array(x, dtype=float) for x in zip(*rows))
    if side < 0:
        h, l = l, h
    ema = np.full(len(c), ema) if np.ndim(ema) == 0 else np.array(ema, dtype=float)
    return fn(o, h, l, c, np.full(len(c), spread), np.array(adx, dtype=float), side * ema)


def test_the_holy_grail_buys_above_the_previous_high_after_the_touch_and_aims_at_the_swing_high():
    rows = GRAIL + [(100, 104, 100, 103), (103, 107, 102, 106), (106, 111, 105, 110), (110, 111, 109, 110)]
    adx = ADX + [30, 30, 31, 32]
    assert grail(reseaux.grail_book, rows, adx) == [(6, 8, 102, 110, "intra", "intra")]             # stop au plus bas du repli, 98
    assert grail(reseaux.grail_book, rows[:8], adx[:8]) == [(6, 7, 102, 106, "intra", "close")]     # encore ouverte à la fin des cours : comptée au dernier cours
    assert grail(reseaux.grail_book, rows, adx, spread=1.5) == []                                   # 4 de risque pour 4,5 demandés
    mirror = [(200 - o, 200 - l, 200 - h, 200 - c) for o, h, l, c in rows]
    assert grail(reseaux.grail_book, mirror, adx, side=-1) == [(6, 8, -98, -90, "intra", "intra")]  # la vente : mêmes cours, signe inversé
    assert grail(reseaux.grail_book, rows, [25, 31, 33, 29, 28, 28, 28, 28, 28, 28]) == []          # ADX retombé avant le contact
    assert grail(reseaux.grail_book, rows, [35, 34, 33, 32, 31, 30.5, 30, 30, 30, 30]) == []        # ADX au-dessus de 30 mais en baisse : pas armé
    high = GRAIL[:4] + [(102, 111, 99, 101), (101, 102, 98, 100), (100, 104, 100, 103), (103, 112, 102, 111)]
    # la bougie du contact fait le sommet (111) : pas d'ordre à 111 le lendemain, puis achat à 102, objectif 111
    assert grail(reseaux.grail_book, high, ADX + [30, 30]) == [(6, 7, 102, 111, "intra", "intra")]
    gap = GRAIL + [(100, 104, 100, 103), (111, 112, 97, 98)]                                          # ouvre au-dessus de l'objectif (110), puis chute sous le stop
    assert grail(reseaux.grail_book, gap, ADX + [30, 30]) == [(6, 7, 102, 111, "intra", "open")]    # vendu à l'ouverture, avant la chute
    seen = GRAIL + [(100, 112, 100, 111), (111, 112, 97, 98)]                                         # la bougie d'entrée touche déjà l'objectif
    assert grail(reseaux.grail_book, seen, ADX + [30, 30]) == [(6, 7, 102, 110, "intra", "open")]   # payé à l'objectif, pas aux 111 de l'ouverture
    back = GRAIL + [(100, 112, 100, 109), (109, 109.5, 108, 109), (111, 112, 110, 111)]               # touché à l'entrée, revenu dessous, puis un vrai saut
    assert grail(reseaux.grail_book, back, ADX + [30, 30, 30]) == [(6, 8, 102, 110, "intra", "open")]             # jamais mieux que l'objectif
    assert grail(reseaux.grail_book, GRAIL + [(100, 112, 100, 111)], ADX + [30]) == [(6, 6, 102, 110, "intra", "close")]   # ni à la fin des cours


def test_the_holy_grail_drops_a_pullback_once_price_is_back_at_the_swing_high_without_a_fill():
    rows = GRAIL[:4] + [(102, 111, 99, 101),         # 4 : le contact fait aussi le sommet (111) : pas d'ordre à 111 demain
                        (101, 112, 100, 111.5),      # 5 : le sommet est revu sans nous, ce repli est fini
                        (111.5, 113, 105, 106), (106, 108, 104, 107),
                        (107, 109, 106, 108.5),      # 8 : dépasse le haut de la veille (108) sous 111 ; un ordre resté posé achèterait
                        (108.5, 112, 108, 111)]
    assert grail(reseaux.grail_book, rows, ADX[:5] + [30] * 5) == []
    mirror = [(200 - o, 200 - l, 200 - h, 200 - c) for o, h, l, c in rows]
    assert grail(reseaux.grail_book, mirror, ADX[:5] + [30] * 5, side=-1) == []
    rows[5:7] = [(101, 110.5, 100, 110), (110, 110.4, 105, 106)]   # sans revoir le sommet : l'ordre reste, servi à 108 le jour 8
    assert grail(reseaux.grail_book, rows, ADX[:5] + [30] * 5) == [(8, 9, 108, 111, "intra", "intra")]


def test_the_holy_grail_re_enters_once_at_the_first_entry_price():
    rows = GRAIL + [(100, 104, 100, 103),      # 6 : servi à 102, stop 98
                    (103, 103, 97, 99),        # 7 : stoppé ; clôture au-dessus du creux, l'ordre de réentrée est posé à 102
                    (99, 101, 96, 100),        # 8 : pas servi
                    (100, 103, 99.5, 102.5),   # 9 : réentrée à 102, stop au nouveau plus bas, 96
                    (102.5, 103, 95, 96),      # 10 : stoppé, pas de troisième essai
                    (96, 104, 96, 103), (103, 111, 103, 110)]
    adx = ADX + [30] * 7
    assert grail(reseaux.grail_book, rows, adx) == [(6, 7, 102, 98, "intra", "intra"), (9, 10, 102, 96, "intra", "intra")]
    rows[7] = (103, 103, 97, 97.5)             # clôture sous le creux enfoncé : l'ordre de réentrée est retiré
    assert grail(reseaux.grail_book, rows, adx) == [(6, 7, 102, 98, "intra", "intra")]


def test_after_a_trade_the_holy_grail_waits_for_a_new_signal_from_the_adx():
    again = [(110, 111, 109, 110), (110, 110, 99.5, 101), (101, 105, 100, 104), (104, 112, 103, 111), (111, 112, 110, 111)]
    rows = GRAIL + [(100, 104, 100, 103), (103, 107, 102, 106), (106, 111, 105, 110)] + again       # nouveau contact, nouvelle hausse
    assert len(grail(reseaux.grail_book, rows, ADX + [30] * 8)) == 1                                # l'ADX ne remonte pas : rien
    assert [t[:4] for t in grail(reseaux.grail_book, rows, ADX + [30, 30, 30, 32, 31, 30, 30, 30])] == [(6, 8, 102, 110), (12, 13, 105, 111)]


def pineify_rows():
    rows = [(90 + 0.2 * i, 91 + 0.2 * i, 89 + 0.2 * i, 90 + 0.2 * i) for i in range(25)]
    rows += [(96, 106, 96, 105),         # 25 : l'ADX croise 30, clôture au-dessus de la moyenne, plus haut de 20 bougies
             (105, 110, 104, 108),       # 26 : plus haut 110, l'objectif
             (108, 108.5, 99, 101),      # 27 : contact, clôture au-dessus de la moyenne (100), haut 108,5
             (101, 107, 100.5, 106),     # 28 : pas de clôture au-dessus de 108,5
             (106, 109.5, 105, 109),     # 29 : confirmation
             (109.2, 109.8, 108, 109.5)]  # 30 : achat à l'ouverture
    return rows, [20] * 25 + [31, 33, 32, 31, 30, 30], list(np.linspace(88, 99.5, 25)) + [100] * 6


def test_the_pineify_version_buys_the_open_after_a_close_above_the_touch_bar():
    rows, adx, ema = pineify_rows()
    won = rows + [(109.5, 112, 109, 111), (111, 112, 110, 111)]
    assert grail(reseaux.grail_pineify, won, adx + [30, 30], ema + [100, 100]) == [(30, 31, 109.2, 110, "open", "intra")]
    slow = rows + [(109.5, 109.9, 108.5, 109.4)] * 4 + [(109.4, 109.9, 108.5, 109.3), (109.3, 112, 109, 111)]
    assert grail(reseaux.grail_pineify, slow, adx + [30] * 6, ema + [100] * 6) == [(30, 35, 109.2, 109.3, "open", "close")]   # cinquième bougie
    assert grail(reseaux.grail_pineify, slow[:33], adx + [30] * 2, ema + [100] * 2) == [(30, 32, 109.2, 109.4, "open", "close")]   # fin des cours avant la cinquième bougie
    lost = rows + [(109.5, 109.6, 98, 99), (99, 100, 98, 99)]
    assert grail(reseaux.grail_pineify, lost, adx + [30, 30], ema + [100, 100]) == [(30, 31, 109.2, 99, "open", "intra")]     # stop au bas du contact
    rows[28] = (101, 102, 98.5, 99.5)                                         # clôture sous la moyenne avant la confirmation : annulé
    assert grail(reseaux.grail_pineify, rows + [(109.5, 112, 109, 111)], adx + [30], ema + [100]) == []
    rows, adx, ema = pineify_rows()
    assert grail(reseaux.grail_pineify, rows + [(109.5, 112, 109, 111)], [20] * 24 + [31] * 8, ema + [100]) == []   # ADX déjà au-dessus de 30 la veille


def test_holy_grail_trades_carry_the_engine_times_and_never_overlap():
    o, h, l, c, _ = prices(900, 3)
    index = pd.bdate_range("2022-01-03", periods=900, tz="UTC")
    b = traders.bars_of(pd.DataFrame({"open": o, "high": h, "low": l, "close": c, "spread": 0.01}, index=index), "US500", "INDICES", 1440)
    book = reseaux.holy_grail(b)
    assert len(book["entry"]) > 5 and set(book["way"]) == {1.0, -1.0}
    assert (book["entry"][1:] > book["exit"][:-1]).all()                      # une position à la fois
    assert (book["minute"] >= b.tmin[book["entry"]]).all() and (book["out"] <= b.tend[book["exit"]]).all() and (book["out"] >= book["minute"]).all()
    assert (book["price_in"] > 0).all() and (book["price_out"] > 0).all()

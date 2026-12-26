"""Banc d'essai des techniques de traders (fast/traders.py) : bougies fabriquées, résultats connus d'avance."""

import dataclasses

import numpy as np
import pandas as pd

from fast import lab, traders

NAN = float("nan")


def bars(rows, spread=0.0, step=1440, start="2025-03-03", kind="INDICES"):
    """Des bougies à partir de lignes (ouverture, haut, bas, clôture)."""
    index = pd.date_range(start, periods=len(rows), freq=f"{step}min", tz="UTC")
    frame = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index, dtype=float).assign(spread=spread)
    return traders.bars_of(frame, "X", kind, step)


def col(n, **at):
    out = np.full(n, NAN)
    for i, value in at.items():
        out[int(i[1:])] = value
    return out


def flag(n, *spots):
    out = np.zeros(n, dtype=bool)
    out[list(spots)] = True
    return out


FLAT = [(100, 101, 99, 100)] * 6


def test_close_entry_held_a_number_of_bars_pays_spread_and_nights():
    b = bars([(100, 101, 99, 100), (100, 102, 100, 102), (102, 104, 101, 103), (103, 106, 103, 106)], spread=0.2)
    book = traders.play(b, {"buy_close": flag(4, 0), "max_bars": 2})
    assert list(book["entry"]) == [0] and list(book["exit"]) == [2]
    assert np.allclose(book["gross"], [0.03]) and np.allclose(book["cost"], [0.002])      # 100 -> 103, un écart de 0,2 % en tout
    assert list(book["nights"]) == [2]
    assert np.allclose(lab.net(book), [0.03 - 0.002 - 2 * 0.00022])                   # deux nuits d'indice à 0,022 %


def test_stop_order_fills_at_the_level_or_at_the_open_after_a_gap():
    b = bars([(100, 101, 99, 100), (100, 103, 100, 102), (102, 102, 101, 101)])
    book = traders.play(b, {"buy_stop": col(3, i1=101.0), "max_bars": 2})
    assert list(book["price_in"]) == [101.0] and list(book["price_out"]) == [101.0]
    gap = bars([(100, 101, 99, 100), (104, 105, 103, 104), (104, 106, 104, 106)])
    book = traders.play(gap, {"buy_stop": col(3, i1=101.0), "max_bars": 2})
    assert list(book["price_in"]) == [104.0]                                              # ouverture au-dessus du niveau : servi à l'ouverture


def test_limit_order_buys_below_and_sells_above():
    b = bars([(100, 101, 99, 100), (100, 100, 97, 98), (98, 99, 98, 99)])
    assert list(traders.play(b, {"buy_limit": col(3, i1=98.0), "max_bars": 2})["price_in"]) == [98.0]
    up = bars([(100, 101, 99, 100), (100, 103, 100, 102), (102, 102, 101, 101)])
    book = traders.play(up, {"sell_limit": col(3, i1=102.5), "max_bars": 2})
    assert list(book["way"]) == [-1.0] and np.allclose(book["gross"], [1 - 101 / 102.5])


def test_the_nearest_of_two_orders_is_served():
    b = bars([(100, 101, 99, 100), (100, 104, 96, 100), (100, 100, 100, 100)])
    book = traders.play(b, {"buy_stop": col(3, i1=103.0), "sell_stop": col(3, i1=98.0), "max_bars": 2})
    assert list(book["way"]) == [-1.0] and list(book["price_in"]) == [98.0]              # 98 est à 2 de l'ouverture, 103 à 3


def test_two_orders_as_far_from_the_open_take_turns():
    """Open ± k × range: both touched in one bar, nobody knows which came first. Buys must not take all those days."""
    b = bars([(100, 101, 99, 100)] + [(100, 104, 96, 100)] * 4 + [(100, 100, 100, 100)])
    level = lambda x: np.array([NAN, x, x, x, x, NAN])
    book = traders.play(b, {"buy_stop": level(102.0), "sell_stop": level(98.0), "max_bars": 1})
    assert list(book["way"]) == [-1.0, 1.0, -1.0, 1.0]


def test_stop_comes_before_target_in_the_same_bar():
    b = bars([(100, 101, 99, 100), (100, 106, 94, 100), (100, 100, 100, 100)])
    book = traders.play(b, {"buy_close": flag(3, 0), "stop_dist": np.full(3, 5.0), "target_r": 1.0})
    assert list(book["why"]) == ["stop"] and list(book["price_out"]) == [95.0]
    calm = bars([(100, 101, 99, 100), (100, 106, 99, 105), (105, 105, 105, 105)])
    book = traders.play(calm, {"buy_close": flag(3, 0), "stop_dist": np.full(3, 5.0), "target_r": 1.0})
    assert list(book["why"]) == ["objectif"] and list(book["price_out"]) == [105.0]
    gap = bars([(100, 101, 99, 100), (106, 107, 94, 95), (95, 95, 95, 95)])                  # ouvre au-delà de l'objectif, puis chute
    book = traders.play(gap, {"buy_close": flag(3, 0), "stop_dist": np.full(3, 5.0), "target_r": 1.0})
    assert list(book["why"]) == ["objectif"] and list(book["price_out"]) == [106.0]          # servi à l'ouverture, avant la chute


def test_a_gap_through_the_stop_is_filled_at_the_open():
    b = bars([(100, 101, 99, 100), (90, 91, 89, 90), (90, 90, 90, 90)])
    book = traders.play(b, {"buy_close": flag(3, 0), "stop_dist": np.full(3, 5.0)})
    assert list(book["price_out"]) == [90.0] and list(book["why"]) == ["stop"]


def test_an_order_served_inside_a_bar_can_be_stopped_there_but_not_paid_there():
    b = bars([(100, 101, 99, 100), (100, 110, 97, 100), (100, 100, 100, 100)])
    plan = {"buy_stop": col(3, i1=101.0), "stop_long": col(3, i1=98.0), "target_long": col(3, i1=105.0)}
    book = traders.play(b, plan)
    assert list(book["why"]) == ["stop"] and list(book["price_out"]) == [98.0]           # le pire des deux ordres possibles
    kind = bars([(100, 101, 99, 100), (100, 110, 99, 109), (109, 109, 100, 100)])
    book = traders.play(kind, plan)
    assert list(book["exit"]) == [2] and list(book["why"]) == ["objectif"]               # l'objectif attend la bougie suivante
    assert list(book["price_out"]) == [105.0]                                            # déjà touché dans la bougie d'entrée : payé à l'objectif, pas aux 109 de l'ouverture
    jump = bars([(100, 101, 99, 100), (100, 103, 99, 102), (107, 108, 106, 107)])        # objectif jamais touché avant : un vrai saut d'ouverture
    assert list(traders.play(jump, plan)["price_out"]) == [107.0]                        # payé à l'ouverture
    later = bars([(100, 101, 99, 100), (100, 110, 99, 104), (104, 104, 103, 104), (107, 108, 106, 107)])
    assert list(traders.play(later, plan)["price_out"]) == [105.0]                       # touché à l'entrée, revenu dessous, puis un saut : jamais mieux que l'objectif
    book = traders.play(kind, {**plan, "exit_long": flag(3, 1)})                         # sortie au signal à la clôture de la bougie d'entrée, à 109
    assert list(book["why"]) == ["signal"] and list(book["price_out"]) == [105.0]
    short = {"sell_stop": col(3, i1=99.0), "stop_short": col(3, i1=102.0), "target_short": col(3, i1=95.0)}
    fall = bars([(100, 101, 99, 100), (100, 101, 90, 91), (91, 100, 91, 100)])           # le miroir : vente à 99, objectif 95 touché, ouverture à 91
    assert list(traders.play(fall, short)["price_out"]) == [95.0]
    drop = bars([(100, 101, 99, 100), (100, 101, 97, 98), (93, 94, 92, 93)])               # objectif jamais touché avant : payé à l'ouverture
    assert list(traders.play(drop, short)["price_out"]) == [93.0]
    late = bars([(100, 101, 99, 100), (100, 106, 99, 100), (107, 108, 106, 107)])        # achat à la clôture : le haut de cette bougie est passé avant
    assert list(traders.play(late, {"buy_close": flag(3, 1), "target_long": col(3, i1=105.0)})["price_out"]) == [107.0]
    wrong = {**plan, "target_long": col(3, i1=100.5)}                                    # objectif du mauvais côté du prix d'achat (101) : rien à plafonner
    assert list(traders.play(jump, wrong)["price_out"]) == [107.0]


def test_signal_exit_then_reentry_on_the_same_close():
    b = bars([(100, 100, 100, 100), (100, 102, 100, 102), (102, 103, 101, 101), (101, 101, 99, 99)])
    plan = {"buy_close": flag(4, 0), "exit_long": flag(4, 1), "sell_close": flag(4, 1), "exit_short": flag(4, 3)}
    book = traders.play(b, plan)
    assert list(book["way"]) == [1.0, -1.0] and list(book["entry"]) == [0, 1]
    assert np.allclose(book["gross"], [0.02, 1 - 99 / 102])


def test_one_position_at_a_time_and_a_daily_limit():
    rows = [(100, 101, 99, 100)] * 8
    b = bars(rows, step=30)
    book = traders.play(b, {"buy_close": flag(8, 0, 1, 2, 3, 4, 5), "max_bars": 2})
    assert list(book["minute"] - b.tmin[0]) == [30, 90, 150]     # clôtures 0, 2 et 4 : une sortie à la clôture laisse rentrer à cette même clôture
    book = traders.play(b, {"buy_close": flag(8, 0, 1, 2, 3, 4, 5), "max_bars": 2, "max_per_day": 1})
    assert len(book["minute"]) == 1


def test_last_bar_closes_everything_and_takes_no_entry():
    rows = [(100, 101, 99, 100)] * 4
    b = bars(rows, step=30)
    book = traders.play(b, {"buy_close": flag(4, 0, 2), "last": flag(4, 2)})
    assert len(book["minute"]) == 1 and list(book["why"]) == ["fin de séance"]


def test_a_stop_closer_than_three_spreads_is_not_traded():
    b = bars(FLAT, spread=1.0)
    assert traders.play(b, {"buy_close": flag(6, 0), "stop_dist": np.full(6, 2.0), "max_bars": 2}) is None
    assert traders.play(b, {"buy_close": flag(6, 0), "stop_dist": np.full(6, 4.0), "max_bars": 2}) is not None


def test_open_position_at_the_end_of_data_is_counted_at_the_last_price():
    """A rule with no stop hides its losers in the position still open when the data ends: it is marked there."""
    book = traders.play(bars(FLAT[:5] + [(100, 101, 90, 92)]), {"buy_close": flag(6, 4), "max_bars": 5})
    assert list(book["exit"]) == [5] and list(book["price_out"]) == [92.0] and list(book["why"]) == ["fin des cours"]
    assert traders.play(bars(FLAT), {"buy_close": flag(6, 5), "max_bars": 5}) is None   # bought at the very last close


def test_the_benchmark_is_the_ruleless_buyer_of_the_same_bars():
    """Night gap +1 %, session flat: a trade held open-to-close owes nothing to the market, one held close-to-open
    owes the whole night, and half a bar counts for half."""
    rows = [(100.0, 100.5, 99.5, 100.0)]
    for _ in range(9):
        o = rows[-1][3] * 1.01
        rows.append((o, o * 1.005, o * 0.995, o))
    b = bars(rows)
    book = lambda entry, exit_, t_in, t_out: traders.book_of(b, [entry], [exit_], [1], [1.0], [1.0], [t_in], [t_out])
    cut = int(b.tend[-1]) + 1
    mid = (b.tmin + b.tend) // 2
    assert abs(traders.bench(b, cut, book(3, 3, b.tmin[3], b.tend[3]))[0]) < 1e-12                 # the session alone
    assert abs(traders.bench(b, cut, book(3, 5, b.tend[3], b.tmin[5]))[0] - 0.02) < 2e-3           # two nights
    assert abs(traders.bench(b, cut, book(3, 4, b.tend[3], b.tend[4]))[0] - 0.01) < 2e-3           # one night, one session
    half = traders.book_of(b, [3], [4], [1], [1.0], [1.0], [mid[3]], [b.tend[4]], weight=[0.5])
    assert abs(traders.bench(b, cut, half)[0] - 0.005) < 1e-3                                      # half the stake


def test_the_edge_is_counted_before_costs_on_both_sides():
    """Always in the market and paying the spread each day: no better and no worse than the ruleless buyer, who would
    pay it too. The net is what the first bar judges."""
    rows = [(100.0, 100.2, 99.9, 100.1)]
    for _ in range(79):
        o = rows[-1][3]
        rows.append((o, o * 1.002, o * 0.999, o * 1.001))
    frame = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=pd.date_range("2025-03-03", periods=80, freq="1D", tz="UTC")).assign(spread=0.05)
    b = traders.bars_of(frame, "X", "INDICES", 1440)
    every = np.arange(80)
    book = traders.book_of(b, every, every, np.ones(80), b.o, b.c, b.tmin, b.tend)
    cut = int(b.tmin[50])
    book["bench"], book["years"] = traders.bench(b, cut, book), np.ones(80)
    found = traders.measure(book, cut, 1)
    assert found["sel_net"] < found["brut_pct"] and abs(found["sel_edge_net"]) < 1e-9 and abs(found["ctl_edge_net"]) < 1e-9


def test_a_line_must_beat_the_ruleless_buyer_to_be_kept():
    row = {"sel_days": 40, "sel_net": 0.2, "sel_t": 4.0, "sel_edge_t": 1.0, "ctl_days": 20, "ctl_net": 0.2, "ctl_t": 3.0,
           "ctl_edge_t": 0.5, "edge_t": 1.0, "brut_pct": 0.3, "stop_bougie": 0.0}
    table = traders.verdicts(pd.DataFrame([row, {**row, "sel_edge_t": 3.5, "ctl_edge_t": 2.5, "edge_t": 4.0}]))
    assert list(table["retenue"]) == [False, True] and list(table["confirmee"]) == [False, True] and list(table["passe"]) == [True, True]
    assert traders.verdict(table.iloc[0].to_dict()) == "gagne avec le marché, pas mieux que lui"
    assert traders.verdict(table.iloc[1].to_dict()) == "confirmée"
    lost = traders.verdicts(pd.DataFrame([{**row, "sel_net": -0.1, "ctl_net": -0.1, "brut_pct": -0.05, "stop_bougie": 0.2}])).iloc[0]
    assert traders.verdict(lost.to_dict()).startswith("perd, stop compté dans la bougie d'entrée")


def test_daily_candles_drop_what_is_not_a_real_price():
    days = pd.date_range("2020-01-01", periods=120, freq="D", tz="UTC")
    close = np.full(120, 100.37)
    close[60] = 10.04                                  # one day ten times cheaper, back the next day
    frame = pd.DataFrame({"open": close, "high": close, "low": close, "close": close, "spread": 0.1}, index=days)
    assert days[60] not in traders.clean(frame, "SHARES").index and len(traders.clean(frame, "SHARES")) == 119
    crash = frame.copy()
    crash.iloc[60:, :4] = 55.21                        # a real crash stays
    assert len(traders.clean(crash, "SHARES")) == 120
    holed = frame.drop(days[10:50])                    # forty days missing: history starts after the hole
    assert traders.clean(holed, "INDICES").index[0] == days[50]
    assert len(traders.clean(frame.drop(days[30:50]), "INDICES")) == 99   # twenty days missing: both sides are kept
    old = frame.set_axis(pd.date_range("2017-10-01", periods=120, freq="D", tz="UTC"))
    assert traders.clean(old, "CRYPTOCURRENCIES").index[0] == pd.Timestamp("2018-01-01", tz="UTC")
    penny = frame.copy()
    penny.iloc[:70, :4] = 1.25                         # a cent is 0.8 % of the price
    assert traders.clean(penny, "SHARES", "NVDA").index[0] == days[70]   # a stock split since: rounded prices, dropped
    assert len(traders.clean(penny, "SHARES", "AMD")) == 120             # never split: a real price to the cent, kept


def test_a_trade_open_at_the_cut_is_counted_at_the_last_close_of_the_selection():
    b = bars([(100, 101, 99, 100), (100, 103, 99, 102), (102, 105, 101, 104), (104, 111, 103, 110), (110, 121, 109, 120)])
    cut = int(b.tend[2])                               # the selection ends with the third bar
    book = traders.book_of(b, [0, 1, 3, 0], [4, 4, 4, 1], [1, 1, 1, 1], [100.0, 102.0, 110.0, 100.0], [120.0, 120.0, 120.0, 102.0],
                           b.tend[[0, 1, 3, 0]], b.tend[[4, 4, 4, 1]], weight=[0.5, 0.5, 0.5, 1.0], first=[0, 0, 0, 0])
    kept = traders.at_the_cut(b, cut, book)
    # the two parts bought before the cut leave at 104, the part bought after is dropped, the closed trade is untouched
    assert list(kept["exit"]) == [2, 2, 1] and list(kept["price_out"]) == [104.0, 104.0, 102.0] and list(kept["out"]) == [cut, cut, b.tend[1]]
    assert np.allclose(kept["gross"], [0.5 * 0.04, 0.5 * (104 / 102 - 1), 0.02]) and list(kept["why"][:2]) == ["fin de la sélection"] * 2
    assert list(book["exit"]) == [4, 4, 4, 1]          # the book given is left as it was
    later = traders.book_of(b, [3], [4], [1], [110.0], [120.0], b.tend[[3]], b.tend[[4]])
    assert traders.at_the_cut(b, cut, later) is later  # opened in the control: nothing to cut


def test_weekend_bar_is_merged_into_monday():
    index = pd.to_datetime(["2025-03-07", "2025-03-09", "2025-03-10", "2025-03-11"], utc=True)   # vendredi, dimanche, lundi, mardi
    frame = pd.DataFrame({"open": [10, 11, 12, 13], "high": [10.5, 11.5, 12.5, 13.5], "low": [9.5, 10.8, 11.9, 12.9],
                          "close": [10.2, 11.2, 12.2, 13.2], "volume": [5, 1, 6, 7], "spread": [0.1, 0.3, 0.1, 0.1]}, index=index)
    merged = traders.merge_weekend(frame)
    assert list(merged.index.dayofweek) == [4, 0, 1]
    monday = merged.iloc[1]
    assert (monday["open"], monday["high"], monday["low"], monday["close"], monday["volume"]) == (11, 12.5, 10.8, 12.2, 7)


def test_buying_a_rising_market_wins_but_does_not_beat_the_market():
    """Une règle qui achète au hasard un marché qui monte gagne (t net élevé) sans avantage propre (t hors marché nul)."""
    rng = np.random.default_rng(7)
    n = 3000
    close = 100 * np.exp(np.cumsum(rng.normal(0.0006, 0.01, n)))
    open_ = np.r_[100.0, close[:-1]]
    rows = np.column_stack([open_, np.maximum(open_, close) * 1.002, np.minimum(open_, close) * 0.998, close])
    b = bars(rows, start="2015-01-01", kind="CURRENCIES")
    plan = {"buy_close": rng.random(n) < 0.3, "max_bars": 3}
    technique = traders.Technique("hasard", "Hasard", "", "", "", "", ("jour",), ("X",), lambda bars_, **_: plan, {"origine": {}})
    cut = int(b.tmin[2000])
    table = traders.verdicts(pd.DataFrame(traders.study(technique, {"X": b}, cut, "jour", progress=lambda *_: None)))
    main = table[table["portee"] == "principale"].iloc[0]
    assert main["sel_net"] > 0 and main["ctl_net"] > 0
    assert abs(main["edge_t"]) < 2 and not main["mieux"]
    assert set(table["portee"]) == {"principale", "tous", "classe", "marche"}


def test_report_is_written_for_an_empty_and_a_filled_table():
    technique = traders.Technique("t", "Technique", "Auteur", "https://exemple.test", "Annonce.", "Règle.", ("jour",), ("INDICES",),
                                  lambda b, **_: {"buy_close": np.arange(len(b)) % 7 == 0, "max_bars": 2}, {"origine": {}})
    rng = np.random.default_rng(1)
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, 1500)))
    rows = np.column_stack([close, close * 1.01, close * 0.99, close])
    table, info = traders.run("jour", {"X": bars(rows, start="2018-01-01", spread=0.01)}, [technique], None, progress=lambda *_: None, contexts=True)
    text = traders.to_markdown(table, [technique], {"jour": info})
    assert "### Technique" in text and "| Technique |" in text and "Bougies journalières" in text and "### Adaptations" in text
    assert "Pas encore mesurée" in traders.to_markdown(pd.DataFrame(), [technique], {})


def test_a_setting_already_seen_under_another_technique_keeps_a_line_in_its_own_note():
    """Les mêmes trades sous deux techniques ne comptent qu'une fois ; chaque fiche montre pourtant son réglage, une seule fois."""
    rule = lambda b, **_: {"buy_close": np.arange(len(b)) % 7 == 0, "max_bars": 2}
    pair = [traders.Technique(k, k, "", "", "", "", ("jour",), ("INDICES",), rule, {f"réglage {k}": {}}) for k in "ab"]
    close = 100 * np.exp(np.cumsum(np.random.default_rng(1).normal(0, 0.01, 1500)))
    rows = np.column_stack([close, close * 1.01, close * 0.99, close])
    table, info = traders.run("jour", {"X": bars(rows, start="2018-01-01")}, pair, None, progress=lambda *_: None)
    text = traders.to_markdown(table, pair, {"jour": info})
    assert list(table[table["portee"] == "principale"]["doublon"]) == [False, True]
    assert [text.count(f"| réglage {k}, ") for k in "ab"] == [1, 1] and "| réglage b, marchés de la source |" in text
    # deux marchés : les lignes par marché de b, déjà vues sous a, restent hors de ses « trois meilleurs marchés »
    both = {"X": bars(rows, start="2018-01-01"), "Y": dataclasses.replace(bars(rows[::-1], start="2018-01-01"), epic="Y")}
    table, info = traders.run("jour", both, pair, None, progress=lambda *_: None)
    assert [traders.to_markdown(table, pair, {"jour": info}).count(f"| réglage {k}, ") for k in "ab"] == [3, 1]


def test_context_is_known_before_the_bar_and_splits_a_rule():
    rng = np.random.default_rng(3)
    close = 100 * np.exp(np.cumsum(rng.normal(0.0003, 0.01, 1200)))
    rows = np.column_stack([close, close * 1.01, close * 0.99, close])
    b = bars(rows, start="2018-01-01")
    trend, busy = traders.context(b)
    assert np.isnan(trend[:200]).all() and trend[700] == float(close[699] > close[500:700].mean())
    later = rows.copy()
    later[900:] *= 3                                            # d'autres cours à partir de la bougie 900
    again = traders.context(bars(later, start="2018-01-01"))
    assert np.array_equal(trend[:901], again[0][:901], equal_nan=True) and np.array_equal(busy[:901], again[1][:901], equal_nan=True)
    technique = traders.Technique("t", "Technique", "", "", "", "", ("jour",), ("INDICES",),
                                  lambda b_, **_: {"buy_close": np.arange(len(b_)) % 5 == 0, "max_bars": 2}, {"origine": {}})
    table, _ = traders.run("jour", {"X": b}, [technique], None, progress=lambda *_: None, contexts=True)
    whole = table[(table["portee"] == "tous") & (table["contexte"] == "tout")].iloc[0]
    split = table[(table["portee"] == "tous") & table["contexte"].isin(["tendance haussière", "tendance baissière"])]
    assert len(split) == 2 and 0 < split["trades"].sum() < whole["trades"]              # les 200 premiers jours n'ont pas de tendance
    assert "achats seuls" not in set(table["contexte"])                                 # la règle n'achète que : rien à séparer
    assert set(table[table["portee"] == "marche"]["contexte"]) == {"tout"}             # pas de contexte marché par marché
    half = bars(np.repeat(rows[:300], 48, axis=0), step=30, start="2018-01-01")          # 48 bougies de 30 minutes par jour
    inside = traders.context(half)[0].reshape(300, 48)
    assert (np.isnan(inside) | (inside == inside[:, :1])).all() and np.nanmax(inside[250:]) in (0.0, 1.0)


def test_confirmed_lines_are_replayed_on_markets_never_looked_at():
    base = {"technique": "t", "nom": "Technique", "variante": "origine", "contexte": "tout", "trades": 100, "brut_pct": 0.3,
            "cout_pct": 0.01, "sel_net": 0.2, "sel_t": 3.5, "ctl_net": 0.2, "ctl_t": 2.5, "sel_an": 5.0, "ctl_an": 5.0, "edge_t": 2.5,
            "jugee": True, "retenue": True, "confirmee": True, "mieux": True, "ctl_days": 40, "doublon": False, "passe": True,
            "ctl_edge_t": 2.5, "stop_bougie": 0.0, "fixe": True, "hasard_ctl": 0.0}
    table = pd.DataFrame([{**base, "source": "jour", "portee": "marche", "lot": "BTCUSD"},
                          {**base, "source": "ailleurs", "portee": "classe", "lot": "CRYPTOCURRENCIES", "sel_net": -0.1, "ctl_net": -0.2,
                           "fixe": False, "retenue": False, "confirmee": False, "passe": False},
                          {**base, "source": "jour", "portee": "classe", "lot": "CURRENCIES"}])
    text = "\n".join(traders.replication(table))
    assert "BTCUSD : rejouée sur crypto hors univers" in text and "perd, mangée par les frais" in text    # une ligne d'un marché : sa classe
    assert "devises : aucun marché hors univers" in text
    assert traders.replication(table[table["source"] == "jour"]) == []
    tied = pd.DataFrame([{**base, "source": "jour", "portee": "classe", "lot": f"lot {k:02d}", "sel_t": 3.5 - k % 2} for k in range(40)]
                        + [table.iloc[1].to_dict()])
    order = [row.split("lot ")[1][:2] for row in traders.replication(tied) if "lot " in row]
    assert order == sorted(order, key=lambda k: (int(k) % 2, k))                  # à égalité de t, l'ordre du tableau, pas celui de la machine
    # de même dans les listes triées du rapport : ligne principale, « pas mieux qu'un acheteur », « sous la barre », trois meilleurs marchés
    low = {**base, "source": "jour", "fixe": False, "retenue": False, "confirmee": False}
    tied = pd.DataFrame([{**low, "nom": f"nom {k:02d}", "portee": "principale", "lot": "marchés de la source", "origine": True, "passe": False,
                          "sel_t": 3.5 - k % 2} for k in range(40)]
                        + [{**low, "portee": "marche", "lot": f"nom {k:02d}", "origine": False, "sel_t": 3.5 - k % 2} for k in range(40)])
    span = {"markets": [], **dict.fromkeys(("first", "cut", "last"), pd.Timestamp("2020-01-01"))}
    text = traders.to_markdown(tied, [traders.Technique("t", "Technique", "", "", "", "", ("jour",), (), None, {})], {"jour": span})
    ranks = [[int(row.split("nom ")[1][:2]) for row in part.splitlines() if row.startswith("| ") and "nom " in row] for part in text.split("\n### ")]
    first = sorted(range(40), key=lambda k: (k % 2, k))
    assert [r for r in ranks if r] == [first, first[:15], first[:12], first[:3]]


def test_bailout_leaves_at_the_first_winning_open():
    b = bars([(100, 100, 100, 100), (99, 100, 98, 99), (101, 102, 100, 100), (100, 100, 100, 100)])
    book = traders.play(b, {"buy_close": flag(4, 0), "bailout": True})
    assert list(book["exit"]) == [2] and list(book["price_out"]) == [101.0] and list(book["why"]) == ["ouverture"]


def test_reverse_turns_the_position_at_the_moving_stop_once_per_bar():
    rows = [(100, 100, 100, 100), (100, 103, 100, 102), (102, 102, 97, 98), (98, 99, 98, 98), (98, 98, 98, 98)]
    b = bars(rows)
    plan = {"buy_stop": col(5, i1=101.0, i2=104.0, i3=104.0), "sell_stop": col(5, i2=99.0, i3=95.0),
            "trail_long": col(5, i2=99.0, i3=95.0), "trail_short": col(5, i2=104.0, i3=104.0), "reverse": True, "max_bars": 3}
    book = traders.play(b, plan)
    assert list(book["way"]) == [1.0, -1.0] and list(book["price_in"]) == [101.0, 99.0]      # achat à 101, retourné à 99
    assert list(book["price_out"]) == [99.0, 98.0] and list(book["entry"]) == [1, 2]
    wild = bars([(100, 100, 100, 100), (100, 103, 100, 102), (102, 105, 97, 98), (98, 98, 98, 98), (98, 98, 98, 98)])
    book = traders.play(wild, plan)
    assert list(book["way"]) == [1.0, -1.0] and list(book["price_out"]) == [99.0, 104.0]     # retournée puis stoppée, pas de va-et-vient sans fin


def test_day_bars_rebuild_one_bar_per_session():
    rows = [(100, 101, 99, 100.5), (100.5, 103, 100, 102), (102, 102.5, 98, 99), (99, 100, 97, 98)]
    index = pd.to_datetime(["2025-03-03 14:30", "2025-03-03 15:00", "2025-03-04 14:30", "2025-03-04 15:00"], utc=True)
    frame = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index).assign(spread=[0.4, 0.2, 0.6, 0.2])
    days = traders.day_bars(traders.bars_of(frame, "X", "INDICES", 30))
    assert list(days.o) == [100, 102] and list(days.h) == [103, 102.5] and list(days.l) == [99, 97] and list(days.c) == [102, 98]
    assert list(days.sp) == [0.4, 0.6] and list(days.tend - days.tmin) == [60, 60]


def test_a_builder_may_return_trades_and_a_joint_one_all_markets():
    b = bars([(100, 101, 99, 100), (100, 102, 100, 102), (102, 104, 101, 103)] * 20, spread=0.2)
    own = lambda bars_, **_: traders.book_of(bars_, [0, 3], [1, 4], [1, 1], [100, 100], [102, 102], bars_.tend[[0, 3]], bars_.tend[[1, 4]], weight=[1, 0.5])
    technique = traders.Technique("t", "T", "", "", "", "", ("jour",), ("X",), own, {"origine": {}})
    book = traders.books_of(technique, {"X": b}, {})["X"]
    assert np.allclose(book["gross"], [0.02, 0.01]) and np.allclose(book["cost"], [0.002, 0.001]) and list(book["nights"]) == [1, 0.5]
    joint = traders.Technique("j", "J", "", "", "", "", ("jour",), ("X",), lambda markets, **_: {e: own(m) for e, m in markets.items()},
                              {"origine": {}}, joint=True, markets=("INDICES",))
    assert set(traders.books_of(joint, {"X": b, "Y": bars([(1, 1, 1, 1)] * 60, kind="SHARES")}, {})) == {"X"}


def test_a_reference_close_is_known_from_four_pm_new_york(tmp_path):
    (tmp_path / "VIX.csv").write_text("date,close\n2025-03-03,20\n2025-03-04,25\n")
    index = pd.DatetimeIndex(["2025-03-03 14:30", "2025-03-03 20:30", "2025-03-04 14:30", "2025-03-04 20:30"], tz="UTC")
    frame = pd.DataFrame({"open": 100.0, "high": 101.0, "low": 99.0, "close": 100.0, "spread": 0.0}, index=index)
    b = traders.bars_of(frame, "US500", "INDICES", 30)                   # fins de bougie : 15 h et 21 h UTC, soit 10 h et 16 h à New York
    seen = traders.reference("VIX", b, tmp_path)
    assert np.isnan(seen[0]) and list(seen[1:]) == [20.0, 20.0, 25.0]


def test_a_fabricated_market_keeps_its_rise_and_its_bars_but_not_the_order_of_near_days():
    rng = np.random.default_rng(3)
    close = 100 * np.exp(np.cumsum(rng.normal(0.001, 0.02, 400)))
    open_ = np.r_[100.0, close[:-1]] * np.exp(rng.normal(0, 0.003, 400))
    rows = np.column_stack([open_, np.maximum(open_, close) * 1.004, np.minimum(open_, close) * 0.996, close])
    real = {"X": bars(rows, start="2024-01-01", spread=0.05, kind="CRYPTOCURRENCIES"), "Y": bars(rows[50:] * 2, start="2024-02-20", spread=0.1)}
    made = traders.shuffled(real, np.random.default_rng(0))
    for epic, b in real.items():
        m = made[epic]
        assert len(m) == len(b) and (np.diff(m.tmin) > 0).all() and (m.tend - m.tmin == b.step).all()
        assert np.isclose(m.c[-1], b.c[-1]) and np.allclose(np.sort(m.h / m.l), np.sort(b.h / b.l))   # la hausse et chaque bougie restent
        assert (m.h >= np.maximum(m.o, m.c) - 1e-9).all() and (m.l <= np.minimum(m.o, m.c) + 1e-9).all()
        assert not np.allclose(m.c, b.c)                                           # l'ordre des jours, lui, a changé
        monday = int(real["X"].day[0]) - (int(real["X"].day[0]) + 3) % 7
        move = dict(zip(np.round(b.h / b.l, 12), (b.day - monday) // traders.BLOCK))   # chaque bougie reste dans son bloc
        assert all(move[shape] == block for shape, block in zip(np.round(m.h / m.l, 12), (m.day - monday) // traders.BLOCK))
        week = dict(zip(np.round(b.h / b.l, 12), (b.day + 3) % 7 < 5))            # un jour ouvré le reste, un week-end aussi
        assert all(week[shape] == open_day for shape, open_day in zip(np.round(m.h / m.l, 12), (m.day + 3) % 7 < 5))
    # le même tirage pour tous les marchés : deux bougies du même jour restent le même jour
    shape = lambda b: dict(zip(np.round(b.h / b.l, 12), b.day))
    x, y, moved_x, moved_y = shape(real["X"]), shape(real["Y"]), shape(made["X"]), shape(made["Y"])
    together = [k for k in y if k in x and x[k] == y[k]]
    assert len(together) > 300 and all(moved_x[k] == moved_y[k] for k in together)
    # avec la coupure : un bord de bloc tombe dessus, aucune journée ne change de période ni ne dépasse la fin des cours
    cut, last = int(real["X"].day[200]), max(int(b.day[-1]) for b in real.values())
    late = traders.shuffled(real, np.random.default_rng(0), cut)
    for epic, b in real.items():
        m = late[epic]
        side = dict(zip(np.round(b.h / b.l, 12), b.day >= cut))
        assert all(side[shape] == after for shape, after in zip(np.round(m.h / m.l, 12), m.day >= cut))
        assert m.day[-1] <= last and made[epic].day[-1] <= last and not np.allclose(m.c, b.c)


def every_world_does_as_well(seed):
    return np.ones((2, len(traders._JOB[4])), dtype=bool)


def test_a_line_is_replayed_on_fabricated_markets_and_dropped_when_chance_does_as_well(monkeypatch):
    """Un marché où chaque baisse est suivie d'une hausse : acheter après une baisse y gagne, et plus du tout une fois
    l'ordre des jours tiré au sort."""
    rng = np.random.default_rng(5)
    step = np.abs(rng.normal(0.004, 0.002, 2400)) * np.where(np.arange(2400) % 2, 1, -1)
    close = 100 * np.exp(np.cumsum(step))
    open_ = np.r_[100.0, close[:-1]]
    b = bars(np.column_stack([open_, np.maximum(open_, close), np.minimum(open_, close), close]), start="2016-01-04", kind="CURRENCIES")
    rule = lambda m, **_: {"buy_close": np.r_[False, m.c[1:] < m.c[:-1]], "max_bars": 1}
    technique = traders.Technique("t", "T", "", "", "", "", ("jour",), ("X",), rule, {"origine": {}, "autre": {}})
    cut = pd.Timestamp(int(b.tmin[1600]) * 60, unit="s", tz="UTC")
    table, _ = traders.run("jour", {"X": b}, [technique], cut, progress=lambda *_: None, worlds=8)
    main = table[(table["portee"] == "principale") & (table["variante"] == "origine")].iloc[0]
    assert main["fixe"] and main["retenue"] and main["confirmee"] and main["hasard"] == 0 and main["hasard_ctl"] == 0
    assert traders.verdict(main.to_dict()) == "confirmée"
    monkeypatch.setattr(traders, "_world", every_world_does_as_well)
    table, _ = traders.run("jour", {"X": b}, [technique], cut, progress=lambda *_: None, worlds=8)
    main = table[(table["portee"] == "principale") & (table["variante"] == "origine")].iloc[0]
    assert main["fixe"] and not main["retenue"] and not main["confirmee"] and main["hasard"] == 1
    assert traders.verdict(main.to_dict()) == "à la portée du hasard : 100,0 % des marchés fabriqués font aussi bien"
    assert "Double barre passée" in traders.to_markdown(table, [technique], {"jour": {"markets": ["X"], "first": cut, "cut": cut, "last": cut}})
    # des bougies de séance (elles ne vont pas de minuit à minuit) ne sont pas rejouées : la double barre juge seule
    session = dataclasses.replace(b, tend=b.tend - 600)
    table, _ = traders.run("jour", {"X": session}, [technique], cut, progress=lambda *_: None, worlds=8)
    assert table["fixe"].any() and table["hasard"].isna().all()


def test_the_report_counts_sorts_and_labels_its_lines():
    """Le rapport sur un tableau écrit à la main : les comptes de l'en-tête, l'ordre des tableaux, ce que chaque fiche montre
    ou cache, la contre-épreuve et le verdict de chaque ligne."""
    kept = {"technique": "t", "nom": "Achat du lundi", "variante": "origine", "origine": True, "source": "jour", "portee": "principale",
            "lot": "marchés de la source", "contexte": "tout", "trades": 100, "brut_pct": 0.3, "cout_pct": 0.01, "sel_net": 0.2,
            "sel_t": 3.5, "ctl_net": 0.1, "ctl_t": 2.5, "sel_an": 5.0, "ctl_an": 4.0, "edge_t": 2.5, "jugee": True, "fixe": True,
            "retenue": True, "confirmee": True, "passe": True, "doublon": False, "hasard": 0.0, "hasard_ctl": 0.0, "ctl_trades": 50,
            "ctl_days": 40, "ctl_edge_t": 2.5, "stop_bougie": 0.0}
    lost = {"fixe": False, "retenue": False, "confirmee": False, "passe": False}
    table = pd.DataFrame([
        {**kept, **lost, "technique": "u", "nom": "Autre", "sel_t": 1.0, "ctl_net": -0.1},                # gagne puis perd
        kept,
        {**kept, "variante": "plus fort", "origine": False, "sel_t": 5.0, "retenue": False, "confirmee": False, "hasard": 0.2},
        {**kept, "variante": "tardif", "origine": False, "sel_t": 4.0, "confirmee": False, "ctl_t": 1.0},
        {**kept, "portee": "tous", "lot": "tous les marchés", "doublon": True},                              # les mêmes trades que la ligne principale
        {**kept, **lost, "portee": "classe", "lot": "INDICES", "contexte": "achats seuls"},
        {**kept, **lost, "portee": "marche", "lot": "X", "sel_t": 9.0, "jugee": False},
        {**kept, **lost, "source": "ailleurs", "contexte": "achats seuls"}])
    pair = [traders.Technique(k, n, "", "", "", "", ("jour",), ("INDICES",), None, {}) for k, n in (("t", "Achat du lundi"), ("u", "Autre"))]
    span = {"markets": ["X"], "first": pd.Timestamp("2015-01-01"), "cut": pd.Timestamp("2023-01-01"), "last": pd.Timestamp("2026-01-01")}
    text = traders.to_markdown(table, pair, {"jour": span, "ailleurs": span})
    assert ("2 techniques, 5 lignes mesurées, 4 avec assez de jours pour être jugées. Double barre passée : 3. Retenues une fois le "
            "hasard mesuré : 2. Confirmées : 1.") in text
    assert "1 lignes de plus (lots réunis seulement, pas marché par marché), 1 avec assez de jours" in text
    main = "| Achat du lundi | 100 | +0,300 % | 0,010 % | +0,200 % | +3,5 | +0,100 % | +2,5 | +5,0 % | +4,0 % | +2,5 | confirmée |"
    assert text.count("| Achat du lundi |") == 1 and main in text and text.index(main) < text.index("| Autre | 100 |")
    best = [text.index(f"| Achat du lundi, {name}, marchés de la source |") for name in ("origine", "tardif", "plus fort")]
    assert best == sorted(best)                                    # confirmée, puis retenue, puis le reste, malgré un t plus fort
    assert "| Autre | 100 | +0,300 % | 0,010 % | +0,200 % | +1,0 | -0,100 % | +2,5 | +5,0 % | +4,0 % | +2,5 | ne tient pas |" in text
    assert "à la portée du hasard : 20,0 % des marchés fabriqués font aussi bien |" in text and "| pas confirmée |" in text
    assert "Positives sur les deux périodes" not in text and "| trop peu de trades |" not in text
    assert "origine, tous les marchés" not in text and "un des trois meilleurs" not in text and "(adaptation retenue)" not in text
    assert text.count("aucun marché hors univers pour la rejouer") == 1 and " : rejouée sur" not in text
    late = {**kept, "confirmee": False, "hasard_ctl": 0.3}
    assert traders.verdict(late) == "contrôle à la portée du hasard : 30,0 % des marchés fabriqués font aussi bien"
    assert traders.verdict({**late, "ctl_days": 10}) == "gagne aussi au contrôle, trop court pour compter"
    assert traders.verdict({**late, "ctl_trades": 0}) == "pas de trade au contrôle"


def test_out_of_universe_candles_play_the_daily_techniques_and_two_thirds_are_the_selection():
    rule = lambda b, **_: {"buy_close": np.arange(len(b)) % 7 == 0, "max_bars": 2}
    daily, fine = (traders.Technique(k, k, "", "", "", "", (source,), ("INDICES",), rule, {"origine": {}}) for k, source in (("j", "jour"), ("m", "minute")))
    table, info = traders.run("ailleurs", {"X": bars(FLAT * 50)}, [daily, fine], None, progress=lambda *_: None)
    assert set(table["technique"]) == {"j"} and (info["cut"] - info["first"]).days == 2 * (info["last"] - info["first"]).days // 3 == 199
    assert not len(traders.run("seance", {"X": bars(FLAT * 50)}, [daily, fine], None, progress=lambda *_: None)[0])


def test_a_market_the_broker_does_not_return_keeps_its_class(tmp_path, monkeypatch):
    class Client:
        def market(self, epic):
            if epic != "SOLUSD":
                raise ConnectionError("réseau coupé")
            return {"instrument": {"type": "CRYPTOCURRENCIES"}}

        def candles(self, *args, **options):
            return pd.DataFrame({"open": [1.0], "high": [1.0], "low": [1.0], "close": [1.0], "spread": [0.1]}, index=pd.date_range("2026-01-01", periods=1, tz="UTC"))

    monkeypatch.setattr(traders, "client_from_env", Client)
    (tmp_path / "classes.json").write_text('{"AAPL": "SHARES"}', encoding="utf-8")
    traders.fetch_extra(tmp_path)
    assert traders.read_json(tmp_path / "classes.json") == {"AAPL": "SHARES", "SOLUSD": "CRYPTOCURRENCIES"}


def test_a_reference_series_that_fails_to_download_fails_the_run(tmp_path, monkeypatch):
    import bot.data

    def down(symbols, start=None):
        raise bot.data.DataError("Yahoo ne renvoie rien")

    monkeypatch.setattr(bot.data, "yahoo_closes", down)
    monkeypatch.setattr(traders, "fetch_extra", lambda: 0)
    monkeypatch.setattr(traders.fetch_reference, "__defaults__", (tmp_path,))
    monkeypatch.setattr("sys.argv", ["fast.traders", "--extra"])
    assert traders.main() == 1 and not (tmp_path / "VIX.csv").exists()
    monkeypatch.setattr(bot.data, "yahoo_closes", lambda symbols, start=None: pd.DataFrame({"^VIX": [20.0]}, index=pd.to_datetime(["2026-12-15"])))
    assert traders.main() == 0 and traders.reference("VIX", bars([(1, 1, 1, 1)], start="2026-12-16"), tmp_path)[0] == 20.0


def test_the_ruleless_buyer_compounds_what_he_holds():
    close = 100 * 1.003 ** np.arange(1, 401)
    b = bars([(x / 1.003, x, x / 1.003, x) for x in close])
    book = traders.play(b, {"buy_close": flag(400, 0), "max_bars": 200})     # +0,3 % par jour, 199 jours et plus : la même hausse pour lui
    assert np.isclose(traders.bench(b, 10 ** 9, book)[0], book["gross"][0])

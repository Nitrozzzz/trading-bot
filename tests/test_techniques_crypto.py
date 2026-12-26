"""La famille « crypto » : séries de baisses, jours et heures fixes (heure d'été comprise), classement entre cryptos,
canaux à stop suiveur, rotation or / bitcoin, sur des bougies fabriquées."""

import numpy as np
import pandas as pd
import pytest

from fast import traders
from fast.techniques import crypto, indicators as ind
from tests.test_techniques_nuit import at, flat, local

NY, UTC = crypto.NY, crypto.UTC


@pytest.fixture(autouse=True)
def only_made_up_coins(monkeypatch):
    monkeypatch.setattr(crypto, "repo_cryptos", dict)   # les classements ne voient que les cryptos du test


def daily(closes, epic="BTCUSD", start="2025-01-01", weekdays=False):
    """Une bougie par jour (sept jours sur sept, ou les jours ouvrés), ouverture à la clôture de la veille."""
    c = np.asarray(closes, dtype=float)
    o = np.r_[c[0], c[:-1]]
    index = (pd.bdate_range if weekdays else pd.date_range)(start, periods=len(c), tz="UTC")
    frame = pd.DataFrame({"open": o, "high": np.maximum(o, c), "low": np.minimum(o, c), "close": c, "spread": 0.0}, index=index)
    return traders.bars_of(frame, epic, "COMMODITIES" if weekdays else "CRYPTOCURRENCIES", 1440)


def dates(b, rows):
    return [str(x.date()) for x in b.index[np.asarray(rows)]]


# --- Replis ---------------------------------------------------------------------------

def test_a_down_streak_between_two_averages_is_bought_at_the_next_open_and_held_seven_days():
    # quatre baisses après le saut à 30 ; à 26 : moyenne courte 27 (au-dessus), moyenne longue 25 (au-dessous)
    b = daily([10] * 6 + [30, 29, 28, 27, 26, 25, 24] + [24] * 8)
    plan = crypto.down_streak(b, under=3, over=6)
    assert list(np.flatnonzero(plan["buy_open"])) == [11]            # signal à la clôture de la bougie 10, achat à l'ouverture de la 11
    book = traders.play(b, plan)
    assert list(book["entry"]) == [11] and list(book["exit"]) == [17] and list(book["nights"]) == [7]
    assert book["price_in"][0] == 26 and book["price_out"][0] == 24
    three = crypto.down_streak(b, n=3, under=0, over=0)
    assert list(np.flatnonzero(three["buy_open"])) == [10, 11, 12, 13]   # trois baisses dès la bougie 9, jusqu'à la 12


def test_the_ten_percent_fall_is_measured_over_the_three_days_of_the_streak():
    b = daily([100, 100, 97, 94, 91, 100, 96, 93, 89, 89, 89, 80])
    plan = crypto.down_streak(b, n=3, hold=90, under=0, over=0, drop=0.10)
    assert list(np.flatnonzero(plan["buy_open"])) == [9]             # 91 / 100 : -9 %, rien ; 89 / 100 : -11 %
    book = traders.play(b, plan)
    assert list(book["exit"]) == [11] and book["why"][0] == "fin des cours"
    rising = crypto.down_streak(b, n=3, hold=90, under=0, over=0, drop=0.10, rising=2)
    assert not rising["buy_open"].any()                              # moyenne de 2 jours en baisse ce jour-là
    low = crypto.down_streak(b, n=3, under=0, over=0, low=5)
    assert list(np.flatnonzero(low["buy_open"])) == [5, 9]           # 91 et 89 : clôtures les plus basses de 5 jours
    high = daily([80, 100, 99, 98, 97, 97])                          # trois baisses, mais 80 est plus bas dans les 5 jours
    assert not crypto.down_streak(high, n=3, under=0, over=0, low=5)["buy_open"].any()


def climb(slope, n=230, fall=4.0):
    """Une hausse régulière, deux fortes baisses (bougies n - 4 et n - 3), un rebond, un jour de plus."""
    steps = np.full(n, slope)
    steps[n - 4:n - 2], steps[n - 2] = -fall, 3 * fall
    return 100 + np.cumsum(steps)


def test_rsi2_takes_the_three_strongest_signals_and_none_when_bitcoin_is_under_its_average():
    coins = {"BTCUSD": daily(climb(0.5, fall=-0.5))}                 # le bitcoin monte sans repli : pas de signal, régime haussier
    coins.update({name: daily(climb(slope), name) for name, slope in (("A", 0.5), ("B", 0.6), ("C", 0.7), ("D", 0.8))})
    books = crypto.rsi2_top(coins)
    assert books["BTCUSD"] is None and books["A"] is None            # A : le rendement sur 7 jours le plus faible des quatre
    for name in "BCD":
        assert list(books[name]["entry"]) == [227] and list(books[name]["exit"]) == [228]
        assert np.allclose(books[name]["weight"], 1 / 3)
        assert np.allclose(books[name]["gross"], (coins[name].c[228] / coins[name].c[227] - 1) / 3)
    every = crypto.rsi2_top(coins, slots=0)
    assert all(list(every[name]["entry"]) == [227] and every[name]["weight"][0] == 1 for name in "ABCD")
    bear = {**coins, "BTCUSD": daily(climb(-0.5, fall=0.5))}         # le bitcoin sous sa moyenne 50 jours
    assert all(book is None for book in crypto.rsi2_top(bear).values())
    assert list(crypto.rsi2_top(bear, regime=0)["D"]["entry"]) == [227]
    alone = crypto.rsi2_top({"D": coins["D"]}, slots=0, regime=0)    # la règle de base : celle de repli.rsi2, sous la moyenne 5 jours
    assert list(alone["D"]["entry"]) == [227] and list(alone["D"]["exit"]) == [228]


# --- Élan et tendance -----------------------------------------------------------------

def test_a_channel_enters_on_a_new_closing_high_and_trails_its_stop_at_the_middle():
    c = np.array([11.5, 9, 9.5, 11, 12, 13, 12.2, 12.4, 9, 9.5, 14, 15])
    # entrée à 11 : la plus haute des trois dernières clôtures, la sienne comprise (11,5 est sorti de la fenêtre)
    # stop à 10 (milieu de 9 et 11), puis 10,75 et 12 ; 12,2 reste au-dessus du stop de la veille (12), qui passe à 12,5 ;
    # 12,4 le touche. Nouvelle entrée à 14, encore ouverte à la fin : comptée au dernier cours
    assert crypto.channel(c, 3) == [(3, 7), (10, 11)]
    assert crypto.channel(np.array([10, 9, 8, 7, 6, 5.0]), 3) == []
    # le milieu des trois jours redescend à 12,9 : le stop reste à 13,25, que 13,1 touche
    assert crypto.channel(np.array([10, 10, 14, 13, 12.5, 13.3, 13.1, 13.1]), 3) == [(2, 6)]


def test_channels_share_the_position_between_windows_and_size_it_on_ninety_day_volatility():
    step = np.log(1.01)
    c = 100 * np.exp(np.cumsum(np.r_[np.tile([step, -step], 50), [0.05, 0.05, -0.2]]))   # 100 jours à ±1 %, une cassure, une chute
    b = daily(c)
    book = crypto.channels(b, windows=(3, 5))
    last = book["entry"] >= 100
    assert list(book["entry"][last]) == [100, 100] and list(book["exit"][last]) == [102, 102]   # les deux fenêtres cassent le même jour
    vol = ind.stdev(np.diff(np.log(c), prepend=np.nan), 90)[100] * 365 ** 0.5
    assert np.allclose(book["weight"][last], 0.25 / vol / 2) and 0.1 < 0.25 / vol < 2
    assert np.allclose(book["gross"][last], book["weight"][last] * (c[102] / c[100] - 1))
    assert (book["entry"] >= 90).all()                               # pas de position tant que la volatilité de 90 jours manque


def test_momentum_buys_strength_and_sells_under_the_middle():
    b = daily([100] * 20 + [110] * 5 + [95] * 3)
    book = traders.play(b, crypto.momentum(b, rule="bollinger"))
    assert list(book["entry"]) == [20] and list(book["exit"]) == [25]     # au-dessus de la bande haute, puis sous la moyenne 20 jours
    near = daily([99, 101] * 10 + [101.5, 110])                      # 101,5 : à 1,4 écart-type de la moyenne, sous la bande ; 110 : au-dessus
    assert list(np.flatnonzero(crypto.momentum(near, rule="bollinger")["buy_close"])) == [21]
    wave = daily(100 + np.r_[np.arange(10), 9 - np.arange(10)])
    book = traders.play(wave, crypto.momentum(wave))
    quick = ind.rsi(wave.c, 5)
    assert list(book["entry"]) == [int(np.flatnonzero(quick > 50)[0])] and list(book["exit"]) == [int(np.flatnonzero(quick < 50)[0])]


def test_eth_btc_thresholds_follow_the_bitcoin_regime():
    eth = daily(100 + np.cumsum(np.r_[np.tile([1.0, -1.0], 105), np.full(12, 1.0), np.full(18, -1.0)]), "ETHUSD")
    r, cross = ind.rsi(eth.c, 8), lambda hit: np.flatnonzero(hit & ~np.r_[False, hit[:-1]])
    for slope, enter, leave in ((1.0, 80, 65), (-1.0, 65, 70)):      # bitcoin au-dessus de sa moyenne 200 jours, puis dessous
        btc = daily(1000 + slope * np.arange(len(eth)))
        book = crypto.eth_btc_rsi({"BTCUSD": btc, "ETHUSD": eth})["ETHUSD"]
        entry = cross(r >= enter)
        entry = entry[entry >= 199]                                  # la moyenne 200 jours du bitcoin n'existe pas avant
        assert list(book["entry"]) == [entry[0]] and list(book["exit"]) == [cross(r < leave)[cross(r < leave) > entry[0]][0]]
    assert crypto.eth_btc_rsi({"ETHUSD": eth}) == {}


def test_gold_or_bitcoin_is_held_from_wednesday_to_wednesday():
    # semaines du jeudi au mercredi ; la clôture de chaque jour est celle de sa semaine
    weekly = {"BTCUSD": [100, 100, 110, 120, 112, 100, 90, 90], "GOLD": [100, 100, 100, 101, 102, 103, 102.5, 101]}
    btc = daily(np.repeat(weekly["BTCUSD"], 7), start="2025-01-02")
    gold = daily(np.repeat(weekly["GOLD"], 5), "GOLD", start="2025-01-02", weekdays=True)
    books = crypto.gold_bitcoin({"BTCUSD": btc, "GOLD": gold}, weeks=(2,))
    # semaine 2 et 3 : le bitcoin a le plus monté ; 4, 5 et 6 : l'or ; 7 : les deux baissent, rien
    assert dates(btc, books["BTCUSD"]["entry"]) == ["2025-01-22"] and dates(btc, books["BTCUSD"]["exit"]) == ["2025-02-05"]
    assert dates(gold, books["GOLD"]["entry"]) == ["2025-02-05"] and dates(gold, books["GOLD"]["exit"]) == ["2025-02-26"]
    assert np.allclose(books["BTCUSD"]["gross"], 112 / 110 - 1) and np.allclose(books["GOLD"]["gross"], 101 / 102 - 1)
    both = crypto.gold_bitcoin({"BTCUSD": btc, "GOLD": gold}, weeks=(2, 3))
    assert (both["BTCUSD"]["weight"] == 0.5).all() and len(both["BTCUSD"]["entry"]) == 2
    assert crypto.gold_bitcoin({"BTCUSD": btc}) == {}
    # semaine 7 : le bitcoin baisse moins que l'or, mais il baisse : rien non plus (une semaine de plus pour le voir)
    falls = {"BTCUSD": daily(np.repeat(weekly["BTCUSD"][:7] + [99, 99], 7), start="2025-01-02"),
             "GOLD": daily(np.repeat(weekly["GOLD"] + [101], 5), "GOLD", start="2025-01-02", weekdays=True)}
    assert dates(falls["BTCUSD"], crypto.gold_bitcoin(falls, weeks=(2,))["BTCUSD"]["entry"]) == ["2025-01-22"]


def test_the_volatility_cap_resizes_the_gold_or_bitcoin_position_every_wednesday():
    weekly = 100 * np.cumprod(np.tile([1.10, 1.02], 8))              # le bitcoin monte chaque semaine, l'or ne bouge pas
    btc = daily(np.repeat(weekly, 7), start="2025-01-02")
    gold = daily(np.full(5 * len(weekly), 100.0), "GOLD", start="2025-01-02", weekdays=True)
    book = crypto.gold_bitcoin({"BTCUSD": btc, "GOLD": gold}, weeks=(2,), cap=0.20)["BTCUSD"]
    # il faut 12 rendements hebdomadaires : première ligne le mercredi de la semaine 12, puis une par semaine
    assert dates(btc, book["entry"]) == ["2025-04-02", "2025-04-09", "2025-04-16"]
    assert dates(btc, book["exit"]) == ["2025-04-09", "2025-04-16", "2025-04-23"]
    assert np.allclose(book["weight"], 0.20 / (0.04 * 52 ** 0.5))                   # rendements de 10 % et 2 % : écart-type 4 %
    capped = crypto.gold_bitcoin({"BTCUSD": btc, "GOLD": gold}, weeks=(2,), cap=5.0)["BTCUSD"]
    assert (capped["weight"] == 1).all()                                            # jamais plus de 100 %


def test_study_weeks_count_seven_days_from_new_year_and_the_last_takes_the_rest():
    first = int(np.datetime64("2024-12-01").astype(np.int64))
    ends = (first + crypto.week_ends(first, 45)).astype("datetime64[D]").astype(str).tolist()
    assert ends == ["2024-12-01", "2024-12-08", "2024-12-15", "2024-12-22", "2024-12-31", "2025-01-07", "2025-01-14"]


def test_two_week_momentum_buys_the_best_fifth_sells_the_worst_and_keeps_a_coin_that_stays():
    # clôture de chaque semaine de l'étude (1er au 7 janvier, 8 au 14...), tenue toute la semaine, puis deux jours de plus
    weekly = {"A": [100, 100, 130, 150, 150, 150], "B": [100, 100, 110, 110, 140, 140], "C": [100] * 6,
              "D": [100, 100, 95, 95, 94, 94], "E": [100, 100, 80, 80, 80, 60]}
    coins = {name: daily(np.r_[np.repeat(week, 7), week[-1:] * 2], name) for name, week in weekly.items()}
    books = crypto.cross_momentum(coins)
    seen = {name: list(zip(dates(coins[name], bk["entry"]), dates(coins[name], bk["exit"]), bk["way"])) for name, bk in books.items() if bk}
    assert seen == {"A": [("2025-01-21", "2025-02-04", 1.0)],                    # la plus forte deux semaines de suite : une seule ligne
                    "B": [("2025-02-04", "2025-02-13", 1.0)],                    # encore tenue à la fin des cours
                    "D": [("2025-02-04", "2025-02-11", -1.0)],
                    "E": [("2025-01-21", "2025-02-04", -1.0), ("2025-02-11", "2025-02-13", -1.0)]}
    assert np.allclose(books["A"]["gross"], 150 / 130 - 1) and (books["A"]["weight"] == 1).all()
    assert books["C"] is None


# --- Jours et heures ------------------------------------------------------------------

def test_monday_is_bought_at_its_open_and_sold_at_its_close():
    b = daily(100 + np.arange(21), start="2025-01-06")               # trois semaines à partir d'un lundi
    book = traders.play(b, crypto.weekday_hold(b))
    assert dates(b, book["entry"]) == ["2025-01-06", "2025-01-13", "2025-01-20"] and (book["exit"] == book["entry"]).all()
    assert np.allclose(book["gross"][1:], b.c[book["entry"][1:]] / b.o[book["entry"][1:]] - 1) and list(book["nights"]) == [1, 1, 1]
    rest = traders.play(b, crypto.weekday_hold(b, days=(1, 2, 3, 4, 5, 6)))
    assert len(rest["entry"]) == 18 and not np.isin(rest["entry"], book["entry"]).any()
    friday = traders.play(b, crypto.weekday_hold(b, days=(4,), side=-1))
    assert dates(b, friday["entry"]) == ["2025-01-10", "2025-01-17", "2025-01-24"] and (friday["way"] == -1).all()


def test_the_month_end_trade_runs_from_the_25th_to_the_open_of_the_3rd():
    b = daily(100 + np.arange(100))                                  # du 1er janvier au 10 avril 2025
    book = traders.play(b, crypto.month_days(b))
    assert dates(b, book["entry"]) == ["2025-01-25", "2025-02-25", "2025-03-25"]
    assert dates(b, book["exit"]) == ["2025-02-03", "2025-03-03", "2025-04-03"]
    assert (book["price_in"] == b.o[book["entry"]]).all() and (book["price_out"] == b.o[book["exit"]]).all()
    assert list(book["nights"]) == [9, 6, 9]
    control = traders.play(b, crypto.month_days(b, buy=(5, 15), sell=(13, 23)))
    assert dates(b, control["entry"])[:3] == ["2025-01-05", "2025-01-15", "2025-02-05"] and (control["nights"][:-1] == 8).all()
    assert control["why"][-1] == "fin des cours"                     # l'achat du 5 avril, sans 13 avril dans les cours


def test_the_eleven_o_clock_trade_keeps_utc_hours_and_its_filter_reads_only_the_morning():
    b = flat("ETHUSD", 30, "2026-11-02", "2026-11-07")
    book = traders.play(b, crypto.day_bias(b))
    assert len(book["entry"]) == 5 and set(t[4:] for t in local(b, book["entry"], UTC)) == {"11:00"}
    assert set(t[4:] for t in local(b, book["exit"], UTC)) == {"23:30"} and (book["nights"] == 1).all()   # 23 h 45 n'existe pas à 30 minutes
    early = traders.play(b, crypto.day_bias(b, sell=1290))
    assert set(t[4:] for t in local(b, early["exit"], UTC)) == {"21:30"} and (early["nights"] == 0).all()
    short = traders.play(b, crypto.day_bias(b, buy=0, sell=660, side=-1))
    assert set(local(b, short["entry"], UTC)[k][4:] + ">" + local(b, short["exit"], UTC)[k][4:] for k in range(5)) == {"00:00>11:00"}
    quarter = flat("ETHUSD", 15, "2026-11-02", "2026-11-07")
    late = traders.play(quarter, crypto.day_bias(quarter))
    assert set(t[4:] for t in local(quarter, late["exit"], UTC)) == {"23:45"}
    b.h[at(b, "2026-11-03 09:00", UTC)] = 101.0                      # mardi matin : 1 % au-dessus du plus haut de lundi
    b.h[at(b, "2026-11-05 12:00", UTC)] = 102.0                      # jeudi après 11 h : trop tard pour jeudi, et vendredi ne le dépasse pas
    b.h[at(b, "2026-11-06 10:30", UTC)] = 102.5                      # vendredi : moins de 0,75 % au-dessus de jeudi
    strong = traders.play(b, crypto.day_bias(b, above=0.0075))
    assert local(b, strong["entry"], UTC) == ["Tue 11:00"]


def test_the_last_half_hour_follows_new_york_time_and_fades_the_one_before():
    # New York passe à l'heure d'hiver le 1er novembre 2026
    b = flat("BTCUSD", 30, "2026-10-29", "2026-11-05")
    b.c[at(b, "2026-10-30 16:00", NY)] = 99.0                        # baisse de 16 h à 16 h 30 : achat
    b.c[at(b, "2026-10-31 16:00", NY)] = 101.0                       # hausse : vente
    b.o[at(b, "2026-11-02 09:30", NY)] = 101.0                       # au-dessus du cours de 17 h la veille
    book = traders.play(b, crypto.last_half_hour(b))
    assert len(book["entry"]) == 7 and set(t[4:] for t in local(b, book["entry"], NY)) == {"16:00"}
    assert set(t[4:] for t in local(b, book["exit"], NY)) == {"16:30"} and (book["out"] - book["minute"] == 30).all()
    assert list(book["way"]) == [-1, 1, -1, -1, -1, -1, -1]                        # sans baisse : vendeur, comme la source
    assert np.allclose(book["gross"][:3], [0, 100 / 99 - 1, 1 - 100 / 101])
    first = traders.play(b, crypto.last_half_hour(b, signal="premiere"))
    # le 29 octobre n'a pas de cours de 17 h la veille : pas de trade
    assert local(b, first["entry"], NY)[0] == "Fri 16:00" and list(first["way"]) == [-1, -1, -1, 1, -1, -1]
    both = traders.play(b, crypto.last_half_hour(b, signal="deux"))
    # vendredi 30 : la première dit vente, l'avant-dernière achat ; lundi 2 : l'inverse ; les autres jours, vente des deux côtés
    assert local(b, both["entry"], NY) == ["Sat 16:00", "Sun 16:00", "Tue 16:00", "Wed 16:00"] and (both["way"] == -1).all()
    b.o[at(b, "2026-11-03 17:00", NY)] = 99.0                        # le trajet de mercredi matin part du cours de 17 h, pas de 18 h
    assert list(traders.play(b, crypto.last_half_hour(b, signal="premiere"))["way"]) == [-1, -1, -1, 1, -1, 1]

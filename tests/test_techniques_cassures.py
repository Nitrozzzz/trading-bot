"""La famille « cassures » : niveaux d'ordre posés pour le lendemain, position suivie de séance en séance sur des
bougies de 30 minutes, fenêtres de l'or à l'heure du serveur, figures de bougies, pivots."""

import dataclasses

import numpy as np

from fast import traders
from fast.techniques import cassures as cas
from tests.test_techniques import bars
from tests.test_techniques_nuit import at, flat, local, only

NY, PARIS = "America/New_York", "Europe/Paris"


def put(b, i, o, h, l, c):
    b.o[i], b.h[i], b.l[i], b.c[i] = o, h, l, c


def level(b, i, price):
    """Toutes les bougies de la tranche i au même cours."""
    put(b, i, price, price, price, price)


def book(b, built):
    return built if built is None or "gross" in built else traders.play(b, built)


def spots(x):
    return list(np.flatnonzero(~np.isnan(np.asarray(x, dtype=float))))


def mirror(b, around=200.0):
    """Les mêmes bougies dans un miroir (`around` moins chaque cours, le haut devenu le bas) : la vente d'une règle doit
    y faire ce que l'achat fait à l'endroit."""
    return dataclasses.replace(b, o=around - b.o, h=around - b.l, l=around - b.h, c=around - b.c)


# --- Position gardée plusieurs séances sur des bougies de 30 minutes ---------------------

def test_a_half_hour_position_leaves_at_the_first_winning_session_open_not_at_a_winning_half_hour():
    b = flat("US500", 30, "2026-11-02", "2026-11-07")                  # cinq séances de 13 bougies
    day = np.arange(len(b)) // 13
    put(b, 3, 100, 101.5, 100, 101.2)                                  # lundi : l'achat stop à 101 est servi
    level(b, slice(4, 13), 101.2)                                      # gagnant tout le lundi
    level(b, 13, 100.5)                                                # mardi ouvre perdant
    level(b, slice(14, 26), 101.5)                                     # puis gagnant, mais ce ne sont pas des ouvertures de séance
    level(b, slice(26, 65), 101.4)                                     # mercredi ouvre gagnant
    plan = {"buy_stop": np.where(day <= 1, 101.0, np.nan), "stop_dist": np.full(len(b), 2.0)}
    out = cas.held(b, plan, bailout=True)
    assert list(out["entry"]) == [3] and list(out["exit"]) == [26]     # l'ordre de mardi est ignoré : une position à la fois
    assert list(out["price_in"]) == [101.0] and list(out["price_out"]) == [101.4] and list(out["nights"]) == [2]
    assert out["out"][0] == b.tmin[26]
    two = cas.held(b, plan, days=2)                                    # clôture de la deuxième séance, celle de l'entrée comprise
    assert list(two["exit"]) == [25] and list(two["price_out"]) == [101.5] and two["out"][0] == b.tend[25]
    one = cas.held(b, plan, days=1)                                    # chaque séance fermée à sa clôture : mardi rejoue
    assert list(one["entry"]) == [3, 14] and list(one["exit"]) == [12, 25] and list(one["price_in"]) == [101.0, 101.5]
    b.l[15] = 98.5                                                     # mardi : le stop posé lundi (101 - 2) tient toujours
    hit = cas.held(b, plan, bailout=True)
    assert list(hit["exit"]) == [15] and list(hit["price_out"]) == [99.0]
    late = cas.held(b, {**plan, "buy_stop": np.where(day == 4, 101.0, np.nan)}, days=3)
    assert list(late["exit"]) == [len(b) - 1] and list(late["price_out"]) == [b.c[-1]]   # encore ouverte à la fin des cours : comptée au dernier cours


def test_on_daily_bars_the_engine_holds_the_position_itself():
    b = bars([(100, 101, 99, 100)] * 4)
    plan = {"buy_stop": np.full(4, 100.5)}
    assert cas.held(b, plan, days=3) == {**plan, "bailout": False, "max_bars": 3}
    assert cas.held(b, plan, bailout=True) == {**plan, "bailout": True}


# --- Oops ----------------------------------------------------------------------------------

def test_oops_buys_back_at_the_low_of_the_eve_after_an_open_below_it():
    b = flat("DE40", 30, "2026-11-02", "2026-11-05")                   # trois séances de 17 bougies
    b.h[5], b.l[9] = 101.0, 99.0                                       # lundi : de 99 à 101
    level(b, slice(17, 34), 98.5)                                      # mardi ouvre sous le plus bas de lundi
    put(b, 20, 98.5, 99.2, 98.5, 99.1)
    level(b, slice(21, 34), 99.1)
    level(b, slice(34, 51), 99.4)                                      # mercredi ouvre au-dessus du prix d'achat
    out = cas.oops(b)
    assert list(out["entry"]) == [20] and list(out["price_in"]) == [99.0]            # servi au plus bas de lundi
    assert list(out["exit"]) == [34] and list(out["price_out"]) == [99.4]            # première ouverture gagnante
    sold = cas.oops(mirror(b))                                         # le miroir : ouverture au-dessus du plus haut de lundi, vente à 101
    assert list(sold["way"]) == [-1.0] and list(sold["entry"]) == [20] and list(sold["price_in"]) == [101.0] and np.isclose(sold["price_out"], 100.6).all()
    same_day = cas.oops(b, exit=1, stop="atr")
    assert list(same_day["exit"]) == [33] and list(same_day["price_out"]) == [99.1]  # Oxfordstrat : clôture du jour d'entrée
    assert cas.oops(b, gap=0.01) is None                               # 98,5 n'est pas à 1 % sous 99
    assert list(cas.oops(b, gap=0.005)["entry"]) == [20]
    level(b, slice(17, 20), 100.5)                                     # ouverture dans l'amplitude de la veille : pas d'ordre
    assert cas.oops(b) is None


def gapped(epic, price, low, open_, entry, later):
    """Trois séances : la veille descend à `low`, le lendemain ouvre à `open_`, la bougie 20 remonte au plus bas de
    la veille, la bougie 25 est donnée."""
    b = flat(epic, 30, "2026-11-02", "2026-11-05", price=price)
    first = np.flatnonzero(b.first)[1]
    b.l[9] = low
    level(b, slice(first, len(b)), open_)
    put(b, first + 3, *entry)
    level(b, slice(first + 4, len(b)), entry[3])
    put(b, first + 8, *later)
    return b, first


def test_oops_stop_is_eighty_dax_points_on_germany_40_and_the_same_share_of_price_elsewhere():
    for price in (12000.0, 24000.0):                                   # 80 points quel que soit le niveau de l'indice
        b, _ = gapped("DE40", price, price - 100, price - 150, (price - 150, price - 90, price - 150, price - 95),
                      (price - 95, price - 95, price - 185, price - 170))
        out = cas.oops(b)
        assert list(out["price_in"]) == [price - 100] and list(out["price_out"]) == [price - 180]
    b, _ = gapped("FR40", 24000.0, 23900, 23850, (23850, 23910, 23850, 23905), (23905, 23905, 23815, 23830))
    assert list(cas.oops(b)["price_out"]) == [23905.0]                 # ailleurs 0,67 % du cours, soit 160 points : 23 815 ne touche rien
    b, _ = gapped("FR40", 24000.0, 23900, 23850, (23850, 23910, 23850, 23905), (23905, 23905, 23735, 23750))
    assert list(cas.oops(b)["price_out"]) == [23900 - 160.0]


def test_a_low_made_before_the_oops_entry_is_not_a_stop():
    # la séance ouvre 200 points sous le plus bas de la veille et y remonte dans la même demi-heure : le creux de la
    # bougie (son ouverture) est sous le stop, mais il précède l'achat
    b, first = gapped("DE40", 12000.0, 11900, 11700, (11700, 11950, 11700, 11940), (11940, 11940, 11930, 11940))
    level(b, slice(first + 17, len(b)), 11960.0)                       # la séance suivante ouvre gagnante
    out = cas.oops(b)
    assert list(out["entry"]) == [first + 3] and list(out["price_in"]) == [11900.0]
    assert list(out["exit"]) == [first + 17] and list(out["price_out"]) == [11960.0]
    b.c[first + 3] = 11810.0                                           # la bougie d'entrée clôture sous le stop (11 820) : stoppé
    assert list(cas.oops(b)["exit"]) == [first + 3] and list(cas.oops(b)["price_out"]) == [11820.0]
    level(b, slice(first, first + 3), 11850.0)                         # séance ouverte entre le stop et l'entrée :
    put(b, first + 3, 11850, 11950, 11810, 11940)                      # on ne sait pas lequel est venu d'abord, le pire est gardé
    assert list(cas.oops(b)["exit"]) == [first + 3] and list(cas.oops(b)["price_out"]) == [11820.0]


# --- Plage de l'or -------------------------------------------------------------------------

def gold():
    return flat("GOLD", 30, "2026-10-26", "2026-11-07", price=2000.0)  # New York passe à l'heure d'hiver le 1er novembre


def test_the_gold_window_follows_the_server_clock_new_york_plus_seven_hours():
    b = gold()
    plan = cas.gold_range(b, first=True)
    live = spots(plan["buy_stop"])
    assert {t[4:] for t in local(b, live, NY)} == {f"{h:02d}:{m}" for h in (23, *range(12)) for m in ("00", "30")}   # 6 h à 19 h au serveur
    assert {t[4:] for t in local(b, np.flatnonzero(plan["last"]), NY)} == {"11:30"}                                   # ferme à 19 h
    assert len(live) == 10 * 26                                         # dix journées, 26 demi-heures chacune
    utc = cas.gold_range(b, clock="UTC", first=True)
    assert {t[4:] for t in local(b, spots(utc["buy_stop"]), "UTC")} == {f"{h:02d}:{m}" for h in range(6, 19) for m in ("00", "30")}
    assert not spots(cas.gold_range(b, rule="B")["buy_stop"])           # plage nulle : sous 0,30 %, la version B saute la journée


def test_gold_five_minute_bars_keep_the_exact_minutes_of_the_source():
    b = flat("GOLD", 5, "2026-11-16", "2026-11-21", price=2000.0)
    plan = cas.gold_range(b, first=True)
    server = (b.local(NY)[1] + 420) % 1440
    assert server[spots(plan["buy_stop"])].min() == 6 * 60 + 5 and server[spots(plan["buy_stop"])].max() == 18 * 60 + 50
    assert set(server[plan["last"]]) == {18 * 60 + 50}                  # la bougie de 18 h 50 ferme à 18 h 55
    b.h[at(b, "2026-11-16 20:00", NY)] = 2050.0                         # 3 h au serveur : avant 3 h 05, hors de la plage
    b.h[at(b, "2026-11-16 20:05", NY)] = 2004.0
    b.h[at(b, "2026-11-16 23:05", NY)] = 2050.0                         # 6 h 05 : après la plage
    assert cas.gold_range(b, first=True)["buy_stop"][at(b, "2026-11-17 02:00", NY)] == 2004.0


def test_gold_range_orders_sit_on_the_range_and_both_sides_can_trade_the_same_day():
    b = gold()
    b.h[at(b, "2026-10-26 21:00", NY)], b.l[at(b, "2026-10-26 22:30", NY)] = 2010.0, 1995.0     # plage de mardi : 1995 à 2010
    b.h[at(b, "2026-10-26 19:30", NY)] = 2050.0                                                   # avant la plage : ne compte pas
    b.h[at(b, "2026-10-27 02:00", NY)] = 2012.0                                                   # cassure par le haut
    b.l[at(b, "2026-10-27 05:00", NY)] = 1990.0                                                   # puis par le bas
    b.h[at(b, "2026-10-27 21:00", NY)] = 2030.0                                                   # plage de mercredi : plus de 1 %
    tuesday = lambda trades: {k: v[b.day[trades["entry"]] == b.day[at(b, "2026-10-27 02:00", NY)]] for k, v in trades.items()}
    out = tuesday(cas.gold_range(b))
    assert sorted(out["way"]) == [-1.0, 1.0] and sorted(out["price_in"]) == [1995.0, 2010.0]
    assert set(local(b, out["exit"], NY)) == {"Tue 11:30"} and set(out["price_out"]) == {2000.0}
    first = tuesday(traders.play(b, cas.gold_range(b, first=True)))
    assert list(first["way"]) == [1.0]                                  # la première cassure prend la journée
    plan = cas.gold_range(b, first=True)
    assert plan["stop_long"][at(b, "2026-10-27 02:00", NY)] == 0.99 * 2010.0
    assert plan["stop_short"][at(b, "2026-10-27 02:00", NY)] == 1.01 * 1995.0
    assert np.isnan(plan["buy_stop"][at(b, "2026-10-28 02:00", NY)])    # plage trop large : journée sautée
    assert sorted(cas.gold_range(b, width=(0.0015, 0.0085))["way"]) == [-1.0, 1.0]      # 0,75 % : seule journée dans le filtre
    holes = np.ones(len(b), dtype=bool)
    holes[at(b, "2026-10-26 21:30", NY)] = False                        # une bougie de la plage manque : journée sautée
    assert cas.gold_range(only(b, holes), width=(0.0015, 0.0085)) is None
    bench = traders.play(b, cas.gold_range(b, rule="bench"))
    assert len(bench["entry"]) == 10 and {t[4:] for t in local(b, bench["entry"], NY)} == {"23:00"}


def test_gold_version_b_caps_the_stop_and_moves_it_to_the_entry_price():
    b = gold()
    b.h[at(b, "2026-10-26 21:00", NY)], b.l[at(b, "2026-10-26 22:30", NY)] = 2010.0, 1995.0
    b.h[at(b, "2026-10-27 02:00", NY)] = 2012.0                         # achat à 2010 ; stop au plus haut de 1995 et de 2010 - 0,6 %
    b.h[at(b, "2026-10-27 03:00", NY)] = 2030.0                         # 1,5 fois le risque (2028,09) est dépassé
    put(b, at(b, "2026-10-27 03:30", NY), 2020, 2020, 2005, 2006)       # la bougie suivante revient au prix d'entrée
    plan = cas.gold_range(b, rule="B")
    i = at(b, "2026-10-27 02:00", NY)
    assert np.isclose(plan["stop_long"][i], 2010 * 0.994) and np.isclose(plan["stop_short"][i], 1995 * 1.006) and plan["target_r"] == 2.5
    assert np.isnan(plan["buy_stop"][at(b, "2026-10-27 00:30", NY)]) and plan["buy_stop"][at(b, "2026-10-27 01:00", NY)] == 2010.0   # dès 8 h au serveur
    out = traders.play(b, plan)
    assert list(out["price_in"]) == [2010.0] and list(out["price_out"]) == [2010.0] and list(out["why"]) == ["stop"]
    assert {t[4:] for t in local(b, np.flatnonzero(plan["last"]), NY)} == {"13:30"}               # tout est fermé à 21 h au serveur
    m = mirror(b, 4000.0)                                               # le miroir : vente à 1990, stop ramené au prix d'entrée de même
    sold = traders.play(m, cas.gold_range(m, rule="B"))
    assert list(sold["way"]) == [-1.0] and list(sold["price_in"]) == [1990.0] and list(sold["price_out"]) == [1990.0] and list(sold["why"]) == ["stop"]
    padded = cas.gold_range(dataclass_spread(b, 0.5), rule="B", buffer=1.0)
    assert padded["buy_stop"][i] == 2010.5 and padded["sell_stop"][i] == 1994.5
    b.h[at(b, "2026-10-27 03:00", NY)] = 2025.0                         # 1,5 fois le risque n'est plus atteint : le stop reste à 1997,94
    assert list(traders.play(b, cas.gold_range(b, rule="B"))["why"]) == ["fin de séance"]
    b.h[at(b, "2026-10-27 21:00", NY)], b.h[at(b, "2026-10-28 21:00", NY)] = 2036.0, 2004.0      # plages de mercredi (1,8 %) et de jeudi (0,2 %)
    wide = cas.gold_range(b, rule="B")["buy_stop"]
    assert np.isnan(wide[at(b, "2026-10-28 02:00", NY)]) and np.isnan(wide[at(b, "2026-10-29 02:00", NY)])   # hors de 0,30 % à 1,60 % : journées sautées


def dataclass_spread(b, spread):
    b.sp[:] = spread
    return b


# --- Faux franchissement du plus haut ou du plus bas de la veille --------------------------

def test_a_false_break_of_the_eve_high_is_sold_when_the_next_bar_closes_back_below():
    b = flat("OIL_CRUDE", 30, "2026-11-02", "2026-11-06", price=70.0)
    b.h[at(b, "2026-11-02 10:00", NY)], b.l[at(b, "2026-11-02 11:00", NY)] = 71.0, 69.0          # journée de lundi : 69 à 71
    i = at(b, "2026-11-03 09:00", NY)
    b.h[i] = 71.3                                                       # mardi : une mèche au-dessus de 71
    put(b, i + 1, 70, 70.9, 70, 70.8)                                   # la bougie suivante clôture dessous : vente à 70,8
    plan = cas.false_break(b, stop=1.5)
    assert list(np.flatnonzero(plan["sell_close"])) == [i + 1] and not plan["buy_close"].any()
    out = traders.play(b, plan)
    assert list(out["price_in"]) == [70.8] and list(local(b, out["exit"], NY)) == ["Tue 16:30"]  # fermé à 17 h, fin de la journée
    m = mirror(b, 140.0)                                                # le miroir : mèche sous le plus bas de la veille, achat au retour dessus
    assert list(np.flatnonzero(cas.false_break(m)["buy_close"])) == [i + 1] and not cas.false_break(m)["sell_close"].any()
    m.l[i + 1] = m.c[i + 1] = 68.9                                      # la bougie suivante clôture encore dessous : l'achat attend le retour
    assert list(np.flatnonzero(cas.false_break(m)["buy_close"])) == [i + 2]
    assert not cas.false_break(b, rule="B")["sell_close"].any()         # version B : il faut une clôture au-dessus, pas une mèche
    b.c[i] = 71.2
    assert list(np.flatnonzero(cas.false_break(b, rule="B")["sell_close"])) == [i + 1]
    b.h[i + 3] = 72.4                                                   # stop à 1,50 dollar du prix d'entrée
    assert list(traders.play(b, cas.false_break(b, stop=1.5))["price_out"][:1]) == [70.8 + 1.5]
    aimed = cas.false_break(b, stop=1.4, target=1.8)
    assert set(aimed["stop_dist"]) == {1.4} and set(aimed["target_dist"]) == {1.8}


def test_on_minute_data_the_eve_and_the_day_of_an_index_are_its_cash_session():
    b = flat("DE40", 15, "2026-11-16", "2026-11-19")                    # cours à la minute : la nuit est cotée aussi
    keep = cas.in_session(b)
    assert {t[4:] for t in local(b, np.flatnonzero(keep), PARIS)} == {f"{h:02d}:{m:02d}" for h in range(9, 18) for m in (0, 15, 30, 45)} - {"17:30", "17:45"}
    b.h[at(b, "2026-11-16 20:00", PARIS)] = 150.0                       # le soir, hors séance : ne compte pas dans la veille
    b.h[at(b, "2026-11-16 11:00", PARIS)] = 101.0
    i = at(b, "2026-11-17 10:00", PARIS)
    put(b, i, 100, 101.5, 100, 101.2)
    plan = cas.false_break(b, rule="B")
    assert list(np.flatnonzero(plan["sell_close"])) == [i + 1]
    assert {t[4:] for t in local(b, np.flatnonzero(plan["last"]), PARIS)} == {"17:15"}


def test_a_day_without_session_bars_is_not_an_eve():
    b = flat("DE40", 15, "2026-10-23", "2026-10-28")                    # dimanche 25 octobre : Paris à l'heure d'hiver, pas New York
    sunday = at(b, "2026-10-25 23:00", PARIS)                           # la cotation reprend à 18 h, New York : un dimanche à Paris
    assert not cas.in_session(b)[b.day == b.day[sunday]].any()
    b.h[at(b, "2026-10-23 11:00", PARIS)] = 101.0
    high, low = cas.eve(b, cas.in_session(b))
    monday = at(b, "2026-10-26 10:00", PARIS)
    assert high[monday] == 101.0 and low[monday] == 100.0               # la veille de lundi est vendredi


# --- 80-20 -----------------------------------------------------------------------------------

def test_eighty_twenty_buys_back_at_the_eve_low_once_price_has_been_five_ticks_below():
    b = flat("US500", 30, "2026-11-02", "2026-11-05")
    put(b, 0, 110, 110, 105, 105)                                       # lundi : ouvre au plus haut (110)...
    level(b, slice(1, 12), 105.0)
    put(b, 12, 105, 105, 100, 100.5)                                    # ... et clôture dans les 20 % du bas (plus bas 100)
    level(b, slice(13, 26), 100.2)
    put(b, 15, 100.2, 100.2, 99.9, 99.95)                               # mardi : 99,9, plus de 5 ticks sous 100
    level(b, 16, 99.95)
    put(b, 17, 99.95, 100.3, 99.95, 100.2)
    plan = cas.eighty_twenty(b)
    assert spots(plan["buy_stop"]) == [16, 17] and set(plan["buy_stop"][16:18]) == {100.0}   # pas d'ordre avant le creux, ni après la touche
    out = traders.play(b, plan)
    assert list(out["entry"]) == [17] and list(out["price_in"]) == [100.0] and list(out["exit"]) == [25]
    assert np.isclose(plan["stop_long"][17], 99.9 * (1 - cas.TICK))
    m = mirror(b)                                                       # le miroir : veille ouverte au plus bas, clôturée en haut ; vente à son plus haut
    sold = traders.play(m, cas.eighty_twenty(m))
    assert list(sold["way"]) == [-1.0] and list(sold["entry"]) == [17] and list(sold["price_in"]) == [100.0]
    assert np.isclose(cas.eighty_twenty(m)["stop_short"][17], 100.1 * (1 + cas.TICK))
    b.sp[:] = 0.05                                                      # stop à 0,11 du prix d'achat, moins de trois écarts : trade refusé
    assert traders.play(b, cas.eighty_twenty(b)) is None                # et pas rejoué à l'ouverture suivante, au-dessus du niveau
    b.sp[:] = 0.0
    b.o[0] = 107.0                                                      # lundi n'ouvre plus dans les 20 % du haut
    assert not spots(cas.eighty_twenty(b)["buy_stop"])
    b.o[0], b.c[12] = 110.0, 102.5                                      # lundi clôture à 25 % du bas : hors des 20 %
    assert not spots(cas.eighty_twenty(b)["buy_stop"]) and not spots(cas.eighty_twenty(mirror(b))["sell_stop"])
    b.c[12] = 100.5
    put(b, 15, 100.2, 100.2, 99.97, 99.97)                              # mardi ne descend que de 3 ticks sous 100 : pas d'ordre
    level(b, 16, 99.97)
    put(b, 17, 99.97, 100.3, 99.97, 100.2)
    assert not spots(cas.eighty_twenty(b)["buy_stop"])


# --- Cassure de volatilité, NR7, stretch -----------------------------------------------------

def test_volatility_breakout_levels_start_from_the_open_or_from_the_eve_close():
    b = bars([(100, 104, 100, 102), (103, 106, 103, 105.5), (105, 106, 104, 105)])
    plan = cas.vol_breakout(b)
    assert plan["buy_stop"][1] == 103 + 0.5 * 4 and plan["sell_stop"][1] == 103 - 0.5 * 4 and plan["bailout"]
    assert plan["stop_long"][1] == plan["sell_stop"][1] and plan["stop_short"][1] == plan["buy_stop"][1]
    wang = cas.vol_breakout(b, k=0.6, exit="open")
    assert wang["buy_stop"][1] == 102 + 0.6 * 4 and "sell_stop" not in wang and wang["exit_long_open"].all()
    out = traders.play(b, wang)
    assert list(out["price_in"]) == [104.4] and list(out["price_out"]) == [105.0]   # vendu à l'ouverture du lendemain
    half = flat("US500", 30, "2026-11-02", "2026-11-05")
    half.h[3], half.l[5] = 102.0, 98.0                                  # lundi : amplitude de 4
    wh = cas.vol_breakout(half, k=0.25, exit="session")
    assert set(wh["buy_stop"][13:26]) == {101.0} and set(wh["sell_stop"][13:26]) == {99.0}
    assert set(wh["stop_dist"][13:26]) == {2.0} and set(wh["target_dist"][13:26]) == {2.0} and wh["max_per_day"] == 1


def narrowing(ranges, open_=100.0):
    """Des journées centrées sur leur ouverture, d'amplitude donnée."""
    return bars([(open_, open_ + r / 2, open_ - r / 2, open_) for r in ranges])


def test_nr7_is_the_narrowest_range_of_seven_days_and_the_stretch_starts_from_the_next_open():
    b = narrowing([10, 9, 8, 7, 6, 5, 4, 6, 6, 6, 3, 8])
    assert list(np.flatnonzero(cas.narrow(b))) == [6, 10]              # 4 puis 3 : plus étroits que les six jours d'avant
    assert not cas.narrow(narrowing([4, 5, 6, 7, 8, 9, 4]))[6]         # à égalité avec un des six : pas un NR7
    plan = cas.stretch(b)
    noise = np.array([10, 9, 8, 7, 6, 5, 4, 6, 6, 6, 3]) / 2           # plus petit de (haut - ouverture, ouverture - bas)
    assert spots(plan["buy_stop"]) == [11] and np.isclose(plan["buy_stop"][11], 100 + 2 * noise[1:].mean())
    assert np.isclose(plan["sell_stop"][11], 100 - 2 * noise[1:].mean()) and plan["max_bars"] == 10
    assert plan["stop_long"][11] == plan["sell_stop"][11]
    quiet = bars([(100, 110, 90, 100)] * 21 + [(100, 101, 99, 100)] * 4)
    assert list(np.flatnonzero(cas.narrow(quiet, 4, 20))) == [24]      # les 4 derniers jours tiennent en 2 points
    assert spots(cas.vol_breakout(narrowing([4, 5, 6, 7, 8, 9, 10, 3, 9]), after=True)["buy_stop"]) == [8]   # le lendemain du NR7
    assert spots(cas.vol_breakout(narrowing([10, 9, 12, 13]), after=True)["buy_stop"]) == [2]                 # ou d'un jour intérieur


def test_nr7_bought_at_the_close_is_sold_above_the_high_of_the_eve():
    b = bars([(100, 100 + r, 100 - r, 100) for r in (5, 5, 5, 5, 5, 5, 2)] + [(100, 101, 99, 100.5), (100.5, 103, 100, 102.5)])
    out = traders.play(b, cas.nr7_close(b))
    assert list(out["entry"]) == [6] and list(out["exit"]) == [8]      # 102,5 clôture au-dessus du plus haut de la veille (101)


def test_bulkowski_pattern_spans_the_seven_days_and_trades_its_first_close_outside():
    rows = [(100, 100 + r, 100 - r, 100) for r in (8, 7, 6, 5, 4, 3, 2)]            # figure : 92 à 108
    rows += [(100, 107, 99, 106), (106, 110, 105, 109), (109, 112, 108, 111), (111, 113, 110, 112)]
    b = bars(rows)
    plan = cas.nr7_figure(b)
    assert list(np.flatnonzero(plan["buy_open"])) == [9] and not plan["sell_open"].any()      # 109 clôture au-dessus de 108, une seule fois
    assert plan["stop_long"][9] == 92 and plan["target_long"][9] == 108 + 2 * 16
    sold = cas.nr7_figure(mirror(b))                                    # le miroir : clôture sous la figure, vente, objectif deux hauteurs plus bas
    assert list(np.flatnonzero(sold["sell_open"])) == [9] and not sold["buy_open"].any()
    assert sold["stop_short"][9] == 108 and sold["target_short"][9] == 92 - 2 * 16
    stop = cas.nr7_figure(b, entry="stop")
    assert list(stop["buy_stop"][7:9]) == [108.0, 108.0] and np.isnan(stop["buy_stop"][9:]).all()   # un cours est sorti le jour 8
    assert stop["target_long"][8] == 140 and stop["stop_long"][8] == 92
    far = bars(rows[:9] + [(141, 143, 140.5, 142), (142, 143, 141, 142)])                     # le jour d'entrée ouvre au-dessus de l'objectif (140)
    assert not cas.nr7_figure(far)["buy_open"].any() and traders.play(far, cas.nr7_figure(far)) is None
    assert not cas.nr7_figure(mirror(far))["sell_open"].any()
    leap = bars(rows[:7] + [(141, 143, 140.5, 142), (142, 143, 141, 142)])
    assert np.isnan(cas.nr7_figure(leap, entry="stop")["buy_stop"][7])                        # l'ordre stop non plus


# --- Écart d'ouverture ---------------------------------------------------------------------

def test_the_gap_is_faded_to_the_close_of_the_eve_or_closed_at_the_end_of_the_session():
    b = bars([(100, 101, 99, 100), (101, 101.5, 100.5, 100.8), (100, 101, 99.8, 100.2), (100.2, 100.2, 100.2, 100.2)])
    out = traders.play(b, cas.gap_fade(b))
    assert list(out["way"]) == [-1.0, 1.0] and list(out["price_in"]) == [101.0, 100.0]
    assert list(out["price_out"]) == [100.8, 100.8] and list(out["why"]) == ["durée", "objectif"]   # non comblé, puis comblé
    half = traders.play(b, cas.gap_fade(b, part=0.5))
    assert list(half["price_out"][:1]) == [100.5] and list(half["why"][:1]) == ["objectif"]
    inside = cas.gap_fade(bars([(100, 101, 99, 100), (100.5, 101, 100, 100), (101.5, 102, 101, 102)]), inside=True)
    assert list(inside["sell_open"]) == [False, True, False]            # 101,5 ouvre au-dessus du plus haut de la veille
    wide = [(100 + i % 2, 102 + i % 2, 98 + i % 2, 100 + i % 2) for i in range(16)]
    small = cas.gap_fade(bars(wide + [(100.5, 102, 99, 101), (103.5, 104, 102, 103)]), small=0.3)
    assert small["buy_open"][16] and not small["sell_open"][17]         # 0,5 point puis 2,5 points, pour un ATR(14) d'environ 4


# --- TTM Squeeze ---------------------------------------------------------------------------

def test_the_regression_end_point_matches_a_fitted_line():
    x = np.random.default_rng(0).normal(size=60).cumsum()
    got = cas.linreg_end(x, 20)
    assert np.isnan(got[:19]).all()
    for i in (19, 33, 59):
        slope, start = np.polyfit(np.arange(20), x[i - 19:i + 1], 1)
        assert np.isclose(got[i], start + 19 * slope)


def test_the_squeeze_fires_on_the_first_bar_out_of_compression_in_the_direction_of_momentum():
    quiet = [100 + 0.3 * (-1) ** i for i in range(45)]                  # clôtures serrées, bougies larges : compression
    closes = quiet + [100 + 2.5 * k for k in range(1, 12)] + [127 - 2.0 * k for k in range(1, 8)]
    b = bars([(c, c + 2, c - 2, c) for c in closes])
    plan = cas.squeeze(b)
    fire = list(np.flatnonzero(plan["buy_close"]))
    assert len(fire) == 1 and 45 <= fire[0] <= 52 and not plan["sell_close"].any()
    assert plan["stop_long"][fire[0]] == min(b.l[20:fire[0]])           # plus bas de la compression (connue depuis la 20e bougie)
    out = traders.play(b, plan)
    assert list(out["entry"]) == fire and out["exit"][0] > 56 and list(out["why"]) == ["signal"]   # deux bougies d'élan en recul
    m = mirror(b)                                                       # le miroir : la même cassure vers le bas est vendue
    sold = cas.squeeze(m)
    assert list(np.flatnonzero(sold["sell_close"])) == fire and not sold["buy_close"].any() and sold["stop_short"][fire[0]] == max(m.h[20:fire[0]])
    short = traders.play(m, sold)
    assert list(short["way"]) == [-1.0] and list(short["exit"]) == list(out["exit"]) and list(short["why"]) == ["signal"]


# --- Turtle Soup -----------------------------------------------------------------------------

def test_turtle_soup_waits_for_the_break_of_an_old_twenty_day_low():
    b = flat("US500", 30, "2026-10-05", "2026-11-07")                   # 25 séances
    day = np.arange(len(b)) // 13
    b.l[5 * 13 + 4] = 95.0                                              # plus bas de 20 jours, fait le jour 5
    first = 21 * 13
    put(b, first + 2, 100, 100, 94.8, 94.9)                             # jour 21 : le cours passe dessous
    put(b, first + 3, 94.9, 94.9, 94.85, 94.9)
    put(b, first + 4, 94.9, 95.2, 94.9, 95.1)                           # puis revient : achat 5 ticks au-dessus de 95
    level(b, slice(first + 5, len(b)), 95.1)
    plan = cas.turtle_soup(b, days=4)
    assert plan is not None and list(plan["entry"]) == [first + 4] and np.isclose(plan["price_in"][0], 95 * (1 + 5 * cas.TICK))
    assert list(plan["exit"]) == [24 * 13 + 12]                         # clôture du 4e jour, celui de l'entrée compris
    sold = cas.turtle_soup(mirror(b), days=4)                           # le miroir : vente 5 ticks sous l'ancien plus haut (105)
    assert list(sold["way"]) == [-1.0] and list(sold["entry"]) == [first + 4] and np.isclose(sold["price_in"][0], 105 * (1 - 5 * cas.TICK))
    b.sp[:] = 0.1                                                       # stop à moins de trois écarts : trade refusé, pas rejoué plus tard
    assert cas.turtle_soup(b, days=4) is None
    b.sp[:] = 0.0
    b.l[20 * 13 + 4] = 95.0                                             # le même plus bas refait la veille : trop récent
    assert cas.turtle_soup(b) is None
    b.l[20 * 13 + 4], b.l[18 * 13 + 4] = 100.0, 95.0                    # refait trois séances avant : encore trop récent, il en faut quatre
    assert cas.turtle_soup(b) is None and cas.turtle_soup(mirror(b)) is None
    assert day[first] == 21


def test_an_order_is_spent_by_its_first_touch():
    b = flat("US500", 30, "2026-11-02", "2026-11-04")                   # deux séances de 13 bougies
    b.h[3], b.l[16] = 101.5, 98.5
    plan = cas.once(b, {"buy_stop": np.full(len(b), 101.0), "sell_stop": np.full(len(b), 99.0), "stop_dist": np.ones(len(b))})
    assert spots(plan["buy_stop"]) == [0, 1, 2, 3] + [13, 14, 15, 16] and spots(plan["sell_stop"]) == spots(plan["buy_stop"])
    assert set(plan["stop_dist"]) == {1.0}                              # la touche d'un côté consomme les deux, chaque journée repart à neuf


def test_on_five_minute_bars_the_day_of_an_index_runs_from_six_pm_new_york():
    b = flat("US500", 5, "2026-10-05", "2026-11-07")                    # cours à la minute : coté jour et nuit
    b.l[at(b, "2026-10-08 11:00", NY)] = 95.0                           # plus bas de 20 jours
    put(b, at(b, "2026-11-03 03:00", NY), 100, 100, 94.8, 94.9)         # la nuit du 3 novembre : le cours passe dessous
    i = at(b, "2026-11-03 03:05", NY)
    put(b, i, 94.9, 95.2, 94.9, 95.1)                                   # et revient cinq minutes plus tard
    level(b, slice(i + 1, len(b)), 95.1)
    out = cas.turtle_soup(b, days=2)
    assert list(out["entry"]) == [i] and np.isclose(out["price_in"][0], 95 * (1 + 5 * cas.TICK))
    assert local(b, out["exit"], NY) == ["Wed 16:55"]                   # fin de la deuxième journée (18 h à 17 h, New York)
    days = cas.futures_day(b).day
    assert len(np.unique(days)) == 25 and days[at(b, "2026-10-11 19:00", NY)] == days[at(b, "2026-10-12 10:00", NY)]   # le dimanche soir va avec le lundi


def daily_soup(close=94.5):
    rows = [(100, 101, 99, 100)] * 28
    rows[5] = (100, 101, 95, 100)                                       # plus bas de 20 jours
    rows[21] = (100, 100, 94, close)                                    # jour 1 : nouveau plus bas, clôture dessous
    rows[22] = (94.5, 96, 94.2, 95.8)                                   # jour 2 : achat stop à 95
    return bars(rows)


def test_turtle_soup_plus_one_buys_the_day_after_a_close_below_the_old_low():
    b = daily_soup()
    plan = cas.turtle_plus(b, days=4)
    assert spots(plan["buy_stop"]) == [22] and plan["buy_stop"][22] == 95.0 and plan["max_bars"] == 4
    assert np.isclose(plan["stop_dist"][22], 6 * cas.ind.atr(b.h, b.l, b.c, 20)[21])
    out = traders.play(b, plan)
    assert list(out["entry"]) == [22] and list(out["price_in"]) == [95.0] and list(out["exit"]) == [25]
    assert not spots(cas.turtle_plus(daily_soup(close=95.5))["buy_stop"])           # clôture au-dessus de l'ancien plus bas
    sold = cas.turtle_plus(mirror(b), days=4)                           # le miroir : vente stop à l'ancien plus haut (105)
    assert spots(sold["sell_stop"]) == [22] and sold["sell_stop"][22] == 105.0 and not spots(sold["buy_stop"])
    assert not spots(cas.turtle_plus(mirror(daily_soup(close=95.5)))["sell_stop"])
    assert cas.turtle_plus(b, stop="book") is None                      # le stop du livre demande des bougies de 30 minutes


def test_the_book_stop_of_plus_one_sits_under_the_lows_of_both_days():
    b = flat("US500", 30, "2026-10-05", "2026-11-07")
    b.l[5 * 13 + 4] = 95.0
    put(b, 21 * 13 + 12, 100, 100, 94, 94.5)                            # jour 1 : plus bas 94, clôture à 94,5
    second = 22 * 13
    level(b, slice(second, len(b)), 94.5)
    put(b, second + 1, 94.5, 94.5, 93.5, 94.0)                          # jour 2 : plus bas 93,5 avant l'entrée
    put(b, second + 3, 94.0, 95.3, 94.0, 95.2)
    level(b, slice(second + 4, len(b)), 95.2)
    out = cas.turtle_plus(b, days=2, stop="book")                       # stop sous 93,5 : le creux d'avant l'entrée ne le touche pas
    assert list(out["entry"]) == [second + 3] and list(out["price_in"]) == [95.0] and list(out["exit"]) == [23 * 13 + 12]
    put(b, second + 6, 95.2, 95.2, 93.4, 93.6)                          # un nouveau plus bas après l'entrée : stoppé
    assert np.isclose(cas.turtle_plus(b, days=2, stop="book")["price_out"][0], 93.5 * (1 - cas.TICK))
    assert np.isclose(cas.turtle_plus(mirror(b), days=2, stop="book")["price_out"][0], 106.5 * (1 + cas.TICK))   # le miroir : stop au-dessus des deux plus hauts


# --- Points pivots ---------------------------------------------------------------------------

def test_pivot_levels_come_from_the_eve_and_the_range_play_needs_an_open_between_s1_and_r1():
    b = flat("EURUSD", 30, "2026-11-02", "2026-11-06")
    first = np.flatnonzero(b.first)
    one, two, three = first[1], first[2], first[3]                      # trois journées entières (17 h, New York)
    b.h[one + 3], b.l[one + 6], b.c[two - 1] = 110.0, 100.0, 104.0      # veille : 110, 100, clôture 104
    b.o[two] = 104.0
    plan = cas.pivots(b)
    p = (110 + 100 + 104) / 3
    for key, value in (("sell_limit", 2 * p - 100), ("buy_limit", 2 * p - 110), ("stop_short", p + 10), ("stop_long", p - 10), ("target_long", p)):
        assert np.isclose(plan[key][two:three], value).all(), key
    b.o[two] = 111.0                                                    # ouverture au-dessus de R1 : pas d'ordre
    assert np.isnan(cas.pivots(b)["sell_limit"][two:three]).all()
    b.c[two + 5] = 109.5                                                # première clôture au-dessus de R1 (109,33)
    b.c[two + 6] = 109.8
    broke = cas.pivots(b, rule="break")
    assert list(np.flatnonzero(broke["buy_close"][two:three])) == [5] and np.isclose(broke["target_long"][two + 5], p + 10) and np.isclose(broke["stop_long"][two + 5], p)
    sold = cas.pivots(mirror(b), rule="break")                          # le miroir : première clôture sous S1, objectif à S2
    assert list(np.flatnonzero(sold["sell_close"][two:three])) == [5] and np.isclose(sold["target_short"][two + 5], 190 - p) and np.isclose(sold["stop_short"][two + 5], 200 - p)


# --- Jour extérieur, jour intérieur, bougies -------------------------------------------------

OUTSIDE = [(100, 102, 99, 101), (101, 103, 98, 98.5), (98, 98.6, 97.8, 98.2), (98.4, 99, 98, 98.5), (98.5, 99, 98, 98.5)]


def test_the_outside_day_is_bought_on_a_lower_open_but_not_on_a_thursday():
    b = bars(OUTSIDE)                                                   # lundi 3 mars 2025 : l'entrée tombe un mercredi
    plan = cas.outside_day(b)
    assert list(np.flatnonzero(plan["buy_open"])) == [2] and np.isclose(plan["stop_dist"][2], 80 / 12000 * 98.5)
    out = traders.play(b, plan)
    assert list(out["price_in"]) == [98.0] and list(out["price_out"]) == [98.4] and list(out["why"]) == ["ouverture"]
    thursday = bars(OUTSIDE, start="2025-03-04")
    assert not cas.outside_day(thursday)["buy_open"].any() and cas.outside_day(thursday, skip=None)["buy_open"][2]
    higher = bars(OUTSIDE[:2] + [(99, 99.5, 98.8, 99.2)] + OUTSIDE[3:])
    assert not cas.outside_day(higher)["buy_open"].any() and cas.outside_day(higher, lower_open=False)["buy_open"][2]
    assert not cas.outside_day(bars([(100, 102, 99, 101), (101, 103, 98, 99.5)] + OUTSIDE[2:]))["buy_open"].any()   # clôture au-dessus du plus bas de la veille


def test_the_inside_day_sets_both_orders_for_the_next_day_only():
    b = bars([(100, 104, 96, 100), (100, 102, 98, 101), (101, 103, 100, 102.5), (102.5, 107, 102, 106.5), (106, 107, 105, 106)])
    plan = cas.inside_day(b)
    assert spots(plan["buy_stop"]) == [2] and plan["buy_stop"][2] == 102 and plan["sell_stop"][2] == 98
    assert plan["stop_long"][2] == 98 and plan["stop_short"][2] == 102   # le stop : l'autre côté du jour intérieur
    out = traders.play(b, plan)
    assert list(out["price_in"]) == [102.0] and list(out["price_out"]) == [106.0]   # objectif à une amplitude (4 points)
    assert cas.inside_day(b, r=2.0)["target_r"] == 2.0


def falling(last):
    """Douze bougies noires qui baissent d'un point par jour, puis la bougie donnée et dix jours de plus."""
    rows = [(120 - i, 120.2 - i, 119.3 - i, 119.5 - i) for i in range(12)]            # la dernière : ouvre à 109, clôture à 108,5
    return bars(rows + [last] + [(109, 110, 108.5, 109.5)] * 11)


def test_candles_are_read_as_bulkowski_defines_them():
    b = falling((108.2, 109.5, 108.0, 109.4))                           # ouvre sous 108,5, clôture au-dessus de 109 : avalement
    plan = cas.candles(b, trend=False)
    assert list(np.flatnonzero(plan["buy_close"])) == [12] and plan["max_bars"] == 10
    out = traders.play(b, plan)
    assert list(out["entry"]) == [12] and list(out["exit"]) == [22]    # vendu dix jours plus tard
    assert cas.candles(b, trend=False, stop=True)["stop_long"][12] == 108.0          # plus bas des deux bougies
    assert not cas.candles(b)["buy_close"].any()                        # pas de moyenne 200 jours : pas de tendance de fond
    assert not cas.candles(falling((108.2, 109.5, 108.0, 108.9)), trend=False)["buy_close"].any()   # ne dépasse pas l'ouverture de la noire
    hammer = falling((108.4, 108.52, 107.9, 108.5))                     # corps 0,1, ombre basse 0,5, ombre haute 0,02
    assert list(np.flatnonzero(cas.candles(hammer, pattern="hammer", trend=False)["buy_close"])) == [12]
    assert not cas.candles(falling((108.4, 108.8, 107.9, 108.5)), pattern="hammer", trend=False)["buy_close"].any()   # ombre haute trop longue
    rising = bars([(100 + i, 100.7 + i, 99.8 + i, 100.5 + i) for i in range(12)] + [(111.8, 112, 110.5, 110.6)] * 2)
    bear = cas.candles(rising, trend=False, side=-1)
    assert list(np.flatnonzero(bear["sell_close"])) == [12]             # blanche puis noire qui l'avale, après une hausse

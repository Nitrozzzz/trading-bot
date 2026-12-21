"""La famille « nuit » : fenêtres à heure fixe (heure d'été comprise), condition de fin de séance, zone de bruit gardée
la nuit, calendrier de la bourse de New York, panier des perdants de la nuit, écart du week-end, plage asiatique."""

import dataclasses

import numpy as np
import pandas as pd

from fast import rules, traders
from fast.techniques import calendrier, nuit
from tests.test_techniques import fake, market

NY, LONDON, FRANKFURT = nuit.NY, nuit.LONDON, nuit.FRANKFURT
FIELDS = ("o", "h", "l", "c", "sp", "v", "day", "tmin", "tend")


def flat(epic, step, start, end, price=100.0, spread=0.0):
    """Des bougies plates aux vraies heures du marché : chaque test y pose ses cours."""
    b = market(epic, 1 if step < 30 else step, start, end, 0)
    b = traders.resample(b, step) if step < 30 else b
    n = len(b)
    return dataclasses.replace(b, sp=np.full(n, spread), **{k: np.full(n, price) for k in "ohlc"})


def only(b, keep):
    return dataclasses.replace(b, index=b.index[keep], **{k: getattr(b, k)[keep] for k in FIELDS})


def at(b, when, zone):
    """La bougie qui ouvre à cette heure locale."""
    return int(np.flatnonzero(b.index == pd.Timestamp(when, tz=zone))[0])


def local(b, bars, zone):
    return [f"{t:%a %H:%M}" for t in b.index[np.asarray(bars)].tz_convert(zone)]


# --- Fenêtres à heure fixe ------------------------------------------------------------

def test_a_window_follows_local_time_across_the_clock_change():
    # Londres passe à l'heure d'hiver le 25 octobre 2026, New York le 1er novembre
    b = flat("GOLD", 30, "2026-10-19", "2026-11-07")
    book = traders.play(b, nuit.window(b, NY, 1080, 180, days=(0, 1, 2, 3)))
    assert len(book["entry"]) == 12                                           # trois semaines, du lundi au jeudi
    assert set(local(b, book["entry"], NY)) == {"Mon 18:00", "Tue 18:00", "Wed 18:00", "Thu 18:00"}
    assert set(local(b, book["exit"], NY)) == {"Tue 03:00", "Wed 03:00", "Thu 03:00", "Fri 03:00"}
    assert (book["out"] - book["minute"] == 9 * 60).all() and (book["nights"] == 0).all()
    with_sunday = traders.play(b, nuit.window(b, NY, 1080, 180, days=(6, 0, 1, 2, 3)))
    assert len(with_sunday["entry"]) == 14 and local(b, with_sunday["entry"], NY).count("Sun 18:00") == 2
    fix = traders.play(b, nuit.window(b, LONDON, 900, 630))
    # le dernier achat, sans lendemain dans les cours, est compté au dernier cours
    assert set(t[4:] for t in local(b, fix["entry"], LONDON)) == {"15:00"} and set(t[4:] for t in local(b, fix["exit"][:-1], LONDON)) == {"10:30"}
    assert fix["exit"][-1] == len(b) - 1 and fix["why"][-1] == "fin des cours"
    assert local(b, fix["entry"][4:5], LONDON) + local(b, fix["exit"][4:5], LONDON) == ["Fri 15:00", "Mon 10:30"]   # le week-end est traversé
    assert list(fix["nights"][:5]) == [1, 1, 1, 1, 3]
    short = traders.play(b, nuit.window(b, LONDON, 630, 900, side=-1))
    assert (short["way"] == -1).all() and (short["out"] - short["minute"] == 270).all()


def test_a_missing_exit_bar_is_replaced_by_the_next_one_and_a_missing_entry_bar_skips_the_night():
    b = flat("GOLD", 30, "2026-11-02", "2026-11-07")
    holes = np.ones(len(b), dtype=bool)
    holes[[at(b, "2026-11-03 03:00", NY), at(b, "2026-11-03 18:00", NY)]] = False
    b = only(b, holes)
    book = traders.play(b, nuit.window(b, NY, 1080, 180))
    assert local(b, book["entry"], NY) == ["Mon 18:00", "Wed 18:00", "Thu 18:00"]
    assert local(b, book["exit"], NY) == ["Tue 03:30", "Thu 03:00", "Fri 03:00"]


def test_the_night_drift_is_bought_at_half_past_one_and_only_after_a_falling_close_when_asked():
    b = flat("US500", 15, "2026-11-02", "2026-11-14")
    for day, close in (("2026-11-02", 99.0), ("2026-11-03", 101.0), ("2026-11-05", 99.5), ("2026-11-06", 99.0), ("2026-11-10", 99.0)):
        b.c[at(b, f"{day} 16:00", NY)] = close                                # la bougie de 16 h ferme à 16 h 15
    every = traders.play(b, nuit.derive(b))
    assert len(every["entry"]) == 10 and set(t[4:] for t in local(b, every["entry"], NY)) == {"01:30"}
    assert set(t[4:] for t in local(b, every["exit"], NY)) == {"03:30"} and (every["nights"] == 0).all()
    hour = traders.play(b, nuit.derive(b, buy=120, sell=180))
    assert (hour["out"] - hour["minute"] == 60).all()
    late = traders.play(b, nuit.derive(b, buy=1410))                          # 23 h 30 la veille, dimanche soir compris
    assert local(b, late["entry"][:2], NY) == ["Sun 23:30", "Mon 23:30"] and (late["out"] - late["minute"] == 240).all()
    after = traders.play(b, nuit.derive(b, after="fin"))
    # lundi 2 en baisse : mardi ; mardi 3 en hausse, mercredi 4 plat : rien ; jeudi 5 et vendredi 6 en baisse : vendredi et lundi
    assert [f"{t:%m-%d}" for t in b.index[after["entry"]].tz_convert(NY)] == ["11-03", "11-06", "11-09", "11-11"]
    gone = np.ones(len(b), dtype=bool)
    gone[at(b, "2026-11-09 16:00", NY)] = False                               # sans fin de séance lundi 9, le signal de vendredi est trop vieux mardi
    stale = traders.play(only(b, gone), nuit.derive(only(b, gone), after="fin"))
    assert [f"{t:%m-%d}" for t in only(b, gone).index[stale["entry"]].tz_convert(NY)] == ["11-03", "11-06", "11-09", "11-11"]
    b = flat("US500", 15, "2026-11-02", "2026-11-07")
    b.o[at(b, "2026-11-03 09:30", NY)], b.c[at(b, "2026-11-03 15:45", NY)] = 100.0, 99.0     # séance du mardi sous son ouverture
    b.c[at(b, "2026-11-04 16:00", NY)] = 98.0                                # après 16 h : hors de la séance
    session = traders.play(b, nuit.derive(b, after="seance"))
    assert [f"{t:%m-%d}" for t in b.index[session["entry"]].tz_convert(NY)] == ["11-04"]


def test_the_european_night_runs_from_the_close_to_the_next_open():
    b = flat("DE40", 30, "2026-11-02", "2026-11-07")
    first, last = np.flatnonzero(b.first), np.flatnonzero(b.last)
    b.o[last], b.c[last], b.o[first] = 99.0, 100.0, 101.0
    book = traders.play(b, nuit.close_to_open(b))
    assert list(book["entry"]) == list(last[:-1]) and list(book["exit"]) == list(first[1:])
    assert np.allclose(book["gross"], 0.01) and list(book["nights"]) == [1, 1, 1, 1]
    assert local(b, book["entry"][:1], FRANKFURT) == ["Mon 17:00"] and (book["out"] - book["minute"] == 930).all()   # de 17 h 30 à 9 h
    early = traders.play(b, nuit.close_to_open(b, early=True))
    assert np.allclose(early["gross"][:-1], 101 / 99 - 1) and (early["out"] - early["minute"] == 960)[:-1].all()
    assert np.isclose(early["gross"][-1], 100 / 99 - 1)                      # la dernière nuit manque : comptée au dernier cours
    us = flat("US500", 30, "2026-11-02", "2026-11-07")
    night = traders.play(us, nuit.close_to_open(us))
    assert (night["out"] - night["minute"] == 1050).all()                     # de 16 h à 9 h 30


def test_at_the_minute_the_european_night_keeps_frankfurt_time_and_skips_the_sunday_reopening():
    # du 25 au 31 octobre 2026 New York est encore à l'heure d'été : la reprise du dimanche tombe à 23 h à Francfort
    b = flat("DE40", 15, "2026-10-22", "2026-10-29")
    assert "Sun 23:00" in local(b, np.arange(len(b)), FRANKFURT)
    book = traders.play(b, nuit.close_to_open(b))
    # la nuit de mercredi, sans lendemain dans les cours, est comptée au dernier cours
    assert local(b, book["entry"], FRANKFURT) == ["Thu 17:15", "Fri 17:15", "Mon 17:15", "Tue 17:15", "Wed 17:15"]
    assert local(b, book["exit"][:-1], FRANKFURT) == ["Fri 09:00", "Mon 09:00", "Tue 09:00", "Wed 09:00"]
    assert list(book["nights"][:-1]) == [1, 3, 1, 1] and book["exit"][-1] == len(b) - 1
    early = traders.play(b, nuit.close_to_open(b, early=True))
    assert set(t[4:] for t in local(b, early["entry"], FRANKFURT)) == {"17:00"}
    us = flat("US500", 15, "2026-11-02", "2026-11-07")
    night = traders.play(us, nuit.close_to_open(us))
    assert set(t[4:] for t in local(us, night["entry"], NY)) == {"16:00"} and set(t[4:] for t in local(us, night["exit"][:-1], NY)) == {"09:30"}


# --- Zone de bruit gardée la nuit -----------------------------------------------------

def test_carrying_longs_overnight_changes_nothing_but_the_exit_of_longs_still_open_at_the_close():
    b = fake("demi-heure")["US100"]
    flat_book, carried, mirror = (traders.play(b, nuit.noise_carry(b, carry=c)) for c in ("", "long", "short"))
    held = np.zeros(len(b))
    for i, j, way in zip(flat_book["entry"], flat_book["exit"], flat_book["way"]):
        held[i + 1:j + 1] = way
    rule = rules.noise_area(b.frame().tz_convert(NY), 14).to_numpy()          # la règle du bot : décidée à une clôture, tenue une bougie
    assert (held[1:] == rule[:-1]).all()
    for book, way in ((carried, 1), (mirror, -1)):
        assert list(book["entry"]) == list(flat_book["entry"]) and list(book["way"]) == list(flat_book["way"])
        moved = book["exit"] != flat_book["exit"]
        expected = (flat_book["way"] == way) & b.last[flat_book["exit"]]
        assert moved.any() and (moved == expected).all()
        assert (book["exit"][moved] == flat_book["exit"][moved] + 1).all() and b.first[book["exit"][moved]].all()
        assert np.allclose(book["price_out"][moved], b.o[book["exit"][moved]]) and (book["nights"][moved] >= 1).all()
    assert not b.last[flat_book["entry"]].any()                               # rien n'est ouvert sur la dernière bougie


def test_the_end_of_session_exit_of_the_bot_can_be_carried_too():
    b = fake("demi-heure")["DE40"]
    book = traders.play(b, nuit.noise_carry(b, carry="", hold=True))
    held = np.zeros(len(b))
    for i, j, way in zip(book["entry"], book["exit"], book["way"]):
        held[i + 1:j + 1] = way
    rule = rules.noise_area_exit(b.frame().tz_convert("Europe/Paris"), 14, hold=True).to_numpy()
    assert (held[1:] == rule[:-1]).all()


# --- Bitcoin et calendrier de la bourse de New York ------------------------------------

def test_the_nyse_calendar_is_coherent():
    days = pd.DatetimeIndex(calendrier.NYSE.astype("datetime64[D]"))
    days = days[days.year >= 2024]
    assert days.is_monotonic_increasing and days.is_unique and (days.dayofweek < 5).all()
    assert days.year.value_counts().sort_index().to_dict() == {2024: 10, 2025: 11, 2026: 10}   # 2025 : le deuil national du 9 janvier
    for year in (2024, 2025, 2026):
        mine = days[days.year == year]
        thanksgiving = mine[mine.month == 11][0]
        assert thanksgiving.dayofweek == 3 and 22 <= thanksgiving.day <= 28
        assert {(d.month, d.dayofweek) for d in mine if d.month in (2, 5, 9)} == {(2, 0), (5, 0), (9, 0)}   # trois lundis
        assert pd.Timestamp(year, 1, 1) in mine and pd.Timestamp(year, 12, 25) in mine and pd.Timestamp(year, 6, 19) in mine


def test_bitcoin_is_bought_at_the_close_of_a_trading_day_and_sold_when_the_exchange_reopens():
    b = flat("BTCUSD", 30, "2026-11-09", "2026-12-02")                        # Thanksgiving : jeudi 26 novembre 2026
    book = traders.play(b, nuit.btc_night(b, always=True))
    entries, exits = local(b, book["entry"], NY), local(b, book["exit"], NY)
    # le dernier achat, sans lendemain dans les cours, est compté au dernier cours
    assert set(t[4:] for t in entries) == {"16:00"} and set(t[4:] for t in exits[:-1]) == {"10:00"}
    assert not {t[:3] for t in entries} & {"Sat", "Sun"} and not {t[:3] for t in exits} & {"Sat", "Sun"}
    days = [f"{t:%m-%d}" for t in b.index[book["entry"]].tz_convert(NY)]
    out = [f"{t:%m-%d}" for t in b.index[book["exit"]].tz_convert(NY)]
    assert "11-26" not in days and "11-26" not in out
    assert out[days.index("11-25")] == "11-27" and out[days.index("11-27")] == "11-30"   # le férié puis le week-end sont traversés
    assert set(t[4:] for t in local(b, traders.play(b, nuit.btc_night(b, always=True, sell=570))["exit"][:-1], NY)) == {"09:30"}
    three = traders.play(b, nuit.btc_night(b, always=True, days=(4, 0, 1)))
    assert {t[:3] for t in local(b, three["entry"], NY)} == {"Fri", "Mon", "Tue"}


def test_bitcoin_is_bought_only_at_a_ten_day_high():
    b = flat("BTCUSD", 30, "2026-11-09", "2026-12-02")
    fall = 100.0 - np.arange(len(b)) * 0.01                                   # un cours qui baisse sans arrêt : jamais au plus haut
    b = dataclasses.replace(b, **{k: fall.copy() for k in "ohlc"})
    assert traders.play(b, nuit.btc_night(b)) is None and traders.play(b, nuit.btc_night(b, high="hours")) is None
    spike = at(b, "2026-11-24 16:00", NY)                                     # mardi 24 : au-dessus des relevés de 16 h des neuf jours d'avant
    b.o[spike] = b.o[at(b, "2026-11-15 16:00", NY)] + 0.001
    book = traders.play(b, nuit.btc_night(b))
    assert list(book["entry"]) == [spike] and local(b, book["exit"], NY) == ["Wed 10:00"]
    assert traders.play(b, nuit.btc_night(b, high="hours")) is None           # mais pas au-dessus des cours des 240 dernières heures
    b.o[spike] = b.o[spike - 479] + 0.001
    assert list(traders.play(b, nuit.btc_night(b, high="hours"))["entry"]) == [spike]
    daily = traders.day_bars(b)
    closes = np.r_[np.arange(100.0, 112.0), 110.0, 113.0, 112.0]
    daily = dataclasses.replace(only(daily, np.arange(len(daily)) < len(closes)), **{k: closes for k in "ohlc"})
    book = traders.play(daily, nuit.btc_high(daily))
    assert list(book["entry"]) == [9, 13] and list(book["exit"]) == [12, 14]  # tenu tant que la clôture est la plus haute de 10


# --- Panier des perdants de la nuit ---------------------------------------------------

def test_night_losers_are_weighted_against_the_basket_average_and_closed_the_same_day():
    feed = {epic: flat(epic, 30, "2026-11-02", "2026-11-05") for epic in ("US100", "US500", "US30")}
    for epic, night, second, close in (("US100", 99.0, 99.5, 100.0), ("US500", 100.0, 100.0, 101.0), ("US30", 102.0, 101.0, 100.0)):
        b = feed[epic]
        day2 = np.flatnonzero(b.first)[1]
        b.o[day2], b.o[day2 + 1], b.c[np.flatnonzero(b.last)[1]] = night, second, close
    books = nuit.night_losers(feed)
    # nuits de -1 %, 0 % et +2 % : moyenne +1/3 ; écarts à la moyenne +4/3, +1/3, -5/3 ; 100 % d'achats et 100 % de ventes
    weights = {"US100": 0.8, "US500": 0.2, "US30": -1.0}
    for epic, b in feed.items():
        first, last = np.flatnonzero(b.first), np.flatnonzero(b.last)
        book = books[epic]
        assert list(book["entry"]) == [first[1], first[2]] and list(book["exit"]) == [last[1], last[2]]   # pas de veille le premier jour
        assert book["way"][0] == np.sign(weights[epic]) and np.isclose(book["steps"][0], 13 * abs(weights[epic]))
        assert np.isclose(book["gross"][0], weights[epic] * (b.c[last[1]] / b.o[first[1]] - 1))
        assert (book["nights"] == 0).all()
    late = nuit.night_losers(feed, late=True)
    b = feed["US30"]
    assert late["US30"]["entry"][0] == np.flatnonzero(b.first)[1] + 1 and np.isclose(late["US30"]["gross"][0], -1.0 * (100 / 101 - 1))
    assert np.isclose(sum(abs(weights[e]) for e in weights), 2.0)
    assert nuit.night_losers({"US100": feed["US100"]}) == {}                  # un seul marché : pas de panier


# --- Écart du week-end ----------------------------------------------------------------

def weeks(epic="EURUSD", price=1.1):
    b = flat(epic, 30, "2026-10-04", "2026-11-21", price=price, spread=0.0001)
    b.h[:], b.l[:] = price + 0.005, price - 0.005                             # chaque journée fait 100 pips : ATR de 100 pips
    week = (b.tmin - 3600) // 10080
    return b, np.flatnonzero(np.r_[False, week[1:] != week[:-1]]), np.flatnonzero(np.r_[week[1:] != week[:-1], True])


def test_the_weekend_gap_is_faded_until_friday_when_it_is_worth_five_spreads():
    b, start, end = weeks()
    assert set(local(b, start, NY)) == {"Sun 17:00"} and set(local(b, end, NY)) == {"Fri 16:30"}
    b.c[end[2]], b.c[end[4]] = 1.1010, 1.0990                                 # clôtures des vendredis 23 octobre et 6 novembre
    b.o[start[1]], b.o[start[2]], b.o[start[3]] = 1.0980, 1.1013, 1.1030       # -20 pips ; +3 pips, sous 5 écarts achat-vente ; +30 pips
    book = traders.play(b, nuit.weekend_gap(b))
    # le 8 novembre la reprise à 1,1000 est 10 pips au-dessus de la clôture du vendredi (1,0990) : vendue aussi
    assert list(book["entry"]) == [start[1], start[3], start[4]] and list(book["exit"]) == [end[2], end[4], end[5]]
    assert list(book["way"]) == [1.0, -1.0, -1.0] and list(book["nights"]) == [5, 5, 5]
    assert np.allclose(book["gross"], [1.1010 / 1.0980 - 1, -(1.0990 / 1.1030 - 1), 0.0])
    cut = only(b, np.arange(len(b)) <= start[4] + 100)                        # cours arrêtés un mardi : pas de vendredi pour sortir
    assert local(cut, [len(cut) - 1], NY)[0][:3] == "Tue"
    short = traders.play(cut, nuit.weekend_gap(cut))                          # la position du 8 novembre est comptée au dernier cours
    assert list(short["entry"]) == [start[1], start[3], start[4]] and short["exit"][-1] == len(cut) - 1


def test_the_fxnx_reading_waits_one_bar_and_aims_at_the_friday_close():
    b, start, end = weeks()
    b.o[start[2]], b.o[start[2] + 1] = 1.0970, 1.0975                         # -30 pips, soit 0,3 ATR ; encore -25 pips une demi-heure après
    b.o[start[3]] = 1.1070                                                    # +70 pips : 0,7 ATR, trop grand
    b.o[start[4]], b.o[start[4] + 1] = 1.1030, 1.0995                         # +30 pips, mais comblé une demi-heure après
    plan = nuit.weekend_gap(b, rule="fxnx")
    assert list(np.flatnonzero(plan["buy_open"])) == [start[2] + 1] and not plan["sell_open"].any()
    assert np.isclose(plan["target_long"][start[2] + 1], 1.1) and np.isclose(plan["stop_dist"][start[2] + 1], 1.2 * 0.0025)
    book = traders.play(b, plan)
    assert list(book["price_in"]) == [1.0975] and np.allclose(book["price_out"], 1.1) and list(book["why"]) == ["objectif"]
    b.h[start[2] + 1:], b.o[start[2] + 2:], b.c[start[2] + 1:] = 1.0990, 1.0980, 1.0980   # l'objectif n'est jamais touché, le stop (1,0945) non plus
    book = traders.play(b, nuit.weekend_gap(b, rule="fxnx"))
    assert book["exit"][0] == np.flatnonzero(b.last & (b.day == b.day[start[2]]))[0] and local(b, book["exit"][:1], NY) == ["Mon 16:30"]
    assert book["why"][0] == "signal" and np.isclose(book["price_out"][0], 1.0980)   # sortie à la fin de la première journée


def test_on_daily_bars_the_gap_is_the_monday_open_against_the_friday_close():
    b = fake("jour")["EURUSD"]
    plan = nuit.weekend_gap(b)
    days = b.index.dayofweek.to_numpy()
    entries = np.flatnonzero(plan["buy_open"] | plan["sell_open"])
    assert len(entries) > 50 and (days[entries] == 0).all() and (days[entries - 1] == 4).all()
    assert (plan["buy_open"][entries] == (b.o[entries] < b.c[entries - 1])).all()
    big = np.abs(b.o - np.r_[np.nan, b.c[:-1]]) >= 5 * pd.Series(b.sp).rolling(5).mean().shift(1).to_numpy()
    assert list(entries) == list(np.flatnonzero(big & (days == 0)))
    assert days[-1] != 4 and (days[np.flatnonzero(plan["exit_long"])] == 4).all()   # la dernière bougie, un lundi, n'est pas une fin de semaine


# --- Plage asiatique ------------------------------------------------------------------

def test_the_asian_range_is_faded_at_the_bands_inside_the_window_only():
    b = market("EURUSD", 30, "2026-10-04", "2026-11-14", 3)                   # cours fabriqués autour de 100 : un pip vaut 0,01
    hour, moscow = b.index.hour + b.index.minute / 60, b.index + pd.Timedelta(hours=3)
    plan = nuit.asia_fade(b)
    live = ~np.isnan(plan["sell_limit"])
    assert (live == ~np.isnan(plan["buy_limit"])).all()
    assert (live[11:] == (((hour >= 22) | (hour < 8)) & (moscow.dayofweek != 1))[11:]).all()   # 1 h à 11 h à Moscou, pas le mardi
    closes = pd.Series(b.c)
    mean, dev = closes.rolling(11).mean().shift(1).to_numpy(), closes.rolling(11).std(ddof=0).shift(1).to_numpy()
    assert np.allclose(plan["sell_limit"][live], (mean + 2 * dev)[live]) and np.allclose(plan["buy_limit"][live], (mean - 2 * dev)[live])
    assert np.allclose(plan["stop_dist"], 0.14) and np.allclose(plan["target_dist"], 0.12)
    book = traders.play(b, plan)
    assert live[book["entry"]].all() and live[book["exit"]].all()             # rien ne reste ouvert après la fenêtre
    timed = book["why"] == "signal"
    assert timed.any() and set(b.index[book["exit"][timed]].strftime("%H:%M")) == {"07:30"}
    usual = nuit.asia_fade(b, rule="usual")
    live = ~np.isnan(usual["sell_limit"])
    assert (live[20:] == (hour < 6)[20:]).all() and np.allclose(usual["stop_dist"], 0.25)
    assert np.allclose(usual["target_long"][live], closes.rolling(20).mean().shift(1).to_numpy()[live])
    assert np.isclose(10.0 ** (np.floor(np.log10(1.1)) - 4), 0.0001) and np.isclose(10.0 ** (np.floor(np.log10(150.0)) - 4), 0.01)

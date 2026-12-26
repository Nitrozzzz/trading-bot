"""La famille « calendrier » : les calendriers écrits en dur sont cohérents, et chaque règle achète et vend les jours
que sa source dit, sur des bougies fabriquées aux vraies dates."""

import datetime as dt

import numpy as np
import pandas as pd
from dateutil.easter import easter

from fast import traders
from fast.techniques import calendrier as cal


def dates(days):
    return [dt.date(1970, 1, 1) + dt.timedelta(int(d)) for d in days]


def daily(start, end, epic="US500"):
    """Une bougie par jour ouvré, jours fériés compris (le courtier les cote), clôture = 100, 101, 102..."""
    index = pd.bdate_range(start, end, tz="UTC")
    close = 100.0 + np.arange(len(index))
    frame = pd.DataFrame({"open": close - 0.5, "high": close + 1, "low": close - 1, "close": close, "spread": 0.0}, index=index)
    return traders.bars_of(frame, epic, "INDICES", 1440)


def trades(b, plan):
    """Les trades d'un plan : (date d'achat, date de vente)."""
    book = traders.play(b, plan)
    if book is None:
        return []
    day = lambda rows: [str(x.date()) for x in b.index[rows]]
    assert (book["price_in"] == b.c[book["entry"]]).all() and (book["price_out"] == b.c[book["exit"]]).all()   # de clôture à clôture
    return list(zip(day(book["entry"]), day(book["exit"])))


# --- Les calendriers -------------------------------------------------------------------

def test_fed_days_are_eight_a_year_on_wednesdays_but_for_known_exceptions():
    days = dates(cal.FED)
    count = {y: sum(d.year == y for d in days) for y in range(2014, 2028)}
    assert count == {**dict.fromkeys(range(2014, 2027), 8), 2020: 7, 2027: 7}   # mars 2020 annulée ; octobre 2027 sans annonce
    thursdays = [str(d) for d in days if d.weekday() == 3]
    assert thursdays == ["2015-09-17", "2018-11-08", "2020-11-05", "2024-11-07"]
    assert all(d.weekday() in (2, 3) for d in days)
    assert not np.isin(cal.FED, cal.NYSE).any() and len(set(days)) == len(days)
    assert not np.isin(cal.FED - 1, cal.NYSE).any()                        # la veille au calendrier est toujours un jour de bourse
    assert not {"2020-03-03", "2020-03-15", "2020-03-18", "2027-10-27", "2027-12-08"} & {str(d) for d in days}
    assert str(days[-1]) == "2027-11-17" and dates([cal.KNOWN])[0] == dt.date(2027, 12, 31)


def test_new_york_holidays_follow_their_rules():
    where = {"nouvel an": (1, None, (1, 2)), "martin luther king": (1, 0, (15, 21)), "presidents day": (2, 0, (15, 21)),
             "memorial day": (5, 0, (25, 31)), "juneteenth": (6, None, (18, 20)), "4 juillet": (7, None, (3, 5)),
             "fete du travail": (9, 0, (1, 7)), "thanksgiving": (11, 3, (22, 28)), "noel": (12, None, (24, 26))}
    for name, (month, weekday, (lo, hi)) in where.items():
        days = dates(cal.HOLIDAYS[name])
        years = [d.year for d in days]
        expected = list(range(2022, 2028)) if name == "juneteenth" else [y for y in range(2014, 2028) if (name, y) != ("nouvel an", 2022)]
        assert years == expected, name
        assert all(d.month == month and lo <= d.day <= hi and d.weekday() < 5 for d in days), name
        assert weekday is None or all(d.weekday() == weekday for d in days), name
    assert dates(cal.HOLIDAYS["vendredi saint"]) == [easter(y) - dt.timedelta(2) for y in range(2014, 2028)]
    assert all(d.weekday() == 1 and 2 <= d.day <= 8 and d.month == 11 for d in dates(cal.ELECTIONS)) and len(cal.ELECTIONS) == 14
    per_year = {y: sum(d.year == y for d in dates(cal.NYSE)) for y in range(2014, 2028)}
    assert per_year == {**dict.fromkeys(range(2014, 2022), 9), 2018: 10, 2022: 9, 2023: 10, 2024: 10, 2025: 11, 2026: 10, 2027: 10}
    assert [str(d) for d in dates(cal.NYSE) if d.year == 2027] == [   # le calendrier 2027 de la bourse, lu le 26 décembre 2026
        "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24"]
    assert len(cal.LISTS["source"]) == 9 * 14 - 1 + 14 and len(cal.LISTS["fermetures"]) == 9 * 14 - 1
    assert len(cal.LISTS["petrole"]) == 8 * 14 - 1 + 6 and not np.isin(cal.HOLIDAYS["vendredi saint"], cal.LISTS["petrole"]).any()


def test_european_closures_are_weekdays_with_easter_every_year():
    for name, closed in (("XETRA", cal.XETRA), ("PARIS", cal.PARIS), ("LONDON", cal.LONDON)):
        days = dates(closed)
        assert all(d.weekday() < 5 for d in days) and len(set(days)) == len(days), name
        for year in range(2014, 2028):
            mine = [d for d in days if d.year == year]
            assert easter(year) - dt.timedelta(2) in mine and easter(year) + dt.timedelta(1) in mine, (name, year)
            assert 3 <= len(mine) <= 10, (name, year)
    assert {str(d) for d in dates(cal.XETRA)} >= {"2019-06-10", "2019-10-03", "2021-05-24", "2024-12-24", "2024-12-31"}
    assert not {"2022-06-06", "2022-10-03", "2024-05-20"} & {str(d) for d in dates(cal.XETRA)}     # rouverts depuis 2022
    assert {"2020-05-08", "2022-06-02", "2022-06-03", "2022-09-19", "2023-05-08", "2021-12-28"} <= {str(d) for d in dates(cal.LONDON)}
    assert "2020-05-04" not in {str(d) for d in dates(cal.LONDON)}
    in_2027 = lambda closed: [str(d)[5:] for d in dates(closed) if d.year == 2027]   # les calendriers 2027 des trois bourses, lus le 26 décembre 2026
    assert in_2027(cal.PARIS) == ["01-01", "03-26", "03-29"] and in_2027(cal.XETRA) == ["01-01", "03-26", "03-29", "12-24", "12-31"]
    assert in_2027(cal.LONDON) == ["01-01", "03-26", "03-29", "05-03", "05-31", "08-30", "12-27", "12-28"]
    assert set(cal.CLOSED) == {*cal.INDICES, "OIL_CRUDE"}


def test_days_after_the_last_written_announcement_are_unknown_not_quiet():
    b = daily("2027-11-01", "2028-03-31")
    late = lambda plan: [x for x in trades(b, plan) if x[1] >= "2028-01-01"]
    assert not late(cal.fed_eve(b, control=True)) and not late(cal.fed_cycle(b)) and trades(b, cal.fed_eve(b, control=True))


# --- Les règles ------------------------------------------------------------------------

def test_a_closed_day_is_not_a_trading_day_even_when_the_broker_quotes_it():
    b = daily("2025-06-30", "2025-07-10")
    spots, date = cal.sessions(b)
    assert "2025-07-04" in {str(x.date()) for x in b.index} and "2025-07-04" not in {str(d) for d in dates(date)}
    assert len(spots) == len(b) - 1
    # un bloc tenu par-dessus la bougie du 4 juillet : acheté le 2 à la clôture, vendu le 7
    block = np.where(np.isin(date, cal.days("2025-07-03 2025-07-07")), 5, -1)
    assert trades(b, cal.held(b, spots, block)) == [("2025-07-02", "2025-07-07")]
    # chaque indice suit sa place : le 3 octobre 2019 est férié à Francfort, le 2 juin 2022 à Londres, aucun des deux à Paris
    open_days = lambda epic, start, end: {str(d) for d in dates(cal.sessions(daily(start, end, epic))[1])}
    assert "2019-10-03" not in open_days("DE40", "2019-09-30", "2019-10-04") and "2019-10-03" in open_days("FR40", "2019-09-30", "2019-10-04")
    assert "2022-06-02" not in open_days("UK100", "2022-05-30", "2022-06-03") and "2022-06-02" in open_days("EU50", "2022-05-30", "2022-06-03")


def test_fed_eve_buys_the_close_before_the_announcement_and_sells_its_close():
    b = daily("2025-01-02", "2025-03-31")
    assert trades(b, cal.fed_eve(b)) == [("2025-01-28", "2025-01-29"), ("2025-03-18", "2025-03-19")]
    control = trades(b, cal.fed_eve(b, control=True))
    assert ("2025-01-28", "2025-01-29") not in control and ("2025-01-29", "2025-01-30") in control
    assert ("2025-01-08", "2025-01-10") in control                       # par-dessus le deuil national du 9 janvier
    assert len(control) == len(cal.sessions(b)[0]) - 1 - 2               # tous les jours, sauf le premier et les deux annonces
    paris = daily("2024-04-22", "2024-05-10", "FR40")                    # annonce du 1er mai 2024 : Paris est fermé
    assert trades(paris, cal.fed_eve(paris)) == []


def test_fed_eve_reads_the_volatility_known_at_the_purchase():
    """Volatilité des 20 dernières séances contre sa médiane de 250 séances, lue la veille de l'annonce."""
    index = pd.bdate_range("2023-12-01", "2025-03-31", tz="UTC")
    day = np.array([str(x.date()) for x in index])
    size = np.where(day < "2024-08-01", 0.003, 0.001)                              # des mois agités, puis le calme
    size[(day >= "2025-02-19") & (day <= "2025-03-10")] = 0.01                      # une secousse, finie six séances avant l'annonce de mars
    move = size * np.where(np.arange(len(index)) % 2, 1, -1)
    move[day == "2025-01-29"] = 0.05                                                # le jour même de l'annonce de janvier : pas encore connu la veille
    close = 100 * np.exp(np.cumsum(move))
    frame = pd.DataFrame({"open": close, "high": close * 1.001, "low": close * 0.999, "close": close, "spread": 0.0}, index=index)
    b = traders.bars_of(frame, "US500", "INDICES", 1440)
    assert trades(b, cal.fed_eve(b, vol=1)) == [("2025-03-18", "2025-03-19")]       # les annonces de 2024 : pas encore 250 séances de recul
    assert trades(b, cal.fed_eve(b, vol=-1)) == [("2025-01-28", "2025-01-29")]


def half_hours(days, epic="US500", step=30):
    """Des bougies de séance (9 h 30 à 16 h, New York) pour quelques jours."""
    index = pd.DatetimeIndex([t for day in days for t in pd.date_range(f"{day} 09:30", f"{day} 16:00", freq=f"{step}min",
                                                                        tz=cal.NY, inclusive="left")]).tz_convert("UTC")
    close = 100.0 + np.arange(len(index))
    frame = pd.DataFrame({"open": close - 0.5, "high": close + 1, "low": close - 1, "close": close, "spread": 0.0}, index=index)
    day = index.tz_convert(cal.NY).tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(np.int64)
    return traders.bars_of(frame, epic, "INDICES", step, day)


def test_fed_window_runs_from_two_pm_to_two_pm_new_york(monkeypatch):
    b = half_hours(["2025-01-27", "2025-01-28", "2025-01-29", "2025-01-30"])
    local = b.index.tz_convert(cal.NY)
    clock = lambda book, key: [f"{t:%m-%d %H:%M}" for t in local[book[key]]]
    book = traders.play(b, cal.fed_window(b))
    assert clock(book, "entry") == ["01-28 13:30"] and clock(book, "exit") == ["01-29 13:30"]       # bougies qui ferment à 14 h
    assert book["price_in"][0] == b.c[book["entry"][0]] and book["price_out"][0] == b.c[book["exit"][0]]
    book = traders.play(b, cal.fed_window(b, before=15))                 # pas de clôture à 13 h 45 : celle de 13 h 30
    assert clock(book, "entry") == ["01-28 13:30"] and clock(book, "exit") == ["01-29 13:00"]
    book = traders.play(b, cal.fed_window(b, start="open", before=15))
    assert clock(book, "entry") == ["01-28 09:30"] and book["price_in"][0] == b.o[book["entry"][0]]
    assert clock(book, "exit") == ["01-29 13:00"]
    quarter = half_hours(["2025-01-28", "2025-01-29"], step=15)          # comme les cours à la minute, en bougies de 15 minutes
    local = quarter.index.tz_convert(cal.NY)
    book = traders.play(quarter, cal.fed_window(quarter, before=15))
    assert clock(book, "entry") == ["01-28 13:45"] and clock(book, "exit") == ["01-29 13:30"]       # 14 h, puis 13 h 45
    local = b.index.tz_convert(cal.NY)
    book = traders.play(b, cal.fed_window(b, control=True))              # les autres jours : pas d'achat la veille de l'annonce
    # l'achat du 30, sans lendemain dans les cours, est compté au dernier cours
    assert clock(book, "entry") == ["01-27 13:30", "01-29 13:30", "01-30 13:30"]
    assert clock(book, "exit") == ["01-28 13:30", "01-30 13:30", "01-30 15:30"]
    monkeypatch.setattr(cal, "KNOWN", cal.days("2025-01-29")[0])         # fin des calendriers : plus d'achat ensuite, le dernier est rendu le lendemain
    book = traders.play(b, cal.fed_window(b, control=True))
    assert clock(book, "entry") == ["01-27 13:30", "01-29 13:30"] and clock(book, "exit") == ["01-28 13:30", "01-30 13:30"]
    gap = half_hours(["2025-01-27", "2025-01-29", "2025-01-30"])         # la veille manque dans les cours : pas d'achat l'avant-veille
    assert traders.play(gap, cal.fed_window(gap)) is None and traders.play(gap, cal.fed_window(gap, start="open", before=15)) is None


def test_turn_of_month_counts_trading_days_from_the_bars_and_skips_closed_days():
    b = daily("2024-11-18", "2025-02-12")
    # décembre finit le 31 ; le 1er janvier est fermé (bougie présente) : jours 1, 2, 3 de janvier = 2, 3 et 6
    assert trades(b, cal.turn_of_month(b)) == [("2024-11-27", "2024-12-04"), ("2024-12-30", "2025-01-06"), ("2025-01-30", "2025-02-05")]
    wide = trades(b, cal.turn_of_month(b, last=4))
    # les quatre derniers jours de bourse : 25, 26, 27 et 29 novembre (le 28 est fermé) ; 26, 27, 30 et 31 décembre ; 28 au 31 janvier
    assert wide == [("2024-11-22", "2024-12-04"), ("2024-12-24", "2025-01-06"), ("2025-01-27", "2025-02-05")]
    control = trades(b, cal.turn_of_month(b, control=True))
    held = {d for _, d in control}
    assert {"2024-12-05", "2024-12-30", "2025-01-07", "2025-01-30"} <= held
    assert not {"2024-12-31", "2025-01-02", "2025-01-06", "2025-01-31", "2024-11-20", "2025-02-10"} & held   # fenêtre, ou mois incomplet
    assert len(control) == 17 + 16                                       # décembre et janvier : 21 et 20 jours de bourse, moins les 4 de la fenêtre
    london = daily("2025-04-22", "2025-05-12", "UK100")                  # lundi 5 mai 2025 férié à Londres
    assert trades(london, cal.turn_of_month(london)) == [("2025-04-29", "2025-05-06")]


def test_fed_cycle_counts_weekdays_as_the_study_does_and_hands_over_six_days_before_the_next_meeting():
    b = daily("2025-01-02", "2025-05-30")
    # annonces des 18 décembre, 29 janvier, 19 mars et 7 mai (un mercredi) : la semaine 0 va du mardi au lundi, les
    # semaines 2 et 4 aussi, deux et quatre semaines de calendrier plus tard, jours fériés ou pas
    assert trades(b, cal.fed_cycle(b)) == [
        ("2025-01-13", "2025-01-17"),      # semaine 4 du 18 décembre : 14 au 20 janvier, le lundi 20 est fermé
        ("2025-01-27", "2025-02-03"),      # semaine 0 : jours -1 à 3
        ("2025-02-10", "2025-02-14"),      # semaine 2 : 11 au 17 février, le lundi 17 est fermé (il garde son rang)
        ("2025-02-24", "2025-03-03"),      # semaine 4 : le 17 février n'a rien décalé
        # pas de semaine 6 : du 11 au 17 mars, ce sont les jours -6 à -2 de l'annonce du 19 mars
        ("2025-03-17", "2025-03-24"),
        ("2025-03-31", "2025-04-07"), ("2025-04-14", "2025-04-21"),      # le vendredi saint 18 avril est dans la semaine 4
        ("2025-05-05", "2025-05-12"), ("2025-05-19", "2025-05-23")]
    assert trades(b, cal.fed_cycle(b, weeks=(2,))) == [("2025-02-10", "2025-02-14"), ("2025-03-31", "2025-04-07"), ("2025-05-19", "2025-05-23")]
    assert trades(b, cal.fed_cycle(b, weeks=(6,))) == []                 # annonces à sept semaines l'une de l'autre
    summer = daily("2023-07-17", "2023-09-29")                           # 26 juillet puis 20 septembre 2023 : huit semaines
    assert trades(summer, cal.fed_cycle(summer, weeks=(6,))) == [("2023-09-01", "2023-09-11")]   # jours 29 à 33, achat avant Labor Day
    autumn = daily("2024-09-02", "2024-11-29")                           # 18 septembre puis jeudi 7 novembre 2024 : 36 jours
    assert trades(autumn, cal.fed_cycle(autumn, weeks=(6,))) == [("2024-10-28", "2024-10-29")]   # le jour 29 seul, le 30 est le jour -6
    frankfurt = daily("2024-04-22", "2024-05-17", "DE40")                # annonce du 1er mai 2024, Francfort fermé ce jour-là
    # la semaine 2, coupée par la fin des cours, est comptée au dernier cours
    assert trades(frankfurt, cal.fed_cycle(frankfurt)) == [("2024-04-29", "2024-05-06"), ("2024-05-13", "2024-05-17")]
    odd = {d for _, d in trades(b, cal.fed_cycle(b, weeks=(-1, 1, 3, 5), single=True))}
    assert {"2025-02-04", "2025-02-10", "2025-03-05", "2025-03-12", "2025-03-17"} <= odd      # semaines 1, 5 et -1
    assert not {"2025-02-03", "2025-02-11", "2025-01-15", "2025-03-18"} & odd


def test_holiday_eve_buys_two_days_before_and_sells_the_day_before():
    b = daily("2024-10-28", "2025-01-24")
    assert trades(b, cal.holiday_eve(b)) == [
        ("2024-11-01", "2024-11-04"),      # veille du jour des élections (mardi 5 novembre)
        ("2024-11-26", "2024-11-27"),      # Thanksgiving
        ("2024-12-23", "2024-12-24"),      # Noël
        ("2024-12-30", "2024-12-31"),      # nouvel an
        ("2025-01-16", "2025-01-17")]      # Martin Luther King, lundi 20 janvier
    assert ("2024-11-01", "2024-11-04") not in trades(b, cal.holiday_eve(b, feasts="fermetures"))
    assert len(trades(b, cal.holiday_eve(b, feasts="fermetures"))) == 4
    control = trades(b, cal.holiday_eve(b, control=True))
    assert not {"2024-11-04", "2024-11-27", "2024-12-24", "2024-12-31", "2025-01-17"} & {d for _, d in control}
    assert ("2025-01-08", "2025-01-10") in control                       # le deuil du 9 janvier n'est pas une fête, juste un jour fermé
    gap = daily("2024-11-18", "2024-12-06")
    gap = traders.bars_of(gap.frame()[gap.index != pd.Timestamp("2024-11-27", tz="UTC")], "US500", "INDICES", 1440)
    assert trades(gap, cal.holiday_eve(gap)) == []                       # la veille manque dans les cours : pas de trade


def test_oil_holds_the_four_trading_days_before_a_holiday():
    b = daily("2024-11-11", "2025-01-10", "OIL_CRUDE")
    assert trades(b, cal.holiday_eve(b, feasts="petrole", hold=4)) == [
        ("2024-11-21", "2024-11-27"),      # Thanksgiving, jeudi 28 novembre
        ("2024-12-18", "2024-12-24"),      # Noël
        ("2024-12-24", "2024-12-31")]      # nouvel an : racheté à la clôture où Noël est vendu
    easter_week = daily("2025-04-07", "2025-04-25", "OIL_CRUDE")
    assert trades(easter_week, cal.holiday_eve(easter_week, feasts="petrole", hold=4)) == []     # le vendredi saint n'est pas dans la liste
    control = trades(b, cal.holiday_eve(b, feasts="petrole", hold=4, control=True))
    # 15, 18, 19 et 20 novembre, puis le 21 seul : la fenêtre de Thanksgiving coupe la tenue suivante
    assert control[:2] == [("2024-11-14", "2024-11-20"), ("2024-11-20", "2024-11-21")]


def test_expiry_week_runs_from_the_friday_before_to_the_third_friday():
    b = daily("2024-12-02", "2025-01-03")
    assert trades(b, cal.expiry_week(b)) == [("2024-12-13", "2024-12-20")]
    assert trades(b, cal.expiry_week(b, after=1)) == [("2024-12-20", "2024-12-27")]              # par-dessus Noël
    b = daily("2025-04-01", "2025-04-30")                                # troisième vendredi = vendredi saint : vente le jeudi
    assert trades(b, cal.expiry_week(b)) == [("2025-04-11", "2025-04-17")]
    control = {d for _, d in trades(b, cal.expiry_week(b, control=True))}
    assert not {"2025-04-14", "2025-04-17"} & control and {"2025-04-11", "2025-04-21"} <= control

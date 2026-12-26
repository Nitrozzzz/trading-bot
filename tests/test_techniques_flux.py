"""La famille « flux » : les calendriers écrits en dur sont cohérents (annonces américaines, banques centrales, gotobi),
et chaque règle achète et vend aux jours et aux heures que sa source dit, sur des bougies fabriquées aux vraies dates."""

import dataclasses

import numpy as np
import pandas as pd

from fast import traders
from fast.techniques import calendrier as cal, flux
from tests.test_techniques_calendrier import daily, dates, half_hours, trades
from tests.test_techniques_nuit import at, flat, local, only

NY, TOKYO = flux.NY, flux.TOKYO
YEARS = range(2015, 2028)


def per_year(days, years=YEARS):
    seen = [d.year for d in dates(days)]
    return {y: seen.count(y) for y in years}


def texts(days):
    return [str(d) for d in dates(days)]


def falling(b):
    """Les mêmes bougies, cours retournés : les clôtures baissent au lieu de monter."""
    return dataclasses.replace(b, **{k: getattr(b, k)[::-1].copy() for k in "ohlc"})


def ways(b, plan):
    book = traders.play(b, plan)
    return [] if book is None else list(book["way"])


# --- Les calendriers -------------------------------------------------------------------

def test_jobs_and_price_reports_come_once_a_month():
    twelve = dict.fromkeys(YEARS, 12)
    assert per_year(flux.JOBS) == {**twelve, 2025: 11} and per_year(flux.CPI) == {**twelve, 2025: 11}   # rien en octobre 2025
    assert per_year(flux.PPI) == {**twelve, 2025: 10, 2026: 13}                        # deux en janvier 2026, rattrapage
    assert "2026-12-15" in texts(flux.PPI) and "2026-12-10" in texts(flux.PRICES)     # décembre 2026 : le CPI sort le premier
    for days in (flux.JOBS, flux.CPI, flux.PPI):
        assert (np.diff(days) > 0).all() and all(d.weekday() < 5 for d in dates(days))
    jobs = dates(flux.JOBS)
    assert sum(d.weekday() == 4 for d in jobs) >= 0.95 * len(jobs)                    # un vendredi, sauf veille de fête et fermetures
    assert [str(d) for d in jobs if d.day > 12] == ["2025-11-20", "2025-12-16"]       # rattrapage après la fermeture de l'administration
    # l'inflation : le premier publié des deux indices, un par mois civil
    assert len(flux.PRICES) == 156 == len({(d.year, d.month) for d in dates(flux.PRICES)})
    assert np.isin(flux.PRICES, np.r_[flux.CPI, flux.PPI]).all()
    assert {"2015-02-18", "2020-04-09", "2025-10-24", "2025-11-25", "2026-01-13"} <= set(texts(flux.PRICES))
    assert not {"2015-02-26", "2020-04-10", "2026-01-14", "2026-01-30"} & set(texts(flux.PRICES))


def test_ism_days_are_the_first_trading_day_of_each_month_but_january():
    days = dates(flux.ISM)
    assert per_year(flux.ISM) == dict.fromkeys(YEARS, 11)
    assert all(d.month > 1 and d.weekday() < 5 and d.day <= 4 for d in days) and not np.isin(flux.ISM, cal.NYSE).any()
    # 1er décembre 2020 : la date du communiqué de l'ISM ; 4 septembre 2018 : samedi 1er, puis la fête du travail
    assert {"2020-12-01", "2018-09-04", "2025-09-02", "2024-11-01"} <= set(texts(flux.ISM))
    assert [t[5:] for t in texts(flux.ISM) if t < "2028" and t > "2027"] == [   # le calendrier 2027 de l'institut, lu le 26 décembre 2026
        "02-01", "03-01", "04-01", "05-03", "06-01", "07-01", "08-02", "09-01", "10-01", "11-01", "12-01"]


def test_gdp_estimates_follow_each_other_within_a_quarter():
    first, second, last = (flux.GDP[k] for k in ("première", "deuxième", "dernière"))
    four = dict.fromkeys(YEARS, 4)
    assert per_year(first) == four and per_year(second) == {**four, 2019: 3, 2025: 3} and per_year(last) == {**four, 2025: 3, 2026: 5}
    every = np.concatenate([first, second, last])
    assert len(set(every)) == len(every) and all(d.weekday() < 5 for d in dates(every))
    wait = last - first                                                  # de la première estimation d'un trimestre à sa dernière
    assert len(first) == len(last) == 52 and (wait >= 28).all() and (wait <= 63).all()
    assert "2018-10-26" in texts(first) and "2018-10-25" not in texts(first)         # l'archive du BEA affiche le 25
    assert np.array_equal(flux.ANNOUNCED["pib"], np.union1d(first, last)) and len(flux.NIGHTS["pib"]) == 154
    assert flux.START == flux.JOBS[0] and str(dates([flux.START])[0]) == "2015-01-09"


def test_central_bank_days_are_the_scheduled_ones():
    eight = dict.fromkeys(YEARS, 8)
    assert per_year(flux.ECB) == eight
    assert [str(d) for d in dates(flux.ECB) if d.weekday() != 3] == ["2015-04-15", "2015-06-03", "2019-04-10"]
    assert per_year(flux.BOJ) == {**eight, 2015: 14, 2020: 7} and all(d.weekday() < 5 for d in dates(flux.BOJ))
    assert not {"2020-03-16", "2020-05-22"} & set(texts(flux.BOJ)) and "2020-03-18" not in texts(flux.ECB)
    assert per_year(flux.SNB) == dict.fromkeys(YEARS, 4)
    assert all(d.weekday() == 3 and d.month in (3, 6, 9, 12) for d in dates(flux.SNB))
    for days in (flux.ECB, flux.BOJ, flux.SNB):
        assert (np.diff(days) > 0).all()
    assert set(flux.EVES) == {"DE40", "EU50", "FR40", "J225", "SW20"}


def test_every_typed_calendar_reaches_the_year_the_rules_trust():
    """`KNOWN` dit jusqu'où un jour hors liste est un jour sans annonce : aucune liste ne doit s'arrêter avant son année."""
    year = dates([cal.KNOWN])[0].year
    for days in (cal.FED, flux.JOBS, flux.CPI, flux.PPI, flux.ISM, *flux.GDP.values(), flux.ECB, flux.BOJ, flux.SNB):
        assert dates(days[-1:])[0].year == year


def test_gotobi_days_move_back_to_a_japanese_business_day():
    days, seen = dates(flux.GOTOBI), set(texts(flux.GOTOBI))
    assert all(d.weekday() < 5 for d in days) and not np.isin(flux.GOTOBI.astype("datetime64[D]"), flux.JAPAN_CLOSED).any()
    # six par mois, pas de 30 février ; le dimanche 5 janvier 2025 recule jusqu'au lundi 30 décembre, déjà compté
    assert per_year(flux.GOTOBI, range(2024, 2028)) == {2024: 71, 2025: 70, 2026: 71, 2027: 70}
    assert {"2026-05-01", "2024-11-29", "2024-12-30", "2026-11-13"} <= seen          # 5 mai férié comme les 3 et 4 ; samedi 30 novembre
    assert not {"2026-05-05", "2024-11-30", "2025-01-03", "2026-11-15"} & seen
    assert per_year(flux.JAPAN_CLOSED.astype(np.int64), range(2024, 2028)) == {2024: 24, 2025: 22, 2026: 21, 2027: 20}   # fériés, 2, 3 janvier et 31 décembre


# --- Les règles ------------------------------------------------------------------------

def test_month_reversal_trades_against_the_five_days_before_the_anchor():
    b = daily("2025-01-02", "2025-03-14")                                # mars, sans sa fin dans les cours, n'est pas joué
    plan = flux.month_reversal(b)                                        # T = 31 janvier et 28 février ; les clôtures montent : vente
    assert trades(b, plan) == [("2025-01-27", "2025-01-30"), ("2025-02-24", "2025-02-27")] and ways(b, plan) == [-1.0, -1.0]
    assert traders.play(b, flux.month_reversal(b, rule="long")) is None
    down = falling(b)                                                    # les clôtures baissent : achat
    for rule in ("sign", "long"):
        plan = flux.month_reversal(down, rule=rule)
        assert trades(down, plan) == [("2025-01-27", "2025-01-30"), ("2025-02-24", "2025-02-27")] and ways(down, plan) == [1.0, 1.0]
    always = flux.month_reversal(b, rule="always")
    assert ways(b, always) == [1.0, 1.0] and trades(b, always) == trades(b, flux.month_reversal(b))
    # le 17 janvier, cinq séances avant l'ancre du 27 (le 20 est férié), clôture bien plus haut : le rendement devient négatif
    spike = dataclasses.replace(b, c=np.where(b.index == pd.Timestamp("2025-01-17", tz="UTC"), 200.0, b.c))
    assert ways(spike, flux.month_reversal(spike)) == [1.0, -1.0]


def test_the_shifted_anchor_follows_the_settlement_delay():
    old = daily("2016-03-01", "2016-05-13")                              # règlement à 3 jours : T-4, le vendredi saint ne compte pas
    assert trades(old, flux.month_reversal(old, shifted=True)) == [("2016-03-24", "2016-03-30"), ("2016-04-25", "2016-04-28")]
    assert trades(old, flux.month_reversal(old)) == trades(old, flux.month_reversal(old, shifted=True))
    two = daily("2020-01-02", "2020-03-13")                              # 2 jours : T-3
    assert trades(two, flux.month_reversal(two, shifted=True)) == [("2020-01-28", "2020-01-30"), ("2020-02-25", "2020-02-27")]
    one = daily("2025-01-02", "2025-03-14")                              # 1 jour : T-2
    assert trades(one, flux.month_reversal(one, shifted=True)) == [("2025-01-29", "2025-01-30"), ("2025-02-26", "2025-02-27")]
    europe = daily("2025-01-02", "2025-03-14", "DE40")                   # Europe : 2 jours sur toute la période
    assert trades(europe, flux.month_reversal(europe, shifted=True)) == [("2025-01-28", "2025-01-30"), ("2025-02-25", "2025-02-27")]
    still = daily("2024-01-02", "2024-03-15")                            # encore 2 jours jusqu'au 28 mai 2024
    assert trades(still, flux.month_reversal(still, shifted=True)) == [("2024-01-26", "2024-01-30"), ("2024-02-26", "2024-02-28")]


def test_an_announcement_day_is_bought_at_the_close_before_and_sold_at_its_close():
    b = daily("2025-01-02", "2025-02-14")
    # emploi 10 janvier (le 9 est fermé) et 7 février ; prix à la production le 14 janvier, avant ceux à la consommation ;
    # PIB le 30 ; ISM le 3 février (pas de janvier) ; prix à la consommation le 12 février
    main = [("2025-01-08", "2025-01-10"), ("2025-01-13", "2025-01-14"), ("2025-01-29", "2025-01-30"), ("2025-01-31", "2025-02-03"),
            ("2025-02-06", "2025-02-07"), ("2025-02-11", "2025-02-12")]
    assert trades(b, flux.announcement_day(b)) == main
    with_fed = trades(b, flux.announcement_day(b, kinds=("emploi", "ism", "pib", "inflation", "fed")))
    assert with_fed == sorted(main + [("2025-01-28", "2025-01-29")])     # la Fed du 29 puis le PIB du 30 : deux trades de suite
    assert trades(b, flux.announcement_day(b, kinds=("ism",))) == [("2025-01-31", "2025-02-03")]
    control = {day for _, day in trades(b, flux.announcement_day(b, control=True))}
    assert not {"2025-01-10", "2025-01-14", "2025-01-29", "2025-01-30", "2025-02-03", "2025-02-07", "2025-02-12", "2025-01-09"} & control
    assert {"2025-01-15", "2025-01-28", "2025-02-13"} <= control         # les seconds indices de prix ne sont pas des jours d'annonce
    early = daily("2014-12-01", "2015-01-20")                            # rien avant la première date des listes
    assert trades(early, flux.announcement_day(early, control=True))[0] == ("2015-01-09", "2015-01-12")
    easter = daily("2026-03-30", "2026-04-10")                           # emploi du vendredi saint 2026 : bourse fermée, pas de trade
    assert trades(easter, flux.announcement_day(easter, kinds=("emploi",))) == []


def test_the_night_before_a_release_runs_from_the_close_to_the_next_open_on_session_bars():
    b = half_hours(["2025-01-31", "2025-02-03", "2025-02-05", "2025-02-06", "2025-02-07", "2025-02-10"])
    clock = lambda book, key: [f"{t:%m-%d %H:%M}" for t in b.index.tz_convert(NY)[book[key]]]
    book = traders.play(b, flux.night_before(b))                         # ISM du lundi 3 février, emploi du vendredi 7
    assert clock(book, "entry") == ["01-31 15:30", "02-06 15:30"] and clock(book, "exit") == ["02-03 09:30", "02-07 09:30"]
    assert list(book["price_in"]) == list(b.c[book["entry"]]) and list(book["price_out"]) == list(b.o[book["exit"]])
    assert clock(traders.play(b, flux.night_before(b, kinds=("emploi",))), "entry") == ["02-06 15:30"]
    assert traders.play(b, flux.night_before(b, kinds=("pib",))) is None
    control = traders.play(b, flux.night_before(b, control=True))        # la dernière clôture n'achète rien
    assert clock(control, "entry") == ["02-03 15:30", "02-05 15:30", "02-07 15:30"]
    assert clock(control, "exit") == ["02-05 09:30", "02-06 09:30", "02-10 09:30"]


def test_the_night_before_a_release_ends_five_minutes_before_it_on_minute_bars():
    b = flat("US500", 5, "2026-11-23", "2026-12-05")
    # PIB du mercredi 25 novembre (8 h 30), ISM du mardi 1er décembre (10 h), emploi du vendredi 4 (8 h 30)
    book = traders.play(b, flux.night_before(b))
    assert local(b, book["entry"], NY) == ["Tue 15:55", "Mon 15:55", "Thu 15:55"]            # bougies qui ferment à 16 h
    assert local(b, book["exit"], NY) == ["Wed 08:20", "Tue 09:50", "Fri 08:20"]             # et à 8 h 25 ou 9 h 55
    assert list(book["out"] - book["minute"]) == [985, 1075, 985]
    assert local(b, traders.play(b, flux.night_before(b, kinds=("ism",)))["exit"], NY) == ["Tue 09:50"]
    holed = only(b, np.arange(len(b)) != at(b, "2026-12-04 08:20", NY))                      # bougie de vente absente : la suivante
    assert local(holed, traders.play(holed, flux.night_before(holed, kinds=("emploi",)))["exit"], NY) == ["Fri 08:25"]
    control = traders.play(b, flux.night_before(b, control=True))
    eves = local(b, control["entry"], NY)
    # ni la veille d'une annonce, ni celle de Thanksgiving (bourse fermée le jeudi 26 : la nuit du mercredi finit le vendredi)
    assert eves == ["Mon 15:55", "Wed 15:55", "Fri 15:55", "Tue 15:55", "Wed 15:55", "Fri 15:55"]
    assert set(t[4:] for t in local(b, control["exit"][:-1], NY)) == {"08:20"} and local(b, control["exit"][1:3], NY) == ["Fri 08:20", "Mon 08:20"]


def test_the_vix_build_up_only_reads_past_rises(tmp_path, monkeypatch):
    index = pd.bdate_range("2024-01-01", periods=300)
    frame = lambda values: pd.DataFrame({"close": values}, index=index[:len(values)].strftime("%Y-%m-%d")).rename_axis("date")
    frame([20.0] * 299 + [30.0]).to_csv(tmp_path / "VIX.csv")
    assert texts(flux.vix_build_up(tmp_path)) == [str(index[-1].date())]                     # seule hausse en six séances
    frame([20.0] * 199 + [30.0]).to_csv(tmp_path / "VIX.csv")
    assert len(flux.vix_build_up(tmp_path)) == 0                                             # moins de 250 hausses passées : pas de seuil
    frame([20.0] * 280 + [21.0, 22, 23, 24, 25, 26] + [26.0] * 14).to_csv(tmp_path / "VIX.csv")
    assert texts(flux.vix_build_up(tmp_path)) == [str(day.date()) for day in index[280:291]]  # six jours de montée : onze jours plus haut que six séances avant
    frame([20.5, 20.5, 20.5, 20, 20, 20, 20, 20, 20, 20] * 29 + [20.0, 20, 20, 20, 20, 30]).to_csv(tmp_path / "VIX.csv")
    assert texts(flux.vix_build_up(tmp_path)) == [str(index[295].date())]                    # trois jours sur dix montent de 0,5 : ce n'est pas le cinquième le plus fort
    b = half_hours(["2025-02-06", "2025-02-07"])
    monkeypatch.setattr(flux, "vix_build_up", lambda: flux.days("2025-02-05"))
    assert traders.play(b, flux.night_before(b, vix=True)) is None                           # la veille n'est pas un jour de montée
    monkeypatch.setattr(flux, "vix_build_up", lambda: flux.days("2025-02-06"))
    assert len(traders.play(b, flux.night_before(b, vix=True))["entry"]) == 1


def test_the_dollar_is_sold_on_fed_days_and_the_yen_on_bank_of_japan_days():
    euro, cad, yen = (daily("2025-01-02", "2025-02-14", epic) for epic in ("EURUSD", "USDCAD", "USDJPY"))
    fed = [("2025-01-28", "2025-01-29")]                                 # annonce du 29 janvier
    assert trades(euro, flux.bank_day(euro)) == fed and ways(euro, flux.bank_day(euro)) == [1.0]
    assert trades(cad, flux.bank_day(cad)) == fed and ways(cad, flux.bank_day(cad)) == [-1.0]
    assert ways(yen, flux.bank_day(yen)) == [-1.0] and flux.bank_day(yen, low=False) is None and flux.bank_day(euro, low=False)
    control = trades(euro, flux.bank_day(euro, control=True))
    assert fed[0] not in control and len(control) == len(euro) - 2       # les devises cotent tous les jours ouvrés
    boj = flux.bank_day(yen, bank="boj")                                 # décision du 24 janvier : la paire en yen est achetée
    assert trades(yen, boj) == [("2025-01-23", "2025-01-24")] and ways(yen, boj) == [1.0]
    early = daily("2014-12-15", "2015-01-23", "USDJPY")                  # rien avant la première date de la liste
    assert trades(early, flux.bank_day(early, bank="boj", control=True))[0] == ("2015-01-21", "2015-01-22")
    aud, franc = (daily("2025-01-02", "2025-02-14", epic) for epic in ("AUDUSD", "USDCHF"))     # dollar australien acheté ; franc à taux bas, comme le yen
    assert ways(aud, flux.bank_day(aud)) == [1.0] and ways(franc, flux.bank_day(franc)) == [-1.0] and flux.bank_day(franc, low=False) is None


def test_the_eve_of_a_central_bank_day_is_bought_two_closes_before_the_decision():
    b = daily("2025-01-20", "2025-02-07", "DE40")                        # BCE du jeudi 30 janvier
    assert trades(b, flux.bank_eve(b)) == [("2025-01-28", "2025-01-29")]
    assert trades(b, flux.bank_eve(b, hold=2)) == [("2025-01-27", "2025-01-29")]
    control = trades(b, flux.bank_eve(b, control=True))
    assert ("2025-01-28", "2025-01-29") not in control and ("2025-01-29", "2025-01-30") in control and len(control) == len(b) - 2
    japan = daily("2025-01-13", "2025-01-31", "J225")                    # Banque du Japon du vendredi 24 janvier
    assert trades(japan, flux.bank_eve(japan)) == [("2025-01-22", "2025-01-23")]
    swiss = daily("2025-03-10", "2025-03-28", "SW20")                    # Banque nationale suisse du jeudi 20 mars
    assert trades(swiss, flux.bank_eve(swiss)) == [("2025-03-18", "2025-03-19")]
    labour = daily("2024-04-22", "2024-05-10", "FR40")                   # aucune décision dans ces cours : rien
    assert trades(labour, flux.bank_eve(labour)) == []


def test_gold_is_held_from_thursday_evening_to_friday_evening():
    b = daily("2025-03-03", "2025-03-21", "GOLD")
    assert trades(b, flux.gold_weekday(b)) == [("2025-03-06", "2025-03-07"), ("2025-03-13", "2025-03-14"), ("2025-03-20", "2025-03-21")]
    assert trades(b, flux.gold_weekday(b, day=4))[0] == ("2025-03-07", "2025-03-10")         # le contrôle du vendredi passe le week-end
    half = flat("GOLD", 30, "2026-11-02", "2026-11-14")
    book = traders.play(half, flux.gold_weekday(half))
    assert local(half, book["entry"], NY) == ["Thu 16:00", "Thu 16:00"] and local(half, book["exit"], NY) == ["Fri 16:00", "Fri 16:00"]
    assert (book["out"] - book["minute"] == 1440).all()
    monday = traders.play(half, flux.gold_weekday(half, day=0))
    assert set(local(half, monday["entry"], NY)) == {"Mon 16:00"} and set(local(half, monday["exit"], NY)) == {"Tue 16:00"}


def test_cvr3_trades_a_vix_close_ten_percent_away_from_its_average(monkeypatch):
    b = daily("2025-03-03", "2025-03-28")                                # 20 bougies
    vix = lambda tail: monkeypatch.setattr(traders, "reference", lambda name, bars: np.array([20.0] * 10 + tail + [20.0] * (10 - len(tail))))
    spots = lambda book: (list(book["entry"]), list(book["exit"]), list(book["way"]))
    vix([23.0, 23.0, 19.0])              # 23 contre une moyenne de 20,3 : achat ; 19 sous la moyenne de la veille (20,6) : sortie
    assert spots(traders.play(b, flux.cvr3(b))) == ([10], [12], [1.0])
    late = traders.play(b, flux.cvr3(b, at="open"))                      # décidé à la clôture, acheté à l'ouverture suivante
    assert spots(late) == ([11], [12], [1.0]) and late["price_in"][0] == b.o[11]
    vix([23.0] * 10)                     # le VIX reste haut : sortie à la clôture du quatrième jour, pas de nouvel achat (moyenne à 21,5)
    assert spots(traders.play(b, flux.cvr3(b))) == ([10], [14], [1.0])
    vix([17.0, 17.0, 21.0])              # 17 contre 19,7 : vente ; 21 au-dessus de la moyenne de la veille : rachat
    assert spots(traders.play(b, flux.cvr3(b))) == ([10], [12], [-1.0])
    vix([21.5])                          # 7 % au-dessus : rien
    assert traders.play(b, flux.cvr3(b)) is None
    vix([23.0, 23.0, 20.65])             # 20,65 : au-dessus de la moyenne de la veille (20,6), sous celle du jour ; la sortie attend le lendemain
    assert spots(traders.play(b, flux.cvr3(b))) == ([10], [13], [1.0])


def test_gotobi_buys_at_three_and_sells_at_the_tokyo_fixing():
    b = flat("USDJPY", 5, "2026-11-02", "2026-11-14")
    # jours gotobi : jeudi 5, mardi 10, vendredi 13 novembre (le 15 est un dimanche)
    book = traders.play(b, flux.gotobi(b))
    assert local(b, book["entry"], TOKYO) == ["Thu 03:00", "Tue 03:00", "Fri 03:00"]
    assert local(b, book["exit"], TOKYO) == ["Thu 09:55", "Tue 09:55", "Fri 09:55"] and (book["out"] - book["minute"] == 415).all()
    assert [str(t) for t in b.index[book["entry"][:1]]] == ["2026-11-04 18:00:00+00:00"]     # 3 h à Tokyo : 18 h UTC la veille
    control = traders.play(b, flux.gotobi(b, control=True))             # mardi 3 novembre férié, lundis et samedis exclus
    assert local(b, control["entry"], TOKYO) == ["Wed 03:00", "Fri 03:00", "Wed 03:00", "Thu 03:00"]
    assert traders.play(b, flux.gotobi(b, rule="vente")) is None         # cours plats : l'achat ne gagnait pas à 9 h
    b.o[at(b, "2026-11-05 09:00", TOKYO)] = 100.5
    sale = traders.play(b, flux.gotobi(b, rule="vente"))
    assert local(b, sale["entry"], TOKYO) == ["Thu 09:55"] and local(b, sale["exit"], TOKYO) == ["Thu 12:00"] and list(sale["way"]) == [-1.0]


def test_the_gotobi_script_sells_for_twenty_five_minutes_with_a_stop():
    b = flat("USDJPY", 5, "2026-11-02", "2026-11-14")
    b.h[at(b, "2026-11-10 10:00", TOKYO)] = 100.2                        # au-dessus du stop à 0,15 % (100,15)
    book = traders.play(b, flux.gotobi(b, rule="script"))
    assert local(b, book["entry"], TOKYO) == ["Thu 09:55", "Tue 09:55", "Fri 09:55"] and (book["way"] == -1).all()
    assert local(b, book["exit"], TOKYO) == ["Thu 10:20", "Tue 10:00", "Fri 10:20"]
    assert list(book["why"]) == ["ouverture", "stop", "ouverture"] and np.isclose(book["price_out"][1], 100.15)
    half = flat("USDJPY", 30, "2026-11-02", "2026-11-14")               # bougies de 30 minutes : 10 h au lieu de 9 h 55, pas de script
    assert flux.gotobi(half, rule="script") is None
    slow = traders.play(half, flux.gotobi(half))
    assert local(half, slow["entry"], TOKYO) == ["Thu 03:00", "Tue 03:00", "Fri 03:00"] and set(t[4:] for t in local(half, slow["exit"], TOKYO)) == {"10:00"}

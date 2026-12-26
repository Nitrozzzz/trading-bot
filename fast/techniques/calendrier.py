"""Effets de calendrier : veille d'annonce de la Fed, tournant du mois, semaines paires du cycle de la Fed, veille de
jour férié (indices, pétrole), semaine d'expiration des options. Tout se décide sur les dates, connues d'avance, sans
stop ni filtre. Les annonces de la Fed sont écrites en dur, avec leur source ; les fermetures des bourses se calculent."""

from __future__ import annotations

import numpy as np
import pandas as pd
from pandas.tseries.holiday import (MO, TU, Easter, EasterMonday, GoodFriday, Holiday, USLaborDay, USMartinLutherKingJr, USMemorialDay,
                                    USPresidentsDay, USThanksgivingDay, nearest_workday, next_monday, next_monday_or_tuesday, sunday_to_monday)

from ..traders import DAILY, Bars, Technique
from ..universe import INDICES, NY, US
from . import indicators as ind


def days(text: str) -> np.ndarray:
    """Des dates AAAA-MM-JJ en nombre de jours depuis 1970, triées."""
    return np.sort(np.array(text.split(), dtype="datetime64[D]").astype(np.int64))


# Jour de l'annonce (14 h, New York) de chaque réunion programmée de la Fed, 2014-2027. Source : federalreserve.gov,
# fomccalendars.htm (2021-2026) et fomchistorical2014.htm à 2020.htm, lus le 15 décembre 2026. Hors liste : les réunions
# non programmées (dont celles de mars 2020), les votes par écrit, et la réunion des 17 et 18 mars 2020, annulée.
# 2027 : calendrier révisé du 12 novembre 2026 (monetary20261112a.htm), lu le 26 décembre 2026. Sept annonces : la réunion
# des 26 et 27 octobre, consacrée à la stratégie, n'en fait pas ; celle de décembre est avancée aux 16 et 17 novembre.
FED = days(
    "2014-01-29 2014-03-19 2014-04-30 2014-06-18 2014-07-30 2014-09-17 2014-10-29 2014-12-17 "
    "2015-01-28 2015-03-18 2015-04-29 2015-06-17 2015-07-29 2015-09-17 2015-10-28 2015-12-16 "
    "2016-01-27 2016-03-16 2016-04-27 2016-06-15 2016-07-27 2016-09-21 2016-11-02 2016-12-14 "
    "2017-02-01 2017-03-15 2017-05-03 2017-06-14 2017-07-26 2017-09-20 2017-11-01 2017-12-13 "
    "2018-01-31 2018-03-21 2018-05-02 2018-06-13 2018-08-01 2018-09-26 2018-11-08 2018-12-19 "
    "2019-01-30 2019-03-20 2019-05-01 2019-06-19 2019-07-31 2019-09-18 2019-10-30 2019-12-11 "
    "2020-01-29 2020-04-29 2020-06-10 2020-07-29 2020-09-16 2020-11-05 2020-12-16 "
    "2021-01-27 2021-03-17 2021-04-28 2021-06-16 2021-07-28 2021-09-22 2021-11-03 2021-12-15 "
    "2022-01-26 2022-03-16 2022-05-04 2022-06-15 2022-07-27 2022-09-21 2022-11-02 2022-12-14 "
    "2023-02-01 2023-03-22 2023-05-03 2023-06-14 2023-07-26 2023-09-20 2023-11-01 2023-12-13 "
    "2024-01-31 2024-03-20 2024-05-01 2024-06-12 2024-07-31 2024-09-18 2024-11-07 2024-12-18 "
    "2025-01-29 2025-03-19 2025-05-07 2025-06-18 2025-07-30 2025-09-17 2025-10-29 2025-12-10 "
    "2026-01-28 2026-03-18 2026-04-29 2026-06-17 2026-07-29 2026-09-16 2026-10-28 2026-12-09 "
    "2027-01-27 2027-03-17 2027-04-28 2027-06-09 2027-07-28 2027-09-15 2027-11-17")

# Fin des calendriers d'annonces écrits à la main (Fed ici, les autres dans flux.py), à avancer quand une année s'ajoute :
# au-delà, un jour sans annonce connue n'est pas un jour sans annonce. Les dates de 2027 sont celles des calendriers
# officiels lus le 26 décembre 2026 : programmées, à relire une fois passées.
KNOWN = days("2027-12-31")[0]


def yearly(*rules: Holiday) -> np.ndarray:
    """Les jours de semaine, de 2014 à 2027, où tombent ces fêtes."""
    found = pd.DatetimeIndex(np.concatenate([rule.dates("2014-01-01", "2027-12-31") for rule in rules]))
    return np.unique(found[found.dayofweek < 5].to_numpy().astype("datetime64[D]").astype(np.int64))


fixed = lambda month, day, moved=None, **k: Holiday("", month=month, day=day, observance=moved, **k)
# Jours de fermeture complète de la bourse de New York, par fête : la règle de la bourse redonne une à une les dates de ses
# communiqués annuels (ir.theice.com) de 2014 à 2027. Pas de nouvel an quand il tombe un samedi ; Juneteenth depuis 2022.
HOLIDAYS = {name: yearly(rule) for name, rule in {
    "nouvel an": fixed(1, 1, sunday_to_monday), "martin luther king": USMartinLutherKingJr, "presidents day": USPresidentsDay,
    "vendredi saint": GoodFriday, "memorial day": USMemorialDay, "juneteenth": fixed(6, 19, nearest_workday, start_date="2022-01-01"),
    "4 juillet": fixed(7, 4, nearest_workday), "fete du travail": USLaborDay, "thanksgiving": USThanksgivingDay,
    "noel": fixed(12, 25, nearest_workday)}.items()}
MOURNING = days("2018-12-05 2025-01-09")   # deuils nationaux (George Bush père, Jimmy Carter) : bourse fermée, pas une fête
NYSE = np.sort(np.concatenate([*HOLIDAYS.values(), MOURNING]))
# Jour des élections : le mardi qui suit le premier lundi de novembre. La bourse n'y ferme plus.
ELECTIONS = yearly(fixed(11, 2, offset=pd.DateOffset(weekday=TU(1))))

# Jours de semaine sans séance en Europe, recalculés de même. Paris : calendriers d'Euronext ; sert aussi à l'Euro Stoxx 50,
# dont l'indice n'est pas calculé ces six jours-là (hypothèse).
PARIS = yearly(fixed(1, 1), GoodFriday, EasterMonday, fixed(5, 1), fixed(12, 25), fixed(12, 26))
# Francfort (Deutsche Börse, « Xetra trading calendar ») : aussi les 24 et 31 décembre ; le lundi de Pentecôte de 2015 à
# 2021, le 3 octobre jusqu'en 2021, le 31 octobre 2017.
XETRA = np.unique(np.r_[PARIS, yearly(
    fixed(12, 24), fixed(12, 31), fixed(10, 3, end_date="2021-12-31"),
    fixed(1, 1, offset=[Easter(), pd.DateOffset(days=50)], start_date="2015-01-01", end_date="2021-12-31")), days("2017-10-31")])
# Londres : jours fériés d'Angleterre et du pays de Galles (londonstockexchange.com), jours de remplacement compris, et ses
# exceptions : deux jours déplacés (mai 2020, mai 2022), le jubilé, les funérailles d'Elizabeth II, le couronnement.
LONDON = np.union1d(np.setdiff1d(yearly(
    fixed(1, 1, next_monday), GoodFriday, EasterMonday, fixed(5, 1, offset=pd.DateOffset(weekday=MO(1))), USMemorialDay,
    fixed(8, 31, offset=pd.DateOffset(weekday=MO(-1))), fixed(12, 25, next_monday), fixed(12, 26, next_monday_or_tuesday)),
    days("2020-05-04 2022-05-30")), days("2020-05-08 2022-06-02 2022-06-03 2022-09-19 2023-05-08"))
# Le pétrole suit le calendrier de New York : c'est celui de l'ETF de sa source, et la règle compte en jours de bourse.
CLOSED = {**dict.fromkeys((*US, "OIL_CRUDE"), NYSE), "DE40": XETRA, "FR40": PARIS, "EU50": PARIS, "UK100": LONDON}

FEASTS = ("nouvel an", "martin luther king", "presidents day", "vendredi saint", "memorial day", "4 juillet", "fete du travail",
          "thanksgiving", "noel")   # la liste de Hansen et Lunde, sans le jour des élections
LISTS = {"source": np.sort(np.concatenate([*(HOLIDAYS[k] for k in FEASTS), ELECTIONS])),
         "fermetures": np.sort(np.concatenate([HOLIDAYS[k] for k in FEASTS])),
         "petrole": np.sort(np.concatenate([HOLIDAYS[k] for k in (*FEASTS, "juneteenth") if k != "vendredi saint"]))}


def sessions(b: Bars) -> tuple[np.ndarray, np.ndarray]:
    """Les jours de bourse d'un marché : la place de leur bougie et leur date (jours depuis 1970). Le courtier cote
    aussi la plupart des jours où la bourse est fermée : ces bougies-là ne comptent pas. Sans calendrier de fermeture
    connu (devises, or, indices hors univers), toutes comptent."""
    date = (b.tend - 1) // 1440
    spots = np.flatnonzero(~np.isin(date, CLOSED.get(b.epic, ())))
    return spots, date[spots]


def held(b: Bars, spots: np.ndarray, block: np.ndarray) -> dict:
    """Le plan qui tient un achat pendant chaque bloc de jours de bourse. `block` donne à chaque jour de bourse le
    numéro de son bloc, ou -1 : achat à la clôture du jour de bourse qui précède le bloc, vente à la clôture de son
    dernier jour. Deux blocs qui se touchent font deux trades. Le dernier jour des données n'ouvre rien (il
    faudrait la date du jour suivant) ; un bloc encore tenu ce jour-là est compté à sa clôture par le moteur."""
    turn = block[1:] != block[:-1]
    buy, leave = np.zeros(len(b), dtype=bool), np.zeros(len(b), dtype=bool)
    buy[spots[:-1][turn & (block[1:] >= 0)]] = True
    leave[spots[:-1][turn & (block[:-1] >= 0)]] = True
    return {"buy_close": buy, "exit_long": leave}


def fed_eve(b: Bars, control: bool = False, vol: int = 0) -> dict:
    spots, date = sessions(b)
    inside = (np.isin(date, FED) != control) & (date <= KNOWN)
    if vol:   # volatilité des 20 derniers jours, connue à l'achat, contre sa médiane des 250 derniers jours
        level = ind.stdev(np.diff(np.log(b.c[spots]), prepend=np.nan), 20)
        usual = pd.Series(level).rolling(250).median().to_numpy()
        inside &= ind.shift(level > usual if vol > 0 else level <= usual)
    return held(b, spots, np.where(inside, np.arange(len(date)), -1))


def fed_window(b: Bars, start: str = "14h", before: int = 0, control: bool = False) -> dict:
    """Bougies de 30 ou de 15 minutes, heures de New York."""
    week, minute = b.local(NY)
    date = b.date(NY)
    open_day = (week < 5) & ~np.isin(date, NYSE)
    fed = FED[np.isin(FED, date[open_day])]   # les annonces dont le jour est dans les cours
    # La veille est le jour d'avant au calendrier (annonces le mercredi ou le jeudi, jamais après un jour fermé) : si
    # elle manque dans les cours, pas de trade, plutôt qu'un achat l'avant-veille.
    eve, day = np.isin(date, fed - 1), np.isin(date, fed)
    end, limit = minute + b.step, 14 * 60 - before
    if control:   # tous les autres jours de bourse : de 14 h à 14 h le jour de bourse suivant
        two = open_day & (end == 14 * 60)
        return {"buy_close": two & ~eve & (date <= KNOWN), "exit_long": two}   # après KNOWN : plus d'achat, mais le dernier est rendu
    plan = {"exit_long": day & (end > limit - b.step)}   # la bougie qui ferme à l'heure dite ou juste avant ; la suivante si elle manque
    if start == "open":
        plan["buy_open"] = eve & (minute == 9 * 60 + 30)
    else:
        plan["buy_close"] = eve & (end == 14 * 60)
    return plan


def turn_of_month(b: Bars, last: int = 1, control: bool = False) -> dict:
    spots, date = sessions(b)
    month = date.astype("datetime64[D]").astype("datetime64[M]").astype(np.int64)
    new = np.r_[True, month[1:] != month[:-1]]
    group, start, n = np.cumsum(new) - 1, np.flatnonzero(new), np.arange(len(date))
    rank = n - start[group] + 1                         # 1 : premier jour de bourse du mois
    left = np.r_[start[1:], len(date)][group] - 1 - n   # jours de bourse qui restent dans le mois
    whole_end, whole_start = group < group[-1], group > 0   # le dernier mois des données n'a pas sa fin, le premier pas son début
    ending, opening = (left < last) & whole_end, (rank <= 3) & whole_start
    if control:
        return held(b, spots, np.where(~(ending | opening) & whole_end & whole_start, n, -1))
    return held(b, spots, np.where(ending, group, np.where(opening, group - 1, -1)))


def fed_cycle(b: Bars, weeks: tuple[int, ...] = (0, 2, 4, 6), single: bool = False) -> dict:
    """Le compte de l'étude : en jours de semaine depuis l'annonce (jour 0), jours fériés compris (ils gardent leur
    rang, on n'y traite pas). À six jours ou moins de l'annonce suivante, un jour compte pour elle (jours -6 à -1)."""
    spots, date = sessions(b)
    day = lambda x: x.astype("datetime64[D]")
    k = np.searchsorted(FED, date)                           # l'annonce qui vient, ou celle du jour
    ahead = np.busday_count(day(date), day(FED[np.minimum(k, len(FED) - 1)]))
    near = (k < len(FED)) & (ahead <= 6)
    count = np.where(near, -ahead, np.busday_count(day(FED[np.maximum(k - 1, 0)]), day(date)))
    cycle = np.where(near, k, k - 1)                         # -1 : avant la première annonce de la liste
    week = (count + 1) // 5                                  # semaine -1 : jours -6 à -2, semaine 0 : jours -1 à 3...
    inside = (cycle >= 0) & np.isin(week, weeks) & (date <= KNOWN)
    return held(b, spots, np.where(inside, np.arange(len(date)) if single else (cycle + 1) * 100 + week, -1))


def holiday_eve(b: Bars, feasts: str = "source", hold: int = 1, control: bool = False) -> dict:
    spots, date = sessions(b)
    feast = LISTS[feasts]
    eve = np.searchsorted(date, feast) - 1   # dernier jour de bourse avant chaque fête
    ok = (eve >= 0) & (date[eve] == feast - np.where((feast + 3) % 7 == 0, 3, 1))   # s'il manque dans les cours : pas de trade
    block = np.full(len(date), -1)
    for k, e in enumerate(eve[ok]):
        block[max(e - hold + 1, 0):e + 1] = k
    if control:   # les autres jours, en tenues de même longueur mises bout à bout
        rest = block < 0
        block = np.where(rest, (np.cumsum(rest) - 1) // hold, -1)
    return held(b, spots, block)


def expiry_week(b: Bars, after: int = 0, control: bool = False) -> dict:
    spots, date = sessions(b)
    friday = (date + 4 - (date + 3) % 7 - 7 * after).astype("datetime64[D]")   # le vendredi de la semaine (de la précédente si after=1)
    rank = (friday - friday.astype("datetime64[M]")).astype(np.int64) + 1
    third = (rank >= 15) & (rank <= 21)
    return held(b, spots, np.where(third != control, np.arange(len(date)) if control else friday.astype(np.int64), -1))


# Dans nos fichiers, les bougies journalières n'ont pas de volume jusqu'au 31 décembre 2018 (31 janvier 2019 pour RTY et
# OIL_CRUDE, 29 décembre 2023 pour DE40) : ce sont des bougies de séance, avec un trou entre la clôture et l'ouverture
# suivante (celle de l'US500 du 24 août 2015 donne l'ouverture, les extrêmes et la clôture du S&P 500). Ensuite elles
# vont de minuit à minuit UTC et se touchent.
CLOSES = ("Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le "
          "pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : "
          "les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).")

TECHNIQUES = [
    Technique(
        key="veille_fed", name="Veille d'annonce de la Fed", sources=DAILY, home=INDICES, markets=INDICES,
        build=fed_eve,
        who="David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite",
        url="https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html",
        claim="1994 à mars 2011, 131 réunions programmées : +0,49 % par annonce de 14 h la veille à 14 h (Sharpe 1,14), Sharpe 0,84 "
              "de clôture à clôture ; 0,29 à 0,52 % sur le DAX, le FTSE 100 et le CAC 40. Kurov, Wolfe et Gilbert (24 heures "
              "finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur 2016-2019 pour "
              "les 20 annonces suivies d'une conférence de presse. Sans frais.",
        rule="achat à la clôture du jour de bourse qui précède chaque annonce programmée de la Fed (8 par an, liste de "
             "federalreserve.gov, sans les réunions d'urgence), vente à la clôture du jour de l'annonce : la version « clôture à "
             "clôture » de l'étude. Sans stop ni filtre. Quand la clôture est celle de la bourse (bougies de séance ; bougies "
             "journalières du courtier jusqu'à fin 2018, fin 2023 pour le DE40), elle tombe deux heures après l'annonce de 14 h "
             "(New York) pour les indices américains, comme dans l'étude, et avant l'annonce pour les européens, qui mesurent "
             "alors la seule attente. Ensuite les bougies journalières du courtier ferment à minuit UTC, cinq à six heures après "
             "l'annonce : la tenue prend aussi la réaction, pour les indices européens comme pour les américains. "
             "Un jour où la bourse du marché est fermée ne compte pas (le courtier cote quand même) : les annonces du 1er mai "
             "2019 et 2024 ne sont pas jouées à Paris, à Francfort ni sur l'Euro Stoxx 50. Contrôle : le même achat d'un jour, "
             "tous les autres jours. Coupe de l'étude selon la volatilité : faute de VIX, la volatilité des 20 "
             "derniers jours est comparée à sa médiane des 250 derniers jours (seuil de notre choix).",
        checked="les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.",
        variants={"veille de chaque annonce, clôture à clôture": {},
                  "contrôle : tous les autres jours": {"control": True},
                  "après une volatilité forte (seuil : notre hypothèse)": {"vol": 1},
                  "après une volatilité faible (seuil : notre hypothèse)": {"vol": -1}}),
    Technique(
        key="veille_fed_14h", name="Veille d'annonce de la Fed, de 14 h à 14 h", sources=("demi-heure", "minute"),
        step=15, home=US, markets=US, build=fed_window,
        who="David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite",
        url="https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html",
        claim="1994 à mars 2011 : +0,49 % par annonce de 14 h la veille à 14 h, t au-dessus de 4,5, Sharpe 1,14. Kurov, Wolfe et "
              "Gilbert (24 heures finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur "
              "2016-2019 pour les 20 annonces suivies d'une conférence de presse. Sans frais.",
        rule="heures de New York, indices américains. Achat à 14 h la veille d'une annonce programmée (si ce jour manque dans les "
             "cours, pas de trade), vente à 14 h le jour de l'annonce : les heures de l'étude, écrites quand le communiqué sortait "
             "à 14 h 15. Il sort à 14 h depuis 2013 : la vente se fait au dernier cours d'avant 14 h, sans la marge d'un quart "
             "d'heure que l'étude avait (sur nos bougies, la réaction ne commence qu'à la bougie de 14 h). Deuxième réglage "
             "(adaptation du collecteur ; Kurov, Wolfe et Gilbert s'arrêtent eux aussi 15 minutes avant l'annonce) : vente un "
             "quart d'heure avant l'annonce, à 13 h 45 sur les cours à la minute (bougies de 15 minutes), à 13 h 30 sur les "
             "bougies de 30 minutes, qui n'ont pas de clôture à 13 h 45. Troisième (fenêtre de Kurov, Wolfe et Gilbert après "
             "2011) : achat à l'ouverture de la bourse la veille (9 h 30), même vente. Sans stop ni filtre. Si la bougie de "
             "vente manque, la vente se fait à la clôture de la suivante. Contrôle : tous les autres jours de bourse, de 14 h à "
             "14 h le jour de bourse suivant.",
        checked="les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.",
        variants={"14 h la veille, 14 h le jour de l'annonce": {},
                  "14 h la veille, un quart d'heure avant l'annonce": {"before": 15},
                  "ouverture de la veille, un quart d'heure avant l'annonce (Kurov)": {"start": "open", "before": 15},
                  "contrôle : tous les autres jours, de 14 h à 14 h": {"control": True}}),
    Technique(
        key="tournant_mois", name="Tournant du mois", sources=DAILY, home=INDICES, markets=INDICES,
        build=turn_of_month,
        who="Lakonishok et Smidt (1988), McConnell et Xu (Financial Analysts Journal 2008), Quantpedia, Quantseeker (2025)",
        url="https://quantpedia.com/strategies/turn-of-the-month-in-equity-indexes",
        claim="McConnell et Xu, 1926-2005 : +0,15 % par jour sur les quatre jours du tournant, à peu près zéro les autres jours ; "
              "présent dans 31 pays sur 35. Quantseeker 2025 (0,05 % de frais par ordre) : la fenêtre classique n'est plus "
              "significative sur les ETF américains ; la fenêtre large l'est encore sur la plupart des ETF d'actions (0,05 à "
              "0,12 % par jour), mais rapporte moins par an que l'indice gardé.",
        rule="chaque indice sur ses propres jours de bourse. Fenêtre classique : achat à la clôture de l'avant-dernier jour de "
             "bourse du mois, vente à la clôture du troisième jour de bourse du mois suivant (le dernier jour et les trois "
             "premiers). Fenêtre large d'Etula et al., reprise par Quantseeker : achat à la clôture du cinquième jour avant la "
             "fin du mois, même vente (les quatre derniers jours et les trois premiers, 7 jours). Sans stop ni filtre. "
             "Contrôle : chacun des jours hors de la fenêtre classique, acheté à la clôture précédente et vendu à sa clôture. "
             "Le rang d'un jour dans son mois vient des dates des bougies, jamais des cours. " + CLOSES,
        checked="confirmé par deux relectures ; l'article de McConnell et Xu n'a été lu que par son résumé, les chiffres de "
                "Quantseeker sont dans des images.",
        variants={"fenêtre classique : dernier jour et trois premiers": {},
                  "fenêtre large : quatre derniers jours et trois premiers": {"last": 4},
                  "contrôle : les autres jours du mois": {"control": True}}),
    Technique(
        key="cycle_fed", name="Semaines paires du cycle de la Fed", sources=DAILY, home=("US500", "US100"),
        markets=("US500", "US100", "DE40", "EU50", "UK100"), build=fed_cycle,
        who="Anna Cieslak, Adair Morse et Annette Vissing-Jorgensen (Journal of Finance 2019)",
        url="https://stern.nyu.edu/sites/default/files/assets/documents/cycle_paper_cieslak_morse_vissingjorgensen.pdf",
        claim="1994-2013, rendement moyen sur 5 jours au-delà du taux sans risque : +0,57 % (semaine 0), +0,30 % (semaine 2), "
              "+0,42 % (semaine 4), +0,61 % (semaine 6) ; de 0 à -0,17 % les semaines impaires. Rester dehors les semaines "
              "impaires : Sharpe 0,8 contre 0,4 pour l'indice gardé. Sans frais.",
        rule="jour 0 : le jour d'une annonce programmée de la Fed. Comme dans l'étude, les jours se comptent en jours de semaine, "
             "jours fériés compris (dix jours font deux semaines de calendrier ; un jour férié garde son rang, on n'y traite "
             "pas), et un jour à six jours ou moins de l'annonce suivante compte pour elle (jours -6 à -1). Acheteur les "
             "semaines 0 (jours -1 à 3), 2 (9 à 13), 4 (19 à 23) et 6 (29 à 33) : achat à la clôture du dernier jour de bourse "
             "d'avant la semaine (jours -2, 8, 18, 28), vente à la clôture de son dernier jour de bourse (jours 3, 13, 23, 33). "
             "Dehors le reste du temps, semaine -1 comprise (jours -6 à -2). La semaine 6 n'existe donc que si deux annonces "
             "sont à plus de sept semaines l'une de l'autre, une fois par an environ : elle compte peu de trades. Sans stop ni "
             "filtre. Chaque semaine paire est aussi jouée seule : la semaine 0 contient la veille de Fed, les semaines 2, 4 "
             "et 6 sont la part indépendante. Contrôle : chaque jour des semaines impaires (-1, 1, 3, 5), acheté à la clôture "
             "précédente et vendu à sa clôture. Écarts : rendement brut de l'indice, pas l'excès sur le taux sans risque de "
             "l'étude ; le tableau de sa stratégie n'a pas pu être lu, le classement des jours vient de son graphique 1 et de "
             "sa note 5. DE40, EU50 et UK100 sont une extension, hors de la source. " + CLOSES,
        checked="définition des semaines, les huit moyennes et le Sharpe de 0,8 contre 0,4 confirmés. Relu le 15 décembre 2026 "
                "pour le compte des jours : le graphique 1 « omet les week-ends et met le rendement à zéro les jours fériés », "
                "n'utilise pas depuis l'ancienne réunion un jour situé à six jours ou moins de la suivante, et seuls 3 jours en "
                "20 ans tombent en semaine 7. Le tableau de la stratégie et les indices étrangers étaient dans la fin non lue "
                "du PDF ; aucune reprise après 2013.",
        variants={"semaines 0, 2, 4 et 6": {},
                  "semaine 0 seule": {"weeks": (0,)},
                  "semaine 2 seule": {"weeks": (2,)},
                  "semaine 4 seule": {"weeks": (4,)},
                  "semaine 6 seule": {"weeks": (6,)},
                  "semaines 2, 4 et 6": {"weeks": (2, 4, 6)},
                  "contrôle : les jours des semaines impaires": {"weeks": (-1, 1, 3, 5), "single": True}}),
    Technique(
        key="veille_ferie", name="Veille de jour férié", sources=DAILY, home=US, markets=US, build=holiday_eve,
        who="Hansen et Lunde (« Testing the significance of calendar effects »), résumés par Quantpedia",
        url="https://quantpedia.com/strategies/pre-holiday-effect",
        claim="Dow Jones 1896-2002 : +0,239 % en moyenne le dernier jour de bourse avant un jour férié, environ 2,4 % par an sur "
              "une dizaine de trades.",
        rule="achat à la clôture de l'avant-veille, vente à la clôture du dernier jour de bourse avant chaque jour férié de la "
             "liste de la source : nouvel an, Martin Luther King, Presidents' Day, vendredi saint, Memorial Day, 4 juillet, fête "
             "du travail, jour des élections, Thanksgiving, Noël (jours de fermeture de la bourse de New York). Le jour des "
             "élections n'est plus un jour de fermeture de la bourse et la source ne dit pas quelles années compter : il est joué "
             "chaque année (le mardi qui suit le premier lundi de novembre), et la règle est rejouée sans lui. Juneteenth, "
             "fermé depuis 2022, n'est pas dans la liste de la source. Sans stop ni filtre. Contrôle : le même achat d'un jour, "
             "tous les autres jours. " + CLOSES,
        checked="confirmé sur la page Quantpedia ; l'étude n'a été lue que par son résumé, son échantillon s'arrête en 2002 et "
                "aucune reprise n'a été trouvée.",
        variants={"liste de la source, jour des élections compris": {},
                  "sans le jour des élections": {"feasts": "fermetures"},
                  "contrôle : tous les autres jours": {"control": True}}),
    Technique(
        key="veille_ferie_petrole", name="Veille de jour férié, version pétrole", sources=DAILY,
        home=("OIL_CRUDE",), markets=("OIL_CRUDE",), build=holiday_eve,
        who="Quantpedia (note du 14 octobre 2024)", url="https://quantpedia.com/pre-holiday-effect-in-commodities/",
        claim="ETF pétrole USO (depuis 2006) et essence UGA (depuis 2008), jusqu'en août 2024 : courbe décrite comme montant "
              "régulièrement ; aucun chiffre dans le texte, pas de frais.",
        rule="achat à la clôture du cinquième jour de bourse avant un jour férié américain, vente à la clôture du dernier jour de "
             "bourse avant (4 jours tenus). Neuf fêtes, jours de fermeture complète de la bourse de New York : nouvel an, Martin "
             "Luther King, Presidents' Day, Memorial Day, Juneteenth (depuis 2022), 4 juillet, fête du travail, Thanksgiving, "
             "Noël. Les jours de bourse sont ceux de New York, où cote l'ETF de la source ; notre pétrole est un CFD sur le "
             "contrat à terme, pas cet ETF. Sans stop ni filtre. Contrôle : les autres jours, en tenues de 4 jours mises bout "
             "à bout. " + CLOSES,
        checked="confirmé sur la page Quantpedia : tous les chiffres sont dans des images, aucun frais compté.",
        variants={"du cinquième jour avant la fête à la veille": {"feasts": "petrole", "hold": 4},
                  "contrôle : les autres jours, par 4": {"feasts": "petrole", "hold": 4, "control": True}}),
    Technique(
        key="expiration_options", name="Semaine d'expiration des options", sources=DAILY,
        home=("US500", "US100", "US30"), markets=("US500", "US100", "US30"), build=expiry_week,
        who="Chris Stivers et Licheng Sun (Journal of Banking & Finance 2013), résumés par Quantpedia",
        url="https://quantpedia.com/strategies/option-expiration-week-effect",
        claim="Actions du S&P 100, 1988-2010 : +0,528 % en moyenne la semaine du troisième vendredi du mois, environ 6,3 % par an "
              "pour 12 semaines (estimation de Quantpedia, sans frais) ; la semaine du quatrième vendredi est un peu faible.",
        rule="achat à la clôture du dernier jour de bourse avant la semaine du troisième vendredi du mois, vente à la clôture du "
             "dernier jour de bourse de cette semaine (le vendredi d'expiration, le jeudi quand c'est un vendredi saint). La "
             "source achète les actions du S&P 100 : nous jouons les indices américains de grandes valeurs. Elle ne donne pas "
             "les heures : « rendement de la semaine » est lu de la clôture du vendredi à celle du vendredi suivant. Aussi "
             "jouée : la semaine d'après (celle du quatrième vendredi). Sans stop ni filtre. Contrôle : le même achat d'un "
             "jour, tous les jours hors de la semaine d'expiration. " + CLOSES,
        checked="classique ajouté de mémoire puis contrôlé en ligne le 15 décembre 2026 : résumé de l'étude (RePEc) et page "
                "Quantpedia lus, l'étude elle-même non ouverte.",
        variants={"semaine du troisième vendredi": {},
                  "semaine suivante (quatrième vendredi)": {"after": 1},
                  "contrôle : tous les autres jours": {"control": True}}),
]

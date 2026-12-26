"""Flux et annonces : fins de mois, jours d'annonce, veilles de banque centrale, sur les marchés à petit écart.

Retournement de fin de mois (« Dash for cash »), jours et nuits d'annonce macro américaine, dollar le jour de la Fed, yen
le jour de la Banque du Japon, veille de BCE, or du jeudi au vendredi, CVR3 de Connors, gotobi sur l'USD/JPY. Presque
tout se décide sur des dates connues d'avance : les calendriers sont écrits en dur, avec leur source officielle."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .. import traders
from ..ideas import MACRO as RECENT   # emploi et prix à la consommation 2024-2027, relevés sur bls.gov (2027 : dates programmées)
from ..traders import DAILY, Bars, Technique
from ..universe import NY, US
from . import calendrier as cal, indicators as ind, nuit, repli

TOKYO = "Asia/Tokyo"
days = cal.days
recent = lambda name: np.array(RECENT[name][1], dtype="datetime64[D]").astype(np.int64)


# --- Annonces macro américaines, janvier 2015 à décembre 2027, relues le 16 décembre 2026 ------------------------------
# Rapport sur l'emploi et indices des prix : archives des communiqués du BLS, dont chaque fichier porte sa date de
# publication (bls.gov/bls/news-release/empsit.htm, cpi.htm, ppi.htm). Fermeture de l'administration de fin 2025 : pas
# de rapport sur l'emploi en octobre, pas de prix à la production en octobre ni en décembre. Les trois listes ont été
# comparées date par date, à la relecture, aux dates de publication tenues par la Fed de Saint-Louis
# (alfred.stlouisfed.org, publications n° 50, 10 et 46) ; le 15 décembre 2026 vient du calendrier du BLS.
# 2027 : dates programmées de bls.gov/schedule/2027 (liste et vue calendrier de chaque mois), lues le 26 décembre 2026.
JOBS = np.r_[days(
    "2015-01-09 2015-02-06 2015-03-06 2015-04-03 2015-05-08 2015-06-05 2015-07-02 2015-08-07 2015-09-04 2015-10-02 2015-11-06 2015-12-04 "
    "2016-01-08 2016-02-05 2016-03-04 2016-04-01 2016-05-06 2016-06-03 2016-07-08 2016-08-05 2016-09-02 2016-10-07 2016-11-04 2016-12-02 "
    "2017-01-06 2017-02-03 2017-03-10 2017-04-07 2017-05-05 2017-06-02 2017-07-07 2017-08-04 2017-09-01 2017-10-06 2017-11-03 2017-12-08 "
    "2018-01-05 2018-02-02 2018-03-09 2018-04-06 2018-05-04 2018-06-01 2018-07-06 2018-08-03 2018-09-07 2018-10-05 2018-11-02 2018-12-07 "
    "2019-01-04 2019-02-01 2019-03-08 2019-04-05 2019-05-03 2019-06-07 2019-07-05 2019-08-02 2019-09-06 2019-10-04 2019-11-01 2019-12-06 "
    "2020-01-10 2020-02-07 2020-03-06 2020-04-03 2020-05-08 2020-06-05 2020-07-02 2020-08-07 2020-09-04 2020-10-02 2020-11-06 2020-12-04 "
    "2021-01-08 2021-02-05 2021-03-05 2021-04-02 2021-05-07 2021-06-04 2021-07-02 2021-08-06 2021-09-03 2021-10-08 2021-11-05 2021-12-03 "
    "2022-01-07 2022-02-04 2022-03-04 2022-04-01 2022-05-06 2022-06-03 2022-07-08 2022-08-05 2022-09-02 2022-10-07 2022-11-04 2022-12-02 "
    "2023-01-06 2023-02-03 2023-03-10 2023-04-07 2023-05-05 2023-06-02 2023-07-07 2023-08-04 2023-09-01 2023-10-06 2023-11-03 2023-12-08"),
    recent("emploi")]
CPI = np.r_[days(
    "2015-01-16 2015-02-26 2015-03-24 2015-04-17 2015-05-22 2015-06-18 2015-07-17 2015-08-19 2015-09-16 2015-10-15 2015-11-17 2015-12-15 "
    "2016-01-20 2016-02-19 2016-03-16 2016-04-14 2016-05-17 2016-06-16 2016-07-15 2016-08-16 2016-09-16 2016-10-18 2016-11-17 2016-12-15 "
    "2017-01-18 2017-02-15 2017-03-15 2017-04-14 2017-05-12 2017-06-14 2017-07-14 2017-08-11 2017-09-14 2017-10-13 2017-11-15 2017-12-13 "
    "2018-01-12 2018-02-14 2018-03-13 2018-04-11 2018-05-10 2018-06-12 2018-07-12 2018-08-10 2018-09-13 2018-10-11 2018-11-14 2018-12-12 "
    "2019-01-11 2019-02-13 2019-03-12 2019-04-10 2019-05-10 2019-06-12 2019-07-11 2019-08-13 2019-09-12 2019-10-10 2019-11-13 2019-12-11 "
    "2020-01-14 2020-02-13 2020-03-11 2020-04-10 2020-05-12 2020-06-10 2020-07-14 2020-08-12 2020-09-11 2020-10-13 2020-11-12 2020-12-10 "
    "2021-01-13 2021-02-10 2021-03-10 2021-04-13 2021-05-12 2021-06-10 2021-07-13 2021-08-11 2021-09-14 2021-10-13 2021-11-10 2021-12-10 "
    "2022-01-12 2022-02-10 2022-03-10 2022-04-12 2022-05-11 2022-06-10 2022-07-13 2022-08-10 2022-09-13 2022-10-13 2022-11-10 2022-12-13 "
    "2023-01-12 2023-02-14 2023-03-14 2023-04-12 2023-05-10 2023-06-13 2023-07-12 2023-08-10 2023-09-13 2023-10-12 2023-11-14 2023-12-12"),
    recent("inflation")]
PPI = days(
    "2015-01-15 2015-02-18 2015-03-13 2015-04-14 2015-05-14 2015-06-12 2015-07-15 2015-08-14 2015-09-11 2015-10-14 2015-11-13 2015-12-11 "
    "2016-01-15 2016-02-17 2016-03-15 2016-04-13 2016-05-13 2016-06-15 2016-07-14 2016-08-12 2016-09-15 2016-10-14 2016-11-16 2016-12-14 "
    "2017-01-13 2017-02-14 2017-03-14 2017-04-13 2017-05-11 2017-06-13 2017-07-13 2017-08-10 2017-09-13 2017-10-12 2017-11-14 2017-12-12 "
    "2018-01-11 2018-02-15 2018-03-14 2018-04-10 2018-05-09 2018-06-13 2018-07-11 2018-08-09 2018-09-12 2018-10-10 2018-11-09 2018-12-11 "
    "2019-01-15 2019-02-14 2019-03-13 2019-04-11 2019-05-09 2019-06-11 2019-07-12 2019-08-09 2019-09-11 2019-10-08 2019-11-14 2019-12-12 "
    "2020-01-15 2020-02-19 2020-03-12 2020-04-09 2020-05-13 2020-06-11 2020-07-10 2020-08-11 2020-09-10 2020-10-14 2020-11-13 2020-12-11 "
    "2021-01-15 2021-02-17 2021-03-12 2021-04-09 2021-05-13 2021-06-15 2021-07-14 2021-08-12 2021-09-10 2021-10-14 2021-11-09 2021-12-14 "
    "2022-01-13 2022-02-15 2022-03-15 2022-04-13 2022-05-12 2022-06-14 2022-07-14 2022-08-11 2022-09-14 2022-10-12 2022-11-15 2022-12-09 "
    "2023-01-18 2023-02-16 2023-03-15 2023-04-13 2023-05-11 2023-06-14 2023-07-13 2023-08-11 2023-09-14 2023-10-11 2023-11-15 2023-12-13 "
    "2024-01-12 2024-02-16 2024-03-14 2024-04-11 2024-05-14 2024-06-13 2024-07-12 2024-08-13 2024-09-12 2024-10-11 2024-11-14 2024-12-12 "
    "2025-01-14 2025-02-13 2025-03-13 2025-04-11 2025-05-15 2025-06-12 2025-07-16 2025-08-14 2025-09-10 2025-11-25 "
    "2026-01-14 2026-01-30 2026-02-27 2026-03-18 2026-04-14 2026-05-13 2026-06-11 2026-07-15 2026-08-13 2026-09-10 2026-10-15 2026-11-13 2026-12-15 "
    "2027-01-14 2027-02-12 2027-03-12 2027-04-14 2027-05-13 2027-06-11 2027-07-15 2027-08-10 2027-09-10 2027-10-15 2027-11-12 2027-12-15")


def firsts(dates: np.ndarray) -> np.ndarray:
    """La première date de chaque mois civil d'une liste triée."""
    month = dates.astype("datetime64[D]").astype("datetime64[M]")
    return dates[np.r_[True, month[1:] != month[:-1]]]


PRICES = firsts(np.union1d(CPI, PPI))   # « inflation » d'Ai, Bansal et Guo : le premier publié des deux indices, chaque mois

# PIB : archive des communiqués du BEA (bea.gov/news/archive, filtre « Gross Domestic Product »), recoupée avec les dates
# de publication relevées par la Fed de Saint-Louis (alfred.stlouisfed.org, publication n° 53). L'archive du BEA date du
# 25 octobre 2018 la première estimation publiée le 26 (date du communiqué lui-même, et de la Fed de Saint-Louis).
# Fermetures de l'administration : une seule estimation « initiale » le 28 février 2019 et le 23 décembre 2025 (comptées
# comme premières), une estimation « mise à jour » le 22 janvier 2026 (comptée comme dernière). Le 23 décembre 2026 est
# la date annoncée au calendrier du BEA. 2027 : calendrier du BEA (bea.gov/news/schedule), lu le 26 décembre 2026.
GDP = {name: days(text) for name, text in {
    "première": "2015-01-30 2015-04-29 2015-07-30 2015-10-29 2016-01-29 2016-04-28 2016-07-29 2016-10-28 "
                "2017-01-27 2017-04-28 2017-07-28 2017-10-27 2018-01-26 2018-04-27 2018-07-27 2018-10-26 "
                "2019-02-28 2019-04-26 2019-07-26 2019-10-30 2020-01-30 2020-04-29 2020-07-30 2020-10-29 "
                "2021-01-28 2021-04-29 2021-07-29 2021-10-28 2022-01-27 2022-04-28 2022-07-28 2022-10-27 "
                "2023-01-26 2023-04-27 2023-07-27 2023-10-26 2024-01-25 2024-04-25 2024-07-25 2024-10-30 "
                "2025-01-30 2025-04-30 2025-07-30 2025-12-23 2026-02-20 2026-04-30 2026-07-30 2026-10-29 "
                "2027-01-28 2027-04-29 2027-07-29 2027-10-28",
    "deuxième": "2015-02-27 2015-05-29 2015-08-27 2015-11-24 2016-02-26 2016-05-27 2016-08-26 2016-11-29 "
                "2017-02-28 2017-05-26 2017-08-30 2017-11-29 2018-02-28 2018-05-30 2018-08-29 2018-11-28 "
                "2019-05-30 2019-08-29 2019-11-27 2020-02-27 2020-05-28 2020-08-27 2020-11-25 "
                "2021-02-25 2021-05-27 2021-08-26 2021-11-24 2022-02-24 2022-05-26 2022-08-25 2022-11-30 "
                "2023-02-23 2023-05-25 2023-08-30 2023-11-29 2024-02-28 2024-05-30 2024-08-29 2024-11-27 "
                "2025-02-27 2025-05-29 2025-08-28 2026-03-13 2026-05-28 2026-08-26 2026-11-25 "
                "2027-02-25 2027-05-27 2027-08-25 2027-11-24",
    "dernière": "2015-03-27 2015-06-24 2015-09-25 2015-12-22 2016-03-25 2016-06-28 2016-09-29 2016-12-22 "
                "2017-03-30 2017-06-29 2017-09-28 2017-12-21 2018-03-28 2018-06-28 2018-09-27 2018-12-21 "
                "2019-03-28 2019-06-27 2019-09-26 2019-12-20 2020-03-26 2020-06-25 2020-09-30 2020-12-22 "
                "2021-03-25 2021-06-24 2021-09-30 2021-12-22 2022-03-30 2022-06-29 2022-09-29 2022-12-22 "
                "2023-03-30 2023-06-29 2023-09-28 2023-12-21 2024-03-28 2024-06-27 2024-09-26 2024-12-19 "
                "2025-03-27 2025-06-26 2025-09-25 2026-01-22 2026-04-09 2026-06-25 2026-09-30 2026-12-23 "
                "2027-03-31 2027-06-25 2027-09-30 2027-12-22"}.items()}

# ISM manufacturier : l'institut ne publie que le calendrier de l'année à venir (ismworld.org, rob-report-calendar). Dates
# refaites par la règle de ses communiqués : « le premier jour ouvré du mois, sauf si la bourse de New York est fermée »,
# à 10 h. Janvier est laissé de côté : l'ISM le décale après le nouvel an, d'un nombre de jours que rien ne permet de relire.
# La règle redonne les onze dates du calendrier 2027 de l'institut, lu le 26 décembre 2026.
_months = np.arange("2015-01", "2028-01", dtype="datetime64[M]")
ISM = np.busday_offset(_months[_months.astype(np.int64) % 12 > 0].astype("datetime64[D]"), 0, roll="forward",
                       holidays=cal.NYSE.astype("datetime64[D]")).astype(np.int64)

ANNOUNCED = {"emploi": JOBS, "ism": ISM, "pib": np.union1d(GDP["première"], GDP["dernière"]), "inflation": PRICES, "fed": cal.FED}
NIGHTS = {**ANNOUNCED, "pib": np.sort(np.concatenate([*GDP.values()]))}   # Hu, Pan, Wang et Zhu : les trois estimations du PIB
EVERY = np.unique(np.concatenate([*NIGHTS.values()]))
START = JOBS[0]   # rien n'est joué avant la première date de ces listes

# --- Banques centrales, 2015-2027, réunions programmées, jour de la décision ------------------------------------------
# 2027 : calendriers de chaque banque, lus le 26 décembre 2026 (ecb.europa.eu/press/calendars/mgcgc et communiqué du
# 30 juin 2026 ; boj.or.jp/en/mopo/mpmsche_minu ; snb.ch, « Time schedule »).
# BCE : jours de conférence de presse (ecb.europa.eu/press/tvservices/webcast, lu le 16 décembre 2026 ; les mêmes dates
# jusqu'en septembre 2018 dans l'annexe d'Altavilla et al., « Measuring Euro Area Monetary Policy ») ; le 17 décembre
# 2026 vient du calendrier des réunions. Recoupé à la relecture avec les communiqués « Monetary policy decisions » de
# chaque année (ecb.europa.eu/press/govcdec/mopo). Hors liste : les décisions hors calendrier (18 mars 2020).
ECB = days(
    "2015-01-22 2015-03-05 2015-04-15 2015-06-03 2015-07-16 2015-09-03 2015-10-22 2015-12-03 "
    "2016-01-21 2016-03-10 2016-04-21 2016-06-02 2016-07-21 2016-09-08 2016-10-20 2016-12-08 "
    "2017-01-19 2017-03-09 2017-04-27 2017-06-08 2017-07-20 2017-09-07 2017-10-26 2017-12-14 "
    "2018-01-25 2018-03-08 2018-04-26 2018-06-14 2018-07-26 2018-09-13 2018-10-25 2018-12-13 "
    "2019-01-24 2019-03-07 2019-04-10 2019-06-06 2019-07-25 2019-09-12 2019-10-24 2019-12-12 "
    "2020-01-23 2020-03-12 2020-04-30 2020-06-04 2020-07-16 2020-09-10 2020-10-29 2020-12-10 "
    "2021-01-21 2021-03-11 2021-04-22 2021-06-10 2021-07-22 2021-09-09 2021-10-28 2021-12-16 "
    "2022-02-03 2022-03-10 2022-04-14 2022-06-09 2022-07-21 2022-09-08 2022-10-27 2022-12-15 "
    "2023-02-02 2023-03-16 2023-05-04 2023-06-15 2023-07-27 2023-09-14 2023-10-26 2023-12-14 "
    "2024-01-25 2024-03-07 2024-04-11 2024-06-06 2024-07-18 2024-09-12 2024-10-17 2024-12-12 "
    "2025-01-30 2025-03-06 2025-04-17 2025-06-05 2025-07-24 2025-09-11 2025-10-30 2025-12-18 "
    "2026-02-05 2026-03-19 2026-04-30 2026-06-11 2026-07-23 2026-09-10 2026-10-29 2026-12-17 "
    "2027-02-04 2027-03-18 2027-04-29 2027-06-10 2027-07-22 2027-09-09 2027-10-28 2027-12-16")
# Banque du Japon : dernier jour de chaque réunion (boj.or.jp/en/mopo/mpmsche_minu, pages « past » et de l'année en
# cours). Hors liste : les réunions non programmées des 16 mars et 22 mai 2020.
BOJ = days(
    "2015-01-21 2015-02-18 2015-03-17 2015-04-08 2015-04-30 2015-05-22 2015-06-19 2015-07-15 2015-08-07 2015-09-15 2015-10-07 "
    "2015-10-30 2015-11-19 2015-12-18 "
    "2016-01-29 2016-03-15 2016-04-28 2016-06-16 2016-07-29 2016-09-21 2016-11-01 2016-12-20 "
    "2017-01-31 2017-03-16 2017-04-27 2017-06-16 2017-07-20 2017-09-21 2017-10-31 2017-12-21 "
    "2018-01-23 2018-03-09 2018-04-27 2018-06-15 2018-07-31 2018-09-19 2018-10-31 2018-12-20 "
    "2019-01-23 2019-03-15 2019-04-25 2019-06-20 2019-07-30 2019-09-19 2019-10-31 2019-12-19 "
    "2020-01-21 2020-04-27 2020-06-16 2020-07-15 2020-09-17 2020-10-29 2020-12-18 "
    "2021-01-21 2021-03-19 2021-04-27 2021-06-18 2021-07-16 2021-09-22 2021-10-28 2021-12-17 "
    "2022-01-18 2022-03-18 2022-04-28 2022-06-17 2022-07-21 2022-09-22 2022-10-28 2022-12-20 "
    "2023-01-18 2023-03-10 2023-04-28 2023-06-16 2023-07-28 2023-09-22 2023-10-31 2023-12-19 "
    "2024-01-23 2024-03-19 2024-04-26 2024-06-14 2024-07-31 2024-09-20 2024-10-31 2024-12-19 "
    "2025-01-24 2025-03-19 2025-05-01 2025-06-17 2025-07-31 2025-09-19 2025-10-30 2025-12-19 "
    "2026-01-23 2026-03-19 2026-04-28 2026-06-16 2026-07-31 2026-09-18 2026-10-30 2026-12-18 "
    "2027-01-22 2027-03-18 2027-04-28 2027-06-11 2027-07-22 2027-09-22 2027-10-29 2027-12-17")
# Banque nationale suisse : examens trimestriels (snb.ch, « The SNB's monetary policy decisions »). Hors liste : les
# décisions hors calendrier (15 janvier 2015, 25 mars et 11 mai 2020).
SNB = days(
    "2015-03-19 2015-06-18 2015-09-17 2015-12-10 2016-03-17 2016-06-16 2016-09-15 2016-12-15 "
    "2017-03-16 2017-06-15 2017-09-14 2017-12-14 2018-03-15 2018-06-21 2018-09-20 2018-12-13 "
    "2019-03-21 2019-06-13 2019-09-19 2019-12-12 2020-03-19 2020-06-18 2020-09-24 2020-12-17 "
    "2021-03-25 2021-06-17 2021-09-23 2021-12-16 2022-03-24 2022-06-16 2022-09-22 2022-12-15 "
    "2023-03-23 2023-06-22 2023-09-21 2023-12-14 2024-03-21 2024-06-20 2024-09-26 2024-12-12 "
    "2025-03-20 2025-06-19 2025-09-25 2025-12-11 2026-03-19 2026-06-18 2026-09-24 2026-12-10 "
    "2027-03-18 2027-06-24 2027-09-23 2027-12-16")
EVES = {**dict.fromkeys(("DE40", "EU50", "FR40"), ECB), "J225": BOJ, "SW20": SNB}   # la banque centrale de chaque indice

SETTLEMENT = days("2017-09-05 2024-05-28")   # règlement des actions américaines : 2 jours, puis 1 jour (communiqués de la SEC)

# Jours fériés japonais 2024-2027 : fichier du Cabinet Office (www8.cao.go.jp/chosei/shukujitsu/syukujitsu.csv). La
# Banque du Japon ferme aussi du 31 décembre au 3 janvier (boj.or.jp/en/about/outline/holi.htm, relu le 16 décembre 2026).
JAPAN_CLOSED = np.array(
    "2024-01-01 2024-01-02 2024-01-03 2024-01-08 2024-02-11 2024-02-12 2024-02-23 2024-03-20 2024-04-29 2024-05-03 2024-05-04 "
    "2024-05-05 2024-05-06 2024-07-15 2024-08-11 2024-08-12 2024-09-16 2024-09-22 2024-09-23 2024-10-14 2024-11-03 2024-11-04 "
    "2024-11-23 2024-12-31 "
    "2025-01-01 2025-01-02 2025-01-03 2025-01-13 2025-02-11 2025-02-23 2025-02-24 2025-03-20 2025-04-29 2025-05-03 2025-05-04 "
    "2025-05-05 2025-05-06 2025-07-21 2025-08-11 2025-09-15 2025-09-23 2025-10-13 2025-11-03 2025-11-23 2025-11-24 2025-12-31 "
    "2026-01-01 2026-01-02 2026-01-03 2026-01-12 2026-02-11 2026-02-23 2026-03-20 2026-04-29 2026-05-03 2026-05-04 2026-05-05 "
    "2026-05-06 2026-07-20 2026-08-11 2026-09-21 2026-09-22 2026-09-23 2026-10-12 2026-11-03 2026-11-23 2026-12-31 "
    "2027-01-01 2027-01-02 2027-01-03 2027-01-11 2027-02-11 2027-02-23 2027-03-21 2027-03-22 2027-04-29 2027-05-03 2027-05-04 "
    "2027-05-05 2027-07-19 2027-08-11 2027-09-20 2027-09-23 2027-10-11 2027-11-03 2027-11-23 2027-12-31".split(),
    dtype="datetime64[D]")
# Gotobi : les 5, 10, 15, 20, 25 et 30 du mois, ramenés au jour ouvré japonais d'avant quand ils tombent un jour fermé.
_fives = np.array([f"{month}-{day:02d}" for month in np.arange("2024-01", "2028-01", dtype="datetime64[M]").astype(str)
                   for day in range(5, 31, 5) if (month[-2:], day) != ("02", 30)], dtype="datetime64[D]")
GOTOBI = np.unique(np.busday_offset(_fives, 0, roll="backward", holidays=JAPAN_CLOSED)).astype(np.int64)


# --- Les règles ---------------------------------------------------------------------------------------------------------

def month_reversal(b: Bars, rule: str = "sign", shifted: bool = False) -> dict:
    """T est le dernier jour de bourse du mois. À la clôture de l'ancre (T-4), position contre le rendement des cinq
    séances qui finissent là ; sortie à la clôture de T-1. `shifted` : l'ancre suit le délai de règlement."""
    spots, date = cal.sessions(b)
    month = date.astype("datetime64[D]").astype("datetime64[M]").astype(np.int64)
    new = np.r_[True, month[1:] != month[:-1]]
    group, start = np.cumsum(new) - 1, np.flatnonzero(new)
    left = np.r_[start[1:], len(date)][group] - 1 - np.arange(len(date))   # jours de bourse qui restent dans le mois : 0 pour T
    known = group < group[-1]                                               # le dernier mois des cours n'a pas sa fin
    back = 4
    if shifted:   # le délai de règlement plus un jour ; Europe : 2 jours depuis octobre 2014
        back = 4 - np.searchsorted(SETTLEMENT, date, side="right") if b.epic in US else 3
    close = b.c[spots]
    past = close / ind.shift(close, 5) - 1
    anchor = known & (left == back) & ~np.isnan(past)
    on = lambda flags: np.isin(np.arange(len(b)), spots[flags])
    leave = on(known & (left == 1))
    return {"buy_close": on(anchor & ((past < 0) | (rule == "always"))), "sell_close": on(anchor & (past > 0) & (rule == "sign")),
            "exit_long": leave, "exit_short": leave}


def announcement_day(b: Bars, kinds: tuple[str, ...] = ("emploi", "ism", "pib", "inflation"), control: bool = False) -> dict:
    """Achat à la clôture du jour de bourse d'avant, vente à la clôture du jour d'annonce. Contrôle : les jours sans
    aucune annonce de la liste, Fed comprise."""
    spots, date = cal.sessions(b)
    listed = EVERY if control else np.concatenate([ANNOUNCED[k] for k in kinds])
    inside = (np.isin(date, listed) != control) & (date >= START) & (date <= cal.KNOWN)
    return cal.held(b, spots, np.where(inside, np.arange(len(date)), -1))


def vix_build_up(root=traders.REFERENCE_DIR) -> np.ndarray:
    """Les jours (depuis 1970) où le VIX a plus monté en six séances, clôture du jour comprise, que dans les quatre
    cinquièmes de ses hausses de six séances passées (250 au moins)."""
    v = pd.read_csv(root / "VIX.csv", index_col=0)["close"]
    rise = v - v.shift(6)
    high = rise > rise.expanding(250).quantile(0.8).shift()
    return np.array(v.index[high.to_numpy()], dtype="datetime64[D]").astype(np.int64)


def night_before(b: Bars, kinds: tuple[str, ...] = ("emploi", "ism", "pib"), control: bool = False, vix: bool = False) -> dict:
    """Heure de New York. Achat à 16 h le jour de bourse qui précède une publication, vente cinq minutes avant elle
    (8 h 25, ou 9 h 55 pour l'ISM seul). Bougies de 30 minutes, séance seule : de la clôture à l'ouverture suivante."""
    _, minute = b.local(NY)
    date, closed = b.date(NY), cal.NYSE.astype("datetime64[D]")
    open_day = np.is_busday(date.astype("datetime64[D]"), holidays=closed)
    tomorrow = np.busday_offset(date.astype("datetime64[D]"), 1, roll="backward", holidays=closed).astype(np.int64)   # jour de bourse suivant
    if control:
        eve = ~np.isin(tomorrow, EVERY) & (tomorrow >= START) & (tomorrow <= cal.KNOWN)
    else:
        eve = np.isin(tomorrow, np.concatenate([NIGHTS[k] for k in kinds]))
    if vix:
        eve &= np.isin(date, vix_build_up())
    if b.step == 30:
        return {"buy_close": eve & open_day & b.last, "exit_long_open": b.first}
    end = minute + b.step
    late = np.isin(date, NIGHTS["ism"]) & ~np.isin(date, np.r_[NIGHTS["emploi"], NIGHTS["pib"]])
    # vente à la clôture de la bougie qui ferme à l'heure dite ; la suivante de la journée si elle manque
    return {"buy_close": eve & open_day & (end == 960), "exit_long": open_day & (end >= np.where(late, 595, 505)) & (end < 960)}


BOUGHT = ("EURUSD", "GBPUSD", "AUDUSD", "NZDUSD")   # vendre le dollar : ces paires sont achetées, USD/JPY, USD/CHF et USD/CAD vendues
LOW_RATES = ("USDJPY", "USDCHF")


def bank_day(b: Bars, bank: str = "fed", control: bool = False, low: bool = True) -> dict | None:
    """Position prise à la clôture de la bougie d'avant, rendue à la clôture du jour de décision : dollar vendu le
    jour de la Fed, yen vendu (paire en yen achetée) le jour de la Banque du Japon. `low` : avec le yen et le franc."""
    if bank == "fed" and not low and b.epic in LOW_RATES:
        return None
    listed, buy = (cal.FED, b.epic in BOUGHT) if bank == "fed" else (BOJ, True)
    spots, date = cal.sessions(b)
    inside = (np.isin(date, listed) != control) & (date >= listed[0]) & (date <= cal.KNOWN)
    plan = cal.held(b, spots, np.where(inside, np.arange(len(date)), -1))
    return plan if buy else {"sell_close": plan["buy_close"], "exit_short": plan["exit_long"]}


def bank_eve(b: Bars, hold: int = 1, control: bool = False) -> dict:
    """J est le jour de décision de la banque centrale du marché : achat à la clôture du jour de bourse J-1-hold,
    vente à la clôture de J-1."""
    spots, date = cal.sessions(b)
    listed = EVES[b.epic]
    at = np.searchsorted(date, listed)
    at = at[(at < len(date)) & (date[np.minimum(at, len(date) - 1)] == listed)]   # la décision tombe un jour de bourse du marché
    block = np.full(len(date), -1)
    for k, e in enumerate(at):
        block[max(e - hold, 0):e] = k
    if control:
        block = np.where((block < 0) & (date >= listed[0]) & (date <= cal.KNOWN), np.arange(len(date)), -1)
    return cal.held(b, spots, block)


def gold_weekday(b: Bars, day: int = 3) -> dict:
    """Tenue d'un jour achetée le soir du jour `day` (3 = jeudi) : à 16 h, heure de New York, sur les bougies de
    30 minutes ; de la clôture de la bougie du jour à celle de la suivante sur les bougies journalières."""
    if b.step == 1440:
        return repli.mardi(b, day=day, down=False, stop=None)
    return nuit.window(b, NY, 960, 960, (day,))


def cvr3(b: Bars, at: str = "close") -> dict:
    """CVR3 sur les seules clôtures du VIX : achat quand il clôture 10 % au-dessus de sa moyenne 10 jours, vente
    10 % dessous ; sortie quand il clôture de l'autre côté de sa moyenne de la veille, ou au quatrième jour."""
    v = traders.reference("VIX", b)
    mean = ind.sma(v, 10)
    buy, sell = v >= 1.1 * mean, v <= 0.9 * mean
    late = at == "open"   # décidé à la clôture, exécuté à l'ouverture suivante
    return {f"buy_{at}": ind.shift(buy) if late else buy, f"sell_{at}": ind.shift(sell) if late else sell,
            "exit_long": v < ind.shift(mean), "exit_short": v > ind.shift(mean), "max_bars": 4}


def gotobi(b: Bars, rule: str = "achat", control: bool = False) -> dict | None:
    """Heure de Tokyo. « achat » : de 3 h à 9 h 55, du mardi au vendredi. « vente » : de 9 h 55 à midi si le cours de
    9 h dépasse celui de 3 h. « script » : vente de 9 h 55 à 10 h 20, stop à 0,15 %. En bougies de 30 minutes, 9 h 55
    devient 10 h et le script, qui tient 25 minutes, n'est pas joué."""
    if rule == "script" and b.step > 5:
        return None
    week, clock = b.local(TOKYO)
    date = b.date(TOKYO)
    fix = 595 if b.step <= 5 else 600
    listed = np.isin(date, GOTOBI)
    if control:   # les autres jours ouvrés japonais de la période couverte
        listed = ~listed & np.is_busday(date.astype("datetime64[D]"), holidays=JAPAN_CLOSED) & (date >= GOTOBI[0]) & (date <= GOTOBI[-1])
    opens = lambda minute, within=0: nuit.opens_at(b, TOKYO, minute, within)
    if rule == "achat":
        return {"buy_open": opens(180) & listed & (week > 0), "exit_long_open": opens(fix, 60)}
    if rule == "script":
        return {"sell_open": opens(fix) & listed, "exit_short_open": opens(620, 60), "stop_dist": 0.0015 * b.o}
    keep = lambda hit, x: pd.Series(np.where(hit, x, np.nan)).ffill().to_numpy()   # la dernière valeur relevée à cette heure
    three, nine = clock == 180, clock == 540
    won = (keep(nine, b.o) > keep(three, b.o)) & (keep(three, date) == date) & (keep(nine, date) == date)
    return {"sell_open": opens(fix) & listed & (week > 0) & won, "exit_short_open": opens(720, 60)}


VIX_CLOSES = ("Nous n'avons du VIX que ses clôtures, tenues pour connues à 16 h à New York alors qu'elles tombent à 16 h 15 : un "
              "achat « à la clôture » sur une bougie de séance (jusqu'à fin 2018, et sur les bougies refaites) les lit un quart "
              "d'heure trop tôt, comme la source.")

TECHNIQUES = [
    Technique(
        key="retour_fin_mois", name="Retournement de fin de mois (« Dash for cash »)", sources=DAILY, home=US,
        markets=cal.INDICES, build=month_reversal,
        who="Erkko Etula, Kalle Rinne, Matti Suominen et Lauri Vaittinen (« Dash for Cash », Review of Financial Studies, 2020)",
        url="https://acris.aalto.fi/ws/portalfiles/portal/40965155/hhz054.pdf",
        claim="Indice américain CRSP, juillet 1995 à décembre 2013, sans frais ; T est le dernier jour de bourse du mois. Par "
              "jour en moyenne : -0,03 % de T-8 à T-4, +0,12 % de T-3 à T-1, +0,12 % de T+1 à T+3. Le rendement de T-3 à T-1 "
              "se retourne contre celui de T-8 à T-4 : coefficient -0,35 (t de -2,5), régression faite sur janvier 1999 à "
              "décembre 2013. Moyenne de 22 autres pays développés : -0,03 % puis +0,10 % par jour. L'article ne chiffre "
              "aucune stratégie.",
        rule="chaque indice sur ses propres jours de bourse ; T est le dernier jour de bourse du mois. Signal : le rendement des "
             "cinq séances T-8 à T-4 (clôture de T-4 contre clôture de T-9). S'il est négatif, achat à la clôture de T-4 ; "
             "s'il est positif, vente à découvert ; sortie à la clôture de T-1. Sans stop. Ce qui s'écarte : l'article n'écrit "
             "pas de règle, il publie des moyennes et une régression ; les jours sont les siens (sa note 13 : « la fin du jour "
             "T-4 est le meilleur moment pour investir »), jouer le signe du signal est notre traduction de sa régression. "
             "Autres lignes : les achats seuls ; un contrôle sans condition (achat à T-4 chaque mois) ; et l'ancre déplacée "
             "avec le délai de règlement, qui est notre lecture du mécanisme et pas une règle de l'article (pour avoir l'argent "
             "à la fin du mois il faut vendre au plus tard à T-4 quand le règlement prend 3 jours, à T-3 à 2 jours, à T-2 à "
             "1 jour ; États-Unis : 3 jours jusqu'au 4 septembre 2017, 2 jours jusqu'au 27 mai 2024, 1 jour depuis ; Europe : "
             "2 jours depuis octobre 2014 ; le signal reste les cinq séances qui finissent à l'ancre, la sortie la clôture de "
             "T-1). Les indices européens sont une extension : l'article les couvre, sa mesure principale est américaine. "
             + cal.CLOSES,
        checked="seconde relecture, le 16 décembre 2026 : T et les deux fenêtres, les moyennes par jour du tableau 1 (États-Unis et "
                "22 autres pays), la régression du tableau 5 (-0,352, t de -2,51, sur 1999-2013 et non sur toute la période), "
                "la note 13, la vente au plus tard à T-4 pour avoir l'argent le jour T, le déplacement du retournement vers la "
                "fin du mois quand l'Europe est passée à 2 jours le 6 octobre 2014 ; aucune règle de trading ni résultat de "
                "stratégie dans l'article, lu cette fois jusqu'au bout. Règlement américain : 2 jours en septembre "
                "2017 d'après l'article, 1 jour le 28 mai 2024 d'après investor.gov ; le jour exact de 2017 (le 5) n'a pas été "
                "relu. Sur nos cours, l'ancre tombe au T-4 du calendrier de chaque bourse, sauf quatre mois de décembre où "
                "le courtier n'a pas de bougie un jour de bourse (ancre un jour plus tôt : décembre 2019 sur trois indices "
                "américains, décembre 2019, 2020 et 2021 sur l'EU50).",
        variants={"sens du signal : achat après une baisse, vente après une hausse": {},
                  "achats seuls, après une baisse": {"rule": "long"},
                  "contrôle : achat à T-4 chaque mois, sans condition": {"rule": "always"},
                  "ancre déplacée avec le délai de règlement (notre lecture)": {"shifted": True}}),
    Technique(
        key="jour_annonce", name="Jours d'annonce macro américaine (emploi, ISM, PIB, inflation)", sources=DAILY,
        home=("US500",), markets=US, build=announcement_day,
        who="Hengjie Ai, Ravi Bansal et Hongye Guo (« Macroeconomic Announcement Premium », NBER 31923, 2023) ; Pavel Savor "
            "et Mungo Wilson (Journal of Financial and Quantitative Analysis, 2013)",
        url="https://www.nber.org/system/files/working_papers/w31923/w31923.pdf",
        claim="Marché américain, 1961-2023, sans frais, rendement du jour au-delà du taux sans risque : +0,107 % les jours "
              "d'annonce (t de 5,4 ; 44 jours par an) contre +0,009 % les autres jours ; +0,176 % les jours de Fed, +0,087 % "
              "les jours d'annonce hors Fed (t de 3,7 ; 34 par an) ; +0,163 % par annonce de janvier 2020 à août 2023. Une "
              "moyenne par type de jour, pas une stratégie avec frais.",
        rule="achat à la clôture du jour de bourse qui précède un jour d'annonce, vente à la clôture du jour d'annonce ; deux "
             "jours d'annonce de suite font deux trades ; sans stop. Jours d'annonce de l'étude : rapport sur l'emploi, indice "
             "ISM manufacturier, première et dernière estimations du PIB, et le premier publié, chaque mois, de l'indice des "
             "prix à la consommation ou à la production ; plus la Fed, ajoutée dans la deuxième ligne (la veille de Fed du "
             "catalogue est ce même achat). Dates écrites en dur, de janvier 2015 à décembre 2026 : archives des communiqués "
             "du BLS (emploi, prix) et du BEA (PIB, recoupé avec les dates relevées par la Fed de Saint-Louis). Ce qui "
             "s'écarte : l'ISM ne publie que son calendrier de l'année à venir, ses dates sont refaites par sa règle (premier "
             "jour ouvré du mois, sauf fermeture de la bourse de New York) et janvier, qu'il décale après le nouvel an, n'est "
             "pas joué ; après les fermetures de l'administration, l'estimation « initiale » du PIB (février 2019, décembre "
             "2025) compte pour une première et l'estimation « mise à jour » de janvier 2026 pour une dernière ; une annonce "
             "tombée un jour où la bourse est fermée (vendredi saint) n'est pas jouée ; l'étude mesure un rendement au-delà du "
             "taux sans risque, ici le rendement brut ; elle ne dit pas ses heures, clôture à clôture est la lecture de Savor "
             "et Wilson. Il sort une quarantaine de jours d'annonce hors Fed par an, plus que les 34 de l'étude, dont la "
             "moyenne remonte à 1961. Contrôle : le même achat d'un jour, les jours sans aucune de ces annonces ni réunion "
             "de la Fed (les ISM de janvier, non datés, y tombent ; les jours de deuxième estimation du PIB ne sont ni "
             "annonce ni contrôle). US100, US30 et RTY sont des extensions. " + cal.CLOSES,
        checked="seconde relecture, le 16 décembre 2026 : la note du tableau 1 (Fed, emploi, première et dernière estimations du "
                "PIB, ISM manufacturier, le premier publié du CPI ou du PPI), 44 jours par an, +0,107 % (t de 5,4) contre "
                "+0,009 %, Fed +0,176 %, hors Fed +0,087 % (34 par an), +0,163 % de 2020 à août 2023 ; l'étude ne donne ni "
                "détail par type d'annonce ni heures du rendement. Calendriers : emploi, prix à la consommation, prix à la "
                "production et PIB comparés date par date aux dates de publication de la Fed de Saint-Louis "
                "(alfred.stlouisfed.org) : toutes nos dates y sont, sauf deux de décembre 2026 prises aux calendriers du BLS "
                "et du BEA ; PIB de 2026 relu sur bea.gov ; règle de l'ISM relue sur ismworld.org (premier jour ouvré du "
                "mois à 10 h, janvier décalé par le nouvel an). Sur nos cours : 139 emplois (143 moins quatre vendredis "
                "saints), 132 ISM, 94 PIB, 143 inflations, 499 jours une fois retirés ceux qui portent deux annonces.",
        variants={"emploi, ISM, PIB et inflation (hors Fed)": {},
                  "avec la Fed : les cinq annonces de l'étude": {"kinds": ("emploi", "ism", "pib", "inflation", "fed")},
                  "emploi seul": {"kinds": ("emploi",)},
                  "ISM seul": {"kinds": ("ism",)},
                  "PIB seul (première et dernière estimations)": {"kinds": ("pib",)},
                  "inflation seule (le premier publié des deux indices de prix)": {"kinds": ("inflation",)},
                  "contrôle : les jours sans annonce": {"control": True}}),
    Technique(
        key="dollar_fed", name="Dollar vendu le jour de la Fed", sources=DAILY,
        home=(*BOUGHT, "USDCAD", *LOW_RATES), markets=(*BOUGHT, "USDCAD", *LOW_RATES), build=bank_day,
        who="Philippe Mueller, Alireza Tahbaz-Salehi et Andrea Vedolin (« Exchange Rates and Monetary Policy Uncertainty », "
            "Journal of Finance, 2017)",
        url="https://www.fmg.ac.uk/sites/default/files/publications/dp-54.pdf",
        claim="Neuf devises du G10 contre dollar, 1994-2010, 136 annonces programmées de la Fed : vendre le dollar contre le "
              "panier de 16 h la veille à 16 h le jour de l'annonce (New York) rapporte +0,124 % (t de 2,4) contre +0,003 % les "
              "autres jours ; +0,168 % pour les devises à taux élevé, +0,057 % (t de 1,1) pour celles à taux bas ; écarts "
              "achat-vente déduits : +0,078 % (t de 1,6). Les trois quarts viennent avant l'annonce. Net pour les dollars "
              "australien, canadien, néo-zélandais et la livre ; rien pour le yen, le franc suisse et la couronne norvégienne.",
        rule="jours d'annonce programmée de la Fed (liste de calendrier.py). Entrée à la clôture de la bougie qui précède le "
             "jour d'annonce, sortie à la clôture du jour d'annonce, sans stop, un trade par paire : EUR/USD, GBP/USD, AUD/USD "
             "et NZD/USD achetés, USD/CAD, USD/JPY et USD/CHF vendus (AUD, NZD, CAD et CHF sont des marchés hors univers). Ce "
             "qui s'écarte : il nous manque deux des neuf devises du panier (couronnes norvégienne et suédoise) ; l'étude va "
             "de 16 h à 16 h à New York, nos bougies refaites sur la séance de 17 h à 17 h, les bougies journalières du "
             "courtier de minuit à minuit UTC depuis 2020 (l'annonce de 14 h tombe dans la bougie dans les deux cas). Deuxième "
             "ligne : sans le yen ni le franc suisse, que l'étude trouve sans effet (elle trie chaque mois par niveau de "
             "taux ; nous retirons les deux devises qu'elle classe le plus souvent à taux bas, un tri fait sur ses propres "
             "résultats). Contrôle : les mêmes positions tous les autres jours.",
        checked="seconde relecture, le 16 décembre 2026 : neuf devises, 1994-2010, 136 annonces programmées, de 16 h à 16 h à "
                "New York, dollar vendu ; tableau 2 (+0,124 %, t de 2,4, contre +0,003 % ; taux élevés +0,168 %, taux bas "
                "+0,057 %), tableau 8 après écarts achat-vente (+0,078 %, t de 1,6), détail par devise (t au-dessus de 2 pour "
                "les dollars australien, canadien, néo-zélandais et la livre ; rien pour le yen, le franc suisse et la "
                "couronne norvégienne), environ 75 % du gain avant 14 h 15 ; rien après 2010. Sur nos cours : la bougie du "
                "jour d'annonce contient bien l'annonce (EUR/USD +2,5 % le 18 mars 2015), 95 jours de Fed en douze ans.",
        variants={"panier entier : sept devises contre le dollar": {},
                  "sans le yen ni le franc suisse": {"low": False},
                  "contrôle : tous les autres jours": {"control": True}}),
    Technique(
        key="yen_boj", name="Yen vendu le jour de la Banque du Japon", sources=DAILY, home=("USDJPY",),
        markets=("USDJPY", "EURJPY", "GBPJPY"), build=bank_day,
        who="Philippe Mueller, Alireza Tahbaz-Salehi et Andrea Vedolin (« Exchange Rates and Monetary Policy Uncertainty », "
            "Journal of Finance, 2017)",
        url="https://www.fmg.ac.uk/sites/default/files/publications/dp-54.pdf",
        claim="Jours de décision de la Banque du Japon, février 1998 à décembre 2010 (une quinzaine par an) : vendre le yen "
              "contre les autres devises du G10, de 16 h la veille à 16 h (New York), rapporte +0,182 % contre +0,008 % les "
              "autres jours (écart : t de 2,8). Aucun effet pour les autres banques centrales testées.",
        rule="jours de décision programmée de la Banque du Japon, 2015-2026 (dernier jour de chaque réunion, liste de "
             "boj.or.jp ; sans les réunions non programmées des 16 mars et 22 mai 2020). USD/JPY acheté à la clôture de la "
             "bougie qui précède, vendu à la clôture du jour de décision ; EUR/JPY et GBP/JPY de même (hors univers). Sans "
             "stop. Ce qui s'écarte : l'étude vend le yen contre neuf devises, nous contre trois ; elle va de 16 h à 16 h à "
             "New York, comme nos bougies refaites sur la séance à une heure près ; sur les bougies journalières du courtier "
             "(minuit à minuit UTC depuis 2020) l'entrée se fait à 9 h à Tokyo, trois heures environ avant la décision, au "
             "lieu de six ou sept. Huit décisions par an (quatorze en 2015), contre une quinzaine dans l'étude. Contrôle : "
             "le même achat tous les autres jours.",
        checked="seconde relecture, le 16 décembre 2026 : tableau 5 (toutes les devises achetées contre le yen, depuis février "
                "1998, une quinzaine de décisions par an, +0,182 % contre +0,008 %, écart de 17,4 points de base, t de 2,8) ; "
                "aucun effet pour l'Australie, l'Angleterre, la Nouvelle-Zélande et la Suisse. Calendrier : les 101 dates "
                "comparées une à une aux pages de boj.or.jp (réunions passées et 2026). Sur nos cours : la bougie du jour "
                "contient la décision (USD/JPY +1,9 % le 29 janvier 2016, -3,7 % le 20 décembre 2022) ; les trois plus "
                "fortes baisses (28 avril et 29 juillet 2016, 20 décembre 2022) pèsent plus de la moitié de la perte "
                "moyenne d'avant 2023, négative sept années sur huit.",
        variants={"jour de décision de la Banque du Japon": {"bank": "boj"},
                  "contrôle : tous les autres jours": {"bank": "boj", "control": True}}),
    Technique(
        key="or_vendredi", name="Or du jeudi soir au vendredi soir", sources=("jour", "demi-heure"),
        home=("GOLD",), markets=("GOLD",), build=gold_weekday,
        who="rapport In Gold We Trust 2024 (Incrementum) ; lettre Beyond Passive (Substack, « The Friday gold trade »)",
        url="https://ingoldwetrust.report/nuggets/calendar-anomalies-and-the-gold-market/?lang=en",
        claim="In Gold We Trust, fonds GLD, novembre 2004 à décembre 2023, sans frais ni test : +0,11 % en moyenne le vendredi, "
              "le meilleur jour ; -0,01 % le lundi, seul jour négatif. Beyond Passive "
              "(beyondpassive.substack.com/p/the-friday-gold-trade-a-conditional), GLD depuis décembre 2007 : acheté chaque "
              "jeudi à la clôture, +0,10 % par trade, facteur de profit 1,29, Sharpe 0,57, pire baisse -18 % ; avec un filtre "
              "VIX / VIX3M entre 0,91 et 1,00 le jeudi, +0,267 % par trade (filtre choisi sur ces mêmes données).",
        rule="achat seul, sans stop. Bougies de 30 minutes : achat le jeudi à 16 h, vente le vendredi à 16 h, heure de New York, "
             "la clôture du fonds de la source (si la bougie de 16 h manque le vendredi, la première des trois heures "
             "suivantes, sinon le jour coté suivant). Bougies journalières : achat à la clôture de la bougie du jeudi, vente à "
             "la clôture de la suivante (clôture de séance jusqu'à fin 2017 ; ensuite minuit UTC, soit 19 h ou 20 h à New York "
             "le jeudi, puis la dernière cotation du vendredi, 17 h) ; si le vendredi n'est pas coté, la vente se fait à la "
             "clôture du lundi. Contrôles : la même tenue d'un jour achetée chacun des quatre autres soirs (celle du vendredi "
             "passe le week-end). Ce qui s'écarte : notre or est un CFD, pas le fonds GLD ; la source ne dit pas clairement sa "
             "sortie (elle parle de trades d'un jour, et ailleurs d'une revente le lundi matin), la clôture du vendredi est "
             "notre lecture ; le filtre VIX / VIX3M n'est pas codé, nous n'avons pas le VIX à trois mois.",
        checked="seconde relecture, le 16 décembre 2026 : In Gold We Trust (GLD de novembre 2004 à fin 2023, vendredi +0,11 %, "
                "lundi -0,01 %, les autres jours sans chiffre dans le texte, mode de calcul non dit) ; Beyond Passive (GLD "
                "depuis décembre 2007, achat le jeudi à la clôture, +0,099 % par vendredi, facteur de profit 1,29, Sharpe "
                "0,57, pire baisse -18 %, +0,267 % avec le filtre ; la sortie n'est pas écrite, l'auteur parle de trades d'un "
                "jour ; aucun autre jour testé, ni nombre de trades). Sur nos cours de 30 minutes : 140 trades sur 146 "
                "tiennent 24 heures ; six vendredis fériés à New York, la bougie de 16 h manque et la vente se fait à la "
                "reprise du dimanche soir.",
        variants={"jeudi soir au vendredi soir": {},
                  "contrôle : lundi soir au mardi soir": {"day": 0},
                  "contrôle : mardi soir au mercredi soir": {"day": 1},
                  "contrôle : mercredi soir au jeudi soir": {"day": 2},
                  "contrôle : vendredi soir au lundi soir": {"day": 4}}),
    Technique(
        key="cvr3", name="CVR3 de Connors, sur les clôtures du VIX : acheter quand il clôture 10 % au-dessus de sa "
                                        "moyenne 10 jours", sources=DAILY, home=("US500",), markets=("US500", "US100"), build=cvr3,
        who="Larry Connors (TradingMarkets, « Connors VIX Reversals », 24 septembre 2002)",
        url="https://tradingmarkets.com/?p=661251",
        claim="Contrats S&P 500, 1993-2002 : « mieux que 68 % » de retournements de deux à trois jours bien prédits, un signal "
              "toutes les deux semaines et demie environ. Ni gain moyen, ni frais, ni période de contrôle.",
        rule="règle de la source : achat à la clôture le jour où le plus bas du VIX est au-dessus de sa moyenne 10 jours et où "
             "sa clôture la dépasse d'au moins 10 % ; sortie à la clôture le jour où le VIX passe en séance sous sa moyenne "
             "10 jours de la veille, « ou en deux à quatre jours » ; miroir à la vente (plus haut du VIX sous sa moyenne, "
             "clôture au moins 10 % dessous). Ce qui s'écarte, et c'est beaucoup : faute du plus haut et du plus bas du VIX, la "
             "première condition est abandonnée (seule compte la clôture à 10 % de la moyenne) et la sortie attend que le VIX "
             "clôture, et non passe en séance, de l'autre côté de sa moyenne de la veille ; au plus tard à la clôture du "
             "quatrième jour. C'est une version approchée, plus large à l'entrée et parfois plus lente à la sortie. Moyenne "
             "simple (la source ne précise pas), prise sur nos bougies : un jour coté sans clôture du VIX répète celle de la "
             "veille. " + VIX_CLOSES + " La deuxième ligne entre donc à l'ouverture suivante. Non codées : la variante de "
             "StockCharts (clôture du VIX sous son ouverture, il faudrait l'ouverture du VIX) ; le RSI(7) filtré par un VIX "
             "au-dessus de 20 est déjà au catalogue (replis, deuxième tour). US100 est une extension.",
        checked="seconde relecture, le 16 décembre 2026 : les règles d'achat, de vente et de sortie de l'article (plus bas ou plus "
                "haut du VIX contre sa moyenne 10 jours, clôture à 10 % de cette moyenne, entrée à la clôture, sortie quand "
                "le VIX passe en séance de l'autre côté de la moyenne de la veille ou en deux à quatre jours), « plus de "
                "68 % » sur neuf ans, un signal toutes les deux semaines et demie, type de moyenne non précisé. Notre fichier "
                "du VIX n'a que des clôtures : ce qui est mesuré ici n'est pas la règle de Connors mais une version plus "
                "large (30 signaux par an au lieu de 21). La fiche de StockCharts n'a pas été relue.",
        variants={"achats et ventes, à la clôture": {},
                  "achats et ventes, à l'ouverture suivante": {"at": "open"}}),
    Technique(
        key="nuit_annonce", name="Nuit avant l'emploi, l'ISM et le PIB", sources=("demi-heure", "minute"), step=5,
        home=("US500",), markets=("US500", "US100"), build=night_before,
        who="Grace Xing Hu, Jun Pan, Jiang Wang et Haoxiang Zhu (« Premium for heightened uncertainty », Journal of Financial "
            "Economics, 2022) ; chiffres repris par Ai, Bansal et Guo (NBER 31923)",
        url="https://www.mit.edu/~zhuh/HuPanWangZhu_preannouncement.pdf",
        claim="Contrats S&P 500, septembre 1994 à mai 2018, sans frais, de 16 h la veille à 5 minutes avant la publication : "
              "emploi +0,101 % (t de 3,6 ; 243 publications), ISM +0,091 % (t de 2,1 ; 276), PIB +0,075 % (t de 2,1 ; 233), Fed "
              "+0,271 % ; +0,007 % les nuits sans annonce ; rien avant les indices de prix. Hors Fed : +0,070 % sur 2012-2018 "
              "(t de 2,3). Quand le VIX a le plus monté sur les six jours d'avant (le cinquième le plus haut) : +0,170 % "
              "contre +0,071 % hors Fed. Ai, Bansal et Guo, 1997-2022 : emploi +0,085 %, ISM +0,144 %, PIB +0,084 %.",
        rule="indices américains, heure de New York, achat seul, sans stop. Cours à la minute (bougies de 5 minutes) : achat à "
             "16 h le jour de bourse qui précède la publication, vente à 8 h 25 pour l'emploi et le PIB (publiés à 8 h 30), à "
             "9 h 55 pour l'ISM manufacturier (10 h) ; si la bougie de vente manque, à la clôture de la suivante. Bougies de "
             "30 minutes, qui ne couvrent que la séance : achat à la clôture de la séance, vente à l'ouverture de la suivante "
             "(9 h 30) ; c'est encore avant le chiffre pour l'ISM, mais une heure après pour l'emploi et le PIB : ces lignes-là "
             "contiennent la réaction au chiffre, que l'étude évite. Dates : celles de la technique des jours d'annonce "
             "(bls.gov, bea.gov ; règle de l'ISM, sans janvier) ; pour le PIB, les trois estimations de chaque trimestre "
             "(l'étude compte 233 publications en 24 ans, sans dire lesquelles). Une publication un jour où la bourse est "
             "fermée (l'emploi du vendredi saint 2026) n'est pas jouée. Variante de l'étude : seulement si le VIX a monté "
             "plus que d'habitude sur les six séances jusqu'à la veille (clôture de la veille moins celle de six séances plus "
             "tôt, au-dessus des quatre cinquièmes de ses valeurs passées depuis 2014 ; l'étude prend le cinquième le plus "
             "haut de son échantillon entier, ce qui lit l'avenir ; le VIX clôture un quart d'heure après notre achat). "
             "Contrôle : mêmes heures, les nuits qui ne précèdent aucune annonce (emploi, ISM, PIB, prix, Fed ; les ISM de "
             "janvier, non datés, y tombent). US100 est une extension.",
        checked="seconde relecture, le 16 décembre 2026 : fenêtre (16 h la veille à 5 minutes avant la publication), contrats "
                "S&P 500 de septembre 1994 à mai 2018, tableau 1 (Fed, emploi, ISM manufacturier, PIB, prix), sous-périodes "
                "hors Fed, tableau 6 (VIX de la veille moins celui de six séances plus tôt, cinquième le plus haut de "
                "l'échantillon : +0,170 % contre +0,071 % hors Fed) ; l'étude ne dit pas quelles estimations du PIB elle "
                "compte ; chiffres d'Ai, Bansal et Guo relus dans leur tableau 2. Sur nos bougies de 30 minutes : achats à "
                "la clôture de la veille, ventes à 9 h 30, 34 nuits par an ; ce n'est pas la fenêtre de l'étude pour "
                "l'emploi et le PIB. La règle à la minute n'a tourné que sur des bougies fabriquées.",
        variants={"emploi, ISM et PIB": {},
                  "emploi seul": {"kinds": ("emploi",)},
                  "ISM seul": {"kinds": ("ism",)},
                  "PIB seul": {"kinds": ("pib",)},
                  "emploi, ISM et PIB après une montée du VIX sur six jours": {"vix": True},
                  "contrôle : les nuits sans annonce": {"control": True}}),
    Technique(
        key="veille_bce", name="Veille de BCE sur les indices européens", sources=DAILY, home=("DE40", "EU50"),
        markets=tuple(EVES), build=bank_eve,
        who="Quantpedia (« Uncovering the Pre-ECB Drift and Its Trading Strategy Applications », et sa note sur les banques "
            "d'Angleterre, du Japon et de Suisse)",
        url="https://quantpedia.com/uncovering-the-pre-ecb-drift-and-its-trading-strategy-applications/",
        claim="DAX depuis septembre 1998, STOXX 50 depuis 2007 : rendement « positif » la veille de la décision de la BCE (de la "
              "clôture de J-2 à celle de J-1), réaction négative de l'ouverture à la clôture le jour J. Seconde note (fonds "
              "EWU, EWJ, EWL, 2010-2025) : hausse sur J-2 et J-1. Tous les chiffres sont dans des images ; aucun frais.",
        rule="J est le jour de décision de la BCE (jours de conférence de presse, 2015-2026, liste de ecb.europa.eu ; sans les "
             "décisions hors calendrier). DE40, EU50 et FR40 : achat à la clôture de J-2, vente à la clôture de J-1, en jours "
             "de bourse du marché ; une décision un jour où sa bourse est fermée n'est pas jouée. Sans stop. Deuxième ligne "
             "(seconde note) : achat à la clôture de J-3. Contrôle : le même achat d'un jour, tous les autres jours. Même "
             "règle sur le Japon 225 avec les décisions programmées de la Banque du Japon (boj.or.jp) et sur la Suisse 20 avec "
             "les examens trimestriels de la Banque nationale suisse (snb.ch) : marchés hors univers, dont les jours fériés ne "
             "sont pas retirés, là où la source joue des fonds cotés à New York. Non joué : le Royaume-Uni, faute d'une liste "
             "officielle des décisions de la Banque d'Angleterre relue pour toute la période (son site ne laisse lire que "
             "2026 et mars à décembre 2015). Le FR40 est une extension. " + cal.CLOSES,
        checked="seconde relecture, le 16 décembre 2026 : la règle est écrite en toutes lettres (achat à la clôture de J-2, "
                "vente à celle de J-1, J jour de la conférence de presse ; DAX depuis septembre 1998, STOXX 50 depuis 2007), "
                "la tenue de deux jours aussi ; aucun chiffre lisible, tout est en images, et la seconde note ne dit pas ses "
                "heures. Calendriers comparés date par date aux pages officielles : les 96 décisions de la BCE (communiqués "
                "« Monetary policy decisions » de chaque année, ecb.europa.eu), les 101 de la Banque du Japon (boj.or.jp), "
                "les 48 examens de la Banque nationale suisse (snb.ch).",
        variants={"veille : de la clôture de J-2 à celle de J-1": {},
                  "deux jours : de la clôture de J-3 à celle de J-1": {"hold": 2},
                  "contrôle : tous les autres jours": {"control": True}}),
    Technique(
        key="gotobi", name="Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5",
        sources=("demi-heure", "minute"), step=5, home=("USDJPY",), markets=("USDJPY",), build=gotobi,
        who="Bessho, Sugimoto et Suzuki (prépublication arXiv 2301.13204, 2023) ; script TradingView « Gotobi » d'un auteur anonyme",
        url="https://arxiv.org/pdf/2301.13204.pdf",
        claim="Bessho et al., carnet d'ordres EBS 2018-2020, écart déduit, du mardi au vendredi : achat de 3 h à 9 h 55 (Tokyo) "
              "les jours gotobi, 185 trades, facteur de profit 1,46, 60 % de gagnants (les autres jours : 0,51 et 41 %) ; vente "
              "de 9 h 55 à midi quand l'achat gagnait à 9 h : 113 trades, facteur de profit 2,09, 57 % de gagnants. Script "
              "(tradingview.com/script/EZfE8HHe/), test MetaTrader de septembre 2016 à août 2026 : vente à 9 h 55, sortie à "
              "10 h 20, stop à 0,15 %, 704 trades, facteur de profit 1,81, 58,7 % de gagnants ; perdant les autres jours.",
        rule="jours gotobi : les 5, 10, 15, 20, 25 et 30 du mois ; celui qui tombe un week-end ou un jour férié japonais est "
             "remplacé par le jour ouvré japonais d'avant (jours fériés 2024-2026 du Cabinet Office ; les banques ferment "
             "aussi du 31 décembre au 3 janvier). Heures de Tokyo (UTC+9, sans heure d'été), sans filtre. Ligne principale, "
             "l'étude : achat à 3 h, vente à 9 h 55, du mardi au vendredi (le lundi à 3 h le marché est fermé). Deuxième : "
             "vente à 9 h 55, rachat à midi, seulement si le cours de 9 h dépasse celui de 3 h, du mardi au vendredi. "
             "Troisième, le script : vente à 9 h 55, rachat à 10 h 20, stop à 0,15 % du prix d'entrée, lundi compris. "
             "Contrôle : l'achat de 3 h à 9 h 55 les autres jours ouvrés japonais. Ce qui s'écarte : cours à la minute en "
             "bougies de 5 minutes ; sur les bougies de 30 minutes, 9 h 55 devient 10 h, cinq minutes après le fixing (l'achat "
             "y rend un peu de son gain, la vente part en retard) et la ligne du script, qui ne tient que 25 minutes, n'est pas "
             "jouée ; le script ajoute le dernier jour de février, pas nous ; la variante de l'étude filtrée par un croisement "
             "de moyennes n'est pas reprise. L'achat passe l'heure du financement de nuit (17 h à New York). Le 25 décembre "
             "est un jour ouvré au Japon mais le courtier ne cote pas à l'heure du fixing : l'achat de ce jour-là n'est "
             "vendu que le lendemain à la même heure (deux trades en trois ans).",
        checked="seconde relecture, le 16 décembre 2026 : les jours (5, 10, 15, 20, 25, 30, le jour ouvré d'avant s'il est "
                "férié), l'achat de 3 h à 9 h 55 du mardi au vendredi, la vente de 9 h 55 à midi si l'achat gagnait à 9 h, "
                "données EBS 2018-2020, écart déduit ; chiffres des figures 4, 5 et 7 (185 trades, 1,46, 60 % ; autres "
                "jours 0,51 et 41 % ; 113 trades, 2,09, 57 %) ; avec le croisement de moyennes, non codé : 65 trades, 2,62. "
                "Page du script : vente à 9 h 55, sortie à 10 h 20, stop à 0,15 %, 704 trades, 1,81, 58,7 %, perte les autres "
                "jours. Ni l'étude ni le script ne donnent de gain moyen par trade. Jours fermés japonais comparés un à un "
                "au fichier du Cabinet Office (2024-2026) et à la page de la Banque du Japon (2026, 31 décembre au "
                "3 janvier). Sur nos bougies de 30 minutes : 180 achats sur 182 tiennent 7 heures.",
        variants={"achat de 3 h à 9 h 55": {},
                  "vente de 9 h 55 à midi si l'achat gagnait à 9 h": {"rule": "vente"},
                  "script : vente de 9 h 55 à 10 h 20, stop à 0,15 %": {"rule": "script"},
                  "contrôle : achat de 3 h à 9 h 55 les autres jours": {"control": True}}),
]

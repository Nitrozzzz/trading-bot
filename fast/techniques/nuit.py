"""La nuit : ce qu'un marché fait quand sa bourse est fermée. Dérive de nuit des indices américains, achats de la zone
de bruit gardés jusqu'à l'ouverture suivante, indice européen acheté en fin de séance, or et bitcoin tenus la nuit,
rebond des perdants de la nuit, écart du week-end et plage asiatique des devises pris à contre-pied.

Les heures sont des minutes de la journée dans le fuseau dit (90 = 1 h 30) ; le fuseau gère l'heure d'été."""

from __future__ import annotations

from functools import reduce

import numpy as np
import pandas as pd

from .. import rules, universe
from ..traders import Bars, Technique, book_of, day_bars
from . import indicators as ind

NY, LONDON, FRANKFURT = "America/New_York", "Europe/London", "Europe/Berlin"
SHARES = ("TSLA", "NVDA", "AMD", "PLTR", "COIN", "MSTR", "SMCI", "SHOP")
BASKETS = (("US100", "US500", "US30", "RTY"), ("DE40", "FR40", "UK100", "EU50"), SHARES)   # chaque panier ouvre et ferme à la même heure
# Jours ouvrés où la bourse de New York est fermée. Calendrier 2024-2026 de NYSE Group (communiqué du 10 novembre 2023,
# https://ir.theice.com/press/news-details/2023/NYSE-Group-Announces-2024-2025-and-2026-Holiday-and-Early-Closings-Calendar/default.aspx),
# plus le 9 janvier 2025, jour de deuil national pour le président Carter (communiqué du 30 décembre 2024).
# shortcut: le calendrier s'arrête fin 2026, à prolonger quand les cours de 30 minutes iront plus loin.
NYSE_CLOSED = np.array(
    ["2024-01-01", "2024-01-15", "2024-02-19", "2024-03-29", "2024-05-27", "2024-06-19", "2024-07-04", "2024-09-02", "2024-11-28", "2024-12-25",
     "2025-01-01", "2025-01-09", "2025-01-20", "2025-02-17", "2025-04-18", "2025-05-26", "2025-06-19", "2025-07-04", "2025-09-01", "2025-11-27",
     "2025-12-25",
     "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25"],
    dtype="datetime64[D]")


def opens_at(b: Bars, zone: str, minute: int, within: int = 0) -> np.ndarray:
    """Vrai sur la bougie qui ouvre à `minute` (heure du fuseau) ; avec `within`, sur la première de chaque jour qui
    ouvre à cette heure ou dans les `within` minutes qui suivent."""
    week, clock = b.local(zone)
    hit = (clock >= minute) & (clock <= minute + within)
    same_day = np.r_[False, (week[1:] == week[:-1]) & (np.diff(b.tmin) < 1440)]
    return hit & ~(same_day & np.r_[False, hit[:-1]])


def window(b: Bars, zone: str = NY, buy: int = 0, sell: int = 0, days: tuple = (), side: int = 1) -> dict:
    """Une position prise à l'ouverture de la bougie de `buy` et rendue à l'ouverture de celle de `sell`. `days` :
    jours d'entrée permis (0 = lundi), tous si vide. Pas d'entrée si la bougie de `buy` manque. Si celle de `sell`
    manque (cours troués, fermeture avancée), la première des trois heures suivantes, sinon le lendemain."""
    enter = opens_at(b, zone, buy)
    if days:
        enter = enter & np.isin(b.local(zone)[0], days)
    leave = opens_at(b, zone, sell, within=180)
    return {"buy_open": enter, "exit_long_open": leave} if side > 0 else {"sell_open": enter, "exit_short_open": leave}


def move(b: Bars, zone: str, start: int, end: int) -> np.ndarray:
    """Rendement de l'ouverture de la bougie de `start` à la clôture de celle de `end`, le même jour. Connu à cette
    clôture et gardé trois jours au plus (le temps d'un week-end) ; NaN sinon."""
    _, clock = b.local(zone)
    keep = lambda hit, x: pd.Series(np.where(hit, x, np.nan)).ffill().to_numpy()
    first, since = keep(clock == start, b.o), keep(clock == start, b.tmin)
    done = (clock == end) & (b.tmin - since < 1440)
    value, when = keep(done, b.c / first - 1), keep(done, b.tend)
    return np.where(b.tmin - when < 3 * 1440, value, np.nan)


def derive(b: Bars, buy: int = 90, sell: int = 210, after: str = "") -> dict:
    """Bougies de 15 minutes, heure de New York. `after` : seulement après une fin de séance en baisse (« fin » :
    15 h 15 à 16 h 15) ou une séance qui clôture sous son ouverture (« seance » : 9 h 30 à 16 h)."""
    plan = window(b, NY, buy, sell)
    if after:
        start, end = (915, 960) if after == "fin" else (570, 945)
        plan["buy_open"] = plan["buy_open"] & (ind.shift(move(b, NY, start, end)) < 0)
    return plan


def noise_carry(b: Bars, carry: str = "long", hold: bool = False) -> dict:
    """La zone de bruit du bot (fast/rules.py), entrées inchangées. `carry` : le sens qui n'est pas fermé à la clôture
    de la séance mais à l'ouverture de la suivante (« long », « short », ou vide : tout est fermé à la clôture)."""
    frame = b.frame().tz_convert(universe.BY_EPIC[b.epic][3])   # la zone se mesure heure locale par heure locale, comme dans le bot
    side = (rules.noise_area_exit(frame, 14, hold=True, flat_overnight=False) if hold
            else rules.noise_area(frame, 14, flat_overnight=False)).to_numpy()
    last, up, down = b.last, side > 0, side < 0
    return {"buy_close": up & ~last, "sell_close": down & ~last,   # comme le bot : rien n'est ouvert sur la dernière bougie
            "exit_long": np.where(last, carry != "long", ~up), "exit_short": np.where(last, carry != "short", ~down),
            "exit_long_open": b.first, "exit_short_open": b.first}


def close_to_open(b: Bars, early: bool = False) -> dict:
    if b.step == 30:   # bougies de la séance seule : la dernière ouvre à 17 h (15 h 30 à New York) et ferme à la clôture
        return {"buy_open" if early else "buy_close": b.last, "exit_long_open": b.first}
    if universe.BY_EPIC[b.epic][3] == NY:   # contrôle américain : de la clôture de 16 h à l'ouverture de 9 h 30
        return window(b, NY, 930 if early else 960, 570)
    return window(b, FRANKFURT, 1020 if early else 1035, 540)


def nyse_day(b: Bars) -> np.ndarray:
    """Vrai sur les bougies d'un jour où la bourse de New York ouvre."""
    local = b.index.tz_convert(NY).tz_localize(None)
    return (local.dayofweek.to_numpy() < 5) & ~np.isin(local.to_numpy().astype("datetime64[D]"), NYSE_CLOSED)


def btc_high(b: Bars, n: int = 10) -> dict:
    top = b.c >= ind.highest(b.c, n)
    return {"buy_close": top, "exit_long": ~top}


def btc_night(b: Bars, high: str = "days", days: tuple = (), sell: int = 600, always: bool = False) -> dict:
    """Achat à 16 h (New York) un jour de bourse si le bitcoin est au plus haut de 10 jours, vente à `sell` le jour de
    bourse suivant. `high` : « days », le cours de 16 h est le plus haut des dix derniers relevés de 16 h (un par jour,
    week-ends compris) ; « hours », le plus haut des cours de demi-heure des 240 dernières heures."""
    plan, session = window(b, NY, 960, sell, days), nyse_day(b)
    if high == "days":
        spots = np.flatnonzero(opens_at(b, NY, 960))
        top = np.zeros(len(b), dtype=bool)
        top[spots] = b.o[spots] >= ind.highest(b.o[spots], 10)
    else:
        top = b.o >= ind.highest(b.o, 480)
    return {"buy_open": plan["buy_open"] & session & (top | always), "exit_long_open": plan["exit_long_open"] & session}


def night_losers(markets: dict[str, Bars], late: bool = False) -> dict:
    """Chaque jour à l'ouverture, dans chaque panier : rendement de nuit de chaque marché (ouverture contre clôture de
    la veille) moins la moyenne du panier ; chaque marché est pesé par l'opposé de cet écart, le tout ramené à 100 %
    d'achats et 100 % de ventes ; tout est fermé à la clôture du jour. `late` : entrée à l'ouverture de la deuxième
    bougie, quand le signal est connu depuis une demi-heure."""
    out = {}
    for group in BASKETS:
        bars = [markets[e] for e in group if e in markets]
        if len(bars) < 2:
            continue
        days = reduce(np.intersect1d, [b.day for b in bars])
        first = [np.searchsorted(b.day, days) for b in bars]
        last = [np.searchsorted(b.day, days, side="right") - 1 for b in bars]
        eve = [np.maximum(f - 1, 0) for f in first]             # dernière bougie de la séance précédente
        night = np.array([b.o[f] / b.c[e] - 1 for b, f, e in zip(bars, first, eve)])
        before = np.array([b.day[e] for b, e in zip(bars, eve)])
        opened = np.array([b.tmin[f] for b, f in zip(bars, first)])
        ok = (before == before[0]).all(axis=0) & (before[0] < days) & (opened == opened[0]).all(axis=0)   # même veille, même minute d'ouverture
        ok &= np.all([l >= f + late for f, l in zip(first, last)], axis=0)
        gap = night.mean(axis=0) - night
        scale = np.abs(gap).sum(axis=0) / 2
        for k, b in enumerate(bars):
            spots = np.flatnonzero(ok & (gap[k] != 0))
            entry, exit_ = first[k][spots] + late, last[k][spots]
            out[b.epic] = book_of(b, entry, exit_, np.sign(gap[k][spots]), b.o[entry], b.c[exit_], b.tmin[entry], b.tend[exit_],
                                  steps=exit_ - entry + 1, weight=np.abs(gap[k][spots]) / scale[spots])
    return out


def weekend_gap(b: Bars, rule: str = "semaine") -> dict:
    """Écart entre la dernière cotation du vendredi et la première de la reprise, pris à contre-pied."""
    week = (b.tmin - 3600) // 10080     # la semaine change le samedi à midi UTC, marchés fermés
    # la dernière bougie des cours n'est pas une fin de semaine : la position encore ouverte n'est pas comptée
    start, end = np.r_[False, week[1:] != week[:-1]], np.r_[week[1:] != week[:-1], False]
    friday = ind.shift(b.c)
    if rule == "semaine":   # EarnForex : ni stop ni objectif, tenu jusqu'à la fin de la semaine
        usual = ind.shift(ind.sma(b.sp, 5 * 1440 // b.step))    # écart achat-vente moyen des cinq derniers jours
        big = start & (np.abs(b.o - friday) >= 5 * usual)
        return {"buy_open": big & (b.o < friday), "sell_open": big & (b.o > friday), "exit_long": end, "exit_short": end}
    wait = int(b.step < 1440)   # FXNX attend que l'écart achat-vente se calme : la deuxième bougie de 30 minutes
    d = day_bars(b)
    atr = ind.shift(ind.atr(d.h, d.l, d.c, 14))[np.searchsorted(d.day, b.day)]   # ATR(14) des journées, à la clôture du vendredi
    with np.errstate(divide="ignore", invalid="ignore"):
        size = np.abs(b.o - friday) / atr
    fit = start & (size >= 0.2) & (size <= 0.5)
    go, down, friday = ind.shift(fit, wait), ind.shift(fit & (b.o < friday), wait), ind.shift(friday, wait)
    return {"buy_open": go & down & (b.o < friday), "sell_open": go & ~down & (b.o > friday),   # l'écart n'est pas déjà comblé
            "target_long": friday, "target_short": friday, "stop_dist": 1.2 * np.abs(b.o - friday),
            "exit_long": b.last, "exit_short": b.last}


def asia_fade(b: Bars, rule: str = "article") -> dict:
    """Bandes de Bollinger sur les clôtures, connues à l'ouverture de la bougie : vente à cours limité sur la bande
    haute, achat sur la bande basse, pendant les heures calmes ; tout est fermé à la fin de la fenêtre."""
    pip = 10.0 ** (np.floor(np.log10(b.o[0])) - 4)   # 0,0001 pour un cours autour de 1 (EUR/USD), 0,01 autour de 100 (USD/JPY)
    if rule == "article":   # 1 h à 11 h à Moscou (UTC+3 toute l'année), pas le mardi
        n, moscow = 11, b.tmin + 180
        inside = (moscow % 1440 >= 60) & (moscow % 1440 < 660) & ((moscow // 1440 + 3) % 7 != 1)
    else:                   # minuit à 6 h GMT
        n, inside = 20, b.tmin % 1440 < 360
    mid, wide = ind.shift(ind.sma(b.c, n)), 2 * ind.shift(ind.stdev(b.c, n))
    over = ~np.r_[inside[1:], False]   # la bougie suivante est hors de la fenêtre
    plan = {"sell_limit": np.where(inside, mid + wide, np.nan), "buy_limit": np.where(inside, mid - wide, np.nan),
            "exit_long": over, "exit_short": over}
    if rule == "article":
        return {**plan, "stop_dist": np.full(len(b), 14 * pip), "target_dist": np.full(len(b), 12 * pip)}
    return {**plan, "stop_dist": np.full(len(b), 25 * pip), "target_long": mid, "target_short": mid}


TECHNIQUES = [
    Technique(
        key="derive_nuit", family="nuit", name="Indice américain de 1 h 30 à 3 h 30, heure de New York", sources=("minute",), step=15,
        home=("US500",), markets=("US500", "US100"), build=derive,
        who="Nina Boyarchenko, Lars Larsen et Paul Whelan (Réserve fédérale de New York, « The Overnight Drift ») ; Oleg "
            "Bondarenko et Dmitriy Muravyev, résumés par Alpha Architect",
        url="https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf",
        claim="Contrat E-mini S&P 500, 1998-2020 : de 2 h à 3 h, +1,48 point de base par nuit (t de 7,1). Sharpe avant puis "
              "après frais : 2 h à 3 h, 1,1 puis -0,5 ; 1 h 30 à 3 h 30, 1,3 puis 0,3 ; 1 h 30 à 3 h 30 seulement après des "
              "ventes en fin de séance, 1,8 puis 1,1. Les auteurs : sans condition, « pas rentable en pratique ». Bondarenko "
              "et Muravyev, 2004-2018 : de 23 h 30 à 3 h 30, 7,6 % par an, Sharpe 1,67.",
        rule="bougies de 15 minutes, heure de New York, sans stop : achat à l'ouverture de la bougie de 1 h 30, vente à "
             "l'ouverture de celle de 3 h 30, toutes les nuits cotées (si la bougie de vente manque, la première des trois "
             "heures suivantes). Autres fenêtres des sources : 2 h à 3 h, et 23 h 30 à 3 h 30. Version conditionnelle : la source mesure le sens des ordres de 15 h 15 à 16 h 15, que nous n'avons "
             "pas ; à la place (notre hypothèse) la nuit n'est jouée que si l'indice a baissé de 15 h 15 à 16 h 15 lors de "
             "la dernière séance, datant de trois jours au plus ; second remplaçant : la séance de 9 h 30 à 16 h a clôturé "
             "sous son ouverture. Le filtre de Bondarenko et Muravyev (hausse du VIX) n'est pas codable. L'US Tech 100 est "
             "une extension.",
        checked="deux relectures (les 100 000 premiers caractères du rapport de la Fed, les deux résumés d'Alpha Architect) ; "
                "échantillons arrêtés en 2018 et 2020.",
        variants={"1 h 30 à 3 h 30, toutes les nuits": {},
                  "2 h à 3 h, toutes les nuits": {"buy": 120, "sell": 180},
                  "23 h 30 à 3 h 30, toutes les nuits": {"buy": 1410},
                  "1 h 30 à 3 h 30 après une baisse de 15 h 15 à 16 h 15 (hypothèse)": {"after": "fin"},
                  "1 h 30 à 3 h 30 après une séance en baisse (hypothèse)": {"after": "seance"}}),
    Technique(
        key="zone_nuit", family="nuit", name="Zone de bruit : garder la nuit les achats encore ouverts à la clôture",
        sources=("demi-heure",), home=("US100",), markets=("US100", "US500", "DE40"), build=noise_carry,
        who="Concretum Group (Carlo Zarattini), « Breaking the Rules of Intraday Trading », 26 mars 2026",
        url="https://concretumgroup.com/breaking-the-rules-of-intraday-trading/",
        claim="SPY, janvier 2006 à janvier 2026, sans frais. Achats vendus à la clôture : 7,3 % par an (Sharpe 0,76) ; gardés "
              "jusqu'à l'ouverture suivante : 13,4 % (0,97). Les ventes se dégradent la nuit (6,3 % à 1,5 %). Version mixte "
              "(achats gardés, ventes fermées) : environ 20 % par an, Sharpe 1,07, pire baisse -34,1 %.",
        rule="notre règle de zone de bruit (fast/rules.py, réglages du bot sur l'US Tech 100 : bougies de 30 minutes, 14 jours, "
             "position coupée dès que le cours rentre dans la zone), entrées inchangées. Seul ajout, celui de la source : un "
             "achat encore ouvert pendant la dernière bougie n'est pas vendu à la clôture mais à l'ouverture de la séance "
             "suivante ; les ventes sont rachetées à la clôture. Un vendredi gardé paie trois nuits. Contrôles : tout fermé à "
             "la clôture (la règle du bot), et le miroir, ventes gardées la nuit, que la source dit perdant. Rejouée avec la "
             "sortie du bot sur l'Allemagne 40 (position tenue jusqu'à la fin de séance). Ce qui s'écarte : le signal de la "
             "source (bandes d'ATR autour de l'ouverture, sortie au retour à l'ouverture) n'est pas publié en entier et n'est "
             "pas recodé, c'est notre signal qui est joué ; ni dosage par la volatilité ni levier ; l'US 500 et l'Allemagne 40 "
             "sont des extensions.",
        checked="date, marché, période et chiffres conformes ; le multiple d'ATR, sa durée et la taille des bougies ne sont pas "
                "publiés ; résultats du vendeur, sans frais.",
        variants={"achats gardés la nuit": {},
                  "contrôle : tout fermé à la clôture": {"carry": ""},
                  "miroir : ventes gardées la nuit": {"carry": "short"},
                  "achats gardés la nuit, position tenue jusqu'à la fin de séance": {"hold": True},
                  "contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture": {"carry": "", "hold": True}}),
    Technique(
        key="cloture_ouverture", family="nuit", name="Indice européen acheté en fin de séance, vendu à l'ouverture",
        sources=("demi-heure", "minute"), step=15, home=("DE40",), markets=("DE40", "EU50", "FR40", "US500", "US100"),
        build=close_to_open,
        who="Andrea Unger (Unger Academy, stratégie « bias » sur le DAX) ; contrôles de Rene Berteit (stock3) et d'une note de STOXX",
        url="https://ungeracademy.com/blog/trading-dax-futures-eur122-000-in-2-years-with-these-strategies-explanation-rules",
        claim="Unger, un contrat DAX : 173 trades depuis avril 2021, 56 % de gagnants, plus de 38 000 euros. stock3 : 4 499 "
              "nuits, environ 0,034 % brut par nuit, « pas utilisable tel quel ». STOXX, EURO STOXX 50, 2016-2025 : la nuit "
              "+12,9 % par an, la journée -4,3 % ; la nuit moins 2 points de base par jour, 7,3 %, sous l'indice gardé.",
        rule="achat seul, chaque jour coté, sans stop ni filtre. À la minute (bougies de 15 minutes) : achat à 17 h 15, vente "
             "à 9 h le jour coté suivant, heure de Francfort (fuseau supposé, la source n'en donne pas). Bougies de 30 minutes, "
             "séance seule : 17 h 15 n'existe pas, l'achat se fait à la clôture de la séance (17 h 30) et la vente à "
             "l'ouverture de la séance suivante (9 h). Second réglage : achat à 17 h. L'US 500 et l'US Tech 100 servent de "
             "contrôle : achat à la clôture de 16 h (15 h 30 pour le second réglage), vente à l'ouverture de 9 h 30, heure "
             "de New York. Un vendredi paie trois nuits. Les jours fériés ne sont pas retirés. La source compte 173 trades "
             "en deux ans environ, bien moins qu'un par jour, sans donner de filtre : ici chaque jour coté.",
        checked="entrée à 17 h 15 et sortie à 9 h confirmées ; le gain moyen par trade d'Unger ne colle pas avec ses totaux et "
                "sa phrase sur les frais se contredit.",
        variants={"achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h": {},
                  "achat à 17 h, vente à 9 h": {"early": True}}),
    Technique(
        key="or_nuit", family="nuit", name="Or acheté la nuit", sources=("demi-heure",), home=("GOLD",), markets=("GOLD", "SILVER"),
        build=window,
        who="Istvan Oldemar Schuch Schuch (blog MQL5, 6 novembre 2026) ; mining.com (SK Options Trading) ; Quantified Strategies",
        url="https://www.mql5.com/en/blogs/post/779464",
        claim="MQL5, or, 2011 à octobre 2026, écart et financement payés : 2 489 trades, +2,74 points de base par trade "
              "(t de 2,86) ; +0,07 jusqu'à mi-2020, +5,49 ensuite ; +1,56 avec le dimanche soir. Quantified Strategies, "
              "clôture à ouverture : environ +0,04 % par nuit, « sans doute pas jouable après frais ». mining.com, 2001-2010, "
              "sans frais : du fixing de l'après-midi à celui du matin, +947 %.",
        rule="achat seul, sans stop, à l'ouverture des bougies de 30 minutes. Ligne principale (MQL5) : achat à 18 h, heure de "
             "New York, les lundi, mardi, mercredi et jeudi, vente à 3 h. Le même avec le dimanche soir. Fixings de Londres : "
             "achat à 15 h, vente à 10 h 30 le jour coté suivant, et le miroir de mining.com, vente à 10 h 30 rachetée à 15 h. "
             "Clôture à ouverture de la bourse : achat à 16 h, vente à 9 h 30, heure de New York. Contrôle : la journée, achat "
             "à 3 h, vente à 16 h 30. Si la bougie de vente manque (fermeture avancée, jour férié), la vente se fait à la "
             "première bougie des trois heures suivantes : pour le contrôle, c'est parfois la reprise de 18 h. L'écart "
             "achat-vente payé à 18 h est celui de la fin de cette bougie (18 h 30), le seul que nos bougies gardent : celui "
             "de la reprise elle-même peut être plus large. Un vendredi gardé paie trois nuits. Nos cours commencent en 2024, dans la période où la "
             "source dit que la règle marche : ce n'est pas un contrôle indépendant. L'argent est une extension.",
        checked="chiffres conformes dans toutes les sources ; le résultat de MQL5 est un survivant parmi environ 49 000 essais, "
                "avec des jours choisis après coup, nul pendant ses neuf premières années.",
        variants={"18 h à 3 h (New York), du lundi au jeudi": {"buy": 1080, "sell": 180, "days": (0, 1, 2, 3)},
                  "18 h à 3 h, dimanche soir compris": {"buy": 1080, "sell": 180, "days": (6, 0, 1, 2, 3)},
                  "15 h à 10 h 30 le lendemain (Londres)": {"zone": LONDON, "buy": 900, "sell": 630},
                  "miroir : vente de 10 h 30 à 15 h (Londres)": {"zone": LONDON, "buy": 630, "sell": 900, "side": -1},
                  "16 h à 9 h 30 le lendemain (New York)": {"buy": 960, "sell": 570},
                  "contrôle : la journée, 3 h à 16 h 30 (New York)": {"buy": 180, "sell": 990}}),
    Technique(
        key="btc_haut", family="nuit", name="Bitcoin au plus haut de 10 jours", sources=("jour", "seance"), home=("BTCUSD",),
        markets=("BTCUSD", "ETHUSD"), build=btc_high,
        who="Quantpedia : Padysak et Vojtko (mars 2022), relu par Beluska (septembre 2024)",
        url="https://quantpedia.com/trend-following-and-mean-reversion-in-bitcoin/",
        claim="Règle du plus haut ou du plus bas de 10 jours, novembre 2015 à février 2022, sans frais : 98,4 % par an, "
              "volatilité 47,8 %, pire baisse -37,7 %. Relecture de février 2022 à août 2024 : la règle du plus haut « tient "
              "toujours », 20 jours mieux que 10, celle du plus bas a échoué.",
        rule="à la clôture de la bougie du jour (minuit UTC ; 18 h à New York sur les bougies refaites) : si cette clôture est "
             "la plus haute des 10 dernières, celle du jour comprise, le bitcoin est tenu jusqu'à la clôture suivante, sinon "
             "rien. Tant que la condition tient, la position reste ouverte. Sans stop. Aussi sur 20 jours. La formule de la "
             "source est dans une image : 10 clôtures, celle du jour comprise, est notre lecture. L'ether est une extension.",
        checked="règles, dates et chiffres confirmés par deux relectures ; les chiffres de la règle du plus haut seule sont "
                "dans des images ; aucun frais.",
        variants={"plus haut de 10 jours": {}, "plus haut de 20 jours": {"n": 20}}),
    Technique(
        key="btc_nuit", family="nuit", name="Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée",
        sources=("demi-heure",), home=("BTCUSD",), markets=("BTCUSD", "ETHUSD"), build=btc_night,
        who="Quantpedia : Dujava (novembre 2024), d'après Padysak et Vojtko",
        url="https://quantpedia.com/how-to-profitably-trade-bitcoins-overnight-sessions/",
        claim="Hors échantillon depuis octobre 2021 : « plus de 35 % » pour une pire baisse d'environ -12 %, sans frais ; la "
              "phrase ne dit pas pour quelle version, et semble parler de la règle de base (achat à 16 h, tenu un jour de "
              "bourse entier). Les chiffres de la version de nuit sont dans des images. Les trois nuits de la variante "
              "finale ont été choisies après avoir vu les résultats.",
        rule="un jour où la bourse de New York ouvre, à 16 h : achat si le cours du bitcoin à 16 h est le plus haut des dix "
             "derniers relevés de 16 h (un par jour, week-ends compris, celui du jour compris) ; vente à 10 h le jour de bourse "
             "suivant (la source compte la séance de 10 h à 16 h). Un vendredi est donc tenu jusqu'au lundi, et un jour férié "
             "de la bourse est traversé (calendrier de NYSE en dur ; les clôtures avancées à 13 h sont ignorées). Sans stop. "
             "La source ne dit pas comment mesurer le plus haut de 10 jours en cours de journée : seconde lecture, le cours "
             "de 16 h est le plus haut des cours de demi-heure des 240 dernières heures. Variante finale de la source : "
             "seulement les nuits du vendredi, du lundi et du mardi. Vente à 9 h 30, l'ouverture réelle de la bourse. "
             "Contrôle : toutes les nuits, sans condition. L'ether est une extension.",
        checked="règles et chiffres confirmés par deux relectures ; le chiffre hors échantillon tient en une phrase vague, "
                "aucun frais.",
        variants={"au plus haut de 10 jours à 16 h, vendu à 10 h": {},
                  "au plus haut des 240 dernières heures": {"high": "hours"},
                  "seulement les nuits du vendredi, du lundi et du mardi": {"days": (4, 0, 1)},
                  "vendu à 9 h 30": {"sell": 570},
                  "contrôle : toutes les nuits, sans condition": {"always": True}}),
    Technique(
        key="perdants_nuit", family="nuit", name="Rebond des perdants de la nuit entre indices", sources=("demi-heure",),
        home=("INDICES",), markets=tuple(e for group in BASKETS for e in group), build=night_losers, joint=True,
        who="Pasquale Della Corte, Robert Kosowski et Tianyu Wang (« Market Closure and Short-Term Reversal », 2015), résumé "
            "par CXO Advisory ; rejoué par Quant Returns",
        url="https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/",
        claim="Actions américaines, 1993-2014, sans frais : 1,68 % par jour, Sharpe de 24 (des chiffres qui sentent l'effet du "
              "premier cours coté). Paniers d'ETF de secteurs, 2007-2025 : 0,13 à 0,29 % par jour brut. Aucun chiffre lisible "
              "pour les indices.",
        rule="trois paniers joués séparément : les quatre indices américains, les quatre européens, les huit actions. Chaque "
             "jour à l'ouverture de la séance : rendement de nuit de chaque marché (ouverture contre clôture de la veille) "
             "moins la moyenne du panier ; chaque marché est pesé par l'opposé de cet écart (les perdants de la nuit sont "
             "achetés, les gagnants vendus), le tout ramené à 100 % d'achats et 100 % de ventes ; tout est fermé à la clôture "
             "du jour. Sans stop ni filtre. Le signal lit l'ouverture qui sert aussi de prix d'entrée : la règle est rejouée "
             "avec une entrée à l'ouverture de la deuxième bougie de 30 minutes. Un jour n'est joué que si tout le panier "
             "cote la veille et ouvre ce jour-là à la même minute. Les jours fériés où un indice cote sans que sa bourse "
             "ouvre ne sont pas retirés (une vingtaine de jours sur 756 pour les indices américains). Les actions sont une "
             "extension (c'est le résultat le plus fort de l'étude).",
        checked="règle, poids et périodes conformes ; l'étude elle-même n'a pas été ouverte, rien après frais.",
        variants={"entrée à l'ouverture": {},
                  "contrôle : entrée à l'ouverture de la deuxième bougie": {"late": True}}),
    Technique(
        key="ecart_weekend", family="nuit", name="Écart du week-end à contre-pied (devises et or)", sources=("jour", "demi-heure"),
        home=("CURRENCIES",), markets=("CURRENCIES", "GOLD"), build=weekend_gap,
        who="EarnForex (« Forex Gap Strategy ») ; FXNX (« Forex Weekend Gap Size: 500 Sunday Opens and Their Fill Rates »)",
        url="https://www.earnforex.com/forex-strategy/forex-gap-strategy",
        claim="EarnForex : 1 612 pips en sept semaines sur le GBP/JPY (mai 2010), six signaux bons sur sept, rien d'autre. "
              "FXNX (https://fxnx.com/en/blog/forex-weekend-gap-size-500-sunday-opens-their-fill-rates) : 73 % des écarts "
              "comblés en 24 heures, 85 % sous un demi-ATR, 28 % au-dessus de 0,75 ATR ; aucun résultat de trading.",
        rule="classique ajouté, deux sources en ligne. Écart : première cotation de la semaine contre la dernière du vendredi. "
             "EarnForex (ligne principale) : si l'écart vaut au moins 5 fois l'écart achat-vente moyen des cinq derniers "
             "jours, position contre l'écart à la reprise, ni stop ni objectif, fermée à la dernière clôture de la semaine. "
             "FXNX : écart entre 0,2 et 0,5 fois l'ATR(14) des journées, entrée contre l'écart, objectif à la clôture du "
             "vendredi, stop à 1,2 fois la distance entre l'entrée et cet objectif (la page se contredit : ailleurs elle "
             "mesure cette distance à la reprise) ; la source attend 35 à 45 minutes après "
             "la reprise : ici l'ouverture de la deuxième bougie de 30 minutes, si l'écart n'est pas déjà comblé ; elle ne "
             "donne pas de sortie au temps : fin de la première journée (notre choix, c'est sa fenêtre de 24 heures). Sur les "
             "bougies journalières, la reprise du dimanche est l'ouverture de la bougie du lundi, l'entrée FXNX se fait à "
             "cette ouverture, et l'écart achat-vente compté est l'habituel, plus étroit que celui de la reprise : ces "
             "lignes sont flattées ; à l'inverse, quand la bougie du lundi touche le stop et l'objectif de FXNX, le moteur "
             "compte le stop, ce qui noircit cette ligne-là : pour FXNX, la mesure à 30 minutes fait foi. EarnForex "
             "recommande le GBP/JPY, que nous n'avons pas ; l'or est une extension.",
        checked="règles lues en ligne le 15 décembre 2026 ; aucune des deux pages ne publie de test sérieux.",
        variants={"EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi": {},
                  "FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée": {"rule": "fxnx"}}),
    Technique(
        key="plage_asie", family="nuit", name="Plage asiatique des devises à contre-pied", sources=("demi-heure",),
        home=("EURUSD",), markets=("CURRENCIES",), build=asia_fade,
        who="article MQL5 n° 4102, « Night trading during the Asian session: How to stay profitable » (robot BollingerBandsForFlat)",
        url="https://www.mql5.com/en/articles/4102",
        claim="EUR/USD en bougies de 30 minutes, du 1er janvier au 3 novembre 2017, dépôt de 100 : +152 % en cours reconstruits, "
              "+48 % en cours réels, réglages optimisés sur cette même période.",
        rule="classique ajouté. Bougies de 30 minutes, bandes de Bollinger à 2 écarts-types calculées sur les bougies closes. "
             "Ligne principale, réglages optimisés de l'article : bandes de 11 bougies, de 1 h à 11 h à Moscou (22 h à 8 h "
             "UTC), tous les jours sauf le mardi ; vente quand le cours touche la bande haute, achat sur la bande basse, "
             "objectif à 12 pips, stop à 14 pips, tout est fermé à la fin de la fenêtre. Ce qui s'écarte : l'article "
             "déclenche au marché quand le cours acheteur dépasse la bande d'environ 0,1 pip, ici un ordre à cours limité sur "
             "la bande ; son retournement sur signal inverse n'est pas repris ; l'article donne ses heures en heure de "
             "Moscou, mais le robot lit l'heure du serveur du courtier, supposée ici égale à celle de Moscou (UTC+3 toute "
             "l'année). Second réglage, les conventions usuelles de ce genre de robot (de mémoire, sans source "
             "fiable) : bandes de 20 bougies, de minuit à 6 h GMT, objectif à la moyenne mobile, stop à 25 pips ; ces "
             "conventions parlent de bougies de 5 ou 15 minutes, jouées ici à 30 minutes. L'article juge l'EUR/USD le plus "
             "adapté ; GBP/USD et USD/JPY sont des extensions.",
        checked="règle lue en ligne le 15 décembre 2026 ; dix mois de test, sur la période qui a servi à régler le robot.",
        variants={"réglages de l'article : 11 bougies, 1 h à 11 h à Moscou": {},
                  "conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne": {"rule": "usual"}}),
]

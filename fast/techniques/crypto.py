"""Crypto : ce que les traders et les études disent du bitcoin et de l'ether (replis, élan, jours et heures).

Bougies journalières du courtier (minuit à minuit UTC, sept jours sur sept) sauf mention contraire, achats sans stop.
Les heures sont des minutes de la journée dans le fuseau dit (660 = 11 h)."""

from __future__ import annotations

from functools import lru_cache, reduce

import numpy as np
import pandas as pd

from ..traders import Bars, Technique, book_of, load_daily, play
from . import indicators as ind, nuit, repli

NY, UTC = nuit.NY, "UTC"
CRYPTO = ("CRYPTOCURRENCIES",)
WINDOWS = (5, 10, 20, 30, 60, 90, 150, 250, 360)   # les neuf canaux de Zarattini, Pagani et Barbon


# --- Outils communs -------------------------------------------------------------------

@lru_cache(maxsize=None)
def repo_cryptos() -> dict[str, Bars]:
    """Les cryptos du dépôt : les 2 de l'univers et les 10 hors univers."""
    return {e: b for extra in (False, True) for e, b in load_daily(extra=extra).items() if b.kind == CRYPTO[0]}


def everyone(markets: dict[str, Bars]) -> dict[str, Bars]:
    """Les cryptos reçues, plus celles du dépôt que la passe ne donne pas. Le banc joue l'univers et les marchés hors
    univers séparément ; un classement entre cryptos, ou un filtre lu sur le bitcoin, les veut toutes."""
    return {**repo_cryptos(), **markets}


def board(coins: dict[str, Bars]) -> tuple[int, np.ndarray]:
    """Un axe de jours commun à des marchés : son premier jour (jours depuis 1970) et, pour chaque marché, la place
    de sa bougie chaque jour (-1 : pas de bougie)."""
    first = min(int(b.day[0]) for b in coins.values())
    row = np.full((len(coins), max(int(b.day[-1]) for b in coins.values()) - first + 1), -1)
    for k, b in enumerate(coins.values()):
        row[k, b.day - first] = np.arange(len(b))
    return first, row


def runs(side: np.ndarray) -> list[tuple[int, int]]:
    """Les suites de valeurs égales et non nulles : (premier rang, rang qui suit le dernier)."""
    edge = np.flatnonzero(np.diff(np.r_[0, side, 0]))
    return [(int(i), int(j)) for i, j in zip(edge[:-1], edge[1:]) if side[i]]


def closes(b: Bars, lines: list[tuple]) -> dict | None:
    """Le lot de positions (bougie d'entrée, bougie de sortie, sens, part engagée) prises et rendues à la clôture.
    Une position sans une bougie de tenue (prise à la toute dernière clôture) n'a rien à compter."""
    lines = [x for x in lines if x[1] > x[0]]
    if not lines:
        return None
    entry, exit_, way, weight = (np.array(x) for x in zip(*lines))
    return book_of(b, entry, exit_, way, b.c[entry], b.c[exit_], b.tend[entry], b.tend[exit_], weight=weight)


def recent(b: Bars, hit: np.ndarray, value: np.ndarray) -> np.ndarray:
    """La valeur relevée sur la dernière bougie `hit`, tant qu'elle a moins d'un jour ; NaN sinon."""
    keep = lambda x: pd.Series(np.where(hit, x, np.nan)).ffill().to_numpy()
    return np.where(b.tmin - keep(b.tmin) < 1440, keep(value), np.nan)


# --- Replis ---------------------------------------------------------------------------

def down_streak(b: Bars, n: int = 4, hold: int = 7, under: int = 50, over: int = 100, drop: float = 0.0, low: int = 0,
                rising: int = 0) -> dict:
    """n clôtures en baisse de suite, achat à l'ouverture suivante, vente `hold` jours plus tard. Conditions en plus,
    toutes lues à la clôture du signal : sous la moyenne `under`, au-dessus de la moyenne `over`, baisse d'au moins
    `drop` sur les n jours, clôture la plus basse de `low` jours, moyenne `rising` au-dessus de sa valeur de la veille."""
    c = b.c
    down = c < ind.shift(c)
    signal = reduce(np.logical_and, [ind.shift(down, k) for k in range(1, n)], down)
    if under:
        signal = signal & (c < ind.sma(c, under))
    if over:
        signal = signal & (c > ind.sma(c, over))
    if drop:
        signal = signal & (c / ind.shift(c, n) - 1 <= -drop)
    if low:
        signal = signal & (c <= ind.lowest(c, low))
    if rising:
        mean = ind.sma(c, rising)
        signal = signal & (mean > ind.shift(mean))
    return {"buy_open": ind.shift(signal), "max_bars": hold}


def rsi2_top(markets: dict[str, Bars], slots: int = 3, regime: int = 50) -> dict:
    """Le RSI(2) de repli.rsi2, plus « clôture sous la moyenne 5 jours » à l'entrée, sur toutes les cryptos à la fois.
    `regime` : pas d'entrée si le bitcoin clôture sous sa moyenne de ce nombre de jours (0 : pas de filtre). `slots` :
    positions ouvertes au plus, chacune de 1 / slots ; les signaux du jour sont servis dans l'ordre du rendement sur
    7 jours, le plus fort d'abord (0 : tous les signaux, une position entière par crypto)."""
    coins = everyone(markets)
    names, bars = list(coins), list(coins.values())
    _, row = board(coins)
    spread = lambda values, empty: np.array([np.where(r >= 0, x[r], empty) for x, r in zip(values, row)])
    plans = [repli.rsi2(b) for b in bars]
    signal = spread([p["buy_close"] & (b.c < ind.sma(b.c, 5)) for p, b in zip(plans, bars)], False)
    leave = spread([p["exit_long"] for p in plans], False)
    gain = spread([b.c / ind.shift(b.c, 7) - 1 for b in bars], np.nan)
    ok = np.ones(row.shape[1], dtype=bool)
    if regime:
        btc, r = coins["BTCUSD"], row[names.index("BTCUSD")]
        ok = np.where(r >= 0, (btc.c > ind.sma(btc.c, regime))[r], False)
    held, lines = {}, {name: [] for name in names}
    for d in range(row.shape[1]):
        for k in [k for k in held if leave[k, d]]:
            lines[names[k]].append((held.pop(k), row[k, d]))
        if ok[d]:
            ready = sorted((k for k in np.flatnonzero(signal[:, d]) if k not in held), key=lambda k: -gain[k, d])
            for k in ready[:max(slots - len(held), 0)] if slots else ready:
                held[k] = row[k, d]
    for k, entry in held.items():
        lines[names[k]].append((entry, len(bars[k]) - 1))   # encore ouverte à la fin des cours : comptée au dernier cours
    return {e: closes(markets[e], [(i, j, 1.0, 1 / slots if slots else 1.0) for i, j in lines[e]]) for e in markets}


# --- Élan et tendance -----------------------------------------------------------------

def channel(c: np.ndarray, n: int) -> list[tuple[int, int]]:
    """Le modèle de canal sur n jours, tout à la clôture : (bougie d'entrée, bougie de sortie). Entrée quand la
    clôture est la plus haute des n dernières, elle comprise. Le stop part du milieu entre la plus haute et la plus
    basse clôture de ces n jours, puis prend chaque soir le milieu du jour s'il est plus haut : une clôture est donc
    comparée au stop arrêté la veille. Sortie quand elle le touche, sans rentrée le même jour."""
    top = ind.highest(c, n)
    mid = (top + ind.lowest(c, n)) / 2
    out, entry, stop = [], -1, 0.0
    for i in range(n - 1, len(c)):
        if entry < 0:
            if c[i] >= top[i]:
                entry, stop = i, mid[i]
        elif c[i] <= stop:
            out.append((entry, i))
            entry = -1
        else:
            stop = max(stop, mid[i])
    return out + ([(entry, len(c) - 1)] if entry >= 0 else [])


def channels(b: Bars, windows: tuple = WINDOWS) -> dict | None:
    """Un modèle de canal par fenêtre, à parts égales. Chaque position est dosée à son entrée pour viser 25 % de
    volatilité par an : 25 % divisé par l'écart-type annualisé des rendements des 90 derniers jours, 200 % au plus."""
    vol = ind.stdev(np.diff(np.log(b.c), prepend=np.nan), 90) * 365 ** 0.5
    size = np.minimum(0.25 / vol, 2.0) / len(windows)
    return closes(b, [(i, j, 1.0, size[i]) for n in windows for i, j in channel(b.c, n) if size[i] == size[i]])


def momentum(b: Bars, rule: str = "rsi") -> dict:
    """Acheteur tant que le RSI(5) est au-dessus de 50 ; ou de la clôture au-dessus de la bande haute de Bollinger
    (20 jours, 2 écarts-types) à la clôture sous la moyenne 20 jours."""
    c = b.c
    if rule == "rsi":
        quick = ind.rsi(c, 5)
        return {"buy_close": quick > 50, "exit_long": quick < 50}
    mid = ind.sma(c, 20)
    return {"buy_close": c > mid + 2 * ind.stdev(c, 20), "exit_long": c < mid}


def eth_btc_rsi(markets: dict[str, Bars]) -> dict:
    """RSI(8) de chaque marché, seuils choisis par le régime du bitcoin (au-dessus ou sous sa moyenne 200 jours)."""
    btc = markets.get("BTCUSD")
    if btc is None:
        return {}
    mean, out = ind.sma(btc.c, 200), {}
    for epic, b in markets.items():
        spot = np.minimum(np.searchsorted(btc.day, b.day), len(btc) - 1)     # la bougie du bitcoin du même jour
        known = (btc.day[spot] == b.day) & ~np.isnan(mean[spot])
        bull = btc.c[spot] > mean[spot]
        enter, leave = np.where(bull, 80, 65), np.where(bull, 65, 70)
        r = ind.rsi(b.c, 8)
        out[epic] = play(b, {"buy_close": known & (r >= enter) & (ind.shift(r) < enter),
                             "exit_long": known & (r < leave) & (ind.shift(r) > leave)})
    return out


def gold_bitcoin(markets: dict[str, Bars], weeks: tuple = (8,), cap: float = 0.0) -> dict:
    """Chaque mercredi à la clôture : tenir, du bitcoin et de l'or, celui qui a le plus monté sur `weeks` semaines si
    sa hausse est positive, sinon rien. Plusieurs durées : une stratégie par durée, à parts égales. `cap` : la part
    engagée est revue chaque mercredi pour viser cette volatilité par an, soit `cap` divisé par l'écart-type annualisé
    des 12 derniers rendements hebdomadaires de l'actif tenu, 100 % au plus ; une ligne par semaine tenue."""
    if not {"BTCUSD", "GOLD"} <= set(markets):
        return {}
    pair = [markets["BTCUSD"], markets["GOLD"]]
    days = np.intersect1d(*(b.day[ind.weekday(b) == 2] for b in pair))        # les mercredis cotés des deux côtés
    rows = [np.searchsorted(b.day, days) for b in pair]
    close = np.array([b.c[r] for b, r in zip(pair, rows)])
    vol = np.full(close.shape, np.nan)
    vol[:, 1:] = [ind.stdev(x, 12) * 52 ** 0.5 for x in close[:, 1:] / close[:, :-1] - 1]
    lines = [[], []]
    for n in weeks:
        gain = np.full(close.shape, np.nan)
        gain[:, n:] = close[:, n:] / close[:, :-n] - 1
        best = np.where((gain[0] > gain[1]) & (gain[0] > 0), 0, np.where((gain[1] > gain[0]) & (gain[1] > 0), 1, -1))
        for k, b in enumerate(pair):   # tenu jusqu'au premier mercredi où il n'est plus choisi, sinon jusqu'à la fin des cours
            last = lambda j: rows[k][j] if j < len(days) else len(b) - 1
            if cap:
                lines[k] += [(rows[k][i], last(i + 1), 1.0, min(cap / vol[k, i], 1.0) / len(weeks))
                             for i in np.flatnonzero(best == k) if vol[k, i] > 0]
            else:
                lines[k] += [(rows[k][i], last(j), 1.0, 1 / len(weeks)) for i, j in runs((best == k).astype(int))]
    return {b.epic: closes(b, lines[k]) for k, b in enumerate(pair)}


def week_ends(first: int, size: int) -> np.ndarray:
    """Sur un axe de `size` jours qui part du jour `first`, le rang du dernier jour de chaque semaine de l'étude de
    Borri, Liu, Tsyvinski et Wu : sept jours comptés depuis le 1er janvier, la dernière de l'année prend le reste."""
    date = (first + np.arange(size + 1)).astype("datetime64[D]")      # un jour de plus : la semaine du lendemain
    year = date.astype("datetime64[Y]")
    week = year.astype(np.int64) * 52 + np.minimum((date - year).astype(np.int64) // 7, 51)
    return np.flatnonzero(week[1:] != week[:-1])


def cross_momentum(markets: dict[str, Bars], share: float = 0.2) -> dict:
    """Chaque fin de semaine (week_ends) : les cryptos classées par leur rendement des deux dernières semaines ; achat
    de la part `share` la plus forte, vente de la plus faible, à parts égales, jusqu'à la fin de semaine suivante. Une
    crypto qui reste dans son groupe n'est pas revendue."""
    coins = everyone(markets)
    names, bars = list(coins), list(coins.values())
    first, row = board(coins)
    ends = week_ends(first, row.shape[1])
    close = np.array([np.where(r >= 0, b.c[r], np.nan) for b, r in zip(bars, row)])[:, ends]
    gain = close[:, 2:] / close[:, :-2] - 1                                   # colonne j : connu à la fin de semaine j + 2
    side, part = np.zeros(gain.shape, dtype=int), np.zeros(gain.shape[1])
    for j in range(gain.shape[1]):
        known = np.flatnonzero(~np.isnan(gain[:, j]))
        top = max(1, round(share * len(known)))
        if len(known) >= 2 * top:
            order = known[np.argsort(gain[known, j], kind="stable")]
            side[order[-top:], j], side[order[:top], j], part[j] = 1, -1, 1 / top
    out = {}
    for epic in markets:
        k, b = names.index(epic), coins[epic]
        last = lambda j: int(np.searchsorted(b.day, first + ends[j], side="right")) - 1 if j < len(ends) else len(b) - 1
        out[epic] = closes(b, [(row[k, ends[i + 2]], last(j + 2), side[k, i], part[i]) for i, j in runs(side[k])])
    return out


# --- Jours et heures ------------------------------------------------------------------

def weekday_hold(b: Bars, days: tuple = (0,), side: int = 1) -> dict:
    """Position prise à l'ouverture de la bougie des jours dits (0 = lundi) et rendue à sa clôture."""
    return {"buy_open" if side > 0 else "sell_open": np.isin(ind.weekday(b), days), "max_bars": 1}


def month_days(b: Bars, buy: tuple = (25,), sell: tuple = (3,)) -> dict:
    """Achat à l'ouverture de la bougie des jours du mois `buy`, vente à l'ouverture de celle des jours `sell`."""
    day = b.index.day.to_numpy()
    return {"buy_open": np.isin(day, buy), "exit_long_open": np.isin(day, sell)}


def day_bias(b: Bars, buy: int = 660, sell: int = 1425, above: float = 0.0, side: int = 1) -> dict:
    """Heures UTC : position prise à l'ouverture de la bougie de `buy`, rendue à l'ouverture de celle de `sell`.
    `above` : seulement si le plus haut du jour UTC, avant l'achat, dépasse d'autant celui de la veille entière."""
    plan = nuit.window(b, UTC, buy, sell - sell % b.step, side=side)   # 23 h 45 n'existe pas en bougies de 30 minutes : 23 h 30
    if above:
        day = b.tmin // 1440
        high = pd.Series(b.h).groupby(day)
        so_far = ind.shift(high.cummax().to_numpy())                   # jusqu'à la bougie d'avant
        eve = high.max().reindex(day - 1).to_numpy()                   # NaN si la veille manque : pas de trade
        plan["buy_open"] = plan["buy_open"] & (so_far >= (1 + above) * eve)
    return plan


def last_half_hour(b: Bars, signal: str = "avant") -> dict:
    """Bougies de 30 minutes, heure de New York, journée close à 17 h. Position prise à 16 h 30 (clôture de la bougie
    de 16 h) et rendue à 17 h. « avant » : contre le sens de la bougie de 16 h à 16 h 30. « premiere » : dans le sens
    du trajet de 17 h la veille à 9 h 30. « deux » : seulement quand les deux signaux sont d'accord."""
    _, clock = b.local(NY)
    r2 = b.c / b.o - 1
    r1 = recent(b, clock == 570, b.o / recent(b, clock == 1020, b.o) - 1)
    if signal == "avant":
        buy, sell = r2 < 0, r2 >= 0
    elif signal == "premiere":
        buy, sell = r1 > 0, r1 <= 0
    else:
        buy, sell = (r1 > 0) & (r2 < 0), (r1 <= 0) & (r2 >= 0)
    return {"buy_close": (clock == 960) & buy, "sell_close": (clock == 960) & sell, "max_bars": 1}


REKT = "REKTelligence (lettre Substack), billets de mai 2023, d'octobre 2023 et de février 2025"
OVERLAP = ("Une position à la fois par marché : un signal qui tombe pendant une tenue est perdu. Ce billet ne dit pas si la "
           "source fait de même ; celui des huit baisses de suite, du même auteur, dit que oui. ")

TECHNIQUES = [
    Technique(
        key="btc_baisses", family="crypto", name="Bitcoin : quatre baisses de suite entre ses moyennes 50 et 100 jours, tenu 7 jours",
        sources=("jour",), home=("BTCUSD",), markets=CRYPTO, build=down_streak, who=REKT,
        url="https://rektelligence.substack.com/p/4-days-down-for-bitcoin-heres-whats",
        claim="Comptages sur le BTC/USD depuis 2011, sans frais. Quatre baisses, sous la moyenne 50 jours et au-dessus de la "
              "100 jours : 21 cas, 62 % de gagnants à 7 jours, +7,8 % en moyenne (gagnant moyen +15,9 %, perdant moyen "
              "-5,5 %), facteur de profit 4,66. Cinq baisses au plus bas de 10 jours, au-dessus de la moyenne 365 jours : "
              "+1,0 % à 7 jours, +1,2 % à 15 et à 30 jours (faible).",
        rule="quatre clôtures en baisse de suite, la dernière sous la moyenne 50 jours et au-dessus de la moyenne 100 jours : "
             "achat à l'ouverture de la bougie suivante, vente 7 jours plus tard (clôture de la septième bougie), sans stop. "
             "Second billet : cinq baisses de suite, clôture la plus basse de 10 jours, au-dessus de la moyenne 365 jours, "
             "même achat, même vente à 7 jours. La source ne dit pas le type de moyenne : moyenne simple. " + OVERLAP +
             "Elle teste le bitcoin depuis 2011 ; nos cours commencent en 2018. L'ether et les cryptos hors univers sont "
             "une extension.",
        checked="relu le 16 décembre 2026 : conditions, achat à l'ouverture suivante, sortie à 7 jours et chiffres conformes "
                "pour les deux billets ; ce sont des comptages d'occurrences, sans frais ni période de contrôle, et les "
                "tableaux par durée sont dans des images. Le même auteur publie un cas contraire (huit baisses de suite, "
                "4 cas depuis 2011, -9,3 % à 7 jours, sans proposer de vente), trop rare pour être joué : deux cas sur nos "
                "cours du bitcoin depuis 2018.",
        variants={"quatre baisses, sous la moyenne 50 jours, au-dessus de la 100 jours": {},
                  "cinq baisses, plus bas de 10 jours, au-dessus de la moyenne 365 jours": {"n": 5, "under": 0, "over": 365, "low": 10}}),
    # Les actions sont jouées aussi : sans elles le test générique n'a aucun trade pour ces réglages, ses cryptos
    # fabriquées bougent de 1,2 % par jour et ne perdent jamais 10 % en trois jours.
    Technique(
        key="btc_baisses_10", family="crypto", name="Bitcoin : trois baisses de suite et -10 % en trois jours, tenu 90 jours",
        sources=("jour",), home=("BTCUSD",), markets=(*CRYPTO, "SHARES"), build=down_streak, who=REKT,
        url="https://rektelligence.substack.com/p/ugly-with-a-positive-edge",
        claim="BTC/USD depuis 2015, sans frais, vendu 90 jours après : 23 trades, 60,9 % de gagnants, +18,7 % en moyenne, "
              "facteur de profit 2,99 ; avec une moyenne 200 jours qui monte : 16 trades, 68,75 % de gagnants, +30,2 %, "
              "facteur de profit 5,71.",
        rule="trois clôtures en baisse de suite et une baisse d'au moins 10 % sur ces trois jours : achat à l'ouverture de la "
             "bougie suivante, vente 90 jours plus tard, sans stop. Second réglage de la source : en plus, la moyenne "
             "200 jours monte. La source ne dit ni comment les 10 % sont mesurés (ici de la clôture d'il y a trois jours à "
             "celle du signal), ni l'instant de l'achat (ici l'ouverture suivante, comme dans ses autres billets), ni sur "
             "quelle durée la moyenne « monte » (ici : au-dessus de sa valeur de la veille). " + OVERLAP +
             "Avec 90 jours de tenue, quatre trades par an au plus. L'ether et les cryptos hors univers sont une extension. "
             "Les actions aussi, bien plus loin de la source : ce sont les seuls autres marchés où une baisse de 10 % en "
             "trois jours arrive assez souvent pour être comptée ; pour elles, 90 bougies sont 90 séances, soit plus de "
             "quatre mois. La ligne « tous les marchés » mêle donc cryptos et actions : pour la source, lire la ligne du "
             "bitcoin ou celle de la classe crypto.",
        checked="relu le 16 décembre 2026 : les deux jeux de conditions, la sortie à 90 jours et les chiffres sont conformes ; "
                "l'instant d'entrée et la mesure des 10 % ne sont pas écrits. Une vingtaine de cas, sans frais.",
        variants={"trois baisses et -10 % en trois jours": {"n": 3, "hold": 90, "under": 0, "over": 0, "drop": 0.10},
                  "le même, moyenne 200 jours montante": {"n": 3, "hold": 90, "under": 0, "over": 0, "drop": 0.10, "rising": 200}}),
    Technique(
        key="crypto_lundi", family="crypto", name="Bitcoin acheté le lundi : de minuit à minuit UTC", sources=("jour",),
        home=("BTCUSD",), markets=CRYPTO, build=weekday_hold,
        who="Guglielmo Maria Caporale et Alex Plastun (CESifo Working Paper 6716, 2017) ; mémoire de master d'Ossola "
            "(Universidade Católica Portuguesa, 2022) ; note de CXO Advisory (août 2025)",
        url="https://www.ifo.de/DocDL/cesifo1_wp6716.pdf",
        claim="Sans frais. Caporale et Plastun, bitcoin 2013-2017 : +0,91 % en moyenne le lundi contre +0,47 % le mardi, "
              "-0,13 % le mercredi, +0,37 % le jeudi, +0,05 % le vendredi ; simulation : 245 trades, 60 % de gagnants, "
              "t de 2,01 sur l'ensemble, mais quatre années sur cinq ne se distinguent pas du hasard ; rien sur Litecoin, "
              "Ripple et Dash. Ossola, Binance 2017-2022 : lundi +0,8 % (BTC), +0,9 % (ETH), +1,4 % (XRP) de plus que les "
              "autres jours, vendredi -0,5 % (BTC) et -0,6 % (ETH) ; rien de net sur les données CoinGecko depuis 2013. "
              "CXO, 2014 à juillet 2025 : le lundi reste le jour le plus fort, mais les écarts sont petits devant la "
              "dispersion et irréguliers d'une année à l'autre.",
        rule="achat à l'ouverture de la bougie du lundi (minuit UTC), vente à sa clôture (minuit suivant) : la simulation de "
             "Caporale et Plastun, « achat le lundi à 0 h, vente à 23 h 59 ». Une nuit financée par trade. Sans stop. "
             "Contrôle : la même tenue d'un jour, chacun des six autres jours (les tableaux de la source s'arrêtent au "
             "vendredi, le samedi et le dimanche sont ajoutés). Miroir tiré du mémoire d'Ossola, qui ne teste "
             "aucune règle : vente à découvert à l'ouverture du vendredi, rachat à sa clôture. L'ether et les cryptos hors "
             "univers sont une extension.",
        checked="relu le 16 décembre 2026 : moyennes par jour, coefficient du lundi (0,0091, p = 0,002) et tableau de la "
                "simulation conformes ; rendements de clôture à clôture, cours CoinMarketCap. Mémoire d'Ossola : ce sont "
                "des coefficients de régression, pas des moyennes, et aucun test de trading. CXO : seul le résumé est "
                "lisible, le détail est payant.",
        variants={"lundi": {},
                  "contrôle : les six autres jours": {"days": (1, 2, 3, 4, 5, 6)},
                  "miroir : vente à découvert le vendredi (Ossola)": {"days": (4,), "side": -1}}),
    Technique(
        key="crypto_lundi_30min", family="crypto", name="Bitcoin acheté le lundi (bougies de 30 minutes)", sources=("demi-heure",),
        home=("BTCUSD",), markets=("BTCUSD", "ETHUSD"), build=nuit.window,
        who="Guglielmo Maria Caporale et Alex Plastun (CESifo Working Paper 6716, 2017)",
        url="https://www.ifo.de/DocDL/cesifo1_wp6716.pdf",
        claim="Sans frais, bitcoin 2013-2017 : +0,91 % en moyenne le lundi ; simulation : 245 trades, 60 % de gagnants, t de "
              "2,01 sur l'ensemble.",
        rule="la même règle sur les bougies de 30 minutes (2024-2026) : achat à l'ouverture de la bougie de 0 h UTC le lundi, "
             "vente à l'ouverture de celle de 0 h le mardi. Second réglage, le nôtre et pas celui de la source : vente à "
             "21 h 30 UTC, avant la nuit financée de 22 h. Contrôle : les six autres jours, de 0 h à 0 h. Si la bougie de "
             "vente manque, la première des trois heures suivantes, sinon le lendemain. Sans stop. L'ether est une extension.",
        checked="voir « Bitcoin acheté le lundi : de minuit à minuit UTC ».",
        variants={"lundi, de 0 h à 0 h UTC": {"zone": UTC, "days": (0,)},
                  "lundi, vendu à 21 h 30 UTC, avant la nuit financée (notre réglage)": {"zone": UTC, "sell": 1290, "days": (0,)},
                  "contrôle : les six autres jours, de 0 h à 0 h UTC": {"zone": UTC, "days": (1, 2, 3, 4, 5, 6)}}),
    Technique(
        key="rsi2_crypto", family="crypto", name="RSI(2) sur les cryptos, filtré par le bitcoin, les trois plus fortes sur 7 jours",
        sources=("jour",), home=CRYPTO, markets=CRYPTO, build=rsi2_top, joint=True,
        who="Pavel, de Robuxio (vendeur de stratégies crypto), fil X du 28 juillet 2025 lu sur Thread Reader",
        url="https://threadreaderapp.com/thread/1949739147616305185",
        claim="Sans frais, 2020 à mi-2023, résultats en courbes. RSI(2) de base sur le bitcoin : environ +50 %, courbe plate, "
              "le plus souvent hors du marché ; plat aussi sur l'ether. Les 100 plus grosses cryptos, les trois signaux les "
              "plus forts sur 7 jours : environ +370 %, plat en 2022, baisses jusqu'à 50 %. Avec le filtre « bitcoin "
              "au-dessus de sa moyenne 50 » : évite l'essentiel de 2022 et repart en 2023, sans chiffre.",
        rule="tout à la clôture, sans stop. Signal par crypto : clôture au-dessus de la moyenne 200 jours, sous la moyenne "
             "5 jours, RSI(2) sous 10 ; sortie à la première clôture au-dessus de la moyenne 5 jours. Ligne principale, la "
             "version complète de la source : pas d'entrée quand le bitcoin clôture sous sa moyenne 50 jours (le filtre ne "
             "force pas les sorties, la source n'en dit rien) ; trois positions au plus, d'un tiers chacune (poids non "
             "précisé par la source) ; quand plusieurs cryptos donnent le signal le même jour, celles dont le rendement "
             "sur 7 jours est le plus fort passent d'abord. Puis le filtre sans le classement (chaque signal est pris, "
             "position entière), puis la règle de base seule, qui est le RSI(2) du catalogue à une condition près. "
             "Ce qui s'écarte : la source classe les 100 plus grosses cryptos, nous en avons 12 (bitcoin, ether et les dix "
             "hors univers, cinq seulement avant 2021). Le classement et les trois places portent sur les 12 à la fois, "
             "que la passe joue l'univers ou les marchés hors univers : les cryptos que la passe ne donne pas sont lues "
             "dans le dépôt, et chaque passe ne compte que ses propres marchés. Ces 12 sont de grosses cryptos "
             "d'aujourd'hui, choisies après coup : celles qui ont disparu depuis 2018 n'y sont pas. La source ne dit pas "
             "le type de ses moyennes : moyennes simples. La variante d'un second auteur (setup4alpha : moyenne 50 jours, "
             "RSI(2) sous 30, sortie au-dessus de 80, dix positions parmi 500 contrats) n'est pas jouée : son code visible "
             "ne dit ni comment choisir quand il y a plus de signaux que de places ni l'instant d'exécution, et ses "
             "résultats sont ceux d'une version payante.",
        checked="relu le 16 décembre 2026 sur Thread Reader : les trois conditions d'entrée, la sortie, « entrée et sortie à "
                "la clôture », le filtre et le choix des trois plus fortes sur 7 jours sont conformes ; aucun chiffre pour "
                "la version filtrée, pas de frais, pas de nombre de trades, poids des positions non dit.",
        variants={"filtre bitcoin et trois plus fortes sur 7 jours": {},
                  "filtre bitcoin, tous les signaux": {"slots": 0},
                  "règle de base, sans filtre ni classement": {"slots": 0, "regime": 0}}),
    Technique(
        key="eth_11h", family="crypto", name="Ether acheté à 11 h UTC, vendu en fin de journée", sources=("demi-heure", "minute"),
        step=15, home=("ETHUSD",), markets=("ETHUSD", "BTCUSD"), build=day_bias,
        who="Andrea Unger (The Cryptonomist, 18 mars 2023 ; Unger Academy pour la version de 2021)",
        url="https://en.cryptonomist.ch/2023/03/18/intraday-bias-trading-system-ethereum/",
        claim="Ether, 2017 à début 2023, 1 000 dollars par trade : achat à 11 h, vente à 23 h 45, +0,327 % brut par trade, "
              "environ +0,127 % une fois retirés 0,2 % de frais. Avec le filtre : +0,75 % brut, plus de 450 trades, positif "
              "chaque année, 2022 comprise (hors échantillon). Version de 2021 (vendeur de minuit à 11 h, acheteur de 11 h à "
              "23 h 50, Binance 2018-2021) : 2 800 trades, +0,2 % en moyenne, les achats meilleurs que les ventes. « Bons "
              "résultats » sur le bitcoin, sans chiffre.",
        rule="heures UTC (la source dit GMT, journée commençant à minuit), un achat par jour, ni stop ni objectif. Achat à "
             "l'ouverture de la bougie de 11 h, vente à 23 h 45 : sur les cours à la minute (bougies de 15 minutes) à "
             "l'ouverture de la bougie de 23 h 45, sur les bougies de 30 minutes à celle de 23 h 30, un quart d'heure plus "
             "tôt. La position traverse 22 h UTC : une nuit financée par trade. Filtre de la source : n'acheter que si le "
             "plus haut de la journée en cours, de 0 h à 11 h, dépasse d'au moins 0,75 % le plus haut de la journée "
             "précédente entière ; la source ne dit pas plus précisément comment ces plus hauts se mesurent. Contrôle, la "
             "moitié vendeuse de la version de 2021 : vente à découvert à 0 h, rachat à 11 h. Notre réglage, pas celui de "
             "la source : vente à 21 h 30, avant la nuit financée. Si la bougie de vente manque, la vente se fait à la "
             "première bougie des trois heures suivantes de la même journée, sinon le lendemain à la même heure. Le "
             "bitcoin est une extension que la source cite sans chiffre.",
        checked="relu le 16 décembre 2026 : heures, filtre, absence de stop, frais estimés et chiffres conformes ; les "
                "résultats par an sont dans une image, le code n'est pas publié. La version de 2021 sort à 23 h 50 dans son "
                "code et parle de 23 h 45 dans son texte.",
        variants={"11 h à 23 h 45 UTC, tous les jours": {},
                  "seulement si le plus haut du jour dépasse de 0,75 % celui de la veille": {"above": 0.0075},
                  "contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021)": {"buy": 0, "sell": 660, "side": -1},
                  "11 h à 21 h 30 UTC, avant la nuit financée (notre réglage)": {"sell": 1290}}),
    Technique(
        key="canaux_crypto", family="crypto", name="Neuf canaux de clôtures sur les cryptos, stop suiveur au milieu du canal",
        sources=("jour",), home=CRYPTO, markets=CRYPTO, build=channels,
        who="Carlo Zarattini, Alberto Pagani et Andrea Barbon, de Concretum (« Catching Crypto Trends », Swiss Finance "
            "Institute Research Paper 25-80, 2025)",
        url="https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf",
        claim="Bitcoin seul, 2015 à mars 2025, sans frais (tableaux 1 et 2) : les neuf modèles ensemble +30 % par an, Sharpe "
              "1,58, pire baisse 19 % ; fenêtre de 5 jours seule +36 % (Sharpe 1,66, 292 trades), 60 jours +28 % (1,30, "
              "28 trades), 360 jours +29 % (1,28, 5 trades). Portefeuille tournant des 20 cryptos les plus liquides, 0,10 % "
              "de frais par échange : +18 % par an, Sharpe 1,57, pire baisse 11 %, alpha annualisé de 10,8 % contre le bitcoin.",
        rule="tout à la clôture, achat seul. Pour chacune des neuf fenêtres (5, 10, 20, 30, 60, 90, 150, 250 et 360 jours) : "
             "entrée quand la clôture est la plus haute des n dernières, celle du jour comprise ; le stop part du milieu "
             "entre la plus haute et la plus basse clôture de ces n jours, puis prend chaque soir le milieu du jour s'il "
             "est plus haut (il ne redescend jamais) ; sortie quand une clôture touche le stop arrêté la veille. Ligne "
             "principale : les neuf modèles ensemble, un neuvième de la position chacun, chaque position dosée pour viser "
             "25 % de volatilité par an (25 % divisé par l'écart-type annualisé des rendements des 90 derniers jours, 200 % "
             "au plus). Ce qui s'écarte : la source revoit ce dosage en cours de route (dès qu'il s'écarte de 20 % de sa "
             "cible), ici il est fixé à l'entrée ; elle n'écrit pas comment elle annualise (ici sur 365 jours) ni ce qui "
             "se passe quand une sortie et une entrée tombent le même jour (ici pas de rentrée ce jour-là) ; son "
             "portefeuille fait tourner les 20 cryptos les plus liquides, ici chaque crypto est jouée seule, comme dans "
             "son tableau du bitcoin seul. Chaque ligne du lot est la position d'un modèle : avec un dosage de 2 à 7 % de "
             "la mise par modèle (5 % sur le bitcoin), les résultats par trade sont petits par construction. Trois "
             "fenêtres sont aussi jouées seules (la plus courte, celle du milieu, la plus longue), avec le même dosage. "
             "Le financement des nuits (0,062 % par nuit sur la part engagée) est le coût qui compte.",
        checked="relu le 16 décembre 2026 dans l'article lui-même (PDF de Concretum) : formules du canal sur les clôtures, "
                "jour compris, entrée, stop au milieu et sa mise à jour, dosage à 25 %, levier de 200 %, neuf fenêtres et "
                "tableaux du bitcoin seul conformes. Nombre de trades sur le bitcoin, par an : 29 (5 jours), 2,7 (60 jours) "
                "et 0,5 (360 jours) dans la source. Le texte dit « plus haut » là où la formule prend des clôtures, et "
                "« 90 jours » puis « 3 mois » pour la volatilité ; un tableau dit « sans frais » quand le texte dit frais "
                "compris.",
        variants={"les neuf fenêtres ensemble": {},
                  "5 jours seule": {"windows": (5,)},
                  "60 jours seule": {"windows": (60,)},
                  "360 jours seule": {"windows": (360,)}}),
    Technique(
        key="elan_btc", family="crypto", name="Bitcoin acheté en élan : RSI(5) au-dessus de 50, ou cassure de la bande haute de Bollinger",
        sources=("jour",), home=("BTCUSD",), markets=CRYPTO, build=momentum,
        who="Quantified Strategies (blog de backtests)", url="https://www.quantifiedstrategies.com/bitcoin-rsi-trading-strategy/",
        claim="Sans frais. RSI(5) au-dessus de 50 : 122 % par an contre 101 % pour le bitcoin gardé, pire baisse 39 % contre "
              "83 % ; acheter un RSI bas « ne marche pas » sur le bitcoin, l'ether et le dogecoin. Bollinger (20 jours, "
              "2 écarts-types) depuis 2015 : 49,7 % par an contre 60,6 %, en position 34 % du temps, pire baisse -66,9 % "
              "contre -83,4 %.",
        rule="tout à la clôture, achat seul, sans stop. RSI : achat quand le RSI(5) passe au-dessus de 50, vente quand il "
             "repasse dessous. Bollinger : achat quand la clôture passe au-dessus de la bande haute (moyenne 20 jours plus "
             "2 écarts-types), vente quand elle repasse sous la moyenne 20 jours ; c'est la lecture des « points clés » de "
             "la page, la règle exacte étant réservée aux abonnés. L'exemple du RSI est pris parmi les meilleurs de 360 "
             "réglages essayés sur 2015-2021 : notre période de sélection recouvre cet échantillon. L'ether et les cryptos "
             "hors univers sont une extension.",
        checked="non relu le 16 décembre 2026 : les deux pages ne rendent qu'une vérification contre les robots (deux "
                "essais ce jour-là). Règles et chiffres viennent du relevé du 15 décembre et n'ont pas pu être vérifiés.",
        variants={"RSI(5) au-dessus de 50": {},
                  "cassure de la bande haute de Bollinger": {"rule": "bollinger"}}),
    Technique(
        key="btc_derniere_demi_heure", family="crypto", name="Dernière demi-heure du bitcoin avant 17 h, heure de New York",
        sources=("demi-heure",), home=("BTCUSD",), markets=("BTCUSD",), build=last_half_hour,
        who="Shen, Urquhart et Wang (« Bitcoin intraday time series momentum », The Financial Review, 2022)",
        url="https://reading-9.eprints-hosting.org/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf",
        claim="Cinq bourses, cours à la minute jusqu'à fin 2020. Pente de la dernière demi-heure sur l'avant-dernière : "
              "-9,778 (t de -10,2) ; sur la première : +0,968 (t de 4,4). Par an : contre l'avant-dernière +17,3 % (Sharpe "
              "1,72) ; dans le sens de la première +7,8 % (0,65) ; les deux d'accord +16,7 % (1,72). Seuils de rentabilité : "
              "7, 3 et 10 points de base par trade ; les auteurs jugent la règle non rentable aux frais d'une bourse "
              "(25 points de base). Le lien avec la première demi-heure n'est net que les jours de forte volatilité "
              "(pente 2,01, t de 6,3) ou de fort volume.",
        rule="bougies de 30 minutes, heure de New York (la source écrit « EST » sans parler de l'heure d'été ; ici l'heure "
             "légale de New York toute l'année), sept jours sur sept ; la journée de la source ferme à 17 h. Position "
             "prise à 16 h 30 (clôture de la bougie de 16 h), rendue à 17 h, sans stop. Ligne principale : achat si la "
             "bougie de 16 h à 16 h 30 a baissé, vente sinon. Deuxième : achat si le cours de 9 h 30 dépasse celui de 17 h "
             "la veille, vente sinon. Troisième : seulement quand les deux signaux sont d'accord. Ce qui s'écarte : la "
             "source place l'ouverture au pic de volume de chaque bourse (entre 9 h et 9 h 40) et mesure jusqu'à 30 minutes "
             "après : ici 9 h 30 ; ses cours sont des prix de transaction, les nôtres des prix milieu, sans le rebond "
             "achat-vente qui peut fabriquer un contre-pied entre deux demi-heures voisines. L'hiver, 17 h à New York "
             "tombe à 22 h UTC et le moteur compte une nuit financée à un achat rendu pile à cette minute. Si la bougie "
             "de 16 h 30 manque, la position est rendue à la clôture de la suivante. Les jours agités de la source sont "
             "lus dans l'adaptation « marché agité » du banc.",
        checked="relu le 16 décembre 2026 : définitions des trois rendements, règles d'achat et de vente (« sinon vendeur »), "
                "pentes, rendements par an et seuils de rentabilité conformes. Le texte cite un R² de 2,12 % que son "
                "tableau donne à 2,32 %.",
        variants={"contre l'avant-dernière demi-heure": {},
                  "dans le sens de la première demi-heure": {"signal": "premiere"},
                  "les deux signaux d'accord": {"signal": "deux"}}),
    Technique(
        key="eth_btc_rsi", family="crypto", name="Bitcoin et ether achetés sur un RSI(8) fort, seuils selon le régime du bitcoin",
        sources=("jour",), home=("BTCUSD", "ETHUSD"), markets=("BTCUSD", "ETHUSD"), build=eth_btc_rsi, joint=True,
        who="Trading Strategy (stratégie « enzyme-arbitrum-eth-btc-rsi », un coffre sur Arbitrum), code source publié",
        url="https://tradingstrategy.ai/strategies/enzyme-arbitrum-eth-btc-rsi/source",
        claim="Backtest Binance, 2020 à août 2024, 0,30 % de frais : 84 % par an, pire baisse -34 %, Sharpe 1,78 (bitcoin "
              "seul 76 % et -76 %, ether seul 85 % et -79 %) ; un rééquilibrage tous les 20 jours environ. Le texte de la "
              "page dit ailleurs 80 % et -30 %.",
        rule="tout à la clôture, achat seul, sans stop. Régime, le même pour les deux : haussier si le bitcoin clôture "
             "au-dessus de sa moyenne simple 200 jours, baissier sinon. Pour chaque marché, RSI sur 8 jours. Régime "
             "haussier : entrée quand le RSI passe au-dessus de 80, sortie quand il repasse sous 65. Régime baissier : "
             "entrée au passage au-dessus de 65, sortie au passage sous 70 ; ces seuils sont ceux du code, avec une sortie "
             "plus haute que l'entrée : un achat pris entre 65 et 70 n'est rendu qu'après être monté au-dessus de 70. Les "
             "seuils du jour sont ceux du régime du jour. Pas de trade tant que la moyenne 200 jours n'existe pas (le code "
             "tient alors le régime pour haussier). Ce qui s'écarte : la source répartit 98 % du capital entre les marchés "
             "tenus selon le RSI(5) du rapport ether/bitcoin (poids à la puissance 3,5) et ne rééquilibre que si l'écart "
             "dépasse 27,5 % du capital ; ici chaque marché est joué seul, position entière, et cette répartition n'est "
             "pas codée : le seuil est appliqué par une fonction de la bibliothèque du vendeur, et ni le code publié ni "
             "la documentation lisible ne disent si une sortie plus petite que le seuil est exécutée. Paramètres ajustés "
             "sur 2020-2024 : notre période de sélection recouvre cet échantillon.",
        checked="relu le 16 décembre 2026 dans le code : RSI de 8 jours, entrée et sortie sur un franchissement (valeur du "
                "jour contre celle de la veille), seuils 80 et 65 (haussier), 65 et 70 (baissier), moyenne 200 jours lue "
                "sur le bitcoin seul, bougies du jour, ni stop ni stop suiveur, frais de 0,30 % conformes. Le texte de la "
                "page dit 2019-2024, le code 2020 à août 2024.",
        variants={"réglages du code": {}}),
    Technique(
        key="btc_fin_de_mois", family="crypto", name="Bitcoin acheté le 25, vendu à l'ouverture du 3", sources=("jour",),
        home=("BTCUSD",), markets=CRYPTO, build=month_days,
        who="Andrea Unger (The Cryptonomist, 16 juillet 2022)",
        url="https://en.cryptonomist.ch/2022/07/16/trading-on-bitcoins-monthly-bias/",
        claim="Bitcoin, 2014 à 2022, 10 000 dollars par trade : résultats en courbes seulement, aucun chiffre dans le texte, "
              "ni frais ni stop. Ether depuis juin 2016 : gains plus élevés en moins de temps, mais plus long à se remettre "
              "du creux de 2018.",
        rule="achat « au coup du 25 » de chaque mois : à l'ouverture de la bougie du 25 (minuit UTC, notre lecture) ; vente à "
             "l'ouverture de celle du 3 du mois suivant. Un trade par mois, 6 à 9 nuits financées. Sans stop, comme la "
             "source. Contrôle : deux tenues de même longueur dans le reste du mois, du 5 à l'ouverture du 13 et du 15 à "
             "l'ouverture du 23. L'ether est dans la source ; les cryptos hors univers sont une extension.",
        checked="relu le 16 décembre 2026 : jour d'achat, vente à l'ouverture du 3, un trade par mois et absence de stop "
                "conformes ; aucun résultat chiffré.",
        variants={"du 25 à l'ouverture du 3": {},
                  "contrôle : du 5 au 13 et du 15 au 23": {"buy": (5, 15), "sell": (13, 23)}}),
    Technique(
        key="or_bitcoin", family="crypto", name="Or ou bitcoin : celui qui a le plus monté en 8 semaines", sources=("jour",),
        home=("BTCUSD", "GOLD"), markets=("BTCUSD", "GOLD"), build=gold_bitcoin, joint=True,
        who="Quantpedia (étude maison de mai 2026 sur l'or et le bitcoin)",
        url="https://quantpedia.com/dual-momentum-allocation-between-physical-gold-and-bitcoin-digital-gold/",
        claim="ETF GLD et IBIT (de 2018 à 2024 : des cours Bitfinex du bitcoin à sa place), fin 2018 à avril 2026 ; la page "
              "ne dit pas si des frais sont comptés. 8 semaines : +79,9 % par an, Sharpe 1,64, pire baisse -43,9 %. Moyenne "
              "des durées 4, 8 et 12 semaines : +64,7 %, Sharpe 1,47, pire baisse -49,4 %. La même, part plafonnée pour "
              "viser 20 % de volatilité : +12,0 % par an, volatilité 8,8 %, Sharpe 1,37, pire baisse -12,3 % (la conclusion "
              "de la page dit 14,4 % et -10,8 %). Repères : bitcoin gardé +46,7 % (Sharpe 0,73, -77,5 %), or +18,8 % "
              "(Sharpe 1,10).",
        rule="revue une fois par semaine, à la clôture de la bougie du mercredi (minuit UTC ; la source prend la clôture de "
             "New York, trois à quatre heures plus tôt). Tenir le bitcoin si son rendement sur 8 semaines dépasse celui de "
             "l'or et est positif ; tenir l'or si le sien dépasse celui du bitcoin et est positif ; sinon rien. Jamais les "
             "deux. Second réglage de la source : trois stratégies de 4, 8 et 12 semaines, un tiers chacune. Troisième : "
             "les mêmes trois stratégies, la part engagée revue chaque mercredi pour viser 20 % de volatilité par an "
             "(20 % divisé par l'écart-type annualisé des 12 derniers rendements hebdomadaires de l'actif tenu, 100 % au "
             "plus, le reste en liquide) ; la formule de la page est abîmée, ses trois exemples donnent celle-ci. Sans stop. "
             "Ce qui s'écarte : nos CFD sur le bitcoin et l'or, pas les ETF de la source ; une semaine sans mercredi coté "
             "des deux côtés (Noël, jour de l'an) n'a pas de revue, et les « 8 semaines » sont 8 revues ; dans le "
             "troisième réglage chaque semaine tenue est une ligne à part, qui paie l'écart achat-vente en entier alors "
             "que seule la variation de la part s'échange (coût un peu surestimé). La durée de 8 semaines est la meilleure "
             "de dix essayées par la source sur une période que nos cours couvrent aussi.",
        checked="relu le 16 décembre 2026 : revue à la clôture du mercredi, règle d'allocation, dix durées essayées (1 à "
                "28 semaines), moyenne des durées 4, 8 et 12, plafond de volatilité et chiffres conformes ; les tableaux "
                "par durée sont dans des images, et la page donne deux résultats différents pour la version plafonnée.",
        variants={"8 semaines": {},
                  "moyenne des durées 4, 8 et 12 semaines": {"weeks": (4, 8, 12)},
                  "durées 4, 8 et 12 semaines, part plafonnée pour viser 20 % de volatilité": {"weeks": (4, 8, 12), "cap": 0.20}}),
    Technique(
        key="elan_cryptos", family="crypto", name="Élan de deux semaines entre cryptos : acheter les plus fortes, vendre les plus faibles",
        sources=("jour",), home=CRYPTO, markets=CRYPTO, build=cross_momentum, joint=True,
        who="Borri, Liu, Tsyvinski et Wu (revue pour l'Annual Review of Financial Economics, version de février 2026), "
            "d'après le facteur de Liu, Tsyvinski et Wu",
        url="https://arxiv.org/pdf/2510.14435v3",
        claim="Toutes les cryptos de plus d'un million de dollars, tris hebdomadaires par cinquièmes pesés par la "
              "capitalisation, sans frais. Cinquième le plus fort sur deux semaines moins le plus faible : +2,6 % par "
              "semaine (t de 3,89) de 2014 à septembre 2025, +2,1 % (t de 3,70) depuis 2020. Le cinquième le plus fort "
              "seul : +2,4 % puis +2,1 % par semaine ; le plus faible : à peu près zéro.",
        rule="à la fin de chaque semaine (à la clôture), les cryptos sont classées par leur rendement des deux dernières "
             "semaines : achat du cinquième le plus fort, vente à découvert du cinquième le plus faible, à parts égales "
             "dans chaque groupe, jusqu'à la fin de semaine suivante ; une crypto qui reste dans son groupe n'est ni "
             "revendue ni rachetée. Semaines de l'étude : sept jours comptés depuis le 1er janvier, la dernière de l'année "
             "prend les jours qui restent. Ce qui s'écarte : la source trie des centaines de cryptos et pèse par la "
             "capitalisation, que nous n'avons pas ; nous en avons 12 (cinq avant 2021), soit une crypto par groupe "
             "jusqu'en 2020, deux ensuite. Ces 12 sont de grosses cryptos d'aujourd'hui, choisies après coup, alors que "
             "la source garde les cryptos disparues : nos perdantes vendues à découvert sont toutes des survivantes. Le "
             "classement porte sur les 12 à la fois, que la passe joue l'univers ou les marchés hors univers (les autres "
             "sont lues dans le dépôt), et chaque passe ne compte que ses propres marchés. La jambe acheteuse seule se "
             "lit dans l'adaptation « achats seuls » du banc.",
        checked="relu le 16 décembre 2026 : élan mesuré sur deux semaines, tris par cinquièmes pesés par la capitalisation, "
                "tri fait la semaine t et rendement mesuré la semaine suivante, seuil d'un million de dollars, définition "
                "des semaines et tableau des deux périodes (cinquième fort +2,4 % puis +2,1 % par semaine, faible -0,2 % "
                "puis +0,1 %) conformes ; les frais ne sont pas évoqués.",
        variants={"cinquième le plus fort contre cinquième le plus faible": {}}),
]

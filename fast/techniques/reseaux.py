"""Ce qui tourne sur YouTube et TikTok : trou de 9 h 30 de Percoco, tendance VWAP de Zarattini et Aziz, Supertrend,
cassure d'une action meneuse façon Qullamaggie, Holy Grail de Linda Raschke, Ichimoku, bandes VWAP à contre-pied.

Les règles de séance (trou de 9 h 30, VWAP) se calculent sur les seules bougies de la séance de bourse : cash() les
découpe et spread() remet le plan à la longueur de toutes les bougies. Le VWAP est pesé par le volume du courtier
(un nombre de cotations), pas par celui d'une bourse."""

from __future__ import annotations

import dataclasses

import numpy as np
import pandas as pd

from .. import universe
from ..traders import DAILY, Bars, Technique, book_of, day_bars
from ..universe import NY, SHARES
from . import indicators as ind
from .calendrier import CLOSED   # jours de fermeture des bourses, par marché (New York, Francfort...), vérifiés là-bas

FIELDS = ("o", "h", "l", "c", "sp", "v", "day", "tmin", "tend")


# --- La séance de bourse et son VWAP ----------------------------------------------------

def cash(b: Bars, early: int = 0) -> tuple[Bars, np.ndarray]:
    """Les bougies de la séance de bourse, et leur place dans `b`, sans les jours où la place est fermée : le courtier
    cote l'indice ces jours-là (22 jours fériés de New York sur 758 journées de nos bougies de 30 minutes), mais il
    n'y a ni ouverture ni séance. Bougies de 30 minutes : le dépôt les a déjà découpées en journées. À la minute : de
    l'ouverture à la clôture officielles de la place, à son heure locale, moins `early` minutes (pour être à plat
    avant la clôture) ; la journée y est le jour civil local. Les séances écourtées à 13 h ne sont pas raccourcies."""
    zone, opens, last = universe.BY_EPIC[b.epic][3:]
    keep = ~np.isin(b.date(zone), CLOSED.get(b.epic, ()))   # indices de New York et Allemagne 40 ; une action n'a pas de cours ces jours-là
    if b.step < 30:
        week, clock = b.local(zone)
        keep &= (week < 5) & (clock >= universe.minutes(opens)) & (clock + b.step <= universe.minutes(last) + 30 - early)   # `last` : ouverture de la dernière demi-heure
    if keep.all():
        return b, np.arange(len(b))
    spots = np.flatnonzero(keep)
    return dataclasses.replace(b, index=b.index[spots], **{k: getattr(b, k)[spots] for k in FIELDS}), spots


def spread(plan: dict, spots: np.ndarray, n: int) -> dict:
    """Un plan calculé sur les bougies de la séance, remis à la longueur de toutes les bougies : ni ordre ni signal
    en dehors de la séance."""
    out = {}
    for key, value in plan.items():
        if np.ndim(value):
            value = np.asarray(value)
            full = np.zeros(n, dtype=bool) if value.dtype == bool else np.full(n, np.nan)
            full[spots] = value
            value = full
        out[key] = value
    return out


def vwap(s: Bars, weighted: bool = True) -> tuple[np.ndarray, np.ndarray]:
    """VWAP ancré sur la journée, et son écart-type : moyenne du cours typique (haut + bas + clôture) / 3 des bougies
    de la journée, de la première à celle-ci comprise, pesée par le volume ; l'écart-type est pesé de même. Sans
    volume (marchés cotés jour et nuit en bougies de 30 minutes) ou sur demande, chaque bougie pèse autant."""
    typical, volume = (s.h + s.l + s.c) / 3, np.nan_to_num(s.v)
    weight = volume if weighted and volume.any() else np.ones(len(s))
    since = lambda x: pd.Series(x).groupby(s.day).cumsum().to_numpy()
    with np.errstate(divide="ignore", invalid="ignore"):
        total = since(weight)
        mean = since(weight * typical) / total
        var = since(weight * typical ** 2) / total - mean ** 2
    return mean, np.sqrt(np.maximum(var, 0.0))


def vwap_trend(b: Bars, weighted: bool = True, band: float = 0.0) -> dict:
    s, spots = cash(b, early=1)
    line, _ = vwap(s, weighted)
    ok = ~s.first & ~s.last   # la première bougie est sautée ; un signal sur la dernière n'a plus de bougie où s'exécuter
    up, down = ind.shift(ok & (s.c > line * (1 + band))), ind.shift(ok & (s.c < line * (1 - band)))
    return spread({"buy_open": up, "sell_open": down, "exit_long_open": down, "exit_short_open": up, "last": s.last}, spots, len(b))


def vwap_fade(b: Bars, rule: str = "crosstrade") -> dict:
    s, spots = cash(b, early=5)
    line, sd = vwap(s)
    late = s.tmin - pd.Series(s.tmin).groupby(s.day).transform("first").to_numpy() >= 30   # pas dans la première demi-heure
    plan = {"target_long": ind.shift(line), "target_short": ind.shift(line),   # le VWAP connu à l'entrée
            "exit_long": s.c >= line, "exit_short": s.c <= line, "last": s.last}
    if rule == "usual":   # ordres à cours limité sur les bandes, stop à 3 écarts-types
        return spread({**plan, "buy_limit": np.where(late, ind.shift(line - 2 * sd), np.nan),
                       "sell_limit": np.where(late, ind.shift(line + 2 * sd), np.nan),
                       "stop_long": ind.shift(line - 3 * sd), "stop_short": ind.shift(line + 3 * sd)}, spots, len(b))
    body, risk = np.abs(s.c - s.o), ind.atr(s.h, s.l, s.c, 14)
    ok = late & ~s.last & (ind.adx(s.h, s.l, s.c, 14) <= 25)
    buy = ok & (s.l <= line - 2 * sd) & (np.minimum(s.o, s.c) - s.l > 2 * body) & (s.c > s.o) & (s.c < line)
    sell = ok & (s.h >= line + 2 * sd) & (s.h - np.maximum(s.o, s.c) > 2 * body) & (s.c < s.o) & (s.c > line)
    return spread({**plan, "buy_open": ind.shift(buy), "sell_open": ind.shift(sell),
                   "stop_long": ind.shift(s.l - risk), "stop_short": ind.shift(s.h + risk)}, spots, len(b))


# --- Le trou de 9 h 30 ------------------------------------------------------------------

def open_gap(b: Bars, reward: float = 4.0) -> dict:
    """Le trou (« fair value gap ») est celui de fast/fvg.py : le bas de la troisième bougie au-dessus du haut de la
    première, trois bougies qui se suivent sans coupure. Le reste de la règle est celle de Percoco, pas celle de fvg.py."""
    s, spots = cash(b)
    _, clock = s.local(NY)
    held = lambda x: pd.Series(x).groupby(s.day).ffill().to_numpy()    # gardé jusqu'à la fin de la journée
    start = held(np.where(s.first & (clock == 570), s.o, np.nan))      # l'ouverture de 9 h 30 ; rien ce jour-là si cette bougie manque
    early = (s.tmin - ind.shift(s.tmin, 2) == 2 * s.step) & (clock >= 570 + 2 * s.step) & (clock + s.step <= 600)
    up, down = early & (s.l > ind.shift(s.h, 2)) & (s.c > start), early & (s.h < ind.shift(s.l, 2)) & (s.c < start)
    first = (up | down) & (pd.Series(up | down).groupby(s.day).cumsum().to_numpy() == 1)   # le premier trou du jour seulement
    order = lambda side, level: np.where(s.first, np.nan, ind.shift(held(np.where(first & side, level, np.nan))))
    return spread({"buy_limit": order(up, (ind.shift(s.h, 2) + s.l) / 2), "sell_limit": order(down, (ind.shift(s.l, 2) + s.h) / 2),
                   "stop_long": order(up, ind.shift(s.l)), "stop_short": order(down, ind.shift(s.h)),
                   "target_r": reward, "max_per_day": 1, "last": s.last}, spots, len(b))


# --- Supertrend et Ichimoku -------------------------------------------------------------

def wide(b: Bars, hours: int = 0, offset: int = 0):
    """Haut, bas et clôture de bougies de `hours` heures refaites sur les bougies fines (calées sur minuit UTC plus
    `offset` minutes), et `place` : un signal lu à la clôture d'une bougie large devient vrai sur la première bougie
    fine de la suivante, pour une exécution à son ouverture. Sans `hours` : les bougies telles quelles."""
    if not hours:
        return b.h, b.l, b.c, ind.shift
    bucket = (b.tmin - offset) // (60 * hours)
    start = np.r_[True, bucket[1:] != bucket[:-1]]
    first, rank = np.flatnonzero(start), np.cumsum(start) - 1
    return (np.maximum.reduceat(b.h, first), np.minimum.reduceat(b.l, first), b.c[np.r_[first[1:] - 1, len(b) - 1]],
            lambda signal: start & ind.shift(signal)[rank])


def supertrend(h: np.ndarray, l: np.ndarray, c: np.ndarray, n: int = 10, k: float = 3.0) -> np.ndarray:
    """Sens du Supertrend à la clôture de chaque bougie (+1 hausse, -1 baisse, 0 tant que l'ATR manque), comme le
    script de KivancOzbilgic : deux lignes à k ATR(n) de Wilder du milieu (haut + bas) / 2 ; la ligne basse ne peut
    que monter tant que la clôture précédente est au-dessus, la ligne haute ne peut que descendre tant qu'elle est
    au-dessous ; une clôture au-dessus de la ligne haute de la bougie d'avant retourne à la hausse, une clôture sous
    la ligne basse à la baisse. Le script part à la hausse."""
    reach = k * ind.atr(h, l, c, n)
    lower, upper, close = ((h + l) / 2 - reach).tolist(), ((h + l) / 2 + reach).tolist(), c.tolist()
    side, way = np.zeros(len(c)), 1.0
    for i in range(len(c)):
        if lower[i] != lower[i]:
            continue
        if i and lower[i - 1] == lower[i - 1]:
            low, high = lower[i - 1], upper[i - 1]
            if close[i - 1] > low:
                lower[i] = max(lower[i], low)
            if close[i - 1] < high:
                upper[i] = min(upper[i], high)
            way = 1.0 if way < 0 and close[i] > high else -1.0 if way > 0 and close[i] < low else way
        side[i] = way
    return side


def supertrend_flip(b: Bars, hours: int = 0, offset: int = 0) -> dict:
    h, l, c, place = wide(b, hours, offset)
    side = supertrend(h, l, c)
    up, down = place((side > 0) & (ind.shift(side) < 0)), place((side < 0) & (ind.shift(side) > 0))
    return {"buy_open": up, "sell_open": down, "exit_long_open": down, "exit_short_open": up}


def ichimoku_lines(h: np.ndarray, l: np.ndarray, c: np.ndarray):
    """Tenkan (9), Kijun (26), les deux bords du nuage d'aujourd'hui (calculés il y a 26 bougies : moyenne de Tenkan
    et Kijun, et milieu des 52 bougies) et le cours d'il y a 26 bougies, auquel la « lagging span » compare la clôture
    du jour. Rien n'est décalé vers l'avenir."""
    half = lambda n: (ind.highest(h, n) + ind.lowest(l, n)) / 2
    tenkan, kijun = half(9), half(26)
    return tenkan, kijun, ind.shift((tenkan + kijun) / 2, 26), ind.shift(half(52), 26), ind.shift(c, 26)


def ichimoku(b: Bars, leave: str = "reverse") -> dict:
    c = b.c
    tenkan, kijun, a, z, past = ichimoku_lines(b.h, b.l, c)
    up = (c > np.maximum(a, z)) & (tenkan > kijun) & (c > past)
    down = (c < np.minimum(a, z)) & (tenkan < kijun) & (c < past)
    if leave == "reverse":
        buy, sell = ind.shift(up), ind.shift(down)
        return {"buy_open": buy, "sell_open": sell, "exit_long_open": sell, "exit_short_open": buy}
    return {"buy_open": ind.shift(up & (c >= kijun)), "sell_open": ind.shift(down & (c <= kijun)),   # pas d'entrée déjà sortie
            "exit_long_open": ind.shift(c < kijun), "exit_short_open": ind.shift(c > kijun)}


# --- Cassure d'une action meneuse (Qullamaggie) -----------------------------------------

def leader(b: Bars, ma: int = 10, market: Bars | None = None) -> dict | None:
    """Les trades d'une action. La préparation se lit sur les bougies du jour, à la clôture de la veille ; l'entrée, le
    stop et la sortie se jouent sur les bougies de `b` (du jour, ou de 30 minutes avec la plage de la première heure)."""
    d = b if b.step >= 1440 else day_bars(b)
    h, l, c = d.h, d.l, d.c
    fast, slow, swing = ind.sma(c, 10), ind.sma(c, 20), h - l
    spot = lambda x, n, where: pd.Series(x).rolling(n, min_periods=n).apply(where, raw=True).to_numpy()   # place dans la fenêtre
    ready = ((c >= 1.3 * ind.lowest(l, 63))                              # 30 % au moins au-dessus du plus bas de trois mois
             & (spot(l, 63, np.argmin) - 21 < spot(h, 42, np.argmax))    # ce plus bas précède le sommet : la hausse, puis la consolidation
             & (ind.highest(h, 10) < ind.highest(h, 42))                 # plus de nouveau sommet depuis deux semaines
             & (ind.lowest(l, 5) > ind.shift(ind.lowest(l, 5), 5))       # creux plus hauts : cette semaine contre la précédente
             & (ind.sma(swing, 5) < ind.sma(swing, 20))                  # amplitude qui se resserre
             & (c > fast) & (c > slow) & (fast > ind.shift(fast)) & (slow > ind.shift(slow)))
    if market is not None:   # filtre de Stonks Capital : US 500 au-dessus de sa moyenne exponentielle 140 jours
        m = market if market.step >= 1440 else day_bars(market)
        seen = np.searchsorted(m.day, d.day, side="right") - 1          # dernière clôture de l'indice, ce jour-là au plus tard
        ready &= (seen >= 0) & (m.c > ind.ema(m.c, 140))[np.maximum(seen, 0)]
    pivot = ind.shift(np.where(ready, ind.highest(h, 42), np.nan))       # le haut de la consolidation, connu la veille
    reach, line = ind.shift(ind.atr(h, l, c, 14)), ind.sma(c, ma)
    first, last, mid = np.flatnonzero(b.first), np.flatnonzero(b.last), (b.tmin + b.tend) // 2
    wait = 0 if b.step >= 1440 else 60 // b.step                        # bougies de la plage d'ouverture d'une heure
    rows, k = [], 0
    while k < len(d):
        a, z = int(first[k]), int(last[k])
        j = a + wait
        if pivot[k] != pivot[k] or j > z:
            k += 1
            continue
        level = max(pivot[k], b.h[a:j].max()) if wait else pivot[k]
        hit = np.flatnonzero(b.h[j:z + 1] >= level)
        if not len(hit):
            k += 1
            continue
        j += int(hit[0])
        paid = max(b.o[j], level)
        stop = paid - reach[k]                                           # jamais plus loin qu'une amplitude moyenne
        if j > a:
            stop = max(stop, b.l[a:j].min())                             # le bas du jour au moment de l'entrée
        if not paid - stop >= 3 * b.sp[j]:                               # même garde que le moteur (aussi sans ATR)
            k += 1
            continue
        t_in = b.tmin[j] if b.o[j] >= level else mid[j]
        i, day, whole, done = j, k, True, None
        while i < len(b) and done is None:
            if i > j and b.o[i] <= stop:
                done = (b.o[i], b.tmin[i])
            elif b.l[i] <= stop:
                done = (stop, mid[i])
            elif i == last[day]:                                         # clôture de la journée
                if b.c[i] < line[day]:
                    done = (b.c[i], b.tend[i])
                elif whole and day - k >= 3:                             # une moitié vendue, stop au prix d'entrée
                    rows.append((j, i, paid, b.c[i], t_in, b.tend[i], 0.5))
                    whole, stop = False, max(stop, paid)
                day += 1
            if done is None:
                i += 1
        if done is None:   # encore ouverte à la fin des cours : comptée au dernier cours, comme dans le moteur
            i = len(b) - 1
            done = (b.c[i], b.tend[i])
        rows.append((j, i, paid, done[0], t_in, done[1], 1.0 if whole else 0.5))
        k = int(np.searchsorted(last, i)) + 1                            # pas de nouvelle entrée le jour de la sortie
    if not rows:
        return None
    entry, exit_, paid, got, t_in, t_out, weight = (np.array(x) for x in zip(*rows))
    return book_of(b, entry, exit_, np.ones(len(rows)), paid, got, t_in, t_out, weight=weight)


def breakout(markets: dict[str, Bars], ma: int = 10, filtered: bool = False) -> dict:
    return {e: leader(markets[e], ma, markets.get("US500") if filtered else None) for e in SHARES
            if e in markets and (not filtered or "US500" in markets)}


# --- Holy Grail de Linda Raschke --------------------------------------------------------

def grail_book(o, h, l, c, sp, adx, ema) -> list[tuple]:
    """Les achats du Holy Grail du livre, bougie par bougie (la vente : les mêmes cours, signe inversé). Rend
    (bougie d'entrée, bougie de sortie, prix payé, prix rendu, moment de l'entrée, moment de la sortie)."""
    arm = ((adx > 30) & (adx > ind.shift(adx)) & (l > ema)).tolist()
    weak, touch = (adx < 30).tolist(), (l <= ema).tolist()
    top = pd.Series(h).groupby(np.cumsum((adx > 30) & ~(ind.shift(adx) > 30))).cummax().tolist()   # plus haut depuis que l'ADX a passé 30
    o, h, l, c, sp = (x.tolist() for x in (o, h, l, c, sp))
    out, state = [], "idle"
    goal = low = level = stop = paid = 0.0
    tries, start, at_open, early = 0, 0, False, False
    for i in range(1, len(c)):
        if state == "idle":
            state = "armed" if arm[i] else "idle"
        elif state == "armed":
            if touch[i]:
                state, goal, low, tries = "order", top[i], l[i], 0
            elif weak[i]:
                state = "idle"
        elif state == "order":
            want = level if tries else h[i - 1]   # réentrée : au prix de la première entrée
            if tries and c[i - 1] < stop:
                state = "idle"                    # réentrée retirée : le creux du repli a été enfoncé en clôture
            elif want < goal and h[i] >= want:    # pas d'ordre tant que le haut de la veille n'est pas sous le sommet visé
                paid, stop, start, at_open = max(o[i], want), low, i, o[i] >= want
                if paid >= goal or paid - stop < 3 * sp[i]:   # ouverture déjà au sommet, ou stop trop près (garde du moteur)
                    state = "idle"
                else:
                    state, tries, level = "long", tries + 1, level if tries else paid
            elif not tries and h[i] >= goal:
                state = "idle"                    # le sommet visé est revu sans nous : ce repli est fini
        if state == "long":
            fresh, done = i == start, None
            if not fresh and o[i] <= stop:
                done = (o[i], "open", False)
            elif not fresh and o[i] >= goal:     # l'ouverture précède le reste de la bougie
                done = (goal if early else o[i], "open", True)   # déjà touché dans la bougie d'entrée : jamais payé mieux que l'objectif
            elif l[i] <= stop:
                done = (stop, "intra", False)
            elif (not fresh or at_open) and h[i] >= goal:   # servi en cours de bougie : pas d'objectif dans cette bougie
                done = (goal, "intra", True)
            early = h[i] >= goal if fresh else early
            if done:
                out.append((start, i, paid, done[0], "open" if at_open else "intra", done[1]))
                state = "order" if tries == 1 and not done[2] else "idle"   # stoppé : une seule réentrée
        low = min(low, l[i])
    if state == "long":   # encore ouverte à la fin des cours : comptée au dernier cours, comme dans le moteur, jamais mieux que l'objectif
        out.append((start, len(c) - 1, paid, min(c[-1], goal), "open" if at_open else "intra", "close"))
    return out


def grail_pineify(o, h, l, c, sp, adx, ema) -> list[tuple]:
    """La version entièrement mécanique de Pineify, achats seuls. Même sortie que grail_book."""
    arm = ((adx > 30) & (ind.shift(adx) <= 30) & (c > ema) & (ema > ind.shift(ema, 3)) & (h > ind.shift(ind.highest(h, 20)))).tolist()
    o, h, l, c, sp, ema = (x.tolist() for x in (o, h, l, c, sp, ema))
    out, i, n = [], 0, len(c)
    while i < n:
        if not arm[i]:
            i += 1
            continue
        end, met = i, None
        for j in range(i + 1, min(i + 11, n)):         # le contact, dans les dix bougies
            end = j
            if c[j] < ema[j]:
                break
            if l[j] <= ema[j] and max(h[i:j]) > h[j]:
                met = j
                break
        if met is not None:
            top, key, low = max(h[i:met]), h[met], l[met]
            for j in range(met + 1, min(met + 4, n)):  # la confirmation, dans les trois bougies
                end = j
                if l[j] < low or h[j] >= top or c[j] < ema[j]:
                    break
                if c[j] > key:
                    e = j + 1                           # achat à l'ouverture suivante
                    if e < n and o[e] < top and o[e] - low >= 3 * sp[e]:
                        end = n
                        for k in range(e, min(e + 6, n)):
                            done = ((o[k], "open") if k > e and (o[k] <= low or o[k] >= top) else (low, "intra") if l[k] <= low
                                    else (top, "intra") if h[k] >= top else (c[k], "close") if k in (e + 5, n - 1) else None)   # ou la fin des cours
                            if done:
                                out.append((e, k, o[e], done[0], "open", done[1]))
                                end = k
                                break
                    break
        i = end + 1
    return out


def holy_grail(b: Bars, rule: str = "book") -> dict | None:
    adx, ema = ind.adx(b.h, b.l, b.c, 14), ind.ema(b.c, 20)
    if rule == "book":
        found = ([(1.0, *t) for t in grail_book(b.o, b.h, b.l, b.c, b.sp, adx, ema)]
                 + [(-1.0, *t) for t in grail_book(-b.o, -b.l, -b.h, -b.c, b.sp, adx, -ema)])
    else:
        found = [(1.0, *t) for t in grail_pineify(b.o, b.h, b.l, b.c, b.sp, adx, ema)]
    rows, free = [], -1
    for row in sorted(found, key=lambda r: r[1]):
        if row[1] > free:   # une position à la fois : un achat et une vente ne se chevauchent pas
            rows.append(row)
            free = row[2]
    if not rows:
        return None
    when = {"open": b.tmin, "intra": (b.tmin + b.tend) // 2, "close": b.tend}
    way, entry, exit_, paid, got, how_in, how_out = (np.array(x) for x in zip(*rows))
    t_in, t_out = ([when[kind][bar] for kind, bar in zip(how, bars)] for how, bars in ((how_in, entry), (how_out, exit_)))
    return book_of(b, entry, exit_, way, np.abs(paid), np.abs(got), t_in, t_out)


GAP = Technique(
    key="trou_930", name="Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies d'une minute)",
    sources=("minute",), home=("US100",), markets=("US100", "US500", "US30", "RTY", "NVDA"), build=open_gap,   # step 0 : les cours à la minute tels quels
    who="Craig Percoco (YouTube, « My SIMPLE 9:30AM Open Scalping Strategy [300 Trade Backtest] »), règles transcrites et "
        "rejouées par Trader's Second Brain",
    url="https://traderssecondbrain.com/strategies/9-30-open-fair-value-gap-scalp-nasdaq",
    claim="Trader's Second Brain, contrat Micro Nasdaq-100, trois dernières années : 698 trades (environ 4,5 par semaine), "
          "31 % de gagnants, facteur de profit 1,19, +64 %, pire baisse -15,3 %, gain annuel en recul (+25,5, +21,7 puis "
          "+16,9 milliers de dollars). Tient aussi sur Alphabet, Nvidia, Amazon et le Russell 2000 : 5 marchés sur 34.",
    rule="heure de New York. Après l'ouverture de 9 h 30, le premier trou de trois bougies dans le sens du départ : à la "
         "hausse, le bas de la troisième bougie est au-dessus du haut de la première ; à la baisse, le miroir. Ordre à cours "
         "limité au milieu du trou, stop au bas de la bougie du milieu (à son haut pour une vente), objectif à 4 fois le "
         "risque, un trade par jour. Nos lectures, que la source ne tranche pas : les trois bougies se suivent sans coupure "
         "et tiennent entre 9 h 30 et 10 h ; « sens du départ » : la troisième bougie clôture au-dessus (achat) ou "
         "au-dessous (vente) de l'ouverture de 9 h 30, un trou dans l'autre sens est ignoré et le suivant attendu ; "
         "l'ordre reste posé jusqu'à la fin de la séance ; sans stop ni objectif touché, sortie à la clôture de 16 h. "
         "L'invalidation « trou entièrement comblé avant l'entrée » ne peut pas jouer avec un ordre posé d'avance : le "
         "cours passe par le milieu avant de combler le trou. Les conditions de la vidéo absentes du test de Trader's "
         "Second Brain (niveaux tracés avant 9 h 30, changement de caractère, gestion à la cassure de structure) ne sont "
         "pas codées. La source ne dit pas la taille des bougies de son test principal (la vidéo parle de 1 ou 5 minutes ; "
         "la page dit seulement que son application rejoue la règle en 1 et 15 minutes) : la règle est jouée en bougies "
         "d'une minute et de 5 minutes (deux fiches) ; trois bougies de 15 minutes ne tiennent pas dans la première "
         "demi-heure. Le moteur annule un trade dont le stop est à moins de 3 écarts achat-vente : avec "
         "un stop d'une seule bougie, des jours sautent. Les jours fériés de la bourse de New York sont retirés, les "
         "séances écourtées à 13 h sont jouées comme les autres. US 500, Wall Street 30, Russell 2000 et Nvidia : contrôles.",
    checked="règles, invalidations et tableau par marché relus sur la page de Trader's Second Brain le 15 décembre 2026 ; la "
            "vidéo n'a pas été ouverte ; taille des bougies, frais et dates du test non publiés.",
    variants={"objectif à 4 fois le risque": {}})

GRAIL = Technique(
    key="graal", name="Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30",
    sources=DAILY, home=("INDICES", "COMMODITIES", "CURRENCIES"), build=holy_grail,
    who="Linda Raschke et Laurence Connors (Street Smarts, 1995) ; version codée différente de Pineify",
    url="https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf",
    claim="Aucun résultat annoncé, ni par le livre ni par Pineify, qui écrit que ses règles n'ont pas été testées.",
    rule="règle du livre, à l'achat (la vente est le miroir). L'ADX(14) est au-dessus de 30 et monte, la bougie entière "
         "au-dessus de la moyenne exponentielle 20 : le marché est « armé ». Première bougie qui touche ensuite la "
         "moyenne (bas au niveau de la moyenne ou dessous) : à partir de la bougie suivante, achat stop au plus haut de la "
         "bougie précédente, redescendu de bougie en bougie tant qu'il n'est pas servi. Stop au plus bas du repli (du "
         "contact à la bougie qui précède l'entrée), objectif au plus haut atteint depuis que l'ADX a passé 30. Stoppé : "
         "une seule réentrée, achat stop au prix de la première entrée. Après un trade, il faut un nouvel armement. Nos "
         "encodages, là où le livre ne chiffre rien : le sens se lit sur la place de la bougie par rapport à la moyenne ; "
         "l'armement tombe si l'ADX repasse sous 30 avant le contact ; l'ordre part le lendemain du contact (dans une "
         "bougie, on ne sait pas si le contact précède le dépassement du haut de la veille) ; pas d'ordre tant que le "
         "haut de la veille n'est pas sous l'objectif, et si une bougie d'après le contact revoit l'objectif sans que "
         "l'ordre ait été servi, ce repli est abandonné ; l'ordre de réentrée est retiré si une bougie clôture sous le creux "
         "enfoncé ; le livre « remonte le stop à mesure des gains » sans dire comment : le stop reste fixe ; le nouvel "
         "armement est exigé après tout trade, gagnant ou non. Comme dans le moteur, un ordre servi en cours de bougie "
         "est compté stoppé si la même bougie descend aussi jusqu'au stop, même quand ce bas a précédé l'entrée : près "
         "d'un trade sur cinq sort ainsi dès sa bougie d'entrée, et sur 2024-2026, où les bougies de 30 minutes donnent "
         "l'ordre des cours, 16 de ces 35 stops en bougies du jour sont faux. La mesure penche donc du côté de la perte. "
         "Seconde version, celle de Pineify, achats seuls : armé "
         "quand l'ADX croise 30 à la hausse avec la clôture au-dessus de la moyenne, la moyenne plus haute que trois "
         "bougies avant et un plus haut de 20 bougies ; dans les dix bougies, une bougie touche la moyenne et clôture "
         "dessus, son haut sous le plus haut atteint depuis l'armement (l'objectif) ; dans les trois suivantes, une "
         "clôture au-dessus du haut de cette bougie : achat à l'ouverture suivante, stop au bas de la bougie du contact "
         "(la source dit un échelon dessous), sortie à la clôture de la cinquième bougie après celle de l'entrée ; une "
         "clôture sous la moyenne, un bas sous celui du contact ou un haut à l'objectif avant l'entrée annulent tout.",
    checked="les six règles du livre relues dans le PDF le 15 décembre 2026 ; la page de Pineify relue en entier (elle ne "
            "publie pas de code) ; aucun test publié d'aucune version.",
    variants={"règle du livre, achats et ventes": {},
              "version de Pineify, achats seuls": {"rule": "pineify"}})

SUPERTREND = Technique(
    key="supertrend", name="Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal",
    sources=DAILY, home=("GOLD",), build=supertrend_flip,
    who="script TradingView « SuperTrend STRATEGY » de KivancOzbilgic, repris par de nombreuses chaînes YouTube ; test "
        "indépendant de Truong Pham (HackerNoon, 7 octobre 2026)",
    url="https://hackernoon.com/the-truth-about-tradingviews-supertrend-strategy-after-67-years-of-backtesting",
    claim="HackerNoon, or, janvier 2020 à septembre 2026, écart payé, nuits non financées. Bougies de 4 heures : 267 trades, "
          "facteur de profit 1,97, mais 1,09 en 2020-2021, 1,02 en 2022-2023 et 3,19 depuis 2024 (97 % du gain). Bougies "
          "de 15 minutes 1,03, d'une heure 1,11, du jour 0,93 (63 trades, perdant). Le NZD/USD perd de 15 minutes à 4 heures.",
    rule="deux lignes à 3 ATR(10) de Wilder de part et d'autre du milieu de la bougie, (haut + bas) / 2 ; la ligne basse ne "
         "peut que monter tant que la tendance monte, la ligne haute ne peut que descendre tant qu'elle baisse. Une bougie "
         "clôture au-dessus de la ligne haute : achat ; sous la ligne basse : vente. Exécution à l'ouverture de la bougie "
         "suivante, position retournée à chaque signal, ni stop ni objectif. Ici sur les bougies du jour, où la source "
         "perd sur l'or ; l'or est la ligne principale, les 24 autres marchés sont des extensions. Le financement des "
         "nuits est compté (la source l'ignore). Ce qui s'écarte : la source joue des cotations Exness, dont la semaine "
         "compte une courte bougie du dimanche soir ; nos bougies du jour n'en ont pas. De janvier 2020 à septembre "
         "2026 elle compte 63 trades sur l'or, nous 46.",
    checked="règle et chiffres relus sur HackerNoon le 15 décembre 2026, découpage par période compris.",
    variants={"ATR 10, multiplicateur 3": {}})

TECHNIQUES = [
    GAP,
    dataclasses.replace(GAP, key="trou_930_5min", step=5, name=GAP.name.replace("d'une minute", "de 5 minutes")),
    Technique(
        key="vwap_tendance", name="Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous",
        sources=("demi-heure", "minute"), home=("US100",), markets=("US100", "US500", "DE40"), build=vwap_trend,
        who="Carlo Zarattini (Concretum) et Andrew Aziz (Bear Bull Traders), article SSRN 4631351 (2023)",
        url="https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/",
        claim="QQQ, janvier 2018 à septembre 2023, « net de commissions », sans écart achat-vente : +671 %, Sharpe 2,1, pire "
              "baisse 9,4 % (le QQQ gardé : +126 %). Réplication publique sur QuantConnect, même période, sans écart : +593 %, "
              "Sharpe 1,75, 24 387 ordres, 17 % de gagnants ; son auteur parle d'un Sharpe d'environ 0,7 hors échantillon et "
              "d'un coût d'équilibre sous 1 point de base par aller-retour.",
        rule="séance de 9 h 30 à 16 h, heure de New York (9 h à 17 h 30 pour l'Allemagne 40). VWAP : moyenne du cours typique "
             "(haut + bas + clôture) / 3 des bougies de la séance, repartie de zéro à l'ouverture, pesée par le volume. La "
             "première bougie est sautée. Ensuite, à chaque clôture de bougie : au-dessus du VWAP, acheteur ; dessous, "
             "vendeur ; exécution à l'ouverture de la bougie suivante, position retournée à chaque croisement, sans stop. À "
             "la minute, bougies d'une minute, à plat à 15 h 59 (une minute avant la clôture). En bougies de 30 minutes : la "
             "même règle, donc bien plus lente, à plat à la clôture. Ce qui s'écarte : l'article n'a pas été lu, la taille "
             "des bougies, la minute d'attente et la sortie à 15 h 59 viennent du code de la réplication ; le volume est "
             "celui du courtier (un nombre de cotations), pas celui de la bourse, d'où la variante sans pondération ; rien "
             "n'est comparable aux chiffres de l'article. Bande morte : un réplicateur n'entre pas tant que le cours est "
             "trop près du VWAP, sans publier la distance ; 0,1 % est notre réglage (au-delà, on se place ; dedans, on "
             "garde la position). Les jours où la bourse est fermée sont retirés (le courtier cote quand même l'indice) ; "
             "les séances écourtées à 13 h, trois par an à New York, sont jouées jusqu'au bout. US 500 et Allemagne 40 : "
             "extensions.",
        checked="chiffres conformes aux pages des auteurs ; règle relue dans le code de la réplication QuantConnect le "
                "15 décembre 2026 (une minute, cours typique pesé par le volume, première bougie sautée, exécution à "
                "l'ouverture suivante, à plat une minute avant la clôture, pas de bande morte) ; le PDF de l'article n'a pas été lu.",
        variants={"VWAP pesé par le volume du courtier": {},
                  "sans pondération": {"weighted": False},
                  "bande morte de 0,1 % autour du VWAP (notre réglage)": {"band": 0.001}}),
    SUPERTREND,
    dataclasses.replace(
        SUPERTREND, key="supertrend_4h", sources=("demi-heure",), markets=("GOLD", "EURUSD", "GBPUSD", "USDJPY"),
        name="Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures",
        rule="la même règle que sur les bougies du jour, sur des bougies de 4 heures refaites à partir des bougies de "
             "30 minutes ; l'ordre part à l'ouverture de la première bougie de 30 minutes qui suit. La source ne dit pas "
             "comment ses bougies de 4 heures sont calées : calées sur minuit UTC, puis sur 22 h UTC. Nos cours vont de 2024 "
             "à 2026, exactement la période où la source trouve tout son gain (facteur de profit 3,19) : seule, cette ligne "
             "ne prouve rien. Les trois devises sont des extensions (la source perd sur le NZD/USD, que nous n'avons pas). "
             "Le financement des nuits est compté.",
        variants={"bougies de 4 heures calées sur minuit UTC": {"hours": 4},
                  "bougies de 4 heures calées sur 22 h UTC": {"hours": 4, "offset": 120}}),
    Technique(
        key="qullamaggie", name="Cassure d'une action meneuse après une consolidation serrée (Qullamaggie)",
        sources=("jour", "seance", "demi-heure"), home=("SHARES",), markets=(*SHARES, "US500"), build=breakout, joint=True,
        who="Kristjan Kullamägi (« Qullamaggie », son site) ; Martin Luk et Mark Minervini (US Investing Championship) ; "
            "modèle de Niv Goren (Stonks Capital, 17 février 2025)",
        url="https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/",
        claim="Kullamägi, déclaré par lui : 25 à 30 % de gagnants, des gains de 10 à 20 fois le risque. Luk en 2024, selon "
              "Financial Wisdom : 104 gagnants, 319 perdants, +15 % contre -3 % en moyenne. Modèle de Stonks Capital, fin 2007 "
              "à 2025 : 19 % par an, pire baisse -21 %, 2 382 trades ; il écrit que le stop d'un ATR et la vente partielle "
              "au troisième jour « ne marchaient pas » et les a changés.",
        rule="nos 8 actions seulement : le tri des meilleures actions du marché, auquel ces traders attribuent l'essentiel du "
             "gain, n'est pas reproductible. Seule la figure d'entrée est jouée. Préparation, lue à la clôture de la veille "
             "sur les bougies du jour. La source dit : hausse de 30 à 100 % en 1 à 3 mois, puis 2 semaines à 2 mois de "
             "consolidation ordonnée, creux de plus en plus hauts, amplitude qui se resserre, le long des moyennes 10 et "
             "20 jours qui montent ; elle ne chiffre rien d'autre. Nos seuils : clôture à 30 % au moins au-dessus du plus "
             "bas des 63 dernières séances ; le plus haut des 42 dernières séances date de plus de 10 séances (c'est le haut "
             "de la consolidation) et vient après ce plus bas (la hausse d'abord, la consolidation ensuite : une action "
             "qui remonte d'un trou sous un ancien sommet n'est pas la figure) ; le plus bas des 5 dernières séances est "
             "au-dessus de celui des 5 précédentes ; "
             "amplitude moyenne des 5 dernières séances sous celle des 20 dernières ; clôture au-dessus des moyennes 10 et "
             "20 jours, toutes deux plus hautes que la veille. Entrée : achat stop au haut de la consolidation, le "
             "lendemain. Stop : la source dit le bas du jour, jamais plus loin qu'une amplitude moyenne ; sur une bougie du "
             "jour, le bas au moment de l'entrée n'est pas connu, le stop est donc à un ATR(14) sous l'entrée, et une "
             "journée de cassure dont le bas est à plus d'un ATR sous l'entrée est comptée stoppée, même si ce bas a "
             "précédé l'entrée (le pire cas, comme le moteur) ; les bougies de 30 minutes n'ont pas ce biais. Sortie : la "
             "source vend un tiers à la moitié après 3 à 5 jours ; ici la moitié à la clôture du troisième jour après "
             "l'entrée, stop du reste remonté au prix d'entrée ; tout est vendu à la première clôture sous la moyenne "
             "10 jours (20 jours en second réglage), dès le jour de l'entrée. En bougies de 30 minutes : achat stop au plus "
             "haut de la première heure (la source cite 1, 5 ou 60 minutes) s'il dépasse le haut de la consolidation, sinon "
             "à ce dernier, après la première heure ; stop au bas du jour au moment de l'entrée, à un ATR au plus. Filtre de "
             "Stonks Capital : seulement si l'US 500 clôture au-dessus de sa moyenne exponentielle 140 jours (bougies du "
             "jour supposées). Non codés : la plage d'ouverture de 5 minutes, la variante de Martin Luk (moyennes "
             "exponentielles 9, 21 et 50 « qui convergent », sans chiffre).",
        checked="page de Kullamägi relue le 15 décembre 2026 (les 100 000 premiers caractères) : figure, entrée, stop et "
                "sortie conformes ; aucun seuil chiffré pour « ordonnée » ou « resserrée » ; compte non audité ; le modèle "
                "de Stonks Capital ne publie ni ses seuils ni ses frais.",
        variants={"sortie sous la moyenne 10 jours": {},
                  "sortie sous la moyenne 20 jours": {"ma": 20},
                  "avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours)": {"filtered": True}}),
    GRAIL,
    dataclasses.replace(GRAIL, key="graal_30min", sources=("demi-heure",), markets=("INDICES", "GOLD", "CURRENCIES"),
                        home=("INDICES", "GOLD", "CURRENCIES"), name=GRAIL.name + " (bougies de 30 minutes)"),
    Technique(
        key="ichimoku", name="Ichimoku : sortie du nuage confirmée par les trois signaux", sources=DAILY,
        home=("CURRENCIES", "CRYPTOCURRENCIES"), build=ichimoku,
        who="script TradingView « Ichimoku Kinko Hyo: Basic Strategy » ; formules de StockCharts ChartSchool",
        url="https://www.tradingview.com/script/XZcsLIEW-Ichimoku-Kinko-Hyo-Basic-Strategy/",
        claim="Aucun résultat annoncé : ni la page du script ni StockCharts ne publient de test.",
        rule="classique ajouté. Réglages usuels 9, 26, 52, décalage de 26 (formules de StockCharts, "
             "https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/ichimoku-cloud). "
             "Tenkan : milieu du plus haut et du plus bas de 9 bougies ; Kijun : de 26 bougies ; le nuage du jour va de la "
             "moyenne de Tenkan et Kijun au milieu des 52 bougies, tous deux calculés il y a 26 bougies. Achat quand les "
             "trois signaux du script sont haussiers à la clôture : clôture au-dessus du nuage, Tenkan au-dessus de Kijun, "
             "clôture au-dessus du cours d'il y a 26 bougies (la « lagging span », qui ne décale rien vers l'avenir) ; vente "
             "sur le miroir ; exécution à l'ouverture suivante. Ligne principale, le réglage par défaut du script : la "
             "position est gardée jusqu'au signal inverse, qui la retourne. Second réglage, la convention usuelle (de "
             "mémoire, sans source fiable) : sortie à l'ouverture qui suit une clôture du mauvais côté de Kijun, et pas "
             "d'entrée tant que la clôture est de ce côté. Ce qui s'écarte : le code du script n'a pas pu être lu, seule sa "
             "description ; exiger les trois signaux à la fois est notre lecture ; bougies du jour seulement, pas de "
             "4 heures. Devises et crypto, où la méthode est la plus suivie, font la ligne principale.",
        checked="description du script et formules de StockCharts lues en ligne le 15 décembre 2026 ; aucun test publié.",
        variants={"gardée jusqu'au signal inverse": {},
                  "sortie sur une clôture du mauvais côté de Kijun (convention)": {"leave": "kijun"}}),
    Technique(
        key="vwap_bandes", name="Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types",
        sources=("demi-heure", "minute"), step=5, home=("US500", "US100"), markets=("US500", "US100"), build=vwap_fade,
        who="CrossTrade (« VWAP Reversion ») ; TradeZella pour les conventions",
        url="https://crosstrade.io/learn/trading-strategies/vwap-reversion",
        claim="Aucun test publié. CrossTrade donne des attentes, pas des mesures : 55 à 65 % de gagnants avec ses filtres "
              "(45 % sans), facteur de profit 1,2 à 1,6, 2 à 5 trades par jour sur le contrat S&P 500.",
        rule="classique ajouté. VWAP de la séance et ses bandes à 2 écarts-types (écart-type du cours typique autour du VWAP, "
             "pesé par le volume). Ligne principale, CrossTrade : une bougie touche la bande basse, sa mèche basse fait plus "
             "de deux fois son corps, elle clôture en hausse : achat à l'ouverture suivante, stop à 1 ATR(14) "
             "sous le bas de cette bougie, objectif au VWAP ; miroir à la vente. Pas de signal dans la première demi-heure, "
             "ni quand l'ADX(14) dépasse 25 ; à plat à 15 h 55. Ce qui s'écarte : la bougie doit aussi clôturer sous le "
             "VWAP (notre garde, pour que l'objectif soit du bon côté) ; l'objectif est le VWAP connu à l'entrée "
             "(le moteur ne déplace pas un objectif), plus une sortie à la clôture d'une bougie qui a rejoint le VWAP du "
             "moment ; les autres filtres de la page (première heure deux fois plus large que d'habitude, annonces "
             "économiques, heures conseillées) ne sont pas codés ; à la minute, bougies de 5 minutes (la page ne nomme que "
             "les 5 minutes de l'ADX) ; en bougies de 30 minutes la règle est bien plus grossière (une douzaine de bougies "
             "par séance, à plat à la clôture) ; volume du courtier, pas celui de la bourse ; ATR et ADX sont calculés sur "
             "les bougies de la séance seule, saut de la nuit compris ; en bougies de 30 minutes le stop est plus loin "
             "que l'objectif dans 19 trades sur 20 ; les jours fériés de New York sont retirés. "
             "Second réglage, les conventions usuelles (de mémoire ; TradeZella en décrit "
             "une proche, https://www.tradezella.com/blog/vwap-trading-strategy) : ordre à cours limité sur la bande à "
             "2 écarts-types connue à l'ouverture de la bougie, stop à 3 écarts-types, objectif au VWAP, pas dans la première "
             "demi-heure ; « pas les jours de tendance » n'a pas de définition sourcée et n'est pas codé.",
        checked="pages de CrossTrade et de TradeZella lues en ligne le 15 décembre 2026 ; aucune ne publie de test.",
        variants={"CrossTrade : bougie de rejet sur la bande, stop à 1 ATR": {},
                  "conventions usuelles : ordre sur la bande, stop à 3 écarts-types": {"rule": "usual"}}),
]

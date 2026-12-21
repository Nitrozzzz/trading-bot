"""Cassures et fausses cassures : Oops de Larry Williams, plage de l'or avant Londres, faux franchissement du plus haut
ou du plus bas de la veille, 80-20 de Raschke, cassure de volatilité de Williams, NR7 et « stretch » de Crabel, écart
d'ouverture comblé, TTM Squeeze, Turtle Soup, points pivots, jour extérieur et jour intérieur, bougies japonaises.

Beaucoup de ces règles posent le soir un ordre pour le lendemain : le niveau de la journée i ne lit que les journées
d'avant et l'ouverture de i. Sur des bougies de 30 minutes, ce niveau vaut pour chaque bougie de la journée."""

from __future__ import annotations

import dataclasses

import numpy as np
import pandas as pd

from .. import universe
from ..lab import join
from ..traders import Bars, Technique, book_of, day_bars, play
from . import indicators as ind

NY = "America/New_York"
DAILY = ("jour", "seance")
US = ("US100", "US500", "US30", "RTY")
INDICES = (*US, "DE40", "FR40", "EU50", "UK100")
SHARES = ("TSLA", "NVDA", "AMD", "PLTR", "COIN", "MSTR", "SMCI", "SHOP")
ALL = ("INDICES", "COMMODITIES", "CURRENCIES", "CRYPTOCURRENCIES", "SHARES")
TICK = 1e-4     # un « tick » de Street Smarts (1995) rapporté au cours : 0,05 point du contrat S&P 500 vers 500 points. Notre conversion.
DAX = 12_000    # niveau moyen du DAX de 2010 à 2025 : sert à rapporter au cours les 15 et 80 points d'Unger. Notre conversion.


# --- Outils communs ------------------------------------------------------------------

def daily(b: Bars) -> Bars:
    """Les journées : les bougies elles-mêmes si ce sont des bougies du jour, sinon une bougie par journée."""
    return b if b.step >= 1440 else day_bars(b)


def by_bar(b: Bars, d: Bars, plan: dict) -> dict:
    """Un plan calculé sur les journées `d`, étalé sur les bougies `b` : le niveau d'une journée vaut pour chacune
    de ses bougies."""
    spot = np.searchsorted(d.day, b.day)
    return {k: (v[spot] if isinstance(v, np.ndarray) else v) for k, v in plan.items()}


def futures_day(b: Bars) -> Bars:
    """Sur les cours à la minute, un indice ou une action cote aussi la nuit et sa journée est le jour civil, dimanche
    soir à part : elle est recoupée de 18 h à 18 h, heure de New York, comme celle des marchés cotés jour et nuit."""
    if b.step >= 30 or b.kind not in ("INDICES", "SHARES"):
        return b
    local = (b.index.tz_convert(NY) + pd.Timedelta(hours=6)).tz_localize(None).normalize()
    return dataclasses.replace(b, day=local.to_numpy().astype("datetime64[D]").astype(np.int64))


def so_far(b: Bars, x: np.ndarray, top: bool) -> np.ndarray:
    """Plus haut (ou plus bas) de x sur les bougies précédentes de la journée, NaN ignorés ; NaN s'il n'y en a pas."""
    s = pd.Series(np.where(np.isnan(x), -np.inf if top else np.inf, x)).groupby(b.day)
    out = (s.cummax() if top else s.cummin()).groupby(b.day).shift().to_numpy()
    return np.where(np.isfinite(out), out, np.nan)


def today(b: Bars) -> tuple[np.ndarray, np.ndarray]:
    """Plus bas et plus haut de la journée connus à l'ouverture de chaque bougie (cette ouverture comprise)."""
    return np.fmin(so_far(b, b.l, top=False), b.o), np.fmax(so_far(b, b.h, top=True), b.o)


def in_session(b: Bars) -> np.ndarray:
    """Vrai sur les bougies de la séance au comptant d'un indice ou d'une action (utile sur les cours à la minute,
    qui cotent aussi la nuit) ; partout pour un marché coté jour et nuit."""
    if b.kind not in ("INDICES", "SHARES"):
        return np.ones(len(b), dtype=bool)
    _, _, _, zone, opens, last = universe.BY_EPIC[b.epic]
    lo, hi = (int(x[:2]) * 60 + int(x[3:]) for x in (opens, last))
    clock = b.local(zone)[1]
    return (clock >= lo) & (clock < hi + 30)


def eve(b: Bars, keep: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Plus haut et plus bas de la journée précédente, pris sur ses bougies `keep`, pour chaque bougie."""
    table = pd.DataFrame({"h": np.where(keep, b.h, np.nan), "l": np.where(keep, b.l, np.nan)}).groupby(b.day).agg({"h": "max", "l": "min"})
    table = table.dropna().shift().reindex(table.index)   # une journée sans bougie gardée (dimanche soir, jour férié) n'est pas une veille
    spot = np.searchsorted(table.index.to_numpy(), b.day)
    return table["h"].to_numpy()[spot], table["l"].to_numpy()[spot]


def once(b: Bars, plan: dict) -> dict:
    """Un ordre stop valable la journée est servi la première fois que le cours le touche. Si le moteur refuse ce
    trade (stop à moins de trois écarts achat-vente), l'ordre est consommé quand même : sans cela il serait rejoué
    plus tard, à l'ouverture d'une bougie déjà au-delà du niveau, à un prix et avec un stop que la règle ne dit pas."""
    hit = (b.h >= plan.get("buy_stop", np.nan)) | (b.l <= plan.get("sell_stop", np.nan))
    spent = so_far(b, hit.astype(float), top=True) > 0
    return {k: (np.where(spent, np.nan, v) if k in ("buy_stop", "sell_stop") else v) for k, v in plan.items()}


def held(b: Bars, plan: dict, days: int = 0, bailout: bool = False) -> dict | None:
    """Des ordres valables la journée, une position gardée plusieurs jours : jusqu'à la première ouverture de séance
    gagnante (`bailout`) ou jusqu'à la clôture de la `days`-ième journée, celle de l'entrée comprise ; le stop fixé à
    l'entrée reste en place. Bougies du jour : le moteur sait le faire, le plan est rendu complété. Bougies de
    30 minutes : le moteur compterait les demi-heures et sortirait à la première demi-heure gagnante ; la journée
    d'entrée est donc jouée par le moteur (une entrée par journée, à la première touche, aucune sur la dernière
    bougie), puis la position est suivie ici, une à la fois. Une exception au pire cas du moteur : quand la bougie
    d'entrée a ouvert au-delà du stop (Oops : la séance ouvre loin sous le plus bas de la veille, puis y remonte),
    le cours qui touche le stop précède l'entrée ; le trade n'y est compté stoppé que si la bougie clôture au-delà."""
    if b.step >= 1440:
        return {**plan, "bailout": bailout, **({"max_bars": days} if days else {})}
    legs = play(b, {**once(b, plan), "last": b.last, "max_per_day": 1})
    if legs is None:
        return None
    first, last, mid = b.first, b.last, (b.tmin + b.tend) // 2
    rows, free = [], 0
    for k, i in enumerate(legs["entry"]):
        if i < free:
            continue
        way, price, j, out, t_out = legs["way"][k], legs["price_in"][k], int(legs["exit"][k]), legs["price_out"][k], legs["out"][k]
        level = plan.get("stop_long" if way > 0 else "stop_short")
        stop = level[i] if level is not None else price - way * plan["stop_dist"][i] if "stop_dist" in plan else np.nan
        early = j == i and legs["why"][k] == "stop" and way * (b.o[i] - stop) <= 0 < way * (b.c[i] - stop)
        if early or (legs["why"][k] == "fin de séance" and days != 1):
            seen, out = 1, None
            for j in range(j + 1, len(b)):
                seen += first[j]
                if (first[j] and bailout and way * (b.o[j] - price) > 0) or way * (b.o[j] - stop) <= 0:
                    out, t_out = b.o[j], b.tmin[j]
                elif way * ((b.l[j] if way > 0 else b.h[j]) - stop) <= 0:
                    out, t_out = stop, mid[j]
                elif last[j] and seen == days:
                    out, t_out = b.c[j], b.tend[j]
                if out is not None:
                    break
            if out is None:   # encore ouverte à la fin des cours : comptée au dernier cours, comme dans le moteur
                out, t_out = b.c[j], b.tend[j]
        rows.append((i, j, way, price, out, legs["minute"][k], t_out))
        free = j + (t_out > b.tmin[j])   # sortie à l'ouverture : la bougie reste jouable
    if not rows:
        return None
    entry, exit_, way, price_in, price_out, t_in, t_out = (np.array(x) for x in zip(*rows))
    return book_of(b, entry, exit_, way, price_in, price_out, t_in, t_out, steps=exit_ - entry + 1)


def narrow(d: Bars, n: int = 1, look: int = 7) -> np.ndarray:
    """Vrai quand l'amplitude des n derniers jours (plus haut moins plus bas) est la plus étroite de toutes les
    fenêtres de n jours prises dans les `look` derniers jours. n = 1, look = 7 : le NR7."""
    span = ind.highest(d.h, n) - ind.lowest(d.l, n)
    return span < ind.shift(ind.lowest(span, look - n))


def linreg_end(x: np.ndarray, n: int) -> np.ndarray:
    """Valeur, sur la dernière bougie, de la droite de régression des n dernières valeurs."""
    k = np.arange(n) - (n - 1) / 2
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        out[n - 1:] = np.lib.stride_tricks.sliding_window_view(x, n) @ (1 / n + k * k[-1] / (k @ k))
    return out


# --- Les règles ----------------------------------------------------------------------

def oops(b: Bars, exit: str | int = "bailout", gap: float = 0.0, stop: str = "unger") -> dict | None:
    d = daily(b)
    low, high = ind.shift(d.l), ind.shift(d.h)
    points = np.full(len(d), 80.0) if b.epic == "DE40" else 80 / DAX * d.c   # 2 000 euros par contrat DAX ; ailleurs, la même part du cours
    risk = 6 * ind.atr(d.h, d.l, d.c, 20) if stop == "atr" else points
    plan = {"buy_stop": np.where(d.o < low * (1 - gap), low, np.nan), "sell_stop": np.where(d.o > high * (1 + gap), high, np.nan),
            "stop_dist": ind.shift(risk)}
    return held(b, by_bar(b, d, plan), bailout=True) if exit == "bailout" else held(b, by_bar(b, d, plan), days=exit)


def gold_range(b: Bars, rule: str = "A", clock: str = "serveur", first: bool = False, width: tuple = (0.0, 0.01), buffer: float = 0.0):
    """Heures du serveur : New York plus 7 heures (UTC+2 l'hiver, UTC+3 l'été, minuit à la clôture de New York),
    l'horloge habituelle des courtiers MetaTrader ; ou l'horloge UTC prise au pied de la lettre. À 30 minutes, les
    heures sont arrondies à la demi-heure (3 h 05 devient 3 h, 18 h 55 devient 19 h)."""
    minute = (b.local(NY)[1] + 420) % 1440 if clock == "serveur" else b.local("UTC")[1]
    start, end, close = (round(x / b.step) * b.step for x in ((180, 480, 1260) if rule == "B" else (185, 365, 1135)))
    inside, live = (minute >= start) & (minute < end), (minute >= end) & (minute < close)
    over = live & ~np.r_[live[1:], False]          # dernière bougie de la fenêtre : tout y est fermé, rien n'y est ouvert
    if rule == "bench":
        return {"buy_open": live & ~ind.shift(live), "last": over}
    high, low = so_far(b, np.where(inside, b.h, np.nan), top=True), so_far(b, np.where(inside, b.l, np.nan), top=False)
    whole = pd.Series(inside).groupby(b.day).cumsum().to_numpy() == (end - start) // b.step   # aucune bougie de la plage ne manque
    size = (high - low) / low
    if rule == "A":
        ok = live & whole & (size >= width[0]) & (size <= width[1])
        up = {"buy_stop": np.where(ok, high, np.nan), "stop_long": 0.99 * high, "last": over, "max_per_day": 1}
        down = {"sell_stop": np.where(ok, low, np.nan), "stop_short": 1.01 * low, "last": over, "max_per_day": 1}
        # un achat et une vente au plus par jour, qui peuvent être ouverts ensemble : les deux sens sont joués à part
        return {**up, **down} if first else join([play(b, up), play(b, down)])
    ok = live & whole & (size >= 0.003) & (size <= 0.016)
    pad = buffer * ind.shift(b.sp)
    up, down = high + pad, low - pad
    stop_long, stop_short = np.maximum(low, 0.994 * up), np.minimum(high, 1.006 * down)
    peak, trough = so_far(b, np.where(live, b.h, np.nan), top=True), so_far(b, np.where(live, b.l, np.nan), top=False)
    return {"buy_stop": np.where(ok, up, np.nan), "sell_stop": np.where(ok, down, np.nan), "stop_long": stop_long, "stop_short": stop_short,
            "target_r": 2.5, "last": over, "max_per_day": 1,   # stop ramené au prix d'entrée une fois 1,5 fois le risque gagné
            "trail_long": np.where(peak >= up + 1.5 * (up - stop_long), up, np.nan),
            "trail_short": np.where(trough <= down - 1.5 * (stop_short - down), down, np.nan)}


def false_break(b: Bars, rule: str = "A", stop: float = 0.0, target: float = 0.0) -> dict:
    """`rule` A (pétrole) : une bougie passe au-dessus du plus haut de la veille et la suivante clôture dessous.
    B (or, DAX) : une bougie clôture au-dessus, la suivante clôture dessous. `stop`, `target` : en unités de prix."""
    keep = in_session(b)
    high, low = eve(b, keep)
    same = keep & ind.shift(keep) & ~b.first
    over, under = (ind.shift(b.h), ind.shift(b.l)) if rule == "A" else (ind.shift(b.c), ind.shift(b.c))
    plan = {"sell_close": same & (over > high) & (b.c < high), "buy_close": same & (under < low) & (b.c > low),
            "last": keep & ~(np.r_[keep[1:], False] & ~b.last)}   # dernière bougie de la séance
    if stop:
        plan["stop_dist"] = np.full(len(b), stop)
    if target:
        plan["target_dist"] = np.full(len(b), target)
    return plan


def eighty_twenty(b: Bars) -> dict:
    d = daily(b)
    span = d.h - d.l
    fell = (d.o >= d.h - 0.2 * span) & (d.c <= d.l + 0.2 * span)     # ouverte dans le haut, clôturée dans le bas
    rose = (d.o <= d.l + 0.2 * span) & (d.c >= d.h - 0.2 * span)
    eve_ = by_bar(b, d, {"fell": ind.shift(fell), "rose": ind.shift(rose), "low": ind.shift(d.l), "high": ind.shift(d.h)})
    low, high = today(b)
    return once(b, {"buy_stop": np.where(eve_["fell"] & (low <= eve_["low"] * (1 - 5 * TICK)), eve_["low"], np.nan),
                    "sell_stop": np.where(eve_["rose"] & (high >= eve_["high"] * (1 + 5 * TICK)), eve_["high"], np.nan),
                    "stop_long": low * (1 - TICK), "stop_short": high * (1 + TICK), "max_per_day": 1, "last": b.last})


def vol_breakout(b: Bars, k: float = 0.5, exit: str = "bailout", after: bool = False) -> dict | None:
    d = daily(b)
    span = ind.shift(d.h - d.l)
    if exit == "open":      # Wang : depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante
        plan = by_bar(b, d, {"buy_stop": ind.shift(d.c) + k * span})
        return {**plan, "exit_long_open": b.first, "max_per_day": 1}
    ok = ind.shift(narrow(d) | ((d.h < ind.shift(d.h)) & (d.l > ind.shift(d.l)))) if after else True
    up, down = np.where(ok, d.o + k * span, np.nan), np.where(ok, d.o - k * span, np.nan)
    if exit == "session":   # WH SelfInvest : objectif et stop à deux fois la distance de cassure, tout fermé en fin de séance
        return once(b, {**by_bar(b, d, {"buy_stop": up, "sell_stop": down, "stop_dist": 2 * k * span, "target_dist": 2 * k * span}),
                        "last": b.last, "max_per_day": 1})
    return held(b, by_bar(b, d, {"buy_stop": up, "sell_stop": down, "stop_long": down, "stop_short": up}), bailout=True)


def stretch(b: Bars, n: int = 1, look: int = 7) -> dict | None:
    d = daily(b)
    reach = ind.shift(2 * ind.sma(np.minimum(d.h - d.o, d.o - d.l), 10))
    setup = ind.shift(narrow(d, n, look))
    up, down = np.where(setup, d.o + reach, np.nan), np.where(setup, d.o - reach, np.nan)
    return held(b, by_bar(b, d, {"buy_stop": up, "sell_stop": down, "stop_long": down, "stop_short": up}), days=10)


def nr7_close(b: Bars) -> dict:
    return {"buy_close": narrow(b), "exit_long": b.c > ind.shift(b.h)}


def nr7_figure(b: Bars, entry: str = "close") -> dict:
    """La figure de Bulkowski : les 7 jours qui finissent par le NR7. Elle vaut jusqu'à la première sortie, ou
    jusqu'au NR7 suivant."""
    found = narrow(b)
    keep = lambda x: pd.Series(np.where(found, x, np.nan)).ffill().to_numpy()
    top, bottom = keep(ind.highest(b.h, 7)), keep(ind.lowest(b.l, 7))
    figure, aim = np.cumsum(found), top + 2 * (top - bottom)
    if entry == "stop":     # tableaux 4 à 6 : ordre stop au-dessus de la figure tant qu'aucun cours n'en est sorti
        broken = pd.Series((b.h > top) | (b.l < bottom)).groupby(figure).cumsum().to_numpy() > 0
        # une ouverture déjà au-delà de l'objectif : pas d'entrée (le moteur sortirait à l'objectif, sous le prix d'achat)
        return {"buy_stop": np.where(ind.shift(broken) | (b.o >= ind.shift(aim)), np.nan, ind.shift(top)),
                "stop_long": ind.shift(bottom), "target_long": ind.shift(aim)}
    out = (b.c > top) | (b.c < bottom)
    first = out & (pd.Series(out).groupby(figure).cumsum().to_numpy() == 1)      # première clôture hors de la figure
    aim, floor = ind.shift(aim), ind.shift(bottom - 2 * (top - bottom))
    return {"buy_open": ind.shift(first & (b.c > top)) & (b.o < aim), "sell_open": ind.shift(first & (b.c < bottom)) & (b.o > floor),
            "stop_long": ind.shift(bottom), "stop_short": ind.shift(top), "target_long": aim, "target_short": floor}


def gap_fade(b: Bars, part: float = 1.0, small: float = 0.0, inside: bool = False) -> dict:
    before = ind.shift(b.c)
    gap = b.o - before
    ok = np.ones(len(b), dtype=bool)
    if small:
        ok &= np.abs(gap) < small * ind.shift(ind.atr(b.h, b.l, b.c, 14))
    if inside:
        ok &= (b.o < ind.shift(b.h)) & (b.o > ind.shift(b.l))
    aim = b.o - part * gap
    return {"sell_open": ok & (gap > 0), "buy_open": ok & (gap < 0), "target_long": aim, "target_short": aim, "max_bars": 1}


def squeeze(b: Bars) -> dict:
    h, l, c = b.h, b.l, b.c
    mid, wide = ind.sma(c, 20), 2 * ind.stdev(c, 20)                    # bandes de Bollinger
    center, reach = ind.ema(c, 20), 1.5 * ind.atr(h, l, c, 20)          # canaux de Keltner
    on = (mid + wide < center + reach) & (mid - wide > center - reach)
    fire = ~on & ind.shift(on)                                          # première bougie hors compression
    mom = linreg_end(c - ((ind.highest(h, 20) + ind.lowest(l, 20)) / 2 + mid) / 2, 20)
    up, down = mom > ind.shift(mom), mom < ind.shift(mom)
    run = pd.DataFrame({"l": np.where(on, l, np.nan), "h": np.where(on, h, np.nan)}).groupby(np.cumsum(~on))   # chaque compression
    return {"buy_close": fire & (mom > 0) & up, "sell_close": fire & (mom < 0) & down,
            "stop_long": ind.shift(run["l"].cummin().to_numpy()), "stop_short": ind.shift(run["h"].cummax().to_numpy()),
            "exit_long": down & ind.shift(down), "exit_short": up & ind.shift(up)}


def turtle_soup(b: Bars, days: int = 4) -> dict | None:
    """Bougies de 30 ou de 5 minutes : l'ordre n'existe qu'une fois le cours passé sous l'ancien plus bas de 20 jours."""
    b = futures_day(b)
    d = daily(b)
    floor, roof = ind.shift(ind.lowest(d.l, 20)), ind.shift(ind.highest(d.h, 20))        # extrêmes des 20 journées d'avant
    old = by_bar(b, d, {"floor": np.where(ind.shift(ind.lowest(d.l, 3)) > floor, floor, np.nan),    # vieux d'au moins 4 séances
                        "roof": np.where(ind.shift(ind.highest(d.h, 3)) < roof, roof, np.nan)})
    low, high = today(b)
    plan = {"buy_stop": np.where(low < old["floor"], old["floor"] * (1 + 5 * TICK), np.nan),
            "sell_stop": np.where(high > old["roof"], old["roof"] * (1 - 5 * TICK), np.nan),
            "stop_long": low * (1 - TICK), "stop_short": high * (1 + TICK)}
    return held(b, plan, days=days)


def turtle_plus(b: Bars, days: int = 4, stop: str = "atr") -> dict | None:
    d = daily(b)
    if stop == "book" and d is b:   # le plus bas du jour 2 au moment de l'ordre ne se lit pas sur une bougie du jour
        return None
    floor, roof = ind.shift(ind.lowest(d.l, 20)), ind.shift(ind.highest(d.h, 20))
    buy = (d.l < floor) & (ind.shift(ind.lowest(d.l, 2)) > floor) & (d.c <= floor)       # jour 1 ; ancien plus bas vieux d'au moins 3 séances
    sell = (d.h > roof) & (ind.shift(ind.highest(d.h, 2)) < roof) & (d.c >= roof)
    eve_ = by_bar(b, d, {"buy_stop": ind.shift(np.where(buy, floor, np.nan)), "sell_stop": ind.shift(np.where(sell, roof, np.nan)),
                         "low": ind.shift(d.l), "high": ind.shift(d.h), "stop_dist": ind.shift(6 * ind.atr(d.h, d.l, d.c, 20))})
    plan = {"buy_stop": eve_["buy_stop"], "sell_stop": eve_["sell_stop"]}
    if stop == "atr":
        plan["stop_dist"] = eve_["stop_dist"]
    else:                   # un tick sous le plus bas des jours 1 et 2, ce dernier tel qu'il est connu à l'ouverture de la bougie
        low, high = today(b)
        plan["stop_long"], plan["stop_short"] = np.minimum(eve_["low"], low) * (1 - TICK), np.maximum(eve_["high"], high) * (1 + TICK)
    return held(b, plan, days=days)


def pivots(b: Bars, rule: str = "fade") -> dict:
    d = daily(b)
    eve_ = by_bar(b, d, {"h": ind.shift(d.h), "l": ind.shift(d.l), "c": ind.shift(d.c), "o": d.o})
    p = (eve_["h"] + eve_["l"] + eve_["c"]) / 3
    r1, s1, r2, s2 = 2 * p - eve_["l"], 2 * p - eve_["h"], p + eve_["h"] - eve_["l"], p - eve_["h"] + eve_["l"]
    if rule == "fade":      # la journée ouvre entre S1 et R1 : vente sur R1, achat sur S1, retour au pivot
        calm = (eve_["o"] > s1) & (eve_["o"] < r1)
        return {"sell_limit": np.where(calm, r1, np.nan), "buy_limit": np.where(calm, s1, np.nan), "stop_short": r2, "stop_long": s2,
                "target_long": p, "target_short": p, "max_per_day": 1, "last": b.last}
    before = np.where(b.first, b.o, ind.shift(b.c))
    return {"buy_close": (b.c > r1) & (before <= r1), "sell_close": (b.c < s1) & (before >= s1), "stop_long": p, "stop_short": p,
            "target_long": r2, "target_short": s2, "max_per_day": 1, "last": b.last}


def outside_day(b: Bars, lower_open: bool = True, skip: int | None = 3) -> dict:
    signal = ind.shift((b.h > ind.shift(b.h)) & (b.l < ind.shift(b.l)) & (b.c < ind.shift(b.l)))
    if lower_open:
        signal = signal & (b.o < ind.shift(b.c))
    if skip is not None:
        signal = signal & (ind.weekday(b) != skip)
    return {"buy_open": signal, "stop_dist": 80 / DAX * ind.shift(b.c), "bailout": True}


def inside_day(b: Bars, r: float = 1.0) -> dict:
    inside = (b.h < ind.shift(b.h)) & (b.l > ind.shift(b.l))
    up, down = ind.shift(np.where(inside, b.h, np.nan)), ind.shift(np.where(inside, b.l, np.nan))      # ordres du lendemain seulement
    return {"buy_stop": up, "sell_stop": down, "stop_long": down, "stop_short": up, "target_r": r}


def candles(b: Bars, pattern: str = "engulfing", trend: bool = True, stop: bool = False, side: int = 1) -> dict:
    o, h, l, c = b.o, b.h, b.l, b.c
    o1, c1 = ind.shift(o), ind.shift(c)
    quick, slow = ind.shift(ind.sma(c, 10)), ind.sma(c, 200)
    if pattern == "hammer":
        body = np.abs(c - o)
        signal, edge = (body > 0) & (np.minimum(o, c) - l >= 2 * body) & (h - np.maximum(o, c) <= 0.1 * (h - l)) & (c1 < quick), l
    elif side > 0:
        signal, edge = (c1 < o1) & (c > o) & (c > o1) & (o < c1) & (c1 < quick), np.minimum(l, ind.shift(l))
    else:
        signal, edge = (c1 > o1) & (c < o) & (c < o1) & (o > c1) & (c1 > quick), np.maximum(h, ind.shift(h))
    if trend:
        signal = signal & ((c > slow) if side > 0 else (c < slow))
    plan = {"buy_close" if side > 0 else "sell_close": signal, "max_bars": 10}
    if stop:
        plan["stop_long" if side > 0 else "stop_short"] = edge
    return plan


FUTURES = ("INDICES", "COMMODITIES", "CURRENCIES")
WIDE = ("INDICES", "GOLD", "OIL_CRUDE", "EURUSD")   # indices à l'ouverture de la bourse, et trois marchés jour et nuit en contrôle

TECHNIQUES = [
    Technique(
        key="oops", family="cassures", name="Oops de Larry Williams : l'écart d'ouverture qui échoue", sources=("demi-heure",),
        home=("DE40",), markets=(*INDICES, *SHARES), build=oops,
        who="Larry Williams ; rejoué par Andrea Unger (Unger Academy, 4 juin 2025) et par Oxfordstrat",
        url="https://ungeracademy.com/?p=7737",
        claim="Unger, contrat DAX, 2010 à mi-2025 : tout écart, environ 163 000 euros nets, pire baisse 45 000, 230 euros par "
              "trade ; écart d'au moins 15 points, 400 euros par trade ; l'achat nettement meilleur que la vente ; en perte en "
              "2023, 2024 et 2025. Oxfordstrat (https://oxfordstrat.com/?p=4503), 42 contrats à terme, 1980-2011 : note D, la "
              "plus basse.",
        rule="la séance ouvre sous le plus bas de la séance de la veille : achat stop à ce plus bas, valable la journée. Elle "
             "ouvre au-dessus du plus haut de la veille : vente stop à ce plus haut. Ligne principale (Unger) : sortie à la "
             "première ouverture de séance où le trade gagne, stop de 2 000 euros par contrat, soit 80 points de DAX : 80 "
             "points tels quels sur l'Allemagne 40 ; sur les autres marchés, la même part du cours pour un DAX à 12 000, son "
             "niveau moyen de 2010 à 2025, soit 0,67 % de la clôture de la veille (notre conversion). Le second réglage "
             "d'Unger, un écart d'au moins 15 points (0,125 % du cours), est codé (réglage gap) "
             "mais n'est pas une ligne mesurée : les cours fabriqués des tests n'ont aucun écart de cette taille. "
             "Oxfordstrat : sortie à la clôture du jour d'entrée, ou du cinquième jour (n = 1 et n = 5 de son « n-ième jour à "
             "la clôture », balayé de 1 à 40 ; compter le jour d'entrée comme le premier est notre lecture), stop à 6 "
             "ATR(20) de la veille. Cette règle n'a de "
             "sens que sur une vraie ouverture de bourse : elle n'est pas jouée sur les bougies de minuit à minuit. Elle "
             "n'est pas jouée non plus sur les bougies de séance, qui couvrent la même période : un plus bas du jour sous le "
             "stop y compterait comme un stop même s'il précède l'entrée. Bougies de 30 minutes : l'entrée est servie dans "
             "la demi-heure qui touche le niveau (pas dans la dernière de la séance), la position est ensuite suivie de "
             "séance en séance. Quand cette demi-heure passe aussi au-delà du stop, on ne sait pas lequel est venu d'abord "
             "et le pire est compté, un stop (26 trades sur 185 sur l'Allemagne 40, dont 9 sûrs : la bougie clôture au-delà "
             "du stop) ; ce pire cas noircit le résultat. Une exception : si la demi-heure a ouvert au-delà du stop (la "
             "séance ouvre plus de 80 points sous le plus bas de la veille, puis y remonte), le cours qui touche le stop "
             "précède l'entrée, et le trade n'est compté stoppé que si la bougie clôture au-delà (10 trades sur 185 "
             "échappent ainsi à un stop que le moteur aurait compté). Unger joue la séance du contrat, "
             "de 8 h à 22 h ; ici la séance au comptant. Les autres indices et les actions sont des extensions.",
        checked="règles, stop, séance et chiffres des deux scénarios d'Unger confirmés, ainsi que la baisse depuis 2022 ; ses "
                "frais ne sont pas dits ; les statistiques d'Oxfordstrat sont dans des images.",
        variants={"Unger : première ouverture gagnante, stop de 80 points de DAX": {},
                  "Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20)": {"exit": 1, "stop": "atr"},
                  "Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20)": {"exit": 5, "stop": "atr"}}),
    Technique(
        key="or_londres", family="cassures", name="Plage de l'or avant Londres", sources=("demi-heure", "minute"), step=5,
        home=("GOLD",), markets=("GOLD", "SILVER", "EURUSD", "GBPUSD"), build=gold_range,
        who="Rene Balke (YouTube, 5 août 2025), rejoué par Trader's Second Brain ; Shanawaz Pinjori (blog MQL5, 13 octobre "
            "2026, vendeur du robot « Gold London Range Breakout »)",
        url="https://traderssecondbrain.com/strategies/gold-time-range-breakout",
        claim="Trader's Second Brain, règle de Balke, or, trois ans : 793 trades, 54 % de gagnants, facteur de profit 1,40, "
              "+128 %, pire baisse -13,5 %. Pinjori (https://www.mql5.com/en/blogs/post/777540), or, janvier 2023 à septembre "
              "2026 : 715 trades, facteur de profit 1,38, pire baisse 17,3 % ; 1,61 sur 157 trades en 2026. Contre-exemple : la "
              "même idée sur le GBP/USD, 2016-2026, -60 %, facteur de profit 0,72 (Backtrex).",
        rule="A (Balke) : plage = plus haut et plus bas de 3 h 05 à 6 h 05, heure du serveur ; ensuite achat stop au plus haut "
             "et vente stop au plus bas, stop à 1 % du prix d'entrée, pas d'objectif, tout est fermé à 18 h 55 ; journée "
             "sautée si la plage dépasse 1 % ; un achat et une vente au plus par jour, joués à part parce qu'ils peuvent "
             "être ouverts ensemble chez la source. Deux ajouts non confirmés (résumé automatique de la vidéo), chacun à "
             "part : seule la première cassure est jouée ; plage entre 0,15 et 0,85 % du cours. B (Pinjori) : plage de 3 h à "
             "8 h ; à 8 h, achat stop au-dessus et vente stop au-dessous, le premier servi annule l'autre, un trade par "
             "jour ; stop de l'autre côté de la plage, plafonné à 0,6 % ; objectif à 2,5 fois le risque ; stop ramené au "
             "prix d'entrée une fois 1,5 fois le risque gagné (dès la bougie suivante) ; fermé à 21 h ; journée sautée si la "
             "plage fait moins de 0,30 % ou plus de 1,60 %. La « petite marge » de Pinjori n'est pas chiffrée : zéro, puis un "
             "écart achat-vente. Aucune source ne donne le fuseau du serveur : l'horloge habituelle des courtiers MetaTrader "
             "est supposée (New York plus 7 heures, soit UTC+2 l'hiver et UTC+3 l'été, deux heures de plus qu'à Londres), "
             "et les mêmes heures sont rejouées en UTC. Bougies de 30 minutes : 3 h 05, 6 h 05 et 18 h 55 deviennent 3 h, "
             "6 h et 19 h ; à la minute (bougies de 5 minutes) les heures sont exactes. Une journée dont une bougie de la "
             "plage manque est sautée. Contrôle : l'or simplement acheté à la fin de la plage A et vendu à 18 h 55. Nos cours "
             "de 2024 à 2026 sont la période de test des sources et celle de la hausse de l'or : seuls les ventes, le "
             "contrôle et les autres marchés (argent, EUR/USD, GBP/USD, des extensions) apprennent quelque chose.",
        checked="règles et chiffres confirmés pour les deux versions ; ni fuseau du serveur, ni écart achat-vente, ni dates "
                "de test chez Trader's Second Brain ; « compte réel vérifié » n'est qu'un titre de vidéo.",
        variants={"A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur": {},
                  "A, horloge UTC": {"clock": "UTC"},
                  "A, première cassure seulement (non confirmé)": {"first": True},
                  "A, plage entre 0,15 et 0,85 % (non confirmé)": {"width": (0.0015, 0.0085)},
                  "B (Pinjori) : plage de 3 h à 8 h, heure du serveur": {"rule": "B"},
                  "B, horloge UTC": {"rule": "B", "clock": "UTC"},
                  "B, marge d'un écart achat-vente": {"rule": "B", "buffer": 1.0},
                  "contrôle : acheté à la fin de la plage A, vendu à 18 h 55": {"rule": "bench"}}),
    Technique(
        key="faux_veille_petrole", family="cassures", name="Faux franchissement du plus haut ou du plus bas de la veille (pétrole)",
        sources=("demi-heure",), home=("OIL_CRUDE",), markets=("OIL_CRUDE",), build=false_break,
        who="Andrea Unger (Unger Academy, article repris par Benzinga le 5 mai 2025)", url="https://benzinga.com/z/45202553",
        claim="Contrat pétrole, bougies de 30 minutes, 2010-2024, frais non précisés : règle de base 2 989 trades, 33 dollars par trade "
              "(environ 0,05 % du contrat, la taille de notre écart achat-vente) ; 64 avec le filtre de volume ; 78 avec stop "
              "à 1 400 dollars et objectif à 1 800 ; 98 avec un filtre de figure au coefficient non publié.",
        rule="bougies de 30 minutes, journée de 18 h à 17 h (New York). Une bougie passe au-dessus du plus haut de la veille "
             "et la bougie suivante clôture dessous : vente à cette clôture. Miroir à l'achat sous le plus bas de la veille. "
             "Stop à 1,50 dollar le baril (1 500 dollars par contrat de 1 000 barils), tout est fermé à la fin de la journée "
             "(17 h), aucune entrée dans la dernière bougie. Second réglage, optimisé par la source : stop à 1,40 dollar, "
             "objectif à 1,80. La source ne dit pas si l'entrée se fait à la clôture de la bougie ou à l'ouverture suivante "
             "(c'est le même cours à l'écart près), ni si « repasse dessous » est une clôture : c'est notre lecture. Le "
             "filtre de volume (volume de la bougie de cassure sous sa moyenne de 15 bougies) n'est pas codé : nos bougies de "
             "pétrole n'ont pas de volume. Le filtre de figure n'est pas publié en entier.",
        checked="règles du pétrole et tous les chiffres confirmés ; résultats du promoteur, optimisés sur les mêmes données.",
        variants={"règle de base, stop à 1,50 dollar": {"stop": 1.5},
                  "stop à 1,40 dollar et objectif à 1,80 (optimisés par la source)": {"stop": 1.4, "target": 1.8}}),
    Technique(
        key="faux_veille", family="cassures", name="Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40)",
        sources=("demi-heure", "minute"), step=15, home=("GOLD", "DE40"), markets=("GOLD", "DE40"), build=false_break,
        who="Andrea Unger (Unger Academy, stratégies à contre-tendance sur l'or et le DAX)",
        url="https://ungeracademy.com/blog/intraday-strategies-on-gold-that-trade-against-the-trend-or-or-rules-performance",
        claim="Or, bougies de 15 minutes : environ 135 dollars par trade, hors échantillon depuis 2018, sans tableau ; les "
              "frais ne sont pas précisés pour cette règle. DAX : « marche plutôt bien », sans chiffre.",
        rule="une bougie clôture au-dessus du plus haut de la veille, puis la première bougie qui clôture dessous : vente à "
             "cette clôture. Miroir à l'achat sous le plus bas de la veille. Tout est fermé à la fin de la journée, aucune entrée "
             "dans la dernière bougie. La source ne publie ni stop, ni objectif, ni fenêtre horaire : sans stop ni objectif, "
             "toute la séance (notre choix, pour ne rien inventer). Or : journée de 18 h à 17 h, New York (la source ne dit "
             "pas où elle coupe la journée). Allemagne 40 : séance au comptant de 9 h à 17 h 30, veille et jour ; la source "
             "joue le contrat, coté plus longtemps. Bougies de 15 minutes sur les cours à la minute (celles de la source), "
             "de 30 minutes sinon. Le résultat par heure d'entrée, demandé par la relecture, n'est pas dans ce tableau.",
        checked="la page, transcription d'une vidéo, décrit l'entrée en termes généraux (cassure du plus haut de la veille "
                "puis retour dessous) : « clôture au-dessus puis clôture dessous » est la lecture de la relecture ; stop, "
                "objectif et fenêtre non publiés, aucun tableau : des affirmations non vérifiées.",
        variants={"clôture au-dessus puis clôture dessous, sans stop": {"rule": "B"}}),
    Technique(
        key="raschke_80_20", family="cassures", name="80-20 de Linda Raschke", sources=("demi-heure",),
        home=("INDICES", "GOLD", "OIL_CRUDE"), markets=("INDICES", "GOLD", "OIL_CRUDE"), build=eighty_twenty,
        who="Linda Raschke et Laurence Connors (Street Smarts, 1995)",
        url="https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf",
        claim="Le livre ne donne aucune statistique.",
        rule="la veille a ouvert dans les 20 % du haut de son amplitude et clôturé dans les 20 % du bas. Aujourd'hui, une fois "
             "le cours passé d'au moins 5 ticks sous le plus bas de la veille (le livre dit 5 à 15, à titre indicatif), achat "
             "stop au plus bas de la veille ; stop « près du plus bas du jour », dit le livre : un tick sous le plus bas du "
             "jour connu à ce moment, comme pour Turtle Soup (notre chiffrage) ; sortie à la clôture "
             "du jour, aucune entrée dans la dernière bougie. L'ordre est consommé à sa première touche, même si le trade "
             "est refusé parce que le stop est à moins de trois écarts achat-vente. Miroir à la vente. Un tick est compté 0,01 % du cours (0,05 "
             "point du contrat S&P 500 de 1995, vers 500 points : notre conversion). Le stop remonté à la main pour protéger "
             "le gain n'est pas codé. Le livre parle de la séance de jour : c'est le cas pour les indices ; l'or et le "
             "pétrole sont joués sur la journée de 18 h à 17 h (New York). Deux limites des bougies de 30 minutes, qui "
             "noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit le passage sous le plus bas, si "
             "bien qu'un retour dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (26 % "
             "des entrées sur nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas "
             "lequel est venu d'abord et le moteur compte un stop (32 % des trades). Des bougies plus fines trancheraient.",
        checked="règles conformes au livre.",
        variants={"réglages du livre, 5 ticks": {}}),
    Technique(
        key="cassure_volatilite", family="cassures", name="Cassure de volatilité de Larry Williams", sources=("jour", "seance", "demi-heure"),
        home=("INDICES",), markets=WIDE, build=vol_breakout,
        who="Larry Williams (Long-Term Secrets to Short-Term Trading, chapitre 4) ; script TradingView de Jayadev Rana ; "
            "article de Michael Wang",
        url="https://www.tradingview.com/script/ZHInQrDP-Larry-Williams-Volatility-Breakout-Jayadev-Rana/",
        claim="Aucun résultat chiffré lisible dans les sources.",
        rule="niveau haut = ouverture du jour + k fois l'amplitude de la veille (plus haut moins plus bas), niveau bas = "
             "ouverture - k fois cette amplitude ; achat stop en haut, vente stop en bas, un signal par jour. Ligne principale "
             "(script de Rana) : k = 0,5, sortie à la première ouverture de journée où le trade gagne (une option du script), "
             "stop au niveau opposé (le script place son stop à un multiple de l'amplitude sous l'entrée, multiple "
             "illisible sur sa page : le niveau opposé, soit 1 fois l'amplitude, est la lecture de la relecture). Wang "
             "(https://www.tradingview.com/chart/TSLA/vlvAMwqN-Volatility-Breakout-Trading-Explained/) : achat seul au-dessus "
             "de la clôture de la veille + 0,6 fois l'amplitude, vente à l'ouverture du lendemain, sans stop. Filtre du "
             "script, facultatif : seulement après une barre « étroite ou intérieure », lue ici NR7 ou jour intérieur (la page "
             "ne nomme pas le NR7). Le chapitre de Williams n'a pas été lu. Ouverture du "
             "jour : celle de la bourse sur les bougies de séance et de 30 minutes ; minuit UTC sur les bougies du courtier depuis 2019 environ "
             "(avant, la bourse : voir « Comment lire »), ce qui n'est pas l'ouverture de la bourse (mesure grossière sur 12 ans) ; 18 h à New York (17 h pour l'euro) "
             "pour l'or, le pétrole et l'EUR/USD, notre choix, la source n'en dit rien. Quand les deux niveaux sont touchés le même "
             "jour, c'est une perte quel que soit l'ordre (le stop est le niveau opposé) : les bougies du jour suffisent.",
        checked="réglages conformes à chaque page ; aucune source ne montre de résultat lisible ; k et le prix de référence "
                "changent d'une source à l'autre.",
        variants={"k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana)": {},
                  "k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang)": {"k": 0.6, "exit": "open"},
                  "k = 0,5, seulement après un NR7 ou un jour intérieur": {"after": True}}),
    Technique(
        key="cassure_volatilite_seance", family="cassures", name="Cassure de volatilité, version WH SelfInvest dans la séance",
        sources=("demi-heure",), home=("DE40", "US30", "US100", "US500", "FR40"), markets=WIDE, build=vol_breakout,
        who="WH SelfInvest (stratégie gratuite « Volatility Break-out Larry Williams »)",
        url="https://www.whselfinvest.de/en-de/trading-platform/free-trading-strategies/tradingsystem/56-volatility-break-out-larry-williams-free",
        claim="Tests « sur plusieurs années » sur DAX, Dow, Nasdaq, S&P 500, CAC 40 et Bund : « aucun n'est négatif », chiffres "
              "dans des images seulement.",
        rule="niveaux = ouverture du jour plus et moins 0,25 fois l'amplitude de la veille ; achat stop en haut, vente stop en "
             "bas, un signal par jour ; objectif et stop à 2 fois la distance de cassure (soit 0,5 fois l'amplitude de la "
             "veille : la page dit « 2 fois la taille de la plage de cassure », lue ainsi) ; sinon fermé à la fin de la "
             "séance, aucune entrée dans la dernière bougie. La source ferme à 21 h 59 et part de l'ouverture de 14 h 30 ou "
             "15 h 30 pour les marchés américains ; ici la séance au comptant de chaque indice (17 h 30 pour l'Europe). Elle "
             "joue en bougies de 5 minutes, ici 30. Or, pétrole et EUR/USD : journée de 18 h (17 h) à New York, notre choix.",
        checked="réglages conformes à la page ; aucun chiffre lisible.",
        variants={"k = 0,25, objectif et stop à 2 fois la distance, fin de séance": {"k": 0.25, "exit": "session"}}),
    Technique(
        key="nr7_stretch", family="cassures", name="NR7 et « stretch » de Crabel", sources=("jour", "seance", "demi-heure"),
        home=FUTURES, build=stretch,
        who="Toby Crabel (Day Trading with Short Term Price Patterns and Opening Range Breakout), rejoué par Oxfordstrat",
        url="https://oxfordstrat.com/trading-strategies/narrow-range/",
        claim="Oxfordstrat, 42 contrats à terme, 1980 à février 2013 : note C (chiffres dans des images).",
        rule="jour de préparation : l'amplitude des N derniers jours est la plus étroite des fenêtres de N jours des 20 "
             "derniers jours. Deux réglages fixés : N = 1 sur 7 jours (le NR7 classique) et N = 4 sur 20 jours ; Oxfordstrat "
             "balaie N de 2 à 19. Le lendemain : « stretch » = 2 fois la moyenne sur 10 jours du plus petit de (plus haut - "
             "ouverture) et (ouverture - plus bas) ; achat stop à l'ouverture + stretch, vente stop à l'ouverture - stretch ; "
             "le premier touché fait la position, l'autre niveau devient son stop ; sortie à la clôture du dixième jour, "
             "celui de l'entrée compris (Oxfordstrat dit « n-ième jour », n = 10 : compter le jour d'entrée est notre "
             "lecture). Les deux niveaux touchés le même jour sur des bougies du jour : une perte, comme "
             "chez Oxfordstrat. Son stop de secours à 6 ATR(20) n'est pas codé : l'autre niveau est toujours plus près. "
             "Ouverture du jour : minuit UTC sur les bougies du courtier depuis 2019 environ, la bourse avant et sur les autres.",
        checked="Oxfordstrat teste l'amplitude étroite de N jours de Crabel, pas le NR7 lui-même ; chiffres dans des images.",
        variants={"NR7 : le jour le plus étroit de 7": {},
                  "4 jours les plus étroits de 20": {"n": 4, "look": 20}}),
    Technique(
        key="nr7_cloture", family="cassures", name="NR7 acheté à la clôture", sources=DAILY, home=("US500",), markets=("INDICES",),
        build=nr7_close,
        who="Quantified Strategies", url="https://quantifiedstrategies.substack.com/p/nr7-trading-strategy-the-narrow-range-b35",
        claim="Règle donnée pour le SPY depuis 1993, sans aucun chiffre dans le texte ; sur le GLD (règles payantes) : 445 "
              "trades, +0,3 % par trade.",
        rule="l'amplitude du jour est la plus étroite des 7 derniers jours : achat à la clôture ; vente à la première clôture "
             "au-dessus du plus haut de la veille. Achat seul, sans stop. Les autres indices sont des extensions.",
        checked="règle lue sur la page ; aucun chiffre pour le SPY.",
        variants={"NR7, vente au-dessus du plus haut de la veille": {}}),
    Technique(
        key="nr7_figure", family="cassures", name="NR7 de Bulkowski : sortie de la figure de 7 jours", sources=DAILY,
        home=("SHARES",), markets=("SHARES", "INDICES"), build=nr7_figure,
        who="Thomas Bulkowski (ThePatternSite)", url="https://thepatternsite.com/nr7.html",
        claim="1 201 actions, 1990-2013, 29 021 trades de 10 000 dollars : sortie par le haut en marché haussier +78,79 dollars "
              "nets, 57 % de gagnants ; les trois autres cas perdent. Avec objectif à deux hauteurs : l'action moyenne fait "
              "mieux que la figure en tendance haussière (138 dollars contre 116).",
        rule="figure = les 7 jours qui finissent par un NR7 (amplitude plus étroite que celle des six jours d'avant) ; haut et "
             "bas de la figure = plus haut et plus bas de ces 7 jours, hauteur = l'écart entre les deux. Première clôture "
             "au-dessus du haut : achat à l'ouverture suivante, objectif au haut plus deux hauteurs, stop au bas de la "
             "figure. Miroir à la vente sous le bas. La figure vaut jusqu'à sa première sortie ou jusqu'au NR7 suivant. La "
             "relecture parlait du haut de la bougie NR7 : la page dit bien les 7 jours. La source mesure l'entrée à "
             "l'ouverture jusqu'au sommet suivant, connu après coup ; l'objectif et le stop viennent de ses tableaux 4 à 6, "
             "dont la seconde ligne reprend l'entrée : ordre stop au-dessus du haut de la figure tant qu'aucun cours n'en "
             "est sorti, achats seuls. Pas d'entrée si la journée ouvre déjà au-delà de l'objectif. Le centime de marge est "
             "ignoré. Les indices sont une extension.",
        checked="seule source avec des règles NR7 exactes et des chiffres lisibles ; résultats médiocres hors d'un cas sur quatre.",
        variants={"clôture hors de la figure, entrée à l'ouverture suivante": {},
                  "ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6)": {"entry": "stop"}}),
    Technique(
        key="ecart_ouverture", family="cassures", name="Écart d'ouverture comblé sur les indices", sources=("seance",),
        home=("US500", "US100"), markets=("US100", "US500", "RTY", "DE40", "FR40", "UK100"), build=gap_fade,
        who="Dicton de particuliers ; test de MyPivots (contrat S&P 500, 2002-2004) ; statistiques de TradingStats réunies par "
            "le blog Thor (24 novembre 2026)",
        url="https://mypivots.com/gapfill",
        claim="MyPivots, 2002-2004, 514 trades sans stop : 77 % de gagnants, +0,57 point net par trade, la plus grosse perte "
              "24,5 points. TradingStats, Nasdaq 2015-2025 : 60,3 % des écarts comblés à la clôture ; 77,8 % sous 0,3 ATR "
              "(une marche au hasard donne 81,3 %) ; 70,4 % quand l'ouverture est dans l'amplitude de la veille. Thor "
              "(https://thortradecopier.com/blog/do-gaps-always-fill) : « un taux de comblement n'est pas un avantage ».",
        rule="écart = ouverture de la séance moins clôture de la séance de la veille. A (MyPivots, la seule règle testée par "
             "une source) : chaque écart est pris à contre-pied à l'ouverture (vente d'un écart à la hausse, achat d'un écart "
             "à la baisse), objectif à la clôture de la veille, sinon sortie à la clôture de la séance, sans stop. B : "
             "objectif à la moitié de l'écart. C, deux cases des statistiques (un codage du compilateur, pas une règle de "
             "source) : écart de moins de 0,3 fois l'ATR(14) des séances (durée supposée, la source ne la donne pas) ; "
             "ouverture dans l'amplitude de la veille. Jouée sur les bougies de séance seulement : sans stop, l'objectif est "
             "touché ou non dans la journée et les bougies de 30 minutes donneraient les mêmes trades ; les bougies de minuit "
             "à minuit n'ont pas d'écart d'ouverture. Le taux de comblement d'une marche au hasard n'est pas calculé ici.",
        checked="chaque statistique est conforme ; les sources publient des fréquences, pas une espérance ; le seul test est "
                "celui de MyPivots, sur deux ans.",
        variants={"A : tout écart, objectif à la clôture de la veille": {},
                  "B : objectif à la moitié de l'écart": {"part": 0.5},
                  "C : écart de moins de 0,3 ATR(14)": {"small": 0.3},
                  "C : ouverture dans l'amplitude de la veille": {"inside": True}}),
    Technique(
        key="ttm_squeeze", family="cassures", name="TTM Squeeze de John Carter", sources=DAILY, home=ALL, build=squeeze,
        who="John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider",
        url="https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze",
        claim="Aucun chiffre : « une des façons les plus fiables » de prendre une cassure tôt.",
        rule="compression tant que les bandes de Bollinger (20 bougies, 2 écarts-types) sont à l'intérieur des canaux de "
             "Keltner (moyenne de 20 bougies, exponentielle par convention, la page ne le dit pas ; 1,5 fois l'ATR(20)). Signal : première bougie hors compression "
             "après au moins une bougie de compression. Élan = droite de régression sur 20 bougies de (clôture moins la "
             "moyenne du milieu du canal de Donchian 20 et de la moyenne 20). Achat à la clôture si l'élan est positif et "
             "monte, vente s'il est négatif et baisse. Sortie de Carter : deux bougies de suite où l'élan recule. Stop "
             "(TrendSpider, celui de Carter n'est pas donné) : le plus bas de la compression pour un achat, son plus haut "
             "pour une vente. Les filtres facultatifs de TrendSpider n'ont pas de réglage et sont laissés de côté.",
        checked="description conforme sur les deux pages ; le livre de Carter n'a pas été ouvert ; aucune statistique.",
        variants={"réglages de Carter d'après StockCharts": {}}),
    Technique(
        key="ttm_squeeze_30", family="cassures", name="TTM Squeeze en bougies de 30 minutes", sources=("demi-heure",),
        home=("INDICES", "GOLD", "CURRENCIES"), markets=("INDICES", "GOLD", "CURRENCIES"), build=squeeze,
        who="John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider",
        url="https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze",
        claim="Aucun chiffre.",
        rule="la même règle que sur les bougies du jour, en bougies de 30 minutes. Pour un indice, les bougies de la séance "
             "se suivent d'un jour à l'autre sans la nuit, et une position n'est pas fermée en fin de séance : les sources "
             "n'en parlent pas.",
        checked="description conforme sur les deux pages ; aucune statistique.",
        variants={"réglages de Carter d'après StockCharts": {}}),
    Technique(
        key="turtle_soup", family="cassures", name="Turtle Soup : la fausse cassure du plus bas de 20 jours", sources=("demi-heure", "minute"), step=5,
        home=("INDICES", "COMMODITIES", "CURRENCIES", "SHARES"), build=turtle_soup,
        who="Linda Raschke et Laurence Connors (Street Smarts, 1995)",
        url="https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf",
        claim="Le livre ne donne aucune statistique.",
        rule="le plus bas des 20 journées précédentes date d'au moins 4 séances. Aujourd'hui, une fois le cours passé sous "
             "ce plus bas, achat stop 5 ticks au-dessus (le livre dit 5 à 10), valable la journée et consommé à sa première "
             "touche, même si le trade est refusé parce que le stop est à moins de trois écarts achat-vente ; stop un tick "
             "sous le plus bas du jour connu à ce moment. Miroir à la vente sur le plus haut de 20 jours. Un tick est compté 0,01 % "
             "du cours (notre conversion). Le livre suit la position avec un stop remonté à la main, sans chiffre : à la "
             "place, sortie à la clôture du 4e jour, celui de l'entrée compris, puis du 2e et du 6e (la fenêtre de 2 à 6 "
             "bougies que le livre donne pour la version Plus One ; 4 est le milieu, notre choix). La seconde entrée permise "
             "après un stop le premier ou le deuxième jour n'est pas codée. L'ordre dépend de ce que le cours a fait dans "
             "la journée : la règle ne se joue pas sur des bougies du jour. Deux limites des bougies de 30 minutes, qui "
             "noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit la chute, si bien qu'un retour "
             "dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (39 % des entrées sur "
             "nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas lequel est venu "
             "d'abord et le moteur compte un stop (32 % des trades). La règle est donc aussi jouée sur les cours à la "
             "minute, en bougies de 5 minutes ; un indice ou une action y cote aussi la nuit, et sa journée va alors de 18 h "
             "à 18 h, heure de New York, comme celle des autres marchés.",
        checked="règles conformes au livre sur chaque réglage ; aucun test indépendant de cette version.",
        variants={"sortie à la clôture du 4e jour": {},
                  "sortie à la clôture du 2e jour": {"days": 2},
                  "sortie à la clôture du 6e jour": {"days": 6}}),
    Technique(
        key="turtle_soup_plus", family="cassures", name="Turtle Soup Plus One", sources=("jour", "seance", "demi-heure"),
        home=("INDICES", "COMMODITIES", "CURRENCIES", "SHARES"), build=turtle_plus,
        who="Linda Raschke et Laurence Connors (Street Smarts, 1995), rejoué par Oxfordstrat",
        url="https://oxfordstrat.com/?p=5614",
        claim="Le livre ne donne aucune statistique. Oxfordstrat, 42 contrats à terme, 1980-2011 : note D, la plus basse, pour "
              "les deux sorties testées.",
        rule="jour 1 : nouveau plus bas de 20 jours, l'ancien plus bas datant d'au moins 3 séances, et clôture à ce niveau ou "
             "dessous. Jour 2 seulement : achat stop à l'ancien plus bas ; stop un tick sous le plus bas des jours 1 et 2. "
             "Miroir à la vente. Un tick est compté 0,01 % du cours (notre conversion). Le livre prend une partie du gain en "
             "2 à 6 bougies puis suit le reste, sans chiffre : sortie à la clôture du 4e jour, celui de l'entrée compris "
             "(le milieu, notre choix), puis du 2e et du 6e. Ligne principale, le codage d'Oxfordstrat, le seul testé : stop "
             "à 6 ATR(20) du prix d'entrée et sortie au temps. Dernière ligne : le stop du livre, où le plus bas du jour 2 "
             "est celui connu au moment de l'ordre ; elle n'est jouée que sur les bougies de 30 minutes, une bougie du jour "
             "ne disant pas si le creux du jour 2 précède l'entrée.",
        checked="règles du livre conformes ; Oxfordstrat ne teste que cette version, chiffres dans des images.",
        variants={"stop à 6 ATR(20), sortie à la clôture du 4e jour": {},
                  "stop à 6 ATR(20), clôture du 2e jour": {"days": 2},
                  "stop à 6 ATR(20), clôture du 6e jour": {"days": 6},
                  "stop du livre, clôture du 4e jour (30 minutes seulement)": {"stop": "book"}}),
    Technique(
        key="pivots", family="cassures", name="Points pivots", sources=("demi-heure",), home=("CURRENCIES", "INDICES"), build=pivots,
        who="BabyPips (School of Pipsology) ; formules de StockCharts ChartSchool",
        url="https://www.babypips.com/learn/forex/range-trading-with-pivot-points",
        claim="Aucun test dans les sources : des niveaux « qui peuvent servir » de support et de résistance.",
        rule="classique ajouté, règles lues en ligne le 15 décembre 2026. Pivot P = (plus haut + plus bas + clôture de la "
             "veille) / 3 ; R1 = 2P - plus bas ; S1 = 2P - plus haut ; R2 = P + amplitude ; S2 = P - amplitude (StockCharts). "
             "Ligne principale, le jeu de la plage de BabyPips : vente à cours limité sur R1 avec stop à R2, achat sur S1 "
             "avec stop à S2 (son stop « prudent »), objectif au pivot. Seconde règle, la cassure "
             "(https://www.babypips.com/learn/forex/playing-the-breaks-with-pivot-points) : une bougie de 30 minutes clôture "
             "au-delà de R1 (ou de S1), entrée à cette clôture, objectif au niveau suivant (R2 ou S2). Nos choix, que la "
             "source laisse libres : une entrée par journée ; pour la plage, seulement si la journée ouvre entre S1 et R1 ; "
             "pour la cassure, stop au pivot (la source dit « au-delà du niveau cassé ») ; tout est fermé à la fin de la "
             "journée, aucune entrée dans la dernière bougie. Veille : la séance au comptant pour un indice ou une action "
             "(les plateformes prennent d'ordinaire la journée entière du contrat), la journée de 18 h (17 h pour les "
             "devises) à New York pour le reste. Le simple biais « acheteur au-dessus du pivot » n'est pas une règle "
             "complète et n'est pas joué.",
        checked="formules et conseils lus sur les pages ; BabyPips les donne comme des possibilités, sans test.",
        variants={"plage : vente sur R1, achat sur S1, objectif au pivot": {},
                  "cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2": {"rule": "break"}}),
    Technique(
        key="jour_exterieur", family="cassures", name="Jour extérieur de Larry Williams", sources=DAILY, home=("INDICES",), build=outside_day,
        who="Larry Williams (Long-Term Secrets to Short-Term Trading), résumé par Options Trading IQ",
        url="https://optionstradingiq.com/long-term-secrets-to-short-term-trading/",
        claim="Williams tient pour haussière cette figure que les manuels disent baissière ; la page ne donne aucun chiffre.",
        rule="classique ajouté, règle lue en ligne le 15 décembre 2026. Jour extérieur : plus haut au-dessus de celui de la "
             "veille, plus bas dessous, et clôture sous le plus bas de la veille. Si le lendemain ouvre sous cette clôture "
             "et n'est pas un jeudi : achat à l'ouverture ; sortie à la première ouverture où le trade gagne. La page ne "
             "donne pas le montant du stop en argent de Williams : 0,67 % du cours, soit les 80 points de DAX qu'Unger emploie "
             "pour l'Oops du même auteur, rapportés à un DAX à 12 000 (notre choix ; sans stop, une position perdante resterait ouverte jusqu'à redevenir gagnante). Seconde ligne, la règle retenue de mémoire : "
             "achat à l'ouverture suivante, sans condition d'ouverture ni de jour. Sur les bougies du courtier d'après 2019 environ, l'ouverture "
             "de minuit UTC suit la clôture sans pause : la condition d'ouverture plus basse n'y veut presque rien dire, "
             "seule la mesure sur les bougies de séance compte pour la première ligne. Le livre n'a pas été ouvert.",
        checked="règle lue dans un résumé du livre, sans chiffre ; le pourcentage de gagnants annoncé par Williams n'a pas été retrouvé en ligne.",
        variants={"ouverture sous la clôture, sauf le jeudi": {},
                  "sans condition d'ouverture ni de jour": {"lower_open": False, "skip": None}}),
    Technique(
        key="jour_interieur", family="cassures", name="Cassure d'un jour intérieur", sources=DAILY, home=ALL, build=inside_day,
        who="script TradingView « Inside Day Breakout Strategy » (waranyutrkm)",
        url="https://www.tradingview.com/script/E7jfjUgH-Inside-Day-Breakout-Strategy/",
        claim="Aucun test dans la source.",
        rule="classique ajouté, règle lue en ligne le 15 décembre 2026. Jour intérieur : plus haut sous celui de la veille "
             "et plus bas au-dessus. Le lendemain seulement : achat stop à son plus haut, vente stop à son plus bas ; le "
             "stop est l'autre côté du jour intérieur. L'objectif du script, facultatif, est un multiple non donné de l'ATR "
             "du jour : à la place, 1 fois puis 2 fois l'amplitude du jour intérieur, la convention usuelle (de "
             "mémoire). Le script peut aussi tout fermer en fin de séance (une option) ; ici pas de sortie au temps : la "
             "position tient jusqu'au stop ou à l'objectif. Les deux côtés touchés le même jour : le moteur compte un stop.",
        checked="règle lue sur la page du script ; ses réglages par défaut n'y sont pas donnés.",
        variants={"objectif à 1 fois l'amplitude": {},
                  "objectif à 2 fois l'amplitude": {"r": 2.0}}),
    Technique(
        key="bougies", family="cassures", name="Bougies japonaises avec filtre de tendance", sources=DAILY, home=("SHARES",), build=candles,
        who="Thomas Bulkowski (ThePatternSite, Encyclopedia of Candlestick Charts)", url="https://thepatternsite.com/BullEngulfing.html",
        claim="Avalement haussier : retournement à la hausse dans 63 % des cas, 84e sur 103 figures pour la performance. Marteau "
              "(https://thepatternsite.com/Hammer.html) : 60 % des cas, « pas loin du hasard », 65e sur 103.",
        rule="classique ajouté, définitions lues en ligne le 15 décembre 2026. Avalement haussier (Bulkowski) : une bougie "
             "noire puis une bougie blanche qui ouvre sous la clôture de la noire et clôture au-dessus de son ouverture, "
             "après une baisse. Son conseil : seulement quand la tendance de fond monte. Ligne principale : la clôture de "
             "la bougie noire est sous sa moyenne 10 jours (la baisse) et celle de la blanche au-dessus de la moyenne 200 "
             "jours (la tendance de fond) ; achat à la clôture, vente 10 jours plus tard, l'horizon des statistiques de "
             "Bulkowski, sans stop. Ensuite : avec un stop au plus bas de la figure (convention usuelle) ; sans la moyenne "
             "200 jours ; le marteau (corps non nul, ombre basse d'au moins 2 fois le corps, ombre haute d'au plus 10 % de "
             "la bougie, clôture de la veille sous sa moyenne 10 jours) ; l'avalement baissier, miroir vendu sous la "
             "moyenne 200 jours. Bulkowski ne publie pas sa mesure de la tendance : les moyennes 10 et 200 jours et le "
             "seuil de 10 % sont des conventions, pas les siennes. Sur un marché coté jour et nuit, l'ouverture colle à la "
             "clôture de la veille et « ouvrir sous la clôture » ne tient qu'à un souffle.",
        checked="définitions et pourcentages lus sur les pages ; ses statistiques comptent une clôture au-dessus de la "
                "figure, pas un résultat de trade.",
        variants={"avalement haussier après une baisse, tendance de fond haussière, 10 jours": {},
                  "le même, stop au plus bas de la figure": {"stop": True},
                  "avalement haussier sans la moyenne 200 jours": {"trend": False},
                  "marteau après une baisse, tendance de fond haussière": {"pattern": "hammer"},
                  "avalement baissier après une hausse, sous la moyenne 200 jours": {"side": -1}}),
]

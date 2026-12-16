"""Techniques de traders trouvées en ligne, mises en règles et mesurées sur l'historique.

Usage : python -m fast.traders [--source jour,ailleurs,seance,demi-heure,minute] [--minute DOSSIER] [--only cle1,cle2]

Chaque technique du catalogue (fast/techniques/) est codée telle que sa source
la décrit, avec ses réglages d'origine, puis jouée bougie par bougie :

  - entrée à l'ouverture, à la clôture, ou sur un ordre posé d'avance (stop ou limite) ;
  - sortie sur stop, objectif, stop suiveur, signal, durée ou fin de séance ;
  - quand une même bougie touche le stop et l'objectif, le stop passe (choix prudent) ;
  - l'écart achat-vente coté est payé à l'entrée et à la sortie, les nuits sont financées.

Même protocole que le banc d'essai (fast/lab.py) : une ligne est retenue sur la
période de sélection (t d'au moins 3), puis doit gagner encore sur la période de
contrôle, que la sélection n'a pas vue (t d'au moins 2). Une colonne dit en plus
si la technique fait mieux que d'être simplement dans le marché aussi longtemps,
dans le même sens : sur un indice qui monte, n'importe quel achat gagne.
Lecture seule : aucun ordre.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable

import numpy as np
import pandas as pd

from . import explore, lab, scan, universe

ROOT = explore.ROOT
REPORT = ROOT / "RESULTATS-traders.md"
TABLE_DIR = ROOT / "data" / "traders"
MINUTE_DIR = ROOT / "data" / "replay"
EXTRA_DIR = TABLE_DIR / "jour"   # bougies journalières de marchés hors de l'univers, jamais regardés pendant la mise au point
EXTRA = ["SOLUSD", "XRPUSD", "LTCUSD", "ADAUSD", "DOGEUSD", "BNBUSD", "AVAXUSD", "LINKUSD", "DOTUSD", "BCHUSD",
         "J225", "HK50", "AU200", "IT40", "SP35", "NL25", "SW20",
         "AUDUSD", "USDCAD", "USDCHF", "EURGBP", "EURJPY", "GBPJPY", "NZDUSD",
         "OIL_BRENT", "COPPER", "PLATINUM", "PALLADIUM",
         "AAPL", "MSFT", "AMZN", "META", "GOOGL", "NFLX", "INTC", "AVGO", "MU", "UBER", "BABA", "RIOT", "MARA"]
MIN_RISK = 3.0   # distance entre l'entrée et le stop d'au moins trois écarts achat-vente (comme l'explorateur)
EDGE_T = 2.0     # « fait mieux que le marché » : t d'au moins 2 une fois retirée la pente du marché
UNSURE = 0.1     # part des trades stoppés dans leur bougie d'entrée au-delà de laquelle une perte brute ne prouve rien
WORLDS = 400     # marchés fabriqués sur lesquels est rejouée chaque ligne qui passe la barre fixe
CHANCE = (0.005, 0.05)   # part des marchés fabriqués qui font aussi bien, au plus : à la sélection, au contrôle
BLOCK = 364      # jours : les journées d'un marché fabriqué ne sont mélangées qu'à l'intérieur de 52 semaines
KEY = ["technique", "variante", "portee", "lot", "contexte"]
CUTS = {"jour": pd.Timestamp("2023-01-01", tz="UTC"), "ailleurs": pd.Timestamp("2023-01-01", tz="UTC"),
        "seance": pd.Timestamp("2026-01-01", tz="UTC"),
        "demi-heure": pd.Timestamp("2026-01-01", tz="UTC")}   # comme lab.py ; à la minute : les deux premiers tiers
KINDS = {"Indices": "INDICES", "Devises": "CURRENCIES", "Matières premières": "COMMODITIES", "Crypto": "CRYPTOCURRENCIES",
         "Actions": "SHARES"}
LEVELS = ("buy_stop", "sell_stop", "buy_limit", "sell_limit")
FLAGS = ("buy_open", "sell_open", "buy_close", "sell_close")


@dataclass
class Bars:
    """Les bougies d'un marché. Prix milieu ; `sp` est l'écart achat-vente en unités de prix ; `index` l'heure
    d'ouverture de chaque bougie (UTC) ; `day` le numéro de la journée (ou de la séance) de chaque bougie."""
    epic: str
    kind: str
    step: int
    index: pd.DatetimeIndex
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray
    sp: np.ndarray
    v: np.ndarray
    day: np.ndarray
    tmin: np.ndarray = field(default=None)   # minute (UTC, depuis 1970) de l'ouverture de chaque bougie
    tend: np.ndarray = field(default=None)   # minute de sa clôture

    def __post_init__(self):
        if self.tmin is None:
            self.tmin = self.index.tz_convert("UTC").tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64)
        if self.tend is None:
            self.tend = self.tmin + self.step

    def __len__(self) -> int:
        return len(self.c)

    @property
    def first(self) -> np.ndarray:
        """Vrai sur la première bougie de chaque journée."""
        return np.r_[True, self.day[1:] != self.day[:-1]]

    @property
    def last(self) -> np.ndarray:
        """Vrai sur la dernière bougie de chaque journée."""
        return np.r_[self.day[1:] != self.day[:-1], True]

    def local(self, zone: str) -> tuple[np.ndarray, np.ndarray]:
        """Jour de la semaine (0 = lundi) et minute de la journée de l'ouverture de chaque bougie, à l'heure du fuseau."""
        local = self.index.tz_convert(zone)
        return local.dayofweek.to_numpy(), (local.hour * 60 + local.minute).to_numpy()

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame({"open": self.o, "high": self.h, "low": self.l, "close": self.c, "spread": self.sp,
                             "volume": self.v}, index=self.index)


def bars_of(frame: pd.DataFrame, epic: str, kind: str, step: int, day: np.ndarray | None = None) -> Bars:
    """Des bougies à partir d'un tableau open/high/low/close/spread (volume facultatif), index UTC."""
    if day is not None:
        frame = frame.assign(_day=np.asarray(day))
    frame = frame[(frame["close"] > 0) & (frame["high"] >= frame["low"])]
    frame = frame[~frame.index.duplicated()].sort_index()
    day = frame["_day"].to_numpy() if day is not None else None
    quoted = frame["spread"].where(frame["spread"] > 0)
    usual = (quoted / frame["close"]).median()
    spread = quoted.ffill().fillna(frame["close"] * (usual if usual == usual else 0.0))   # écart absent : l'habituel du marché
    volume = frame["volume"].to_numpy(float) if "volume" in frame else np.full(len(frame), np.nan)
    if day is None:
        day = frame.index.tz_convert("UTC").tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(np.int64)
    return Bars(epic, kind, step, frame.index, *(frame[k].to_numpy(float) for k in ("open", "high", "low", "close")),
                spread.to_numpy(float), volume, np.asarray(day, dtype=np.int64))


# --- Le jeu d'une technique, bougie par bougie -------------------------------------

def play(b: Bars, plan: dict) -> dict | None:
    """Joue un plan sur des bougies, une position à la fois. Rend les trades, ou None s'il n'y en a pas.

    Entrées, tableaux de la longueur des bougies, indexés par la bougie où l'ordre joue. Un niveau ne doit rien
    lire au-delà de l'ouverture de sa bougie ; un signal « close » peut lire toute sa bougie :
      buy_open / sell_open     vrai : entrée à l'ouverture de la bougie
      buy_stop / sell_stop     niveau d'un ordre stop (achat au-dessus, vente au-dessous), NaN : pas d'ordre
      buy_limit / sell_limit   niveau d'un ordre à cours limité (achat au-dessous, vente au-dessus)
      buy_close / sell_close   vrai : entrée à la clôture de la bougie
    Sorties (toutes facultatives) :
      stop_long / stop_short   niveau du stop, lu sur la bougie d'entrée ; ou stop_dist, distance au prix d'entrée
      target_long / target_short, target_dist, ou target_r (objectif en nombre de fois le risque)
      trail_long / trail_short niveau d'un stop mobile, qui joue pendant la bougie (calculé sur les précédentes)
      trail_dist               stop suiveur : distance au meilleur cours atteint depuis l'entrée, il ne recule jamais
      exit_long / exit_short   vrai : sortie à la clôture de la bougie ; exit_long_open / exit_short_open : à l'ouverture
      bailout                  vrai : sortie à la première ouverture où le trade est gagnant (Larry Williams)
      reverse                  vrai : un stop mobile (trail_long / trail_short) touché retourne la position au même prix
      max_bars                 sortie à la clôture après ce nombre de bougies tenues
      last                     vrai : tout est fermé à la clôture de cette bougie, et rien n'y est ouvert
      max_per_day              nombre d'entrées permises par journée
      min_risk                 le stop doit être à ce nombre d'écarts achat-vente au moins (défaut MIN_RISK)

    Dans une bougie : sortie à l'ouverture, puis stop, puis objectif, puis sorties à la clôture. Le stop passe avant
    l'objectif. Un ordre servi en cours de bougie peut être stoppé dans la même bougie (on ne sait pas dans quel
    ordre les cours sont passés : le pire est retenu) mais n'y prend pas son objectif. Une ouverture au-delà d'un
    niveau sert l'ordre au prix d'ouverture. Si deux ordres jouent dans la même bougie, le plus proche de
    l'ouverture est servi."""
    n = len(b)
    if not n:
        return None
    o, h, l, c, sp, day = b.o.tolist(), b.h.tolist(), b.l.tolist(), b.c.tolist(), b.sp.tolist(), b.day.tolist()
    nan = float("nan")

    def flags(key):
        value = plan.get(key)
        return None if value is None else np.asarray(value, dtype=bool)

    def levels(key):
        value = plan.get(key)
        return None if value is None else np.asarray(value, dtype=float)

    flag = {k: flags(k) for k in FLAGS + ("exit_long", "exit_short", "exit_long_open", "exit_short_open", "last")}
    level = {k: levels(k) for k in LEVELS + ("stop_long", "stop_short", "stop_dist", "target_long", "target_short",
                                              "target_dist", "trail_long", "trail_short", "trail_dist")}
    candidate = np.zeros(n, dtype=bool)
    for k in FLAGS:
        if flag[k] is not None:
            candidate |= flag[k]
    for k in LEVELS:
        if level[k] is not None:
            candidate |= ~np.isnan(level[k])
    spots = np.flatnonzero(candidate)
    F = {k: (v.tolist() if v is not None else None) for k, v in flag.items()}
    L = {k: (v.tolist() if v is not None else None) for k, v in level.items()}
    target_r, max_bars = plan.get("target_r"), plan.get("max_bars")
    bailout, reverse = bool(plan.get("bailout")), bool(plan.get("reverse"))
    max_per_day, min_risk = plan.get("max_per_day"), plan.get("min_risk", MIN_RISK)
    at = lambda table, i: table is not None and table[i]
    val = lambda table, i: nan if table is None else table[i]

    out = {k: [] for k in ("entry", "exit", "way", "price_in", "price_out", "t_in", "t_out", "steps", "why")}
    tmin, tend, mid = b.tmin.tolist(), b.tend.tolist(), ((b.tmin + b.tend) // 2).tolist()
    j, close_only = 0, -1          # close_only : bougie où une sortie vient d'avoir lieu, seule une entrée à la clôture y est permise
    today, taken, pending, flipped = None, 0, None, -1
    while j < n:
        # --- à plat : la prochaine bougie où une entrée est possible (ou la position retournée à l'instant)
        if pending is None and close_only != j:
            k = int(np.searchsorted(spots, j))
            if k >= len(spots):
                break
            j = int(spots[k])
        if day[j] != today:
            today, taken = day[j], 0
        blocked = (max_per_day is not None and taken >= max_per_day) or at(F["last"], j)
        way, price, mode = 0, nan, ""
        if pending is not None:
            way, price, mode = pending if not blocked else (0, nan, "")
            pending, flipped = None, j
        elif not blocked and close_only != j:
            buy, sell = at(F["buy_open"], j), at(F["sell_open"], j)
            if buy != sell:
                way, price, mode = (1 if buy else -1), o[j], "open"
            if not way:
                best = None
                for key, side, kind in (("buy_stop", 1, "stop"), ("sell_stop", -1, "stop"), ("buy_limit", 1, "limit"), ("sell_limit", -1, "limit")):
                    lv = val(L[key], j)
                    if lv != lv:
                        continue
                    above = (side > 0) == (kind == "stop")   # l'ordre joue quand le cours monte jusqu'au niveau
                    if (h[j] >= lv) if above else (l[j] <= lv):
                        gap = (o[j] >= lv) if above else (o[j] <= lv)
                        fill = o[j] if gap else lv
                        far = abs(lv - o[j])
                        # À égale distance de l'ouverture, l'ordre touché le premier est inconnu : une bougie sur deux pour
                        # chaque sens. Sans cela l'achat prendrait toutes les journées à double touche (des pertes) et la vente aucune.
                        tie = best is not None and abs(far - best[0]) <= 1e-9 * max(far, best[0])
                        if best is None or (j % 2 if tie else far < best[0]):
                            best = (far, side, fill, "open" if gap else "intra")
                if best:
                    _, way, price, mode = best
        if not way and not blocked:   # entrée à la clôture : aussi sur la bougie d'une sortie
            buy, sell = at(F["buy_close"], j), at(F["sell_close"], j)
            if buy != sell:
                way, price, mode = (1 if buy else -1), c[j], "close"
        if not way:
            close_only = -1
            j += 1
            continue
        # --- stop et objectif, fixés à l'entrée
        stop = val(L["stop_long" if way > 0 else "stop_short"], j)
        if stop != stop and L["stop_dist"] is not None and L["stop_dist"][j] == L["stop_dist"][j]:
            stop = price - way * L["stop_dist"][j]
        if stop == stop and way * (price - stop) < max(min_risk * sp[j], 1e-12):
            close_only = -1   # stop trop près pour l'écart achat-vente, ou du mauvais côté : pas de trade
            j += 1
            continue
        target = val(L["target_long" if way > 0 else "target_short"], j)
        if target != target and L["target_dist"] is not None and L["target_dist"][j] == L["target_dist"][j]:
            target = price + way * L["target_dist"][j]
        if target != target and target_r is not None and stop == stop:
            target = price + target_r * (price - stop)
        entry, taken, close_only = j, taken + 1, -1
        t_in = tend[j] if mode == "close" else mid[j] if mode == "intra" else tmin[j]
        best_price = price
        held = 0 if mode == "close" else 1    # bougies tenues, celle de l'entrée comprise quand l'entrée précède sa clôture
        fresh = mode
        if mode == "close":
            j += 1
            fresh = ""
        # --- en position : chaque bougie jusqu'à la sortie
        done, turned = None, ""
        while j < n:
            if not fresh:
                held += 1
                if at(F["exit_long_open" if way > 0 else "exit_short_open"], j) or (bailout and way * (o[j] - price) > 0):
                    done = (o[j], tmin[j], "ouverture")
                    break
            live, moving = stop, False
            trail = val(L["trail_long" if way > 0 else "trail_short"], j)
            if trail == trail and (live != live or way * (trail - live) > 0):
                live, moving = trail, True
            if L["trail_dist"] is not None and j > 0 and L["trail_dist"][j - 1] == L["trail_dist"][j - 1]:
                follow = best_price - way * L["trail_dist"][j - 1]
                if live != live or way * (follow - live) > 0:
                    live, moving = follow, False
                    stop = follow   # il ne recule jamais
            if live == live:
                if not fresh and way * (o[j] - live) <= 0:
                    done, turned = (o[j], tmin[j], "stop"), ("open" if moving else "")
                    break
                if (l[j] <= live) if way > 0 else (h[j] >= live):
                    done, turned = (live, mid[j], "stop"), ("intra" if moving else "")
                    break
            if target == target and fresh != "intra":
                if not fresh and way * (o[j] - target) >= 0:
                    done = (o[j], tmin[j], "objectif")
                    break
                if (h[j] >= target) if way > 0 else (l[j] <= target):
                    done = (target, mid[j], "objectif")
                    break
            if at(F["exit_long" if way > 0 else "exit_short"], j):
                done = (c[j], tend[j], "signal")
                break
            if max_bars is not None and held >= max_bars:
                done = (c[j], tend[j], "durée")
                break
            if at(F["last"], j):
                done = (c[j], tend[j], "fin de séance")
                break
            best_price = max(best_price, h[j]) if way > 0 else min(best_price, l[j])
            fresh = ""
            j += 1
        if done is None:      # fin des cours : la position ouverte est comptée au dernier cours, sinon une règle sans stop
            j = n - 1         # cacherait ses perdants en cours et une règle de tendance ses gagnants
            if entry == j and mode == "close":
                break         # achetée à la toute dernière clôture : rien à compter
            done = (c[j], tend[j], "fin des cours")
        price_out, t_out, why = done
        for key, value in (("entry", entry), ("exit", j), ("way", way), ("price_in", price), ("price_out", price_out),
                           ("t_in", t_in), ("t_out", t_out), ("steps", j - entry + (0 if mode == "close" else 1)), ("why", why)):
            out[key].append(value)
        close_only = j        # une entrée à la clôture reste possible sur la bougie de la sortie
        if why == "ouverture":
            close_only = -1   # sortie à l'ouverture : la bougie entière reste jouable
        elif reverse and turned and flipped != j:   # un seul retournement par bougie
            pending = (-way, price_out, turned)     # la position inverse part du même prix
    if not out["entry"]:
        return None
    entry, exit_ = np.array(out["entry"]), np.array(out["exit"])
    way, price_in, price_out = np.array(out["way"], dtype=float), np.array(out["price_in"]), np.array(out["price_out"])
    t_in, t_out = np.array(out["t_in"], dtype=np.int64), np.array(out["t_out"], dtype=np.int64)
    return {"minute": t_in, "out": t_out, "way": way, "entry": entry, "exit": exit_, "price_in": price_in, "price_out": price_out,
            "gross": way * (price_out / price_in - 1),
            "cost": (b.sp[entry] + b.sp[exit_]) / 2 / price_in, "nights": lab.nights(t_in, t_out),
            "steps": np.array(out["steps"], dtype=float), "why": np.array(out["why"]), "weight": np.ones(len(entry)),
            "anchor": t_in, "first": entry, "kind": np.full(len(entry), b.kind), "epic": np.full(len(entry), b.epic)}


def net(book: dict) -> np.ndarray:
    """Résultat net de chaque trade : brut, moins l'écart achat-vente, moins le financement des nuits."""
    rate = np.zeros(len(book["way"]))
    for kind, (long_rate, short_rate) in lab.NIGHT.items():
        mine = book["kind"] == kind
        rate[mine] = np.where(book["way"][mine] > 0, long_rate, short_rate) / 100
    return book["gross"] - book["cost"] + rate * book["nights"]


def bench(b: Bars, cut: int, book: dict, ctx: tuple[np.ndarray, np.ndarray] | None = None) -> np.ndarray:
    """Ce qu'aurait gagné, sur les bougies de chaque trade, un acheteur sans règle : la hausse moyenne du marché dans la
    même période (sélection ou contrôle) et le même contexte (tendance, agitation, voir context()). La hausse d'une
    bougie est comptée en deux morceaux, le saut depuis la clôture d'avant puis l'intérieur de la bougie, et la première
    bougie d'une journée a sa propre moyenne : sur un indice, la nuit monte et la séance non. Une bougie tenue en partie
    (ordre servi en cours de bougie, sortie à l'ouverture) ne compte que pour sa part."""
    n = len(b)
    gap, inner = np.r_[0.0, b.o[1:] / b.c[:-1] - 1], b.c / b.o - 1
    trend, busy = ctx if ctx is not None else (np.zeros(n), np.zeros(n))
    cell = ((b.tend > cut) * 18 + np.nan_to_num(trend, nan=2).astype(int) * 6 + np.nan_to_num(busy, nan=2).astype(int) * 2 + b.first)
    count = np.maximum(np.bincount(cell, minlength=36), 1)
    usual = lambda x: (np.bincount(cell, weights=x, minlength=36) / count)[cell]
    gaps, inners = usual(gap), usual(inner)
    G, I = np.cumsum(gaps), np.cumsum(inners)
    i, j = book["entry"], book["exit"]
    wide = np.maximum(b.tend - b.tmin, 1)
    start = np.clip((b.tend[i] - book["minute"]) / wide[i], 0, 1)    # part de la bougie d'entrée tenue
    end = np.clip((book["out"] - b.tmin[j]) / wide[j], 0, 1)            # part de la bougie de sortie tenue
    same = inners[i] * np.clip(start + end - 1, 0, 1)
    apart = start * inners[i] + (G[j] - G[i]) + (I[np.maximum(j - 1, i)] - I[i]) + end * inners[j]
    return book["weight"] * np.where(i == j, same, apart)


def at_the_cut(b: Bars, cut: int, book: dict) -> dict:
    """Une position ouverte pendant la sélection et fermée pendant le contrôle est comptée à la dernière clôture de la
    sélection ; une part achetée après cette clôture est retirée. Sinon son résultat, rangé en sélection par sa date
    d'entrée, lit des cours du contrôle : une règle sans stop y cache ses perdants de fin 2022 jusqu'à la remontée de
    2023 (vu sur Smash Day, crypto : t de 6,1 avec ces cours, de 1 à 4 sans)."""
    k = int(np.searchsorted(b.tend, cut, side="right")) - 1   # dernière bougie finie à la coupure
    over = (book["anchor"] < cut) & (book["out"] > cut)
    if k < 0 or not over.any():
        return book
    late = over & (book["minute"] >= b.tend[k])
    held = over & ~late
    book = {key: value.copy() for key, value in book.items()}
    weight, price_in = book["weight"][held], book["price_in"][held]
    book["exit"][held], book["price_out"][held], book["out"][held] = k, b.c[k], b.tend[k]
    book["gross"][held] = weight * book["way"][held] * (b.c[k] / price_in - 1)
    book["cost"][held] = weight * (b.sp[book["entry"][held]] + b.sp[k]) / 2 / price_in
    book["nights"][held] = weight * lab.nights(book["minute"][held], book["out"][held])
    book["steps"][held] = weight * (k - book["entry"][held])
    book["why"] = np.where(held, "fin de la sélection", book["why"])
    return {key: value[~late] for key, value in book.items()}


def join(parts: list[dict]) -> dict | None:
    parts = [p for p in parts if p is not None and len(p["minute"])]
    if not parts:
        return None
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def measure(book: dict, cut: int, markets: int) -> dict:
    """Bilan d'un lot de trades : la mesure de lab.py (net moyen et t par bloc de temps, sélection puis contrôle),
    plus le résultat par an et par marché, et la même mesure pour ce qui dépasse l'acheteur sans règle (bench()).
    Les blocs partent du début de la position : les parts d'un achat en plusieurs fois ne font qu'un essai."""
    result, start = net(book), book["anchor"]
    block = lambda keep: lab.block(int(max(np.median((book["out"] - start)[keep]), 1))) if keep.any() else 1440
    hold = float(np.median(book["out"] - start))
    # L'acheteur sans règle tient les mêmes bougies : il paie le même écart et les mêmes nuits. L'avance se compte donc
    # brut contre brut ; le net, lui, est jugé par la première barre.
    over = book["gross"] - book["way"] * book["bench"]
    out = {}
    for label, keep in (("sel", start < cut), ("ctl", start >= cut)):
        width = block(keep)   # la largeur des blocs d'une période ne lit que ses propres trades
        out.update({k: v for k, v in lab.measure(start, result, cut, width).items() if k.startswith(label)})
        edge = lab.measure(start, over, cut, width)
        # par an : sur toute la durée des cours du marché dans la période, pas du premier au dernier trade
        out[f"{label}_an"] = float((result[keep] / book["years"][keep]).sum() / markets * 100) if keep.any() else float("nan")
        out[f"{label}_edge_net"], out[f"{label}_edge_t"] = edge[f"{label}_net"], edge[f"{label}_t"]
    whole = lab.measure(start, over, int(start.max()) + 1, lab.block(int(max(hold, 1))))
    # un ordre servi dans la bougie puis stoppé dans la même : le banc compte le pire cas, la vraie suite est inconnue
    unsure = (book["exit"] == book["entry"]) & (book["out"] == book["minute"]) & (book["gross"] < 0)
    return {**out, "trades": int(len(result)), "brut_pct": float(book["gross"].mean() * 100), "cout_pct": float(book["cost"].mean() * 100),
            "gagnants": float((result > 0).mean()), "tenue_h": hold / 60, "edge_t": whole["sel_t"],
            "long_pct": float((book["way"] > 0).mean() * 100), "stop_bougie": float(unsure.mean())}


# --- Le catalogue et sa mesure -----------------------------------------------------

@dataclass
class Technique:
    key: str
    name: str                 # nom donné à Ben
    who: str                  # qui la décrit ou la vend
    url: str
    claim: str                # ce que la source annonce
    rule: str                 # la règle telle qu'elle est codée, et ce qui s'écarte de la source
    sources: tuple[str, ...]  # cours sur lesquels elle est jouée : jour, seance, demi-heure, minute
    home: tuple[str, ...]     # marchés (ou classes) pour lesquels la source la donne : la ligne principale
    build: Callable           # (Bars, **réglages) -> plan pour play(), ou directement les trades (clé « gross »)
    variants: dict            # nom -> réglages ; le premier est celui de la source
    step: int = 0             # pour les cours à la minute : taille de bougie demandée
    family: str = ""
    checked: str = ""         # ce que la relecture des sources a confirmé
    markets: tuple[str, ...] = ()   # marchés (ou classes) joués ; vide : tous
    joint: bool = False       # vrai : build reçoit tous les marchés d'un coup et rend {marché: trades}


def scopes(books: dict[str, dict], home: tuple[str, ...]) -> list[tuple[str, str, list[str]]]:
    """Les lots mesurés pour une variante : la ligne principale (marchés de la source), chaque classe, chaque marché,
    et tout réuni."""
    kinds = {epic: str(book["kind"][0]) for epic, book in books.items()}
    mine = [e for e in books if e in home or kinds[e] in home]
    out = [("principale", "marchés de la source", mine)] if mine else []
    out.append(("tous", "tous les marchés", list(books)))
    for kind in sorted(set(kinds.values())):
        out.append(("classe", kind, [e for e in books if kinds[e] == kind]))
    out += [("marche", epic, [epic]) for epic in books]
    return out


def book_of(b: Bars, entry, exit_, way, price_in, price_out, t_in, t_out, steps=None, weight=None, first=None) -> dict | None:
    """Des trades calculés à la main (achats en plusieurs fois, paniers) dans la forme que rend play(). `weight` :
    part de la position engagée par ligne ; le coût et les nuits sont comptés sur cette part. `first` : la bougie où
    la position de chaque ligne a commencé (achats en plusieurs fois) ; les parts d'une même position comptent alors
    pour un seul essai, dans le contexte du premier achat."""
    entry, exit_ = np.asarray(entry, dtype=np.int64), np.asarray(exit_, dtype=np.int64)
    if not len(entry):
        return None
    way, price_in, price_out = (np.asarray(x, dtype=float) for x in (way, price_in, price_out))
    t_in, t_out = np.asarray(t_in, dtype=np.int64), np.asarray(t_out, dtype=np.int64)
    weight = np.ones(len(entry)) if weight is None else np.asarray(weight, dtype=float)
    first = entry if first is None else np.asarray(first, dtype=np.int64)
    return {"minute": t_in, "out": t_out, "way": way, "entry": entry, "exit": exit_, "price_in": price_in, "price_out": price_out,
            "gross": weight * way * (price_out / price_in - 1), "cost": weight * (b.sp[entry] + b.sp[exit_]) / 2 / price_in,
            "nights": weight * lab.nights(t_in, t_out), "steps": weight * (np.asarray(steps, dtype=float) if steps is not None else exit_ - entry),
            "why": np.full(len(entry), "calcul"), "weight": weight, "anchor": np.where(first == entry, t_in, b.tend[first]),
            "first": first, "kind": np.full(len(entry), b.kind), "epic": np.full(len(entry), b.epic)}


def wanted(technique: Technique, markets: dict[str, Bars]) -> dict[str, Bars]:
    keep = technique.markets
    return {e: b for e, b in markets.items() if len(b) >= 50 and (not keep or e in keep or b.kind in keep)}


def books_of(technique: Technique, markets: dict[str, Bars], params: dict) -> dict[str, dict]:
    """Les trades d'une variante sur chaque marché."""
    feed = wanted(technique, markets)
    if technique.joint:
        return {e: book for e, book in (technique.build(feed, **params) or {}).items() if book is not None and len(book["minute"])}
    books = {}
    for epic, b in feed.items():
        built = technique.build(b, **params)
        book = built if built is None or "gross" in built else play(b, built)
        if book is not None and len(book["minute"]):
            books[epic] = book
    return books


def study(technique: Technique, markets: dict[str, Bars], cut: int, source: str = "", progress=print,
          contexts: dict[str, tuple] | None = None, seen: set | None = None) -> list[dict]:
    """Mesure chaque réglage d'une technique sur chaque lot de marchés. Avec `contexts` (le contexte de chaque marché,
    voir context()), chaque lot réuni est aussi mesuré dans un seul contexte à la fois : c'est l'adaptation la plus
    simple d'une règle, la garder seulement quand le marché monte, ou seulement à l'achat."""
    rows, seen = [], set() if seen is None else seen   # `seen` : les paquets de trades déjà mesurés dans cette source
    for position, (label, params) in enumerate(technique.variants.items()):
        books = books_of(technique, markets, params)
        for epic in books:
            b = markets[epic]
            book = books[epic] = at_the_cut(b, cut, books[epic])
            book["bench"] = bench(b, cut, book, contexts[epic] if contexts is not None else None)
            spans = max((cut - b.tmin[0]) / 525_960, 0.25), max((b.tend[-1] - cut) / 525_960, 0.25)
            book["years"] = np.where(book["anchor"] < cut, *spans)
            if contexts is not None:   # le contexte du début de la position
                book["trend"], book["busy"] = (x[book["first"]] for x in contexts[epic])
        for scope, name, epics in scopes(books, technique.home):
            book = join([books[e] for e in epics])
            if book is None:
                continue
            same = (len(book["minute"]), int(book["minute"].sum()), round(float(book["gross"].sum()), 12))
            row = {"technique": technique.key, "nom": technique.name, "variante": label, "origine": position == 0,
                   "source": source, "portee": scope, "lot": name, "marches": len(epics), "doublon": same in seen}
            seen.add(same)   # le même paquet de trades sous un autre nom : autre lot, autre réglage, autre technique
            rows.append({**row, "contexte": "tout", **measure(book, cut, len(epics))})
            if contexts is None or scope == "marche":
                continue
            kept = {"tendance haussière": book["trend"] == 1, "tendance baissière": book["trend"] == 0,
                    "marché calme": book["busy"] == 0, "marché agité": book["busy"] == 1,
                    "achats seuls": book["way"] > 0, "ventes seules": book["way"] < 0}
            for context_name, keep in kept.items():
                if 5 <= keep.sum() <= 0.9 * len(keep):   # un contexte qui garde presque tout n'est pas une adaptation
                    rows.append({**row, "contexte": context_name, **measure({k: v[keep] for k, v in book.items()}, cut, len(epics))})
        progress(f"{technique.key} / {label} : {sum(len(v['minute']) for v in books.values())} trades sur {len(books)} marchés")
    return rows


def context(b: Bars) -> tuple[np.ndarray, np.ndarray]:
    """Le contexte connu avant l'ouverture de chaque bougie, lu sur les journées d'avant. Tendance : la clôture de la
    veille est au-dessus (1) ou au-dessous (0) de sa moyenne 200 jours. Agitation : l'amplitude moyenne de 14 jours,
    rapportée au prix, est au-dessus (1) ou au-dessous (0) de sa médiane des 250 derniers jours. NaN tant que
    l'historique manque."""
    d = b if b.step >= 1440 else day_bars(b)
    close = pd.Series(d.c)
    mean = close.rolling(200, min_periods=200).mean()
    trend = (close > mean).astype(float).where(mean.notna())
    before = close.shift().fillna(close)
    swing = pd.Series((np.maximum(d.h, before) - np.minimum(d.l, before)) / d.c).ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()
    usual = swing.rolling(250, min_periods=100).median()
    busy = (swing > usual).astype(float).where(usual.notna())
    trend, busy = trend.shift().to_numpy(), busy.shift().to_numpy()
    if d is b:
        return trend, busy
    spot = np.searchsorted(d.day, b.day)
    return trend[spot], busy[spot]


def verdicts(table: pd.DataFrame) -> pd.DataFrame:
    """La barre de lab.py (assez de jours, net positif, t d'au moins SELECT_T sur la sélection puis CONTROL_T sur le
    contrôle), demandée deux fois : pour le net, et pour ce qui dépasse l'acheteur sans règle (bench()). Sans la
    seconde, acheter n'importe quand un marché qui monte passe la barre : rejoué sur des marchés fabriqués qui montent
    autant que les vrais mais sans aucune régularité, tout le catalogue donnait autant de lignes « confirmées » que les
    vrais cours. `passe` : la ligne gagne sur les deux périodes au sens de lab.py, avec ou sans le marché."""
    days = table["sel_days"] >= lab.MIN_DAYS[0]
    raw = days & (table["sel_net"] > 0) & (table["sel_t"] >= lab.SELECT_T)
    kept = raw & (table["sel_edge_t"] >= lab.SELECT_T)
    late = (table["ctl_days"] >= lab.MIN_DAYS[1]) & (table["ctl_net"] > 0) & (table["ctl_t"] >= lab.CONTROL_T)
    return table.assign(jugee=days, retenue=kept, confirmee=kept & late & (table["ctl_edge_t"] >= lab.CONTROL_T),
                        passe=raw & late, mieux=table["edge_t"] >= EDGE_T, fixe=kept, hasard=np.nan, hasard_ctl=np.nan)


def shuffled(markets: dict[str, Bars], rng, cut: int | None = None) -> dict[str, Bars]:
    """Des marchés fabriqués, sans rien à trouver d'un jour au suivant. Dans chaque bloc de 52 semaines les journées
    ouvrées sont tirées entre elles, les week-ends entre eux, avec le même tirage pour tous les marchés. Chaque bougie
    garde sa forme (ouverture, haut, bas, clôture rapportés à la clôture d'avant) et son écart. Restent donc en place
    la hausse de chaque marché année par année et ses liens avec les autres marchés le même jour ; l'ordre des jours
    est perdu, et le calendrier avec, comme l'agitation groupée et l'élan. Un bord de bloc tombe sur `cut` (le jour de
    la coupure) et le dernier bloc s'arrête au dernier jour de cours : aucune journée ne change de période ni ne
    dépasse la fin des cours. Un bloc plus court garderait mieux les phases de hausse et d'agitation, mais il fabrique
    un rebond : tirées sans remise dans un petit lot, deux baisses de suite laissent une moyenne plus haute aux jours
    voisins (blocs de quatre semaines : +0,02 % par jour après le signal d'un achat en plusieurs fois, dix fois le vrai)."""
    first = min(int(b.day[0]) for b in markets.values())
    first -= (first + 3) % 7   # un lundi : le jour 0 de 1970 est un jeudi
    target = np.arange(max(int(b.day[-1]) for b in markets.values()) - first + 1)
    edges = sorted({0, len(target), *range((cut - first) % BLOCK if cut is not None else 0, len(target), BLOCK)})
    for start, end in zip(edges, edges[1:]):
        spot = np.arange(start, end)
        for group in (spot[spot % 7 < 5], spot[spot % 7 >= 5]):
            target[group] = rng.permutation(group)
    out = {}
    for epic, b in markets.items():
        move = target[b.day - first] - (b.day - first)
        order = np.argsort(b.day + move, kind="stable")
        before = np.r_[b.c[0], b.c[:-1]]
        close = b.c[0] * np.cumprod((b.c / before)[order])
        scale = np.r_[b.c[0], close[:-1]] / before[order]   # rattache chaque bougie à la clôture qui la précède maintenant
        out[epic] = Bars(epic, b.kind, b.step, (b.index + pd.to_timedelta(move, unit="D"))[order],
                         *(x[order] * scale for x in (b.o, b.h, b.l)), close, b.sp[order] * scale, b.v[order], (b.day + move)[order],
                         tmin=(b.tmin + move * 1440)[order], tend=(b.tend + move * 1440)[order])
    return out


_JOB = None   # ce que chance() confie à ses processus : source, marchés, techniques, coupure, vraies lignes


def _world(seed: int) -> np.ndarray:
    """Un marché fabriqué : pour chaque vraie ligne, fait-il au moins aussi bien à la sélection, puis au contrôle ?"""
    source, markets, catalogue, cut, real = _JOB
    made = shuffled(markets, np.random.default_rng(seed), int(cut.timestamp()) // 86400 if cut is not None else None)
    table, _ = run(source, made, catalogue, cut, lambda *_: None, contexts=True)
    if not len(table):
        return np.zeros((2, len(real)), dtype=bool)
    got = real[KEY].merge(table, on=KEY, how="left")   # une ligne sans trade dans ce monde : elle ne fait pas aussi bien
    return np.array([(got[f"{p}_t"].to_numpy() >= real[f"{p}_t"].to_numpy()) & (got[f"{p}_edge_t"].to_numpy() >= real[f"{p}_edge_t"].to_numpy())
                     for p in ("sel", "ctl")])


def chance(source: str, markets: dict[str, Bars], catalogue: list[Technique], cut, table: pd.DataFrame, worlds: int = WORLDS) -> pd.DataFrame:
    """La barre fixe ne protège pas autant de toutes les règles : celles qui prennent vite leurs gains et gardent ou
    rechargent leurs pertes la passent par hasard dix à vingt fois plus souvent que les autres. Chaque ligne qui la
    passe est donc rejouée sur `worlds` marchés fabriqués (shuffled()). `hasard` : la part de ces marchés où la même
    ligne fait au moins aussi bien à la sélection (t du net et t de l'avance) ; `hasard_ctl` : la même part pour le
    contrôle. Au-delà de CHANCE la ligne n'est plus retenue, ou plus confirmée."""
    real = table[table["fixe"]] if len(table) else table
    # shortcut: marchés fabriqués pour les bougies de minuit à minuit seulement, des bougies plus fines ou de séance
    # demandent de déplacer des journées entières sans décaler les heures d'été ; à faire le jour où une ligne y passe la barre fixe
    if not worlds or not len(real) or any((b.tend - b.tmin != 1440).any() for b in markets.values()):
        return table
    wanted = real.groupby("technique")["variante"].agg(set)
    short = [replace(t, variants={k: v for k, v in t.variants.items() if k in wanted[t.key]}) for t in catalogue if t.key in wanted.index]
    global _JOB
    _JOB = (source, markets, short, cut, real.reset_index(drop=True))
    with multiprocessing.get_context("fork").Pool() as pool:   # les processus héritent de _JOB, rien n'est copié
        hits = sum(pool.imap_unordered(_world, range(worlds)))
    _JOB = None
    table.loc[real.index, "hasard"], table.loc[real.index, "hasard_ctl"] = hits / worlds
    table["retenue"] &= ~(table["hasard"] > CHANCE[0])
    table["confirmee"] &= table["retenue"] & ~(table["hasard_ctl"] > CHANCE[1])
    return table


CRYPTO_FROM = pd.Timestamp("2018-01-01", tz="UTC")
HOLE = pd.Timedelta(days=30)
COARSE = 0.003
# Titres divisés depuis : leur vieil historique, ramené au cours d'aujourd'hui puis arrondi au centime, n'a plus que
# quelques dizaines de valeurs possibles. shortcut: liste tenue à la main (titres de l'univers divisés par dix ou plus
# depuis 2014), à compléter quand un marché s'ajoute ou qu'un titre se divise.
SPLIT = ("NVDA", "SHOP", "SMCI")


def clean(frame: pd.DataFrame, kind: str, epic: str = "") -> pd.DataFrame:
    """Écarte des bougies journalières du courtier ce qui n'est pas un vrai cours, trouvé en vérifiant les lignes
    gagnantes : (1) la bougie qui s'écarte de plus de 60 % de la veille et y revient aux deux tiers le lendemain
    (Nvidia cotée dix fois moins cher le 10 juin 2024, jour de la division du titre) ; (2) la crypto d'avant 2018,
    dont les bougies ne se suivent pas (l'ouverture ne reprend pas la clôture de la veille, volumes minuscules) ;
    (3) tout ce qui précède le dernier trou de plus de trente jours ; (4) pour un titre divisé depuis (SPLIT), tout
    ce qui précède la dernière période où le pas de cotation dépasse 0,3 % du prix : une fois les divisions remontées
    dans le passé, un centime y vaut 2 % et une clôture « au plus bas de la bougie » n'y veut rien dire. Un titre
    jamais divisé qui cotait deux dollars (AMD en 2015) est un vrai cours au centime : il est gardé."""
    c = frame["close"].to_numpy(float)
    if len(c) > 2:
        move, back = np.log(c[1:-1] / c[:-2]), np.log(c[2:] / c[:-2])
        frame = frame[~np.r_[False, (np.abs(move) > math.log(1.6)) & (np.abs(back) < np.abs(move) / 3), False]]
    if kind == "CRYPTOCURRENCIES":
        frame = frame[frame.index >= CRYPTO_FROM]
    holes = np.flatnonzero(frame.index[1:] - frame.index[:-1] > HOLE)
    if len(holes):
        frame = frame.iloc[holes[-1] + 1:]
    if epic not in SPLIT:
        return frame
    c = frame["close"].to_numpy(float)
    decimals = np.array([next((d for d in range(7) if abs(x * 10 ** d - round(x * 10 ** d)) < 1e-6 * max(1.0, x * 10 ** d)), 6) for x in c])
    tick = pd.Series(10.0 ** -decimals).rolling(50, min_periods=20).min().to_numpy()   # le pas le plus fin vu autour
    coarse = np.flatnonzero(tick / c > COARSE)
    return frame.iloc[coarse[-1] + 1:] if len(coarse) else frame


# --- Cours -------------------------------------------------------------------------

def load_daily(root: Path = universe.DATA_DIR, extra: bool = False) -> dict[str, Bars]:
    """Bougies journalières du dépôt, depuis décembre 2014. Elles changent de nature en cours de route : bougies de
    séance (avec un trou de nuit, sans volume) jusqu'à fin 2018 pour les indices américains et les actions, fin 2017
    pour l'or, fin 2019 pour les devises, fin 2023 pour l'Allemagne 40 ; de minuit à minuit UTC ensuite. La courte
    bougie du dimanche soir est fondue dans celle du lundi et la dernière bougie (journée en cours au téléchargement)
    est écartée, comme ce que clean() ne tient pas pour un vrai cours. L'écart
    achat-vente est celui d'aujourd'hui à la clôture de minuit (médiane des 250 dernières bougies), appliqué à toute
    la période comme dans lab.py : l'écart coté des vieilles bougies est absent ou aberrant (0,5 % sur l'EUR/USD en
    2018 et 2019), et la question est ce que la règle coûterait maintenant. `extra` : les marchés hors univers
    (fetch_extra) au lieu des 25 de l'univers."""
    if extra:
        listed = EXTRA_DIR / "classes.json"
        files = {e: (EXTRA_DIR / f"{e}.csv", k) for e, k in (json.loads(listed.read_text(encoding="utf-8")) if listed.exists() else {}).items()}
    else:
        files = {epic: (root / "jour" / f"{epic}.csv", KINDS[kind]) for epic, _, kind, *_ in universe.UNIVERSE}
    out = {}
    for epic, (path, kind) in files.items():
        if not path.exists():
            continue
        frame = pd.read_csv(path, index_col=0)
        frame.index = pd.to_datetime(frame.index, utc=True)
        frame = frame[~frame.index.duplicated()].sort_index().iloc[:-1]
        frame = clean(frame[frame["close"] > 0], kind, epic)
        if kind != "CRYPTOCURRENCIES":   # la crypto cote sept jours sur sept : rien à fondre
            frame = merge_weekend(frame)
        quoted = (frame["spread"] / frame["close"])[frame["spread"] > 0].tail(250).median()
        frame = frame.assign(spread=frame["close"] * (quoted if quoted == quoted else 0.0))
        if len(frame):
            out[epic] = bars_of(frame, epic, kind, 1440)
    return out


def fetch_extra(out: Path = EXTRA_DIR, years: int = 12) -> int:
    """Télécharge les bougies journalières des marchés hors univers et note la classe de chacun (lecture seule)."""
    import os

    client = universe._client(dict(os.environ))
    if client is None:
        print("Clé démo Capital.com absente des secrets")
        return 1
    out.mkdir(parents=True, exist_ok=True)
    now, kinds = pd.Timestamp.now(tz="UTC").floor("h"), {}
    for epic in EXTRA:
        try:
            kind = (client.market(epic).get("instrument") or {}).get("type") or ""
            frame = client.candles(epic, "DAY", now - pd.Timedelta(days=365 * years), now, old=True) if kind else pd.DataFrame()
        except Exception as exc:
            print(f"{epic} : {exc}")
            continue
        if frame.empty:
            print(f"{epic} : pas de cours")
            continue
        frame.to_csv(out / f"{epic}.csv", float_format="%.7g")
        kinds[epic] = kind
        print(f"{epic} ({kind}) : {len(frame)} jours depuis le {frame.index[0]:%Y-%m-%d}")
    (out / "classes.json").write_text(json.dumps(kinds, indent=1) + "\n", encoding="utf-8")
    return 0


REFERENCE_DIR = EXTRA_DIR / "reference"   # séries lues par des règles, jamais jouées
REFERENCES = {"VIX": "^VIX"}              # nom chez nous, symbole chez Yahoo


def fetch_reference(out: Path = REFERENCE_DIR) -> None:
    """Clôtures des séries de référence (l'indice VIX), prises chez Yahoo comme le fait le bot lent."""
    from bot.data import yahoo_closes

    out.mkdir(parents=True, exist_ok=True)
    for name, symbol in REFERENCES.items():
        try:
            closes = yahoo_closes([symbol], start="2014-01-01")[symbol].dropna()
        except Exception as exc:
            print(f"{name} : {exc}")
            continue
        closes.rename("close").rename_axis("date").to_csv(out / f"{name}.csv", float_format="%.7g")
        print(f"{name} : {len(closes)} clôtures depuis le {closes.index[0]:%Y-%m-%d}")


def reference(name: str, b: Bars, root: Path = REFERENCE_DIR) -> np.ndarray:
    """La dernière clôture de la série `name` connue à la fin de chaque bougie de b (NaN avant son début). Une
    clôture est tenue pour connue à 16 h, heure de New York : celle du VIX tombe à 16 h 15, la règle qui achète
    « à la clôture » sur le VIX du jour la lit donc un quart d'heure trop tôt sur une bougie de séance, comme sa
    source ; sur une bougie de minuit à minuit, elle est connue depuis des heures."""
    closes = pd.read_csv(root / f"{name}.csv", index_col=0)["close"]
    known = pd.DatetimeIndex(closes.index).tz_localize("America/New_York") + pd.Timedelta(hours=16)
    spot = np.searchsorted(known.tz_convert("UTC").tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64), b.tend, side="right") - 1
    return np.where(spot >= 0, closes.to_numpy()[np.maximum(spot, 0)], np.nan)


def merge_weekend(frame: pd.DataFrame) -> pd.DataFrame:
    """Fond une bougie de samedi ou de dimanche dans la bougie ouvrée qui suit : son ouverture devient celle du
    lundi, ses extrêmes et son volume s'y ajoutent."""
    weekend = frame.index.dayofweek >= 5
    group = (~weekend)[::-1].cumsum()[::-1]   # chaque bougie de week-end rejoint la prochaine bougie ouvrée
    merged = frame.groupby(group, sort=False).agg({"open": "first", "high": "max", "low": "min", "close": "last",
                                                    **({"volume": "sum"} if "volume" in frame else {}), "spread": "last"})
    merged.index = frame.index.to_series().groupby(group, sort=False).last().to_numpy()
    merged.index = pd.DatetimeIndex(merged.index).tz_localize("UTC") if merged.index.tz is None else merged.index
    return merged[merged.index.dayofweek < 5].sort_index()


def roll(kind: str) -> pd.Timedelta:
    """Décalage qui ramène à minuit le début de la journée d'un marché coté jour et nuit : 17 h à New York pour les
    devises (leur reprise du dimanche), 18 h pour le reste."""
    return pd.Timedelta(hours=7 if kind == "CURRENCIES" else 6)


def load_half_hours(root: Path = ROOT / "data") -> dict[str, Bars]:
    """Bougies de 30 minutes du dépôt : jour et nuit pour les marchés du tour, séance seule pour les autres. La
    journée d'un marché coté jour et nuit va de 18 h à 18 h, heure de New York (17 h pour les devises) ; celle d'un
    autre est sa séance."""
    out = {}
    for epic, _, kind, zone, *_ in universe.UNIVERSE:
        frame = scan.load_all_hours(epic, root / "tour") if epic in scan.ALL_HOURS else None
        if frame is None:
            path = root / "univers" / f"{epic}.csv"
            if not path.exists():
                continue
            frame = pd.read_csv(path, index_col=0)
            frame.index = pd.to_datetime(frame.index, utc=True)
            frame = scan._clean(frame)
            local = frame.index.tz_convert(zone)
        else:
            local = frame.index.tz_convert(universe.NY) + roll(KINDS[kind])
        day = local.tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(np.int64)
        out[epic] = bars_of(frame, epic, KINDS[kind], 30, day)
    return out


def day_bars(b: Bars) -> Bars:
    """Une bougie par journée à partir de bougies fines : la séance de la bourse pour un indice ou une action, la
    journée de 17 h ou 18 h (New York) pour un marché coté jour et nuit. L'écart retenu est le plus large de ceux de
    la première et de la dernière bougie : l'ouverture se paie plus cher que la clôture."""
    first, last = np.flatnonzero(b.first), np.flatnonzero(b.last)
    return Bars(b.epic, b.kind, 1440, b.index[first], b.o[first], np.maximum.reduceat(b.h, first), np.minimum.reduceat(b.l, first),
                b.c[last], np.maximum(b.sp[first], b.sp[last]), np.add.reduceat(np.nan_to_num(b.v), first), b.day[first],
                tmin=b.tmin[first], tend=b.tend[last])


def load_sessions(root: Path = ROOT / "data") -> dict[str, Bars]:
    """Bougies du jour refaites sur les bougies de 30 minutes : elles ferment à la clôture de la bourse, là où les
    bougies journalières du courtier ferment à minuit UTC."""
    return {epic: day_bars(b) for epic, b in load_half_hours(root).items()}


def resample(b: Bars, minutes: int) -> Bars:
    """Des bougies plus larges à partir de bougies fines (cours à la minute vers 5 ou 15 minutes)."""
    frame = b.frame()
    frame["day"] = b.day
    rule = f"{minutes}min"
    wide = frame.resample(rule, label="left", closed="left").agg({"open": "first", "high": "max", "low": "min", "close": "last",
                                                                  "spread": "last", "volume": "sum", "day": "last"}).dropna(subset=["close"])
    return bars_of(wide.drop(columns="day"), b.epic, b.kind, minutes, wide["day"].to_numpy())


def load_minutes(data_dir: Path = MINUTE_DIR) -> dict[str, Bars]:
    """Cours à la minute du rejeu (téléchargés par fast/replay.py, absents du dépôt)."""
    kinds_path = data_dir / "classes.json"
    kinds = json.loads(kinds_path.read_text(encoding="utf-8")) if kinds_path.exists() else {}
    zones = {row[0]: row[3] for row in universe.UNIVERSE}
    out = {}
    for path in sorted(data_dir.glob("*.csv.gz")):
        epic = path.name[:-len(".csv.gz")]
        if not kinds.get(epic):
            continue
        frame = pd.read_csv(path, index_col=0)
        frame.index = pd.to_datetime(frame.index, utc=True)
        if not {"open", "high", "low", "close"} <= set(frame.columns):
            continue
        around_the_clock = kinds[epic] in ("CURRENCIES", "COMMODITIES", "CRYPTOCURRENCIES")
        local = frame.index.tz_convert(universe.NY) + roll(kinds[epic]) if around_the_clock else frame.index.tz_convert(zones.get(epic, universe.NY))
        day = local.tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(np.int64)
        out[epic] = bars_of(frame, epic, kinds[epic], 1, day)
    return out


# --- Rapport -----------------------------------------------------------------------

def fr(value: float, digits: int = 3, sign: bool = True) -> str:
    return explore._fr(value, digits, sign)


def kind_name(name: str) -> str:
    return explore.CLASS_NAMES.get(name, name)


def verdict(row: dict) -> str:
    if not row["jugee"]:
        return "trop peu de trades"
    if row["confirmee"]:
        return "confirmée"
    if row.get("ctl_trades") == 0:
        return "pas de trade au contrôle"
    share = lambda name: f"{fr(row[name] * 100, 1, False)} % des marchés fabriqués font aussi bien"
    if row.get("fixe") == True and not row["retenue"]:   # noqa: E712 (un vieux tableau n'a pas la colonne)
        return f"à la portée du hasard : {share('hasard')}"
    if row["retenue"]:
        late = row["ctl_net"] > 0 and row["ctl_t"] >= lab.CONTROL_T and row["ctl_edge_t"] >= lab.CONTROL_T
        if late and row["ctl_days"] < lab.MIN_DAYS[1]:
            return "gagne aussi au contrôle, trop court pour compter"
        return f"contrôle à la portée du hasard : {share('hasard_ctl')}" if late else "pas confirmée"
    if row["passe"]:
        return "gagne avec le marché, pas mieux que lui"
    if row["sel_net"] > 0 and row["ctl_net"] > 0:
        return "positive, sous la barre"
    if row["sel_net"] <= 0 and row["ctl_net"] <= 0:
        if row["brut_pct"] > 0:
            return "perd, mangée par les frais"
        return "perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines" if row["stop_bougie"] >= UNSURE else "perd même sans frais"
    return "ne tient pas"


def line(row: dict, head: str) -> str:
    return (f"| {head} | {row['trades']} | {fr(row['brut_pct'])} % | {fr(row['cout_pct'], 3, False)} % | {fr(row['sel_net'])} % | "
            f"{fr(row['sel_t'], 1)} | {fr(row['ctl_net'])} % | {fr(row['ctl_t'], 1)} | {fr(row['sel_an'], 1)} % | {fr(row['ctl_an'], 1)} % | "
            f"{fr(row['edge_t'], 1)} | {verdict(row)} |")


HEAD = ["| {} | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
SOURCE_NAMES = {"jour": "Bougies journalières du courtier (douze ans)",
                "ailleurs": "Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point",
                "seance": "Bougies du jour refaites sur la séance",
                "demi-heure": "Bougies de 30 minutes", "minute": "Cours à la minute"}


def to_markdown(table: pd.DataFrame, catalogue: list[Technique], info: dict) -> str:
    """Le rapport : la ligne principale de chaque technique, ce qui passe la barre, les adaptations par contexte,
    puis la fiche de chaque technique."""
    day = lambda stamp: f"{stamp:%d/%m/%Y}"
    lines = ["# Techniques de traders trouvées en ligne, mises en règles et mesurées", "",
             "Des techniques décrites par des traders, des auteurs et des comptes suivis sur les réseaux, cherchées sur Internet "
             "le 15 décembre 2026, chacune codée avec les réglages de sa source puis jouée sur nos cours Capital.com. Ce fichier "
             "est écrit par `python -m fast.traders`. Aucun ordre n'est passé.", "",
             "## Comment lire", "",
             "Tout est compté comme en direct : écart achat-vente payé à l'entrée et à la sortie, nuits financées, une position à "
             "la fois par marché. Quand une bougie touche à la fois le stop et l'objectif, le stop passe. Quand un achat et une "
             "vente à égale distance de l'ouverture sont touchés dans la même bougie, l'ordre réel est inconnu : une bougie sur "
             "deux pour chaque sens. Une position encore ouverte à la fin des cours est comptée au dernier cours. « Brut » : "
             "résultat moyen d'un trade sans aucuns frais. « Net » : après frais. « Par an » : somme des nets rapportée à la "
             "durée des cours, par marché, sans levier. "
             "Sur les bougies journalières, l'écart compté est celui que le courtier cote aujourd'hui à minuit UTC, appliqué à "
             "toute la période : les premières années en sont flattées, surtout en crypto, où l'écart coté valait quatre à "
             "treize fois celui d'aujourd'hui entre 2018 et 2023.", "",
             "Ce qui n'est pas un vrai cours est écarté des bougies journalières : la bougie isolée qui s'écarte de plus de "
             "60 % de ses voisines (Nvidia cotée dix fois moins cher le 10 juin 2024), la crypto d'avant 2018 (bougies qui ne "
             "se suivent pas), ce qui précède un trou de plus de trente jours, et, pour les trois actions divisées depuis "
             "(Nvidia, Shopify, Super Micro), les années où le cours ramené à celui d'aujourd'hui est si bas qu'un centime y "
             "pèse plus de 0,3 %. Restent des bougies de "
             "2017 dont le prix vendeur est faux (écart coté négatif) : leur cours milieu peut être décalé de moitié de cet écart.", "",
             "Les bougies journalières du courtier ne sont pas les mêmes sur toute la période : jusqu'à fin 2018 pour la plupart "
             "des marchés (fin 2023 pour l'Allemagne 40) ce sont des bougies de séance, ensuite elles vont de minuit à minuit UTC "
             "et leur clôture tombe en soirée à New York. Une règle « à la clôture » ne mesure donc pas tout à fait la même chose "
             "avant et après ; les bougies du jour refaites sur la séance (trois ans) servent de recoupement.", "",
             f"Une ligne est retenue si elle gagne sur la période de sélection avec un t d'au moins {fr(lab.SELECT_T, 0, False)} "
             f"({lab.MIN_DAYS[0]} jours de trades au moins), puis confirmée si elle gagne encore sur la période de contrôle, que la "
             f"sélection n'a pas vue, avec un t d'au moins {fr(lab.CONTROL_T, 0, False)} ({lab.MIN_DAYS[1]} jours au moins). "
             "La barre est demandée deux fois : pour le gain net, et pour ce qui dépasse l'acheteur sans règle, c'est-à-dire "
             "quelqu'un qui aurait tenu le même marché pendant les mêmes bougies, dans la même situation (au-dessus ou sous "
             "sa moyenne 200 jours, calme ou agité), sans autre raison. Cet acheteur paierait les mêmes frais : le surplus se "
             "compte donc avant frais des deux côtés, le gain net étant déjà jugé par la première barre. « t hors marché » : "
             "le t de ce surplus sur toute la période. Une position ouverte avant la fin de la sélection et fermée après "
             "est comptée à la dernière clôture de la sélection, pour que la sélection ne lise aucun cours du contrôle. "
             "Sans cette seconde barre, acheter n'importe quand un marché qui monte passe pour une technique : "
             "rejoué sur des marchés fabriqués qui montent autant que les vrais mais sans aucune régularité, le catalogue "
             "entier donnait autant de lignes « confirmées » que les vrais cours. « Gagne avec le marché, pas mieux que lui » : "
             "la ligne passe la première barre, pas la seconde. « Gagne aussi au contrôle, trop court pour compter » : le "
             "contrôle va dans le même sens mais sur trop peu de semaines pour valoir confirmation.", "",
             "Le hasard est mesuré, pas supposé. Le catalogue des 54 premières techniques a été rejoué le 16 décembre 2026 "
             "sur des marchés fabriqués : les vraies bougies, dont l'ordre des jours est tiré au sort, le même tirage "
             "pour tous les marchés. La hausse de chaque marché et ses liens avec les autres restent ; il n'y a plus rien à "
             "trouver d'un jour au suivant. Cette double barre y laisse encore passer 3 à 7 lignes par source et par passe, "
             "et au moins une ligne « confirmée » dans une passe sur quatre à dix. Quatre de ces fausses lignes sur dix viennent des "
             "règles qui prennent vite leurs gains et gardent ou rechargent leurs pertes (sortie à la première ouverture "
             "gagnante, achats en plusieurs fois) : beaucoup de petits gains, de rares grosses pertes, et un t qui s'emballe "
             "tant que la grosse perte n'est pas tombée. "
             f"Chaque ligne qui passe la double barre est donc rejouée sur {WORLDS} marchés fabriqués. Elle n'est retenue "
             f"que si {fr(CHANCE[0] * 100, 1, False)} % au plus de ces marchés font au moins aussi bien qu'elle à la sélection, "
             f"et confirmée que si {fr(CHANCE[1] * 100, 0, False)} % au plus font aussi bien au contrôle. « À la portée du "
             "hasard » : la ligne passe la double barre, pas cette épreuve. Sur les bougies de séance et de moins d'un jour les "
             "marchés fabriqués ne sont pas faits : la double barre y juge seule. Plusieurs lignes retenues qui disent la même "
             "chose sur les mêmes marchés ne valent pas plusieurs preuves ; les lignes identiques sous deux noms ne sont "
             "comptées qu'une fois.", "",
             "Cette épreuve juge chaque ligne à part : elle ne corrige pas le nombre de lignes essayées, plusieurs milliers "
             "par source. Le banc entier, épreuve comprise, a été rejoué le 16 décembre 2026 sur 20 jeux de marchés fabriqués "
             "(54 techniques, 100 marchés fabriqués par ligne) : il y retient encore 3 à 5 lignes par source et par passe en "
             "moyenne, souvent en grappes sur un même marché ou une même famille (jusqu'à 18 dans une passe), et confirme au "
             "moins une ligne dans 4 passes sur 20. Une fois quinze lignes retenues, le hasard en confirme au moins une une "
             "fois sur trois. Une ligne retenue ou confirmée est donc une piste à recouper (autres marchés, autre période), "
             f"pas une preuve. Avec {WORLDS} marchés fabriqués, le seuil de {fr(CHANCE[0] * 100, 1, False)} % se joue à un ou "
             "deux marchés près : une ligne proche du seuil peut basculer d'un tirage à l'autre.", "",
             "Ce que le banc peut voir. Un avantage planté exprès dans des marchés fabriqués (mesure du 16 décembre 2026, "
             "double barre seule) est confirmé une fois sur deux à partir de +0,3 % par trade pour un trade d'un jour, sur "
             "25 marchés et douze ans comme sur quatre marchés calmes, et neuf fois sur dix à +0,45 %. Mesuré avant le "
             "durcissement de la barre et pas refait depuis : +1,5 % sur deux cryptos, +0,8 % pour une règle tenue quelques "
             "jours. Une règle qui achète en plusieurs fois est confirmée une fois sur deux dès +0,15 à +0,18 % par part. "
             "« Aucune ligne ne passe » veut donc dire « pas de gros avantage », pas « aucun avantage ».", "",
             "Pourquoi une ligne perd : « perd même sans frais » (l'idée ne donne rien), « perd, mangée par les frais » (elle gagne "
             "avant l'écart achat-vente et les nuits, plus après), « ne tient pas » (elle gagne sur une période et perd sur l'autre). "
             "« Perd, stop compté dans la bougie d'entrée » : au moins un trade sur dix est entré puis stoppé dans la même "
             "bougie, où le banc suppose le pire ; sur un marché sans rien à gagner cette prudence fabrique déjà une perte, "
             "la règle n'est donc pas jugée à cette unité de temps.", "",
             "La « ligne principale » d'une technique réunit les marchés pour lesquels sa source la donne, avec les réglages de la "
             "source. Les autres lignes (autres marchés, autres réglages cités par la source) sont des essais de plus : sur "
             "plusieurs milliers de lignes, quelques-unes passent la barre par hasard ; le nombre de lignes jugées est "
             "donné en tête de chaque source.", "",
             "Les adaptations : chaque règle est aussi mesurée dans un seul contexte à la fois, connu avant le trade (marché "
             "au-dessus ou au-dessous de sa moyenne 200 jours la veille, marché calme ou agité par rapport à son habitude, achats "
             "seuls, ventes seules). Le contexte est choisi sur la période de sélection et jugé sur le contrôle, comme le reste.", ""]
    scope = lambda r: f"{r['nom']}, {r['variante']}, {kind_name(r['lot']).lower() if r['portee'] != 'marche' else r['lot']}"
    if len(table):   # un tableau écrit avant la mesure du hasard : sa double barre vaut retenue
        table = table.assign(**{k: table.get(k, np.nan) for k in ("fixe", "hasard", "hasard_ctl")})
        table["fixe"] = table["fixe"].where(table["fixe"].notna(), table["retenue"]).astype(bool)

    def counts(part: pd.DataFrame) -> str:
        fixed = part[part["fixe"]]
        replayed = "" if not len(fixed) or fixed["hasard"].notna().any() else " (pas de marchés fabriqués pour ces bougies)"
        return (f"{int(part['jugee'].sum())} avec assez de jours pour être jugées. Double barre passée : {len(fixed)}. Retenues une "
                f"fois le hasard mesuré : {int(part['retenue'].sum())}{replayed}. Confirmées : {int(part['confirmee'].sum())}.")
    for source, title in SOURCE_NAMES.items():
        every = table[table["source"] == source] if len(table) else table
        if not len(every):
            continue
        every = every[~every["doublon"]]
        part, adapted = every[every["contexte"] == "tout"], every[every["contexte"] != "tout"]
        span = info[source]
        lines += [f"## {title}", "",
                  f"{len(span['markets'])} marchés. Sélection du {day(span['first'])} au {day(span['cut'])}, contrôle du {day(span['cut'])} "
                  f"au {day(span['last'])}. {part['technique'].nunique()} techniques, {len(part)} lignes mesurées, {counts(part)}", "",
                  "### La ligne principale de chaque technique (réglages et marchés de la source)", "",
                  HEAD[0].format("Technique"), HEAD[1]]
        main = part[(part["portee"] == "principale") & part["origine"]]
        lines += [line(r, r["nom"]) for r in main.sort_values("sel_t", ascending=False).to_dict("records")]
        kept = part[part["fixe"]].sort_values(["confirmee", "retenue", "sel_t"], ascending=False)
        if len(kept):
            lines += ["", "### Les lignes qui passent la double barre sur la sélection, et ce qu'elles ont fait ensuite", "",
                      HEAD[0].format("Technique, réglage, lot"), HEAD[1], *[line(r, scope(r)) for r in kept.to_dict("records")]]
        else:
            lines += ["", "Aucune ligne ne passe la barre de sélection."]
        rising = part[part["passe"] & ~part["fixe"]].sort_values("sel_t", ascending=False)
        if len(rising):
            lines += ["", "### Gagnent sur les deux périodes, mais pas mieux qu'un acheteur sans règle (les quinze premières)", "",
                      f"{len(rising)} lignes passent la barre sur leur gain net mais pas sur ce qui dépasse la hausse du marché : "
                      "elles gagnent parce que le marché a monté, et gagneraient moins que lui s'il s'arrêtait.", "",
                      HEAD[0].format("Technique, réglage, lot"), HEAD[1], *[line(r, scope(r)) for r in rising.head(15).to_dict("records")]]
        near = part[part["jugee"] & ~part["fixe"] & ~part["passe"] & (part["sel_net"] > 0) & (part["ctl_net"] > 0)]
        near = near.sort_values("sel_t", ascending=False).head(12)
        if len(near):
            lines += ["", "### Positives sur les deux périodes mais sous la barre (les douze premières)", "",
                      HEAD[0].format("Technique, réglage, lot"), HEAD[1], *[line(r, scope(r)) for r in near.to_dict("records")]]
        if len(adapted):
            kept = adapted[adapted["fixe"]].sort_values(["confirmee", "retenue", "sel_t"], ascending=False)
            lines += ["", "### Adaptations : la même règle gardée dans un seul contexte", "",
                      f"{len(adapted)} lignes de plus (lots réunis seulement, pas marché par marché), {counts(adapted)}"]
            if len(kept):
                lines += ["", HEAD[0].format("Technique, réglage, lot, contexte"), HEAD[1],
                          *[line(r, f"{scope(r)}, {r['contexte']}") for r in kept.head(40).to_dict("records")]]
                if len(kept) > 40:
                    lines += ["", f"Les 40 premières sur {len(kept)} ; le tableau complet est dans fast/data/traders/{source}.csv.gz."]
        lines.append("")
    lines += replication(table)
    lines += ["## Les techniques, une par une", ""]
    for t in catalogue:
        part = table[table["technique"] == t.key] if len(table) else table
        lines += [f"### {t.name}", "",
                  f"Source : {t.who} ({t.url}). {t.claim}".rstrip(), "",
                  f"Règle codée : {t.rule}", ""]
        if t.checked:
            lines += [f"Relecture de la source : {t.checked}", ""]
        if not len(part):
            lines += ["Pas encore mesurée sur ces cours.", ""]
            continue
        for source in [k for k in SOURCE_NAMES if k in set(part["source"])]:
            mine = part[(part["source"] == source) & (part["contexte"] == "tout") & ~part["doublon"]]
            lines += [f"{SOURCE_NAMES[source]} :", "", HEAD[0].format("Réglage, lot"), HEAD[1]]
            shown = mine[mine["portee"].isin(["principale", "tous", "classe"])]
            lines += [line(r, f"{r['variante']}, {kind_name(r['lot']).lower()}") for r in shown.to_dict("records")]
            best = mine[(mine["portee"] == "marche") & mine["jugee"]].sort_values("sel_t", ascending=False).head(3)
            lines += [line(r, f"{r['variante']}, {r['lot']} (un des trois meilleurs marchés à la sélection)") for r in best.to_dict("records")]
            adapted = part[(part["source"] == source) & (part["contexte"] != "tout") & part["retenue"] & ~part["doublon"]]
            lines += [line(r, f"{r['variante']}, {kind_name(r['lot']).lower()}, {r['contexte']} (adaptation retenue)") for r in adapted.to_dict("records")]
            lines.append("")
    return "\n".join(lines)


def replication(table: pd.DataFrame) -> list[str]:
    """La contre-épreuve : chaque ligne confirmée sur les 25 marchés de l'univers, rejouée telle quelle sur les marchés
    hors univers de la même classe. Une ligne d'un seul marché est rejouée sur les autres marchés de sa classe."""
    if not len(table) or not {"jour", "ailleurs"} <= set(table["source"]):
        return []
    kinds = {row[0]: KINDS[row[2]] for row in universe.UNIVERSE}
    here, there = table[(table["source"] == "jour") & table["confirmee"] & ~table["doublon"]], table[table["source"] == "ailleurs"]
    lines = ["## Contre-épreuve : les lignes confirmées, rejouées sur des marchés jamais regardés", "",
             "Une règle qui ne gagne que sur les marchés où on l'a trouvée a de bonnes chances d'être un hasard. Chaque ligne "
             "confirmée sur les bougies journalières est rejouée ici, sans rien changer, sur les marchés hors univers de la "
             "même classe (d'autres cryptos, d'autres indices, d'autres devises, d'autres actions). Même lecture : sélection "
             "avant 2023, contrôle ensuite.", "", HEAD[0].format("Ligne confirmée dans l'univers, puis où elle est rejouée"), HEAD[1]]
    for r in here.sort_values("sel_t", ascending=False).to_dict("records"):
        scope, lot = ("classe", kinds.get(r["lot"], "")) if r["portee"] == "marche" else (r["portee"], r["lot"])
        twin = there[(there["technique"] == r["technique"]) & (there["variante"] == r["variante"]) & (there["contexte"] == r["contexte"])
                     & (there["portee"] == scope) & (there["lot"] == lot)]
        where = r["lot"] if r["portee"] == "marche" else kind_name(r["lot"]).lower()
        name = f"{r['nom']}, {r['variante']}, {where}" + ("" if r["contexte"] == "tout" else f", {r['contexte']}")
        if len(twin):
            lines.append(line(twin.iloc[0], f"{name} : rejouée sur {kind_name(lot).lower()} hors univers"))
        else:
            lines.append(f"| {name} : aucun marché hors univers pour la rejouer | | | | | | | | | | | |")
    return lines + [""]


def run(source: str, markets: dict[str, Bars], catalogue: list[Technique], cut: pd.Timestamp | None, progress=print,
        contexts: bool = False, worlds: int = 0) -> tuple[pd.DataFrame, dict]:
    first = min(int(b.tmin[0]) for b in markets.values())
    last = max(int(b.tmin[-1]) for b in markets.values())
    cut_minute = int(cut.timestamp()) // 60 if cut is not None else first + (last - first) * 2 // 3
    rows, cache, known, seen = [], {0: markets}, {}, set()
    for technique in [t for t in catalogue if {"ailleurs": "jour"}.get(source, source) in t.sources]:
        step = technique.step if source == "minute" else 0
        if step not in cache:
            cache[step] = {epic: resample(b, step) for epic, b in markets.items()}
        if contexts and step not in known:
            known[step] = {epic: context(b) for epic, b in cache[step].items()}
        rows += study(technique, cache[step], cut_minute, source, progress, known.get(step), seen)
    stamp = lambda minute: pd.Timestamp(minute * 60, unit="s", tz="UTC")
    table = chance(source, markets, catalogue, cut, verdicts(pd.DataFrame(rows)), worlds) if rows else pd.DataFrame()
    return table, {"markets": sorted(markets), "first": stamp(first), "cut": stamp(cut_minute), "last": stamp(last)}


def main() -> int:
    from .techniques import CATALOGUE

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", default="jour,ailleurs,seance,demi-heure",
                        help="jour, ailleurs, seance, demi-heure, minute : une ou plusieurs, séparées par des virgules")
    parser.add_argument("--minute", default=str(MINUTE_DIR), help="dossier des cours à la minute")
    parser.add_argument("--only", default="", help="clés de techniques, séparées par des virgules (vide : tout le catalogue)")
    parser.add_argument("--extra", action="store_true", help="télécharger les bougies journalières des marchés hors univers et les séries de référence, rien d'autre")
    args = parser.parse_args()
    if args.extra:
        fetch_reference()
        return fetch_extra()
    only = {k.strip() for k in args.only.split(",") if k.strip()}
    catalogue = [t for t in CATALOGUE if not only or t.key in only]
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    loaders = {"jour": load_daily, "ailleurs": lambda: load_daily(extra=True), "seance": load_sessions, "demi-heure": load_half_hours,
               "minute": lambda: load_minutes(Path(args.minute))}
    for source in [s.strip() for s in args.source.split(",") if s.strip()]:
        markets = loaders[source]()
        if not markets:
            print(f"{SOURCE_NAMES[source]} : aucun cours")
            continue
        table, info = run(source, markets, catalogue, CUTS.get(source), contexts=True, worlds=WORLDS)
        if not len(table):
            print(f"{SOURCE_NAMES[source]} : aucune technique du catalogue ne se joue sur ces cours")
            continue
        table.round(5).to_csv(TABLE_DIR / f"{source}.csv.gz", index=False)
        (TABLE_DIR / f"{source}.json").write_text(json.dumps({k: (v if isinstance(v, list) else v.isoformat()) for k, v in info.items()}), encoding="utf-8")
    tables, info = [], {}
    for source in SOURCE_NAMES:
        path = TABLE_DIR / f"{source}.csv.gz"
        if path.exists() and path.stat().st_size > 2:
            tables.append(pd.read_csv(path))
            raw = json.loads((TABLE_DIR / f"{source}.json").read_text(encoding="utf-8"))
            info[source] = {k: (v if isinstance(v, list) else pd.Timestamp(v)) for k, v in raw.items()}
    table = pd.concat(tables, ignore_index=True) if tables else pd.DataFrame()
    REPORT.write_text(to_markdown(table, CATALOGUE, info), encoding="utf-8")
    print(REPORT.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

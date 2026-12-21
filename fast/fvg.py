"""La façon d'acheter montrée dans la vidéo @luxalgo envoyée par Ben le 12 décembre 2026, mise en règle et mesurée.

    python -m fast.fvg             # cours à 30 minutes du dépôt (2024-2026) : affiche le rapport, n'écrit rien
    python -m fast.fvg --minute    # ajoute les cours à la minute du rejeu (fast/data/replay) : bougies de 1, 5 et 15 minutes

Avec --minute, écrit fast/RESULTATS-fvg.md et fast/data/fvg.csv. Aucune clé, aucun ordre.

Ce que l'assistant de la vidéo trace avant d'acheter, traduit en règle :
  1. Les niveaux. Un creux est le plus bas de 7 bougies (3 de chaque côté), un sommet le plus haut. Les stops des
     autres dorment juste derrière : sous les creux, au-dessus des sommets (la « liquidité »).
  2. Le balayage. Le cours passe sous un creux encore intact, puis revient au-dessus.
  3. L'impulsion. Il repart assez fort pour laisser un trou entre le haut de la bougie 1 et le bas de la bougie 3
     (le « fair value gap », FVG).
  4. L'entrée. Ordre d'achat à cours limité au bord haut du trou : on achète le retour, pas la hausse.
  5. Le stop sous le plus bas du mouvement, l'objectif juste sous le prochain sommet intact au-dessus.
La vente est le miroir exact. Les réglages (PIVOT, LOOKBACK, etc.) ont été fixés avant de lire un résultat, à partir
de ce que montre la vidéo, et aucun n'a été retouché ensuite.

Prix : les bougies sont au cours milieu. On achète au prix vendeur et on vend au prix acheteur, l'écart est donc
payé une fois par aller-retour. Si le stop et l'objectif tombent dans la même bougie, le stop passe d'abord.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore, scan, universe
from .files import minute_files, minutes_of, publish, read_json

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "RESULTATS-fvg.md"
SUMMARY = ROOT / "data" / "fvg.csv"
MINUTE_DIR = ROOT / "data" / "replay"

PIVOT = 3         # un creux est le plus bas de 7 bougies : 3 avant, 3 après
LOOKBACK = 240    # un niveau compte pendant 240 bougies (4 heures en bougies d'une minute, comme sur la vidéo)
SWEEP = 15        # le balayage date de 15 bougies au plus quand le trou se forme
VALID = 15        # l'ordre d'achat reste posé 15 bougies
HOLD = 60         # la position est fermée au cours du moment après 60 bougies
MIN_GAP = 1.0     # trou d'au moins une fois l'écart achat-vente
MIN_RISK = 3.0    # distance entre l'entrée et le stop d'au moins trois écarts (comme l'explorateur)
BUFFER = 1.0      # stop un écart sous le plus bas, objectif un écart sous le sommet
MIN_REWARD = 1.5  # le sommet visé est à 1,5 fois le risque au moins
FIXED_REWARD = 2.0
VARIANTS = [      # nom, balayage exigé, objectif
    ("balayage, trou, objectif au sommet", True, "sommet"),          # la méthode de la vidéo
    ("balayage, trou, objectif 2 fois le risque", True, "fixe"),
    ("trou seul, objectif 2 fois le risque", False, "fixe"),          # sans le balayage : ce qu'il apporte
]
VIDEO = {"marche": "GOLD", "debut": "2026-12-10 03:50", "fin": "2026-12-10 04:20",   # heure UTC
         "trace": "2026-12-10 04:11", "entree": 3781.6, "stop": 3774.45, "objectif": 3795.50}


def _pivots(low: np.ndarray, pivot: int = PIVOT) -> np.ndarray:
    """Indices des creux : la bougie dont le plus bas est le plus bas des `pivot` bougies de chaque côté."""
    floor = pd.Series(low).rolling(2 * pivot + 1, center=True).min().to_numpy()
    return np.flatnonzero(low == floor)


def _pierced(low: np.ndarray, pivots: np.ndarray, pivot: int = PIVOT, lookback: int = LOOKBACK) -> np.ndarray:
    """Pour chaque creux, la première bougie qui passe dessous parmi les `lookback` suivantes (len(low) si aucune)."""
    out = np.full(len(pivots), len(low), dtype=np.int64)
    for rank, j in enumerate(pivots):
        start = j + pivot + 1
        below = low[start:start + lookback] < low[j]
        first = int(below.argmax()) if len(below) else 0
        if len(below) and below[first]:
            out[rank] = start + first
    return out


def setups(o, h, l, c, sp, joined) -> list[dict]:
    """Les occasions d'achat. `joined[i]` : les bougies i-2, i-1 et i se suivent sans coupure.

    Chaque occasion donne la bougie i où le trou est formé, l'entrée (bord haut du trou), le stop, l'objectif au
    sommet (nan s'il n'y en a pas d'assez loin) et si un creux a été balayé puis repris juste avant."""
    n = len(c)
    if n < 2 * PIVOT + 3:
        return []
    lows, highs = _pivots(l), _pivots(-h)
    low_hit, high_hit = _pierced(l, lows), _pierced(-h, highs)
    # Le creux le plus bas percé à chaque bougie, puis sur les SWEEP dernières bougies.
    swept = np.full(n, np.nan)
    done = low_hit < n
    np.fmin.at(swept, low_hit[done], l[lows[done]])
    recent = pd.Series(swept).rolling(SWEEP + 1, min_periods=1).min().to_numpy()
    floor = pd.Series(l).rolling(SWEEP, min_periods=SWEEP).min().shift(1).to_numpy()   # plus bas des SWEEP bougies d'avant
    gap = np.zeros(n)
    gap[2:] = l[2:] - h[:-2]
    found = (gap >= MIN_GAP * sp) & joined & (sp > 0)
    out = []
    for i in np.flatnonzero(found):
        entry, stop = l[i], floor[i] - BUFFER * sp[i]
        risk = entry - stop
        if not risk >= MIN_RISK * sp[i]:    # aussi faux quand le plus bas manque (début des cours)
            continue
        a, b = np.searchsorted(highs, i - LOOKBACK), np.searchsorted(highs, i - PIVOT, side="right")
        levels = h[highs[a:b]][high_hit[a:b] > i] - BUFFER * sp[i]     # sommets connus et encore intacts
        far = levels[levels >= entry + MIN_REWARD * risk]
        out.append({"i": int(i), "entree": float(entry), "stop": float(stop),
                    "sommet": float(far.min()) if len(far) else float("nan"),
                    "balayage": bool(recent[i] == recent[i] and c[i] > recent[i])})
    return out


def play(o, h, l, c, sp, last, i: int, entry: float, stop: float, target: float) -> dict | None:
    """Un ordre d'achat à cours limité posé après la bougie i, puis la position jusqu'à sa sortie.

    Rend None si l'ordre n'est pas servi : le cours atteint l'objectif sans repasser par l'entrée, la séance se
    termine (`last`), ou VALID bougies passent."""
    n = len(c)
    fill = -1
    for j in range(i + 1, min(i + VALID, n - 1) + 1):
        if l[j] + sp[j] / 2 <= entry:              # le prix vendeur touche la limite
            fill = j
            break
        if h[j] - sp[j] / 2 >= target or last[j]:  # parti sans nous, ou fin de séance
            return None
    if fill < 0:
        return None
    gapped = o[fill] + sp[fill] / 2 <= entry       # bougie ouverte sous la limite : servi à l'ouverture
    paid = o[fill] + sp[fill] / 2 if gapped else entry
    for j in range(fill, min(fill + HOLD, n - 1) + 1):
        if l[j] - sp[j] / 2 <= stop:
            opened_past = j > fill or gapped     # bougie ouverte sous le stop : sorti à l'ouverture, pas au stop
            return {"ouverture": fill, "fermeture": j, "entree": paid, "sortie": min(stop, o[j] - sp[j] / 2) if opened_past else stop,
                    "issue": "stop", "ecart": sp[fill]}
        if j > fill and h[j] - sp[j] / 2 >= target:   # pas d'objectif dans la bougie d'entrée : l'ordre des deux est inconnu
            return {"ouverture": fill, "fermeture": j, "entree": paid, "sortie": max(target, o[j] - sp[j] / 2),
                    "issue": "objectif", "ecart": sp[fill]}
        if last[j] or j == fill + HOLD or j == n - 1:
            return {"ouverture": fill, "fermeture": j, "entree": paid, "sortie": c[j] - sp[j] / 2, "issue": "durée", "ecart": sp[fill]}
    return None


def prepare(bars: pd.DataFrame, step: int) -> dict:
    """Bougies en tableaux, avec les coupures : `joined` (trois bougies qui se suivent) et `last` (dernière avant une
    coupure de plus de deux heures, où tout est fermé)."""
    stamps = bars.index.tz_convert("UTC")
    minute = minutes_of(stamps)
    n = len(bars)
    joined = np.zeros(n, dtype=bool)
    joined[2:] = (minute[2:] - minute[:-2]) == 2 * step
    last = np.ones(n, dtype=bool)
    last[:-1] = np.diff(minute) > max(120, 4 * step)
    data = {k: bars[k].to_numpy(float) for k in ("open", "high", "low", "close", "spread")}
    return {**data, "joined": joined, "last": last, "stamps": stamps}


def line(stamps, side: str, done: dict, stop: float, target: float, risk: float, **more) -> dict:
    """Un trade en une ligne de tableau : prix en positif (la vente est jouée sur des cours négatifs), gains en % du prix
    d'entrée et en nombre de risques."""
    gain, base = done["sortie"] - done["entree"], abs(done["entree"])
    return {"ouverture_utc": stamps[done["ouverture"]], "fermeture_utc": stamps[done["fermeture"]], **more, "sens": side, "entree": base,
            "stop": abs(stop), "objectif": abs(target), "sortie": abs(done["sortie"]), "issue": done["issue"], "ecart_pct": done["ecart"] / base * 100,
            "resultat_pct": gain / base * 100, "brut_pct": (gain + done["ecart"]) / base * 100, "r": gain / risk}


def trades_of(bars: pd.DataFrame, step: int, epic: str = "", kind: str = "", label: str = "") -> pd.DataFrame:
    """Tous les trades des trois variantes sur un marché, achats et ventes, une position à la fois par variante."""
    m = prepare(bars, step)
    o, h, l, c, sp, joined, last, stamps = (m[k] for k in ("open", "high", "low", "close", "spread", "joined", "last", "stamps"))
    sides = [("achat", (o, h, l, c)), ("vente", (-o, -l, -h, -c))]     # la vente : les mêmes cours, signe inversé
    found = sorted(((s["i"], side, s) for side, prices in sides for s in setups(*prices, sp, joined)), key=lambda x: x[0])
    lists = {side: [x.tolist() for x in (*prices, sp, last)] for side, prices in sides}   # lire un nombre à la fois va bien plus vite dans une liste
    rows = []
    for name, need_sweep, goal in VARIANTS:
        busy = -1
        for i, side, s in found:
            if i <= busy or (need_sweep and not s["balayage"]):
                continue
            risk = s["entree"] - s["stop"]
            target = s["sommet"] if goal == "sommet" else s["entree"] + FIXED_REWARD * risk
            if target != target:
                continue
            done = play(*lists[side], i, s["entree"], s["stop"], target)
            if done is None:
                continue
            busy = done["fermeture"]
            rows.append(line(stamps, side, done, s["stop"], target, risk, marche=epic, classe=kind, bougie=label, idee=name))
    return pd.DataFrame(rows)


# --- Cours ---

def half_hour_markets() -> dict[str, tuple[str, pd.DataFrame]]:
    """Cours à 30 minutes du dépôt : jour et nuit pour 9 marchés, séance du marché pour les indices et les actions."""
    found = {epic: (row["type"], scan.half_hours(epic)[0]) for epic, row in read_json(universe.DATA_DIR / "marches.json").items()}
    return {epic: (kind, bars) for epic, (kind, bars) in found.items() if bars is not None and len(bars)}


def minute_markets(data_dir: Path = MINUTE_DIR) -> dict[str, tuple[str, pd.DataFrame]]:
    """Cours à la minute du rejeu, pour les fichiers qui ont le plus haut et le plus bas de chaque minute."""
    out = {}
    for epic, kind, frame in minute_files(data_dir):
        if not {"open", "high", "low", "close", "spread"} <= set(frame.columns):
            continue
        frame = frame[(frame["close"] > 0) & (frame["spread"] >= 0)]
        if len(frame):
            out[epic] = (kind, scan._clean(frame))
    return out


def resample(bars: pd.DataFrame, minutes: int) -> pd.DataFrame:
    if minutes == 1:
        return bars
    grouped = bars.resample(f"{minutes}min")
    out = pd.DataFrame({"open": grouped["open"].first(), "high": grouped["high"].max(), "low": grouped["low"].min(),
                        "close": grouped["close"].last(), "spread": grouped["spread"].last()})
    return out.dropna()


# --- Mesure ---

YEARS = (pd.Timestamp(scan.CONTROL_FROM, tz="UTC"), "2024-2025", "2026")   # les deux périodes des cours à 30 minutes : leur limite et leurs noms


def halves(trades: pd.DataFrame) -> tuple[pd.Timestamp, str, str]:
    """Les deux périodes des cours à la minute : la première et la deuxième moitié."""
    first, last = trades["ouverture_utc"].min(), trades["ouverture_utc"].max()
    return first + (last - first) / 2, "1re moitié", "2e moitié"


def cell(trades: pd.DataFrame, review: dict, split: pd.Timestamp, tries: pd.Series | None = None) -> dict:
    """Bilan d'un groupe de trades (même mesure que l'explorateur), avec le net de chaque partie de la période."""
    row = explore.measure(trades, review, tries=tries)
    early = trades["ouverture_utc"] < split
    row["r"] = float(trades["r"].mean())
    row["net_debut_pct"] = float(trades.loc[early, "resultat_pct"].mean())
    row["net_fin_pct"] = float(trades.loc[~early, "resultat_pct"].mean())
    row["tient"] = bool(row["verdict"] == "à confirmer" and row["net_debut_pct"] > 0 and row["net_fin_pct"] > 0)
    return row


def table(trades: pd.DataFrame, by: list[str], review: dict, split: pd.Timestamp, measure=cell) -> list[dict]:
    return [{**dict(zip(by, key)), **measure(group, review, split)} for key, group in trades.groupby(by, sort=False)]


def summary(parts: dict[str, pd.DataFrame], by: list[str], review: dict, measure=cell) -> pd.DataFrame:
    """Les bilans des trades de chaque jeu de cours (« 30 min », « minute »), en un tableau."""
    return pd.DataFrame([{"cours": name, **row} for name, trades in parts.items() if len(trades)
                         for row in table(trades, by, review, (YEARS if name == "30 min" else halves(trades))[0], measure)])


def study(markets: dict[str, tuple[str, pd.DataFrame]], steps: list[int], rule=trades_of, progress=print) -> pd.DataFrame:
    parts = []
    for epic, (kind, bars) in markets.items():
        for step in steps:
            part = rule(resample(bars, step) if step < 30 else bars, step, epic, kind, f"{step} min")
            if len(part):
                parts.append(part)
        progress(f"{epic} : {sum(len(p) for p in parts)} trades au total")
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def video_check(markets: dict[str, tuple[str, pd.DataFrame]]) -> list[dict]:
    """Ce que la règle trouve sur l'or à la minute au moment de la vidéo : les achats possibles, sans condition."""
    if VIDEO["marche"] not in markets:
        return []
    bars = markets[VIDEO["marche"]][1]
    m = prepare(bars, 1)
    rows = []
    for s in setups(m["open"], m["high"], m["low"], m["close"], m["spread"], m["joined"]):
        stamp = m["stamps"][s["i"]]
        if pd.Timestamp(VIDEO["debut"], tz="UTC") <= stamp <= pd.Timestamp(VIDEO["fin"], tz="UTC"):
            done = play(m["open"], m["high"], m["low"], m["close"], m["spread"], m["last"], s["i"], s["entree"], s["stop"],
                        s["sommet"] if s["sommet"] == s["sommet"] else s["entree"] + FIXED_REWARD * (s["entree"] - s["stop"]))
            rows.append({"heure_utc": stamp, **s, "issue": done["issue"] if done else "pas servi",
                         "sortie": done["sortie"] if done else float("nan")})
    return rows


def video_order(markets: dict[str, tuple[str, pd.DataFrame]], minutes: int = 60) -> dict | None:
    """L'ordre d'achat tracé dans la vidéo, sur nos cours à la minute : le prix vendeur est-il revenu à l'entrée
    avant que le prix acheteur touche l'objectif ?"""
    if VIDEO["marche"] not in markets:
        return None
    bars = markets[VIDEO["marche"]][1]
    start = pd.Timestamp(VIDEO["trace"], tz="UTC")
    after = bars[(bars.index > start) & (bars.index <= start + pd.Timedelta(minutes=minutes))]
    if after.empty:
        return None
    ask, bid = after["low"] + after["spread"] / 2, after["high"] - after["spread"] / 2
    reached = bid[bid >= VIDEO["objectif"]]
    until = reached.index[0] if len(reached) else after.index[-1]
    before = ask[ask.index <= until]
    return {"plus_bas_vendeur": float(before.min()), "heure_plus_bas": before.idxmin(), "servi": bool(before.min() <= VIDEO["entree"]),
            "objectif_touche": reached.index[0] if len(reached) else None}


# --- Rapport ---

TITLES = {"idee": "Version", "bougie": "Bougie", "classe": "Classe", "sens": "Sens", "marche": "Marché"}
fr = explore._fr


def dates(trades: pd.DataFrame) -> str:
    return f"du {trades['ouverture_utc'].min():%d/%m/%Y} au {trades['ouverture_utc'].max():%d/%m/%Y}"


def markdown_table(trades: pd.DataFrame, by: list[str], review: dict, periods: tuple[pd.Timestamp, str, str], unit: str = "Essais", measure=cell) -> list[str]:
    """Le tableau des bilans par groupe, du meilleur t au moins bon."""
    split, first, second = periods
    lines = [f"| {' | '.join(TITLES[n] for n in by)} | Trades | {unit} | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | {first} | {second} | Verdict |",
             "|" + "---|" * len(by) + "---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in sorted(table(trades, by, review, split, measure), key=lambda r: -(r["t"] if r["t"] == r["t"] else -99)):
        verdict = "tient sur les deux périodes" if r["tient"] else ("une seule période" if r["verdict"] == "à confirmer" else r["verdict"])
        names = " | ".join(explore.class_name(r[n]) for n in by)
        lines.append(f"| {names} | {r['trades']} | {r['groupes']} | {fr(r['net_pct'])} % | {fr(r['brut_pct'])} % | {fr(r['ecart_pct'], 3, False)} % | "
                     f"{r['gagnants'] * 100:.0f} % | {fr(r['r'], 2)} | {fr(r['t'], 1)} | {fr(r['net_debut_pct'])} % | {fr(r['net_fin_pct'])} % | {verdict} |")
    return lines + [""]


def endings(trades: pd.DataFrame, by: list[str], last: str) -> list[str]:
    """Part des trades sortis au stop, à l'objectif ou à `last` (« durée », « fin de séance »), par groupe."""
    lines = ["Comment les trades se terminent :", "", f"| {' | '.join(TITLES[n] for n in by)} | Trades | Au stop | À l'objectif | À la {last} |",
             "|" + "---|" * len(by) + "---:|---:|---:|---:|"]
    for key, group in trades.groupby(by, sort=False):
        shares = " | ".join(f"{(group['issue'] == name).mean() * 100:.0f} %" for name in ("stop", "objectif", last))
        lines.append(f"| {' | '.join(key)} | {len(group)} | {shares} |")
    return lines + [""]


def to_markdown(half: pd.DataFrame, minute: pd.DataFrame, check: list[dict], review: dict, counts: dict, order: dict | None = None) -> str:
    lines = [
        "# La façon d'acheter de la vidéo @luxalgo, mise en règle et mesurée",
        "",
        "Vidéo envoyée par Ben le 12 décembre 2026 : sur l'or en bougies d'une minute, l'assistant trace des niveaux puis un achat. "
        "Ce fichier est écrit par `python -m fast.fvg --minute`. Aucun ordre n'est passé.",
        "",
        "## La règle",
        "",
        "1. Les niveaux. Un creux est le plus bas de 7 bougies, un sommet le plus haut de 7 bougies. Les stops des autres traders "
        "sont juste derrière : sous les creux, au-dessus des sommets.",
        "2. Le balayage. Le cours passe sous un creux encore intact, puis revient au-dessus (les stops sont pris).",
        "3. L'impulsion. Il repart assez fort pour laisser un trou entre le haut de la première bougie et le bas de la troisième.",
        "4. L'entrée. Un ordre d'achat attend au bord haut du trou : on achète le retour du cours, pas sa hausse.",
        "5. Le stop est sous le plus bas du mouvement, l'objectif juste sous le prochain sommet intact au-dessus.",
        "",
        "La vente est le miroir. Trois versions sont comparées : la méthode complète, la même avec un objectif fixe à 2 fois le "
        "risque, et le trou seul sans balayage (pour voir ce que le balayage apporte).",
        "",
        f"Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés : le balayage date de {SWEEP} bougies au plus, "
        f"l'ordre reste {VALID} bougies, la position est fermée après {HOLD} bougies ou avant une coupure de plus de deux heures, "
        f"un niveau compte {LOOKBACK} bougies, le trou vaut au moins {fr(MIN_GAP, 0, False)} fois l'écart achat-vente, le risque au moins "
        f"{fr(MIN_RISK, 0, False)} fois, le sommet visé est à {fr(MIN_REWARD, 1, False)} fois le risque au moins. Une position à la fois par marché.",
        "",
        "Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop "
        "passe d'abord. La prime du stop garanti de Capital.com n'est pas comptée.",
        "",
        f"Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À {fr(review['keep_t'], 0, False)} ou plus "
        "une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, "
        "une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.",
        "",
    ]
    if check:
        lines += ["## Contrôle : la règle retrouve-t-elle le trade de la vidéo ?", "",
                  f"Vidéo : achat vers {fr(VIDEO['entree'], 1, False)}, stop {fr(VIDEO['stop'], 2, False)}, objectif {fr(VIDEO['objectif'], 2, False)}, "
                  "tracé à 5 h 11 heure de Paris le 10 décembre 2026. Ce que la règle voit sur l'or à la minute à ce moment-là :", "",
                  "| Heure de Paris | Entrée | Stop | Sommet visé | Balayage | Issue | Sortie |", "|---|---:|---:|---:|---|---|---:|"]
        for r in check:
            lines.append(f"| {r['heure_utc'].tz_convert(explore.PARIS):%H h %M} | {fr(r['entree'], 2, False)} | {fr(r['stop'], 2, False)} | "
                         f"{fr(r['sommet'], 2, False)} | {'oui' if r['balayage'] else 'non'} | {r['issue']} | {fr(r['sortie'], 2, False)} |")
        lines.append("")
    if order:
        paris = lambda stamp: f"{stamp.tz_convert(explore.PARIS):%H h %M}"
        end = (f"avant que l'objectif soit touché à {paris(order['objectif_touche'])}" if order["objectif_touche"] is not None
               else "dans l'heure qui suit, et l'objectif n'a pas été touché non plus")
        lines += [f"L'ordre de la vidéo sur nos cours de Capital.com : après le tracé, le prix vendeur le plus bas a été "
                  f"{fr(order['plus_bas_vendeur'], 2, False)} à {paris(order['heure_plus_bas'])}, {end}. "
                  + (f"L'achat à {fr(VIDEO['entree'], 1, False)} aurait été servi." if order["servi"] else
                     f"Le cours n'est donc pas revenu à {fr(VIDEO['entree'], 1, False)} : l'ordre d'achat n'aurait pas été servi, la hausse s'est faite sans lui."),
                  ""]
    if len(half):
        lines += ["## Bougies de 30 minutes, depuis 2024", "",
                  f"{counts.get('half', 0)} marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; "
                  f"séance du marché pour les indices et les actions), {dates(half)} : {len(half)} trades. "
                  "Périodes : 2024-2025 puis 2026.", "",
                  *markdown_table(half, ["idee"], review, YEARS), "Par classe d'actifs :", "", *markdown_table(half, ["idee", "classe"], review, YEARS)]
    if len(minute):
        periods = halves(minute)
        lines += ["## Bougies de 1, 5 et 15 minutes, cours à la minute du rejeu", "",
                  f"{counts.get('minute', 0)} marchés, {dates(minute)}, jour, nuit et week-end : {len(minute)} trades. "
                  "Périodes : première et deuxième moitié.", "",
                  *markdown_table(minute, ["idee", "bougie"], review, periods), "Par classe d'actifs :", "",
                  *markdown_table(minute, ["idee", "bougie", "classe"], review, periods), *endings(minute, ["idee", "bougie"], "durée")]
        gold = minute[minute["marche"] == "GOLD"]
        if len(gold):
            lines += ["L'or seul (le marché de la vidéo) :", "", *markdown_table(gold, ["idee", "bougie"], review, periods)]
    elif not len(half):
        lines += ["Aucun trade.", ""]
    return "\n".join(lines)


def load_markets(doc: str) -> tuple[dict, dict]:
    """Lit la ligne de commande, puis les cours : ceux à 30 minutes du dépôt et, avec --minute, ceux du rejeu."""
    parser = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--minute", action="store_true", help="ajoute les cours à la minute du rejeu")
    parser.add_argument("--data", default=str(MINUTE_DIR))
    args = parser.parse_args()
    minute = minute_markets(Path(args.data)) if args.minute else {}
    if args.minute and not minute:
        raise SystemExit(f"Aucun cours à la minute avec plus haut et plus bas dans {args.data}")
    return half_hour_markets(), minute


def finish(report: Path, text: str, table_path: Path, table: pd.DataFrame, minute: dict) -> int:
    """Le rapport publié réunit les deux jeux de cours : sans les cours à la minute il est affiché, pas enregistré, sinon
    il perdrait sa moitié (ces cours ne sont pas dans le dépôt)."""
    if minute:
        publish(report, text, table_path, table)
    else:
        print(text)
    return 0


def main() -> int:
    half_markets, minute_data = load_markets(__doc__)
    review = explore.load_config()["review"]
    half, minute = study(half_markets, [30]), study(minute_data, [1, 5, 15])
    text = to_markdown(half, minute, video_check(minute_data), review, {"half": len(half_markets), "minute": len(minute_data)}, video_order(minute_data))
    return finish(OUT, text, SUMMARY, summary({"30 min": half, "minute": minute}, ["idee", "bougie", "classe"], review), minute_data)


if __name__ == "__main__":
    raise SystemExit(main())

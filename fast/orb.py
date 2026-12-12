"""La méthode du pack « Day Trader Skill » montré dans la vidéo @paul.automatise envoyée par Ben le 12 décembre 2026,
mise en règle et mesurée.

    python -m fast.orb             # version approchée en bougies de 30 minutes du dépôt (2024-2026)
    python -m fast.orb --minute    # ajoute la règle exacte sur les cours à la minute du rejeu (fast/data/replay)

Écrit fast/RESULTATS-orb.md et fast/data/orb.csv. Aucune clé, aucun ordre.

La règle, telle que la vidéo et la page github.com/Jakeschincariol/day-trader-skill la donnent sur Tesla le 19 octobre 2026 :
  1. La plage d'ouverture : le plus haut et le plus bas des 15 premières minutes de la séance.
  2. L'entrée : la première bougie de 5 minutes qui clôture au-dessus de la plage. Achat à cette clôture.
  3. Le stop au milieu de la plage, l'objectif à une fois le risque au-dessus de l'entrée.
  4. Tout est fermé 5 minutes avant la fin de la séance.
Le pack n'achète que la hausse. La vente (première clôture sous la plage) est le miroir exact, mesurée à part. Une
deuxième version garde la position jusqu'à la fin de séance, sans objectif, pour voir ce que l'objectif apporte.
Les réglages ont été fixés avant de lire un résultat, d'après la vidéo, et aucun n'a été retouché ensuite.

Prix : les bougies sont au cours milieu. On achète au prix vendeur et on vend au prix acheteur, l'écart est donc
payé une fois par aller-retour. Si le stop et l'objectif tombent dans la même bougie, le stop passe d'abord.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore, fvg, scan, universe
from .universe import LONDON, NY, PARIS

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "RESULTATS-orb.md"
SUMMARY = ROOT / "data" / "orb.csv"
MINUTE_DIR = fvg.MINUTE_DIR

RANGE_MIN = 15     # la plage d'ouverture : les 15 premières minutes de la séance
STEP = 5           # le déclenchement se lit à la clôture d'une bougie de 5 minutes
FLAT_BEFORE = 5    # tout est fermé 5 minutes avant la fin de la séance (15 h 55 à New York)
REWARD = 1.0       # objectif à une fois le risque
MIN_RISK = 3.0     # distance entre l'entrée et le stop d'au moins trois écarts achat-vente (comme l'explorateur)
MIN_COVER = 2 / 3  # la plage se lit sur au moins deux tiers de ses bougies, la première dans les deux premières
VIDEO_RULE = "objectif à une fois le risque"
VARIANTS = [(VIDEO_RULE, REWARD), ("gardé jusqu'à la fin de séance", float("inf"))]

TOKYO, HONG_KONG = "Asia/Tokyo", "Asia/Hong_Kong"
STOCKS = [("New York", NY, "09:30", "16:00")]
ALL_HOURS = [("Asie", TOKYO, "09:00", "15:00"), ("Londres", LONDON, "08:00", "13:30"), ("New York", NY, "09:30", "16:00")]
INDEX_SESSIONS = {   # la séance de la bourse dont l'indice est tiré
    **{epic: ("New York", NY, "09:30", "16:00") for epic in ("US100", "US500", "US30", "RTY")},
    **{epic: ("Europe", PARIS, "09:00", "17:30") for epic in ("DE40", "FR40", "EU50")},
    "UK100": ("Londres", LONDON, "08:00", "16:30"),
    "J225": ("Asie", TOKYO, "09:00", "15:30"),
    "HK50": ("Asie", HONG_KONG, "09:30", "16:00"),
}
VIDEO = {"marche": "TSLA", "jour": "2026-10-19", "bas": 354.47, "haut": 362.18, "cloture": 364.18, "heure": "10 h 15",
         "stop": 358.32, "objectif": 370.04}


def sessions(epic: str, kind: str) -> list[tuple[str, str, str, str]]:
    """Les séances d'un marché du rejeu : (nom, fuseau, ouverture, fin). Les marchés cotés jour et nuit en ont trois,
    comme dans le tour des marchés."""
    if kind == "SHARES":
        return STOCKS
    if kind == "INDICES":
        return [INDEX_SESSIONS[epic]] if epic in INDEX_SESSIONS else []
    return ALL_HOURS


def _minutes(clock: str) -> int:
    hours, minutes = clock.split(":")
    return int(hours) * 60 + int(minutes)


def _utc(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    return index.tz_convert("UTC") if index.tz is not None else index.tz_localize("UTC")


def play(o, h, l, c, sp, start: int, end: int, stop: float, target: float) -> dict:
    """Un achat à la clôture de la bougie `start`, suivi bougie par bougie jusqu'à `end`, dernière bougie avant la
    fermeture. Une bougie ouverte sous le stop sort à son ouverture, pas au stop."""
    half = sp / 2
    paid = c[start] + half[start]
    for j in range(start + 1, end + 1):
        if l[j] - half[j] <= stop:
            return {"fermeture": j, "entree": paid, "sortie": min(stop, o[j] - half[j]), "issue": "stop",
                    "ambigu": bool(h[j] - half[j] >= target)}
        if h[j] - half[j] >= target:
            return {"fermeture": j, "entree": paid, "sortie": max(target, o[j] - half[j]), "issue": "objectif", "ambigu": False}
    return {"fermeture": end, "entree": paid, "sortie": c[end] - half[end], "issue": "fin de séance", "ambigu": False}


def session_trades(o, h, l, c, sp, rel, bar: int, flat: int, range_min: int = RANGE_MIN, step: int = STEP) -> tuple[list[dict], int]:
    """Les achats d'une séance : au plus un, joué dans chaque version. Rend aussi 1 si le signal a été écarté parce
    que le stop est trop près pour l'écart achat-vente.

    `rel` : minutes écoulées depuis l'ouverture au début de chaque bougie ; `bar` : durée d'une bougie ; `flat` :
    minute où tout est fermé. Rien ne regarde l'avenir : la plage est lue sur ses propres bougies, le signal sur
    une clôture, et la position n'est suivie que sur les bougies d'après."""
    opening = np.flatnonzero(rel < range_min)
    if len(opening) < math.ceil(range_min / bar * MIN_COVER) or rel[opening[0]] >= 2 * bar:
        return [], 0
    top, bottom = h[opening].max(), l[opening].min()
    middle = (top + bottom) / 2
    after = np.flatnonzero((rel >= range_min) & (rel < flat))
    if not len(after):
        return [], 0
    slot = rel[after] // step
    closes = after[np.r_[slot[1:] != slot[:-1], True]]              # la dernière bougie de chaque tranche de `step` minutes
    closes = closes[(rel[closes] // step + 1) * step < flat]        # il reste du temps avant la fermeture
    hit = closes[c[closes] > top]
    if not len(hit):
        return [], 0
    start, end = int(hit[0]), int(after[-1])
    risk = c[start] - middle
    if not risk >= MIN_RISK * sp[start]:
        return [], 1
    out = []
    for name, reward in VARIANTS:
        target = c[start] + reward * risk
        out.append({"idee": name, "ouverture": start, "cloture": float(c[start]), "stop": float(middle), "objectif": float(target),
                    "risque": float(risk), "haut": float(top), "bas": float(bottom), "ecart": float(sp[start]),
                    **play(o, h, l, c, sp, start, end, middle, target)})
    return out, 0


def trades_of(bars: pd.DataFrame, bar: int, plan: list[tuple[str, str, str, str]], epic: str = "", kind: str = "",
              range_min: int = RANGE_MIN, step: int = STEP, flat_before: int = FLAT_BEFORE) -> tuple[pd.DataFrame, int]:
    """Tous les trades d'un marché sur ses séances, achats et ventes, avec le nombre de signaux écartés."""
    stamps = _utc(bars.index)
    o, h, l, c, sp = (bars[k].to_numpy(float) for k in ("open", "high", "low", "close", "spread"))
    sides = [("achat", (o, h, l, c)), ("vente", (-o, -l, -h, -c))]     # la vente : les mêmes cours, signe inversé
    length = pd.Timedelta(minutes=bar)
    rows, skipped = [], 0
    for label, zone, first, last in plan:
        local = stamps.tz_convert(zone).tz_localize(None)
        minute = (local.hour * 60 + local.minute).to_numpy()
        day = local.to_numpy().astype("datetime64[D]").astype(np.int64)
        opens, ends = _minutes(first), _minutes(last)
        inside = np.flatnonzero((minute >= opens) & (minute < ends))
        if not len(inside):
            continue
        for chunk in np.split(inside, np.flatnonzero(np.diff(day[inside])) + 1):
            a, b = int(chunk[0]), int(chunk[-1]) + 1
            rel = minute[a:b] - opens
            for side, (so, sh, sl, sc) in sides:
                found, short = session_trades(so[a:b], sh[a:b], sl[a:b], sc[a:b], sp[a:b], rel, bar, ends - opens - flat_before,
                                              range_min, step)
                skipped += short
                for t in found:
                    gain, base = t["sortie"] - t["entree"], abs(t["entree"])
                    rows.append({"ouverture_utc": stamps[a + t["ouverture"]] + length, "fermeture_utc": stamps[a + t["fermeture"]] + length,
                                 "marche": epic, "classe": kind, "seance": label, "idee": t["idee"], "sens": side,
                                 "haut": max(abs(t["haut"]), abs(t["bas"])), "bas": min(abs(t["haut"]), abs(t["bas"])),
                                 "cloture": abs(t["cloture"]), "entree": base, "stop": abs(t["stop"]), "objectif": abs(t["objectif"]),
                                 "sortie": abs(t["sortie"]), "issue": t["issue"], "ambigu": t["ambigu"],
                                 "ecart_pct": t["ecart"] / base * 100, "resultat_pct": gain / base * 100,
                                 "brut_pct": (gain + t["ecart"]) / base * 100, "r": gain / t["risque"]})
    return pd.DataFrame(rows), skipped


# --- Cours ---

def half_hour_plan(epic: str) -> list[tuple[str, str, str, str]]:
    """Les séances du tour des marchés pour les bougies de 30 minutes. La fin est celle de la dernière bougie."""
    end = lambda clock: f"{(_minutes(clock) + 30) // 60:02d}:{(_minutes(clock) + 30) % 60:02d}"
    _, _, _, zone, first, last = universe.BY_EPIC[epic]
    plan = {scan.HOME[zone]: (zone, first, end(last))}
    if epic in scan.ALL_HOURS:
        plan = {**{label: (z, a, end(b)) for label, (z, a, b) in scan.EXTRA.items()}, **plan}
    return [(label, *rest) for label, rest in plan.items()]


def study(markets: dict[str, tuple[str, pd.DataFrame]], minute: bool, progress=print) -> tuple[pd.DataFrame, int]:
    """La règle sur chaque marché : exacte sur les cours à la minute, approchée sur les bougies de 30 minutes (plage et
    déclenchement sur une bougie de 30 minutes, fermeture à la fin de la dernière bougie)."""
    parts, skipped = [], 0
    for epic, (kind, bars) in markets.items():
        if minute:
            part, short = trades_of(bars, 1, sessions(epic, kind), epic, kind)
        elif epic in universe.BY_EPIC:
            part, short = trades_of(bars, 30, half_hour_plan(epic), epic, kind, range_min=30, step=30, flat_before=0)
        else:
            continue
        skipped += short
        if len(part):
            parts.append(part)
        progress(f"{epic} : {sum(len(p) for p in parts)} trades au total")
    return (pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()), skipped


def video_check(markets: dict[str, tuple[str, pd.DataFrame]]) -> dict | None:
    """Ce que la règle fait sur Tesla le jour de la vidéo, sur nos cours à la minute."""
    if VIDEO["marche"] not in markets:
        return None
    kind, bars = markets[VIDEO["marche"]]
    stamps, day = _utc(bars.index), pd.Timestamp(VIDEO["jour"], tz="UTC")
    found, _ = trades_of(bars[(stamps >= day) & (stamps < day + pd.Timedelta(days=1))], 1, STOCKS, VIDEO["marche"], kind)
    if found.empty:
        return None
    pick = found[(found["sens"] == "achat") & (found["idee"] == VIDEO_RULE)]
    return pick.iloc[0].to_dict() if len(pick) else None


# --- Mesure ---

def measure(trades: pd.DataFrame, review: dict, split: pd.Timestamp) -> dict:
    """Bilan d'un groupe de trades. Le t porte sur le résultat de chaque jour (somme des trades du jour, à mise égale) :
    une cassure d'ouverture se joue une fois par séance et les marchés cassent leur plage ensemble, les trades d'un
    même jour ne sont donc pas des essais séparés."""
    daily = trades.groupby(trades["ouverture_utc"].dt.floor("D"))["resultat_pct"].sum()
    spread = daily.std(ddof=1) if len(daily) > 1 else float("nan")
    t = daily.mean() / (spread / math.sqrt(len(daily))) if spread == spread and spread > 0 else float("nan")
    if len(daily) < review["min_groups"] or t != t:
        verdict = "trop tôt"
    elif t <= review["cut_t"]:
        verdict = "à couper"
    elif t >= review["keep_t"]:
        verdict = "à confirmer"
    else:
        verdict = "rien de net"
    early, late = trades[trades["ouverture_utc"] < split], trades[trades["ouverture_utc"] >= split]
    row = {"trades": int(len(trades)), "groupes": int(len(daily)), "net_pct": float(trades["resultat_pct"].mean()),
           "brut_pct": float(trades["brut_pct"].mean()), "ecart_pct": float(trades["ecart_pct"].mean()),
           "gagnants": float((trades["resultat_pct"] > 0).mean()), "r": float(trades["r"].mean()), "t": float(t), "verdict": verdict,
           "net_debut_pct": float(early["resultat_pct"].mean()) if len(early) else float("nan"),
           "net_fin_pct": float(late["resultat_pct"].mean()) if len(late) else float("nan")}
    row["tient"] = bool(verdict == "à confirmer" and row["net_debut_pct"] > 0 and row["net_fin_pct"] > 0)
    return row


def table(trades: pd.DataFrame, by: list[str], review: dict, split: pd.Timestamp) -> list[dict]:
    if trades.empty:
        return []
    return [{**dict(zip(by, key if isinstance(key, tuple) else (key,))), **measure(group, review, split)}
            for key, group in trades.groupby(by, sort=False)]


def outcomes(trades: pd.DataFrame, by: list[str]) -> list[dict]:
    """Part des trades sortis au stop, à l'objectif ou à la fin de séance, par groupe."""
    if trades.empty:
        return []
    return [{**dict(zip(by, key if isinstance(key, tuple) else (key,))), "trades": int(len(group)),
             **{name: float((group["issue"] == name).mean()) for name in ("stop", "objectif", "fin de séance")}}
            for key, group in trades.groupby(by, sort=False)]


# --- Rapport ---

TITLES = {"idee": "Version", "sens": "Sens", "classe": "Classe", "seance": "Séance", "marche": "Marché"}
fr = fvg.fr


def _rows(rows: list[dict], first: list[str], split_names: tuple[str, str]) -> list[str]:
    head = " | ".join(TITLES[n] for n in first)
    lines = [f"| {head} | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | {split_names[0]} | {split_names[1]} | Verdict |",
             "|" + "---|" * len(first) + "---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in sorted(rows, key=lambda r: -(r["t"] if r["t"] == r["t"] else -99)):
        verdict = "tient sur les deux périodes" if r["tient"] else ("une seule période" if r["verdict"] == "à confirmer" else r["verdict"])
        names = " | ".join(explore.CLASS_NAMES.get(r[n], r[n]) if n == "classe" else str(r[n]) for n in first)
        lines.append(f"| {names} | {r['trades']} | {r['groupes']} | {fr(r['net_pct'])} % | {fr(r['brut_pct'])} % | {fr(r['ecart_pct'], 3, False)} % | "
                     f"{r['gagnants'] * 100:.0f} % | {fr(r['r'], 2)} | {fr(r['t'], 1)} | {fr(r['net_debut_pct'])} % | {fr(r['net_fin_pct'])} % | {verdict} |")
    return lines


def _section(trades: pd.DataFrame, review: dict, split: pd.Timestamp, names: tuple[str, str]) -> list[str]:
    """Les tableaux communs aux deux jeux de cours : les actions d'abord (ce que vise le pack), puis chaque classe."""
    lines = []
    shares = trades[trades["classe"] == "SHARES"]
    if len(shares):
        lines += ["Les actions, ce que vise le pack :", ""] + _rows(table(shares, ["idee", "sens"], review, split), ["idee", "sens"], names) + [""]
        video = shares[(shares["idee"] == VIDEO_RULE) & (shares["sens"] == "achat")]
        if len(video):
            lines += ["Action par action, la règle de la vidéo (achat, objectif à une fois le risque) :", ""]
            lines += _rows(table(video, ["marche"], review, split), ["marche"], names) + [""]
    lines += ["Par classe d'actifs :", ""] + _rows(table(trades, ["idee", "sens", "classe"], review, split), ["idee", "sens", "classe"], names) + [""]
    lines += ["Comment les trades se terminent :", "", "| Version | Sens | Trades | Au stop | À l'objectif | À la fin de séance |", "|---|---|---:|---:|---:|---:|"]
    lines += [f"| {r['idee']} | {r['sens']} | {r['trades']} | {r['stop'] * 100:.0f} % | {r['objectif'] * 100:.0f} % | {r['fin de séance'] * 100:.0f} % |"
              for r in outcomes(trades, ["idee", "sens"])] + [""]
    return lines


def to_markdown(half: pd.DataFrame, minute: pd.DataFrame, check: dict | None, review: dict, counts: dict) -> str:
    lines = [
        "# La méthode de la vidéo « Day Trader Skill », mise en règle et mesurée",
        "",
        "Vidéo @paul.automatise envoyée par Ben le 12 décembre 2026 : un pack gratuit de 11 skills pour Claude "
        "(github.com/Jakeschincariol/day-trader-skill) qui repère une cassure de la plage d'ouverture sur une action, pose le stop "
        "et l'objectif, et calcule la taille. Ce fichier est écrit par `python -m fast.orb`. Aucun ordre n'est passé.",
        "",
        "## La règle",
        "",
        f"1. La plage d'ouverture : le plus haut et le plus bas des {RANGE_MIN} premières minutes de la séance.",
        f"2. L'entrée : la première bougie de {STEP} minutes qui clôture au-dessus de la plage. Achat à cette clôture.",
        "3. Le stop au milieu de la plage. L'objectif à une fois le risque au-dessus de l'entrée : on vise autant qu'on risque.",
        f"4. Tout est fermé {FLAT_BEFORE} minutes avant la fin de la séance. Un seul trade par séance et par sens.",
        "",
        "Le pack n'achète que la hausse. La vente (première clôture sous la plage) est le miroir, mesurée à part. Une deuxième "
        "version garde la position jusqu'à la fin de séance, sans objectif, pour voir ce que l'objectif apporte.",
        "",
        "Séances : New York de 9 h 30 à 16 h pour les actions et les indices américains ; 9 h à 17 h 30 pour l'Allemagne 40, la "
        "France 40 et l'Europe 50 ; 8 h à 16 h 30 pour le UK 100 ; Tokyo et Hong Kong pour leurs indices. Les marchés cotés jour "
        "et nuit (devises, matières premières, crypto) sont joués sur trois séances, comme dans le tour des marchés : Asie, "
        "Londres, New York.",
        "",
        f"Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés. Un seul ajout, repris de l'explorateur : un signal "
        f"est écarté si le stop est à moins de {fr(MIN_RISK, 0, False)} fois l'écart achat-vente ({counts.get('ecartes_minute', 0)} signaux écartés sur les "
        f"cours à la minute, {counts.get('ecartes_half', 0)} sur les bougies de 30 minutes).",
        "",
        "Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop "
        "passe d'abord. Le stop est supposé servi à son prix, sauf si la bougie ouvre au-delà. La prime du stop garanti de "
        "Capital.com n'est pas comptée.",
        "",
        f"Lecture : le t porte sur le résultat de chaque jour (somme des trades du jour, à mise égale), parce que les marchés cassent "
        f"leur plage ensemble. À {fr(review['keep_t'], 0, False)} ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes "
        "sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen "
        "divisé par la distance au stop.",
        "",
    ]
    if check:
        clock = lambda stamp: f"{stamp.tz_convert(NY):%H h %M}"
        lines += ["## Contrôle : la règle retrouve-t-elle le trade de la vidéo ?", "",
                  "Tesla, lundi 19 octobre 2026, heure de New York. La vidéo ne dit pas comment le trade a fini.", "",
                  "| | Vidéo | Nos cours de Capital.com |", "|---|---:|---:|",
                  f"| Bas de la plage | {fr(VIDEO['bas'], 2, False)} | {fr(check['bas'], 2, False)} |",
                  f"| Haut de la plage | {fr(VIDEO['haut'], 2, False)} | {fr(check['haut'], 2, False)} |",
                  f"| Clôture qui déclenche | {fr(VIDEO['cloture'], 2, False)} à {VIDEO['heure']} | {fr(check['cloture'], 2, False)} à {clock(check['ouverture_utc'])} |",
                  f"| Stop | {fr(VIDEO['stop'], 2, False)} | {fr(check['stop'], 2, False)} |",
                  f"| Objectif | {fr(VIDEO['objectif'], 2, False)} | {fr(check['objectif'], 2, False)} |",
                  f"| Issue | non dite | {check['issue']} à {clock(check['fermeture_utc'])}, sortie à {fr(check['sortie'], 2, False)} |",
                  f"| Résultat net | non dit | {fr(check['resultat_pct'], 2)} % ({fr(check['r'], 2)} fois le risque) |", ""]
    if len(minute):
        first, last = minute["ouverture_utc"].min(), minute["ouverture_utc"].max()
        lines += ["## La règle exacte, cours à la minute du rejeu", "",
                  f"{counts.get('minute', 0)} marchés, du {first:%d/%m/%Y} au {last:%d/%m/%Y} : {len(minute)} trades. "
                  "Périodes : première et deuxième moitié.", ""]
        lines += _section(minute, review, first + (last - first) / 2, ("1re moitié", "2e moitié"))
    if len(half):
        first, last = half["ouverture_utc"].min(), half["ouverture_utc"].max()
        video = half[half["idee"] == VIDEO_RULE]
        lines += ["## Version approchée en bougies de 30 minutes, depuis 2024", "",
                  "Les cours à la minute ne remontent qu'à trois mois. Sur les bougies de 30 minutes du dépôt, la même idée en plus "
                  "gros : plage de la première bougie de 30 minutes, entrée à la première clôture de 30 minutes au-dessus, même stop "
                  "au milieu de la plage, même objectif, fermeture à la fin de la dernière bougie de la séance. Ce n'est pas la règle "
                  "de la vidéo, c'est sa cousine sur trois ans.",
                  "",
                  f"{counts.get('half', 0)} marchés, du {first:%d/%m/%Y} au {last:%d/%m/%Y} : {len(half)} trades. Périodes : 2024-2025 puis 2026. "
                  f"Stop et objectif dans la même bougie (compté comme un stop) : {fr(float(video['ambigu'].mean()) * 100 if len(video) else float('nan'), 1, False)} % "
                  "des trades avec objectif.", ""]
        lines += _section(half, review, pd.Timestamp(scan.CONTROL_FROM, tz="UTC"), ("2024-2025", "2026"))
    if not len(minute) and not len(half):
        lines += ["Aucun trade.", ""]
    lines += ["## Limites", "",
              "- Les cours à la minute couvrent trois mois : c'est court pour une règle qui trade une fois par jour et par marché.",
              "- Le pack scanne des milliers d'actions et ajoute d'autres figures (drapeaux, rebonds) et les actualités : seule la "
              "cassure de la plage d'ouverture est mesurée ici, sur les marchés que nous suivons.",
              "- Seul l'écart achat-vente est compté. Un stop servi plus loin que son prix dans un marché rapide coûterait davantage.",
              ""]
    return "\n".join(lines)


def summary(half: pd.DataFrame, minute: pd.DataFrame, review: dict) -> pd.DataFrame:
    rows, by = [], ["idee", "sens", "classe"]
    if len(minute):
        first, last = minute["ouverture_utc"].min(), minute["ouverture_utc"].max()
        rows += [{"cours": "minute", **r} for r in table(minute, by, review, first + (last - first) / 2)]
    if len(half):
        rows += [{"cours": "30 min", **r} for r in table(half, by, review, pd.Timestamp(scan.CONTROL_FROM, tz="UTC"))]
    return pd.DataFrame(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--minute", action="store_true", help="ajoute la règle exacte sur les cours à la minute du rejeu")
    parser.add_argument("--data", default=str(MINUTE_DIR))
    args = parser.parse_args()
    review = explore.load_config()["review"]
    half_markets = fvg.half_hour_markets()
    half, skipped = study(half_markets, minute=False)
    minute, check, counts = pd.DataFrame(), None, {"half": len(half_markets), "ecartes_half": skipped}
    if args.minute:
        minute_data = fvg.minute_markets(Path(args.data))
        if not minute_data:
            print("Aucun cours à la minute avec plus haut et plus bas dans", args.data)
            return 1
        counts["minute"] = len(minute_data)
        check = video_check(minute_data)
        minute, counts["ecartes_minute"] = study(minute_data, minute=True)
    text = to_markdown(half, minute, check, review, counts)
    OUT.write_text(text, encoding="utf-8")
    table = summary(half, minute, review)
    if len(table):
        SUMMARY.parent.mkdir(parents=True, exist_ok=True)
        table.round(4).to_csv(SUMMARY, index=False)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

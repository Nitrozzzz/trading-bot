"""Étude de la foule : suivre ou contrer les autres clients d'IG, sur les relevés gardés depuis le 26 décembre 2026.

Usage : python -m fast.foule [--jusqu-a AAAA-MM-JJ]     (après git pull ; écrit fast/RESULTATS-foule.md, aucun accès au courtier)

Prévue pour le 18 janvier 2027, trois semaines de relevés (promis à Ben le 26 décembre). Tout est fixé ici d'avance, le
1er janvier, avant d'avoir de quoi juger :
  niveau       la part des acheteurs (ou des vendeurs) atteint 60, 70 ou 80 %
  changement   cette part a bougé de 2 ou 3 points en quatre heures
Chaque idée est prise dans les deux sens, avec la foule et contre elle, tenue une heure, quatre heures ou un jour. Un seul
trade à la fois par marché et par idée. Entrée et sortie aux cours du relevé, écart payé, nuits financées. Marchés à plus
de 0,5 % d'écart exclus, comme pour les ordres de l'explorateur. Les jours sont coupés en deux : l'idée est choisie sur la
première moitié, jugée sur la seconde, et un jour compte pour un seul essai dans le t.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore
from .deflate import expected_max_z
from .essais import NIGHT_PCT, OTHER_NIGHT_PCT
from .files import publish

REPORT = explore.ROOT / "RESULTATS-foule.md"
LEVELS, CHANGES = (60, 70, 80), (2, 3)   # points de changement : seuils pris sur leur fréquence (5 % et 1,5 % des relevés), pas sur un résultat
LOOKBACK = pd.Timedelta(hours=4)
HOLDS = {"1 h": pd.Timedelta(hours=1), "4 h": pd.Timedelta(hours=4), "1 jour": pd.Timedelta(days=1)}
LATE = pd.Timedelta(minutes=30)   # relevé attendu au plus tard ; au-delà le marché était fermé : pas de trade, ses horaires sont connus d'avance
MAX_SPREAD_PCT = 0.5
MIN_DAYS = 5                      # jours au moins dans chaque moitié pour juger


def load(folder: Path, until: str | None = None) -> pd.DataFrame:
    """Relevés bout à bout : stamp, marche, part, mid, ecart (en %)."""
    parts = [pd.read_csv(path).assign(jour=path.stem.removeprefix("foule-")) for path in sorted(folder.glob("foule-*.csv"))]
    rows = pd.concat([part for part in parts if len(part)], ignore_index=True)
    if until:
        rows = rows[rows["jour"] <= until]
    mid = (rows["achat"] + rows["vente"]) / 2   # « achat » est le cours acheteur (le plus bas), « vente » le cours vendeur : explore.note_crowd
    return pd.DataFrame({"stamp": pd.to_datetime(rows["jour"] + " " + rows["heure_utc"], utc=True), "marche": rows["marche"], "part": rows["acheteurs_pct"],
                         "mid": mid, "ecart": (rows["vente"] - rows["achat"]) / mid * 100}).sort_values(["marche", "stamp"], ignore_index=True)


def after(stamps: np.ndarray, delay: pd.Timedelta) -> np.ndarray:
    """Pour chaque relevé, le rang du premier relevé au moins `delay` plus tard ; -1 s'il manque ou arrive trop tard."""
    found = np.searchsorted(stamps, stamps + delay.to_timedelta64())
    there = found < len(stamps)
    there[there] = stamps[found[there]] - stamps[there] <= (delay + LATE).to_timedelta64()
    return np.where(there, found, -1)


def signals(part: np.ndarray, stamps: np.ndarray) -> dict[str, np.ndarray]:
    """Côté de la foule à chaque relevé, par idée : 1 acheteuse, -1 vendeuse, 0 rien."""
    ways = {f"niveau {level} %": np.where(part >= level, 1, np.where(part <= 100 - level, -1, 0)) for level in LEVELS}
    later = after(stamps, LOOKBACK)
    change = np.zeros(len(part))
    change[later[later >= 0]] = part[later[later >= 0]] - part[later >= 0]
    return ways | {f"changement {points} points": np.where(change >= points, 1, np.where(change <= -points, -1, 0)) for points in CHANGES}


def trades_of(rows: pd.DataFrame, kinds: dict) -> pd.DataFrame:
    """Les trades « avec la foule » de chaque idée : gain au milieu (brut) et frais, en %. Contre la foule, le brut change de signe."""
    found = []
    for market, frame in rows.groupby("marche", sort=False):
        stamps, mid, spread = frame["stamp"].dt.tz_localize(None).to_numpy("datetime64[ns]"), frame["mid"].to_numpy(float), frame["ecart"].to_numpy(float)
        ways = signals(frame["part"].to_numpy(float), stamps)
        for hold, length in HOLDS.items():
            leave = after(stamps, length)
            night = (NIGHT_PCT.get(kinds.get(market), OTHER_NIGHT_PCT)) if hold == "1 jour" else 0.0
            for idea, way in ways.items():
                free = 0
                for i in np.flatnonzero((way != 0) & (leave >= 0) & (spread <= MAX_SPREAD_PCT)):
                    if i >= free:
                        j = free = leave[i]
                        found.append((idea, hold, market, stamps[i], way[i] * (mid[j] / mid[i] - 1) * 100, (spread[i] + spread[j]) / 2 + night))
    trades = pd.DataFrame(found, columns=["idee", "tenue", "marche", "stamp", "brut", "frais"])
    trades["jour"] = trades["stamp"].dt.tz_localize("UTC").dt.tz_convert(explore.PARIS).dt.strftime("%Y-%m-%d")
    return trades


def both_sides(trades: pd.DataFrame) -> pd.DataFrame:
    return pd.concat([trades.assign(sens=side, brut=sign * trades["brut"], net=sign * trades["brut"] - trades["frais"]) for side, sign in (("avec", 1), ("contre", -1))],
                     ignore_index=True)


def score(trades: pd.DataFrame) -> pd.DataFrame:
    """Par idée, tenue et sens : trades, net et brut moyens par trade, t du net moyen de chaque jour."""
    by = ["idee", "tenue", "sens"]
    daily = trades.groupby([*by, "jour"])["net"].mean().groupby(by)
    return trades.groupby(by).agg(trades=("net", "size"), net=("net", "mean"), brut=("brut", "mean")).assign(jours=daily.size(), t=daily.agg(explore.t_stat))


def halves(trades: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, str]:
    """Coupe au milieu des jours. Un trade entré avant la coupure et sorti après n'est pas compté dans la première moitié."""
    days = sorted(trades["jour"].unique())
    cut = days[len(days) // 2]
    ends = (trades["stamp"] + trades["tenue"].map(HOLDS)).dt.tz_localize("UTC").dt.tz_convert(explore.PARIS).dt.strftime("%Y-%m-%d")
    return trades[(trades["jour"] < cut) & (ends < cut)], trades[trades["jour"] >= cut], cut


def report(rows: pd.DataFrame, journal: pd.DataFrame, kinds: dict) -> str:
    fr = explore._fr
    trades = both_sides(trades_of(rows, kinds))
    first, second, cut = halves(trades)
    a, b = score(first), score(second)
    table = a.join(b, lsuffix="_1", rsuffix="_2", how="outer").sort_values("t_1", ascending=False)
    chance = expected_max_z(len(table))
    line = lambda key, r: f"| {key[0]} | {key[1]} | {key[2]} | {r.trades_1:.0f} | {fr(r.net_1)} | {fr(r.t_1, 1)} | {r.trades_2:.0f} | {fr(r.net_2)} | {fr(r.brut_2)} | {fr(r.t_2, 1)} |"
    ready = [key for key in table.index if table.loc[key, "jours_1"] >= MIN_DAYS and table.loc[key, "jours_2"] >= MIN_DAYS]   # un t sur trois jours ne veut rien dire
    enough, best = bool(ready), (ready or table.index)[0]
    verdict = table.loc[best]
    passed = enough and verdict["net_1"] > 0 and verdict["net_2"] > 0 and verdict["t_2"] >= 2
    lines = ["# Suivre ou contrer la foule des clients d'IG", "",
             f"Relevés du {rows['stamp'].min():%d/%m/%Y} au {rows['stamp'].max():%d/%m/%Y}, {rows['marche'].nunique()} marchés, {len(rows)} lectures. Coupure le {cut}.",
             "" if enough else "\n**Trop peu de jours pour juger : essai du programme, pas un résultat.**", "",
             f"Idée choisie sur la première moitié : {best[0]}, {best[1]}, {best[2]} la foule. Sur la seconde : {fr(verdict['net_2'])} % par trade (t {fr(verdict['t_2'], 1)}).",
             f"Verdict : {'elle tient, à montrer à Ben' if passed else 'elle ne tient pas'} (il faut un net positif sur les deux moitiés et un t d'au moins 2 sur la seconde).",
             f"Le meilleur t de {len(table)} essais sans aucun effet serait d'environ {fr(chance, 1)} : un t de la première moitié ne vaut rien en dessous.", "",
             "| Idée | Tenue | Sens | Trades (1re) | Net % | t | Trades (2e) | Net % | Brut % | t |", "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
             *(line(key, row) for key, row in zip(table.index, table.itertuples())), "", "## L'idée choisie, par classe de marchés (toutes dates)", "",
             "| Classe | Trades | Net % | Brut % |", "|---|---:|---:|---:|"]
    mine = trades[(trades["idee"] == best[0]) & (trades["tenue"] == best[1]) & (trades["sens"] == best[2])]
    lines += [f"| {kind} | {len(g)} | {fr(g['net'].mean())} | {fr(g['brut'].mean())} |" for kind, g in mine.groupby(mine["marche"].map(kinds).fillna("?"))]
    seen = journal[pd.to_numeric(journal["foule_pct"], errors="coerce").notna()]
    seen = seen.assign(jour=seen["ouverture_utc"].dt.tz_convert(explore.PARIS).dt.strftime("%Y-%m-%d"), part=pd.to_numeric(seen["foule_pct"]))
    bands = pd.cut(seen["part"], [-1, 40, 60, 101], right=False, labels=["contre la foule (moins de 40 % du même côté)", "foule partagée", "avec la foule (60 % et plus)"])
    lines += ["", "## Trades de l'explorateur, d'après son journal", "", "| Groupe | Trades | Net % | Brut % | t par jour |", "|---|---:|---:|---:|---:|"]
    groups = [*seen.groupby(bands, observed=True), *seen[seen["angle"].eq("foule")].groupby("idee")]
    lines += [f"| {name} | {len(g)} | {fr(g['resultat_pct'].mean())} | {fr(g['brut_pct'].mean())} | {fr(explore.t_stat(g.groupby('jour')['resultat_pct'].mean()), 1)} |" for name, g in groups]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--jusqu-a", help="dernier jour de relevés pris (UTC, AAAA-MM-JJ)")
    args = parser.parse_args()
    folder = explore.STATE_DIR
    journal = explore.load_trades(folder)
    if args.jusqu_a:
        journal = journal[journal["ouverture_utc"].dt.strftime("%Y-%m-%d") <= args.jusqu_a]
    journal["angle"] = journal["explorateur"]
    import yaml

    kinds = {epic: kind for kind, markets in yaml.safe_load((explore.ROOT / "ig_marches.yaml").read_text(encoding="utf-8")).items() for epic in markets or {}}
    publish(REPORT, report(load(folder, args.jusqu_a), journal, kinds))


if __name__ == "__main__":
    main()

"""Sharpe dégonflé (Bailey et López de Prado) appliqué aux tableaux du banc de techniques.

Méthode de la vidéo Quanta Falcon du 20 déc. 2026 : un t mesuré sur le meilleur de N essais
doit dépasser le plus grand t qu'on attendrait du hasard pur sur N essais.
shortcut: lois normales (pas d'asymétrie ni d'aplatissement des gains), N = toutes les lignes jugées de la source (contextes et portées comprises).
"""
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

from .files import publish

DATA = Path(__file__).parent / "data" / "traders"
EULER = 0.5772156649
norm = NormalDist()


def expected_max_z(n: int) -> float:
    """Espérance du plus grand de n tirages N(0,1)."""
    return (1 - EULER) * norm.inv_cdf(1 - 1 / n) + EULER * norm.inv_cdf(1 - 1 / (n * np.e))


def deflate(table: pd.DataFrame, col: str = "sel_t", trials: int | None = None) -> pd.DataFrame:
    rows = table[table[col].notna()].copy()
    n = max(trials or len(rows), 2)
    rows["t_hasard"] = expected_max_z(n)
    rows["t_degonfle"] = rows[col] - rows["t_hasard"]
    return rows


def main() -> None:
    out = ["# Sharpe dégonflé sur le banc de techniques\n"]
    for f in sorted(DATA.glob("*.csv.gz")):
        full = pd.read_csv(f)
        full = full[full["jugee"]]   # assez de jours pour que son t veuille dire quelque chose (lab.MIN_DAYS)
        t = full[(full["portee"] == "principale") & (full["contexte"] == "tout")]
        d = deflate(t, trials=int(full["sel_t"].notna().sum()))
        win = d[(d["gagnants"] > 0.6) & (d["sel_net"] <= 0)]
        top = d.sort_values("t_degonfle", ascending=False, kind="stable").head(5)
        out.append(f"## {f.name.split('.')[0]} : {len(d)} lignes, t attendu du hasard {d['t_hasard'].iloc[0]:.2f}")
        out.append(f"- au-dessus du hasard : {int((d['t_degonfle'] > 0).sum())} ; win rate > 60 % mais net <= 0 : {len(win)}")
        for _, r in top.iterrows():
            out.append(f"- {r['nom']} / {r['variante']} : t {r['sel_t']:.2f}, dégonflé {r['t_degonfle']:+.2f}, {int(r['sel_trades'])} trades")
        out.append("")
    publish(Path(__file__).parent / "RESULTATS-degonfle.md", "\n".join(out))


if __name__ == "__main__":
    main()

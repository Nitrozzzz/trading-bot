"""Suivi sur le papier de la règle crypto (TPS de Connors, fast/techniques/repli.py) : aucun ordre n'est passé.

La règle ne lit que des clôtures de minuit UTC. Son journal se recalcule donc en entier à partir des bougies du jour
du courtier, quelle que soit l'heure du passage : chaque passage télécharge deux ans de bougies, rejoue la règle et
réécrit fast/state/papier/tps.md avec les positions ouvertes depuis START. Réglages : ceux mesurés sur l'historique
(fast/RESULTATS-traders.md), seuils de la source et quinze jours au plus par position. Frais comptés comme dans le
banc : écart achat-vente et nuits.

    python -m fast.papier
"""
from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pandas as pd

from . import explore, traders, universe
from .techniques import CATALOGUE

START = pd.Timestamp("2026-12-16", tz="UTC")   # première bougie suivie : une position ouverte avant ne compte pas
STAKE = 1000.0                                  # euros fictifs par marché
EPICS = ("BTCUSD", "ETHUSD")
PARAMS = {"rule": "tps", "days": 15}
OUT = explore.ROOT / "state" / "papier" / "tps.md"
COLUMNS = ["marche", "achat", "achats", "mise", "prix", "sortie", "cours", "net", "ouverte"]


def positions(markets: dict[str, traders.Bars], start: pd.Timestamp = START) -> pd.DataFrame:
    """Une ligne par position ouverte depuis `start` : ses achats, sa sortie, son résultat net en part de la mise."""
    technique = next(t for t in CATALOGUE if t.key == "connors")
    rows = []
    for epic, book in traders.books_of(technique, markets, PARAMS).items():
        b = markets[epic]
        parts = pd.DataFrame({"first": book["first"], "exit": book["exit"], "weight": book["weight"], "price": book["price_in"], "net": traders.net(book)})
        for first, g in parts.groupby("first"):
            last = int(g["exit"].iloc[0])
            if b.index[first] >= start:
                # shortcut: une sortie à la toute dernière clôture reste « en cours » un passage de plus, lire le signal de sortie si ça gêne
                rows.append([epic, b.index[first], len(g), g["weight"].sum(), g["weight"].sum() / (g["weight"] / g["price"]).sum(),
                             b.index[last], b.c[last], g["net"].sum(), last == len(b) - 1])
    return pd.DataFrame(rows, columns=COLUMNS)


def journal(markets: dict[str, traders.Bars], start: pd.Timestamp = START, stake: float = STAKE) -> str:
    table = positions(markets, start)
    last = max(b.index[-1] for b in markets.values())
    euros = lambda share: f"{traders.fr(share * stake, 2)} €"
    lines = ["# Règle crypto sur le papier", "",
             f"Aucun ordre passé. La règle TPS de Connors est rejouée sur les bougies du jour du courtier ({', '.join(markets)}) : "
             f"{stake:.0f} € fictifs par marché, positions ouvertes depuis le {start:%Y-%m-%d}, frais comptés. "
             f"Dernière clôture lue : {last:%Y-%m-%d}. Un achat fait à la dernière clôture apparaît au passage suivant.", ""]
    if table.empty:
        return "\n".join(lines + ["Aucune position pour l'instant.", ""])
    lines += ["| Marché | Premier achat (clôture du) | Achats | Mise engagée | Prix moyen | Sortie | Cours | Résultat |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    lines += [f"| {r.marche} | {r.achat:%Y-%m-%d} | {r.achats} | {r.mise * 100:.0f} % | {r.prix:.7g} | "
              f"{'en cours' if r.ouverte else f'{r.sortie:%Y-%m-%d}'} | {r.cours:.7g} | {euros(r.net)} |" for r in table.itertuples()]
    done, held = table[~table["ouverte"]], table[table["ouverte"]]
    lines += ["", f"Positions fermées : {len(done)}, résultat {euros(done['net'].sum())}. En cours : {len(held)}, "
                  f"{euros(held['net'].sum())} au dernier cours.", ""]
    return "\n".join(lines)


def main() -> int:
    client = universe._client(dict(os.environ))
    if client is None:
        print("Clé démo Capital.com absente des secrets")
        return 1
    with tempfile.TemporaryDirectory() as folder:   # les bougies ne sont pas gardées : seul le journal l'est
        if universe.fetch_daily(client, Path(folder), pd.Timestamp.now(tz="UTC").floor("h"), years=2, only=list(EPICS)):
            return 1
        markets = traders.load_daily(Path(folder))
    text = journal(markets)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

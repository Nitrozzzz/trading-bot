"""Le retour sur les trades de l'explorateur : pourquoi ils gagnent ou perdent, et ce que ça change pour les suivants.

Usage : python -m fast.apprendre [--trades FICHIER] [--amorce] [--garder FICHIER]    (sans --trades : les trades notés en direct)

  --amorce   mesure ce que vaut un journal neuf qui part des leçons de l'historique au lieu de zéro (cold_starts)
  --garder   écrit les leçons de tous ces trades dans un fichier, pour amorcer un journal neuf

Deux choses, à partir du journal des trades (en direct ou du rejeu, mêmes colonnes) :

  parcours   ce que chaque trade a valu entre son entrée et sa sortie. Un perdant qui n'a jamais couvert son écart est
             une mauvaise entrée ; un perdant qui a été gagnant en route est une sortie ratée.
  leçons     une prévision du gain de chaque trade, apprise sur les seuls trades déjà clos : l'idée, sa classe d'actifs
             et le contexte à l'entrée (explore.CONTEXTS). Un trade vaut le coup quand le gain prévu dépasse l'écart.

La règle est jugée comme elle aurait servi : chaque jour est prévu avec les trades des jours d'avant, jamais avec la suite.
Les réglages sont fixés ici d'avance, pas d'après les résultats.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore
from .files import read_json, write_json

LESSONS = "lecons.json"
RIDGE = 400        # essais qu'il faut à une case pour qu'on croie à moitié ce qu'elle montre : un bon signal vaut 0,05 écart type
SCALE_PRIOR = 20   # trades avant que l'ampleur habituelle d'un marché l'emporte sur celle de tous les marchés
CLIP = 5.0         # un trade extrême compte au plus pour cinq fois l'ampleur habituelle du marché
BATCH = 5000       # trades appris à la fois : la matrice de tout le journal (9 ko par trade) finirait par ne plus tenir en mémoire
HISTORY = explore.ROOT / "data" / "lecons-historique.json"   # leçons des 24 mois de rejeu : l'amorce d'un journal neuf
POLICIES = {"tout": "Tout prendre", "couper": "Sauter les cases « à couper »", "garder": "Seulement les cases « à confirmer »",
            "lecons": "Leçons : gain prévu au-dessus de l'écart"}


# --- Parcours ------------------------------------------------------------------

def paths(trades: pd.DataFrame) -> list[dict]:
    """Par idée : comment les trades perdent et ce que les gagnants gardent. Les trades d'avant ces colonnes sont laissés de côté."""
    trades = trades[pd.to_numeric(trades["mieux_pct"], errors="coerce").notna()] if "mieux_pct" in trades else trades.iloc[:0]
    rows = []
    for name, group in [*trades.groupby("idee"), *([("toutes les idées", trades)] if len(trades) else [])]:
        best, worst, lost = group["mieux_pct"], -group["pire_pct"], group["resultat_pct"] <= 0
        seen = best > group["ecart_pct"]     # a couvert son écart à un moment : il pouvait sortir gagnant
        won = group[~lost]
        rows.append({"idee": name, "trades": len(group), "perdants": float(lost.mean()), "jamais": float((lost & ~seen).mean()),
                     "rendu": float((lost & seen).mean()), "garde": float(won["brut_pct"].sum() / won["mieux_pct"].sum()) if won["mieux_pct"].sum() > 0 else float("nan"),
                     "mieux_pct": float(best.mean()), "pire_pct": float(worst.mean()),
                     "rapport": float(best.mean() / worst.mean()) if worst.mean() > 0 else float("nan")})
    return rows


# --- Leçons ----------------------------------------------------------------------

def features(trades: pd.DataFrame, cfg: dict) -> list[list[str]]:
    """Les cases de chaque trade : l'idée seule, avec sa classe, avec chaque contexte, et le sens par classe."""
    table = explore.contexts(trades, cfg)
    asked = [name for name in explore.CONTEXTS if table[name].notna().any()]   # une question sans aucune réponse (la foule, avant le 26 décembre 2026) ne fait pas de case
    text = {name: table[name].astype(object).fillna("?").astype(str) for name in ("idee", "classe", "sens", *asked)}
    idea = text["idee"]
    columns = [idea, idea + "|" + text["classe"], text["classe"] + "|" + text["sens"], *(idea + "|" + name + "|" + text[name] for name in asked)]
    return [list(row) for row in zip(*columns)]


class Lessons:
    """Régression régularisée du gain brut, en nombre d'ampleurs habituelles du marché. Sans preuve, elle prévoit zéro,
    ou ce que prévoyait l'amorce (prior) : des leçons déjà apprises ailleurs, qui pèsent comme RIDGE essais par case."""

    def __init__(self, names: list[str], prior: "Lessons | None" = None):
        self.index = {name: i for i, name in enumerate(names)}
        self.xx, self.xy = np.eye(len(names)) * RIDGE, np.zeros(len(names))
        self.squares, self.weights = {}, None      # squares : par marché, somme des carrés des gains et nombre de trades
        if prior is not None and prior.weights is not None:
            for name, i in self.index.items():
                if name in prior.index:
                    self.xy[i] = RIDGE * prior.weights[prior.index[name]]
            # L'ampleur de chaque marché part de celle de l'amorce, comptée pour RIDGE trades au plus : le journal l'emporte ensuite.
            self.squares = {name: (total / count * min(count, RIDGE), min(count, RIDGE)) for name, (total, count) in prior.squares.items() if count}
            self.weights = np.linalg.solve(self.xx, self.xy)

    def matrix(self, cells: list[list[str]]) -> np.ndarray:
        x = np.zeros((len(cells), len(self.index)))
        for i, row in enumerate(cells):
            x[i, [self.index[name] for name in row if name in self.index]] = 1.0
        return x

    def scale(self, markets) -> np.ndarray:
        total, count = self.squares.get("", (0.0, 0))
        usual = total / count if total else 1.0      # rien n'a encore bougé : pas d'ampleur nulle, elle diviserait zéro par zéro
        found = (self.squares.get(name, (0.0, 0)) for name in markets)
        return np.sqrt([(s + SCALE_PRIOR * usual) / (n + SCALE_PRIOR) for s, n in found])

    def learn(self, cells: list[list[str]], trades: pd.DataFrame) -> None:
        """Ajoute des trades clos. Ceux d'une idée ouverts dans le même quart d'heure comptent ensemble pour un essai."""
        gross = trades["brut_pct"].to_numpy(float)
        for name, value in zip(trades["marche"], gross):
            for key in (name, ""):               # "" : tous les marchés ensemble
                total, count = self.squares.get(key, (0.0, 0))
                self.squares[key] = (total + value * value, count + 1)
        weight = 1.0 / trades.groupby(["idee", trades["ouverture_utc"].dt.floor("15min")])["brut_pct"].transform("size").to_numpy(float)
        y = np.clip(gross / self.scale(trades["marche"]), -CLIP, CLIP)
        for part in (slice(i, i + BATCH) for i in range(0, len(cells), BATCH)):
            x = self.matrix(cells[part])
            weighted = (x * weight[part, None]).T
            self.xx += weighted @ x
            self.xy += weighted @ y[part]
        self.weights = np.linalg.solve(self.xx, self.xy)

    def expect(self, cells: list[list[str]], markets) -> np.ndarray:
        """Gain brut prévu de chaque trade, en %."""
        return self.matrix(cells) @ self.weights * self.scale(markets)

    def save(self, path: Path) -> None:
        write_json(path, {"poids": {name: round(float(self.weights[i]), 5) for name, i in self.index.items()}, "ampleurs": self.squares})

    @classmethod
    def load(cls, path: Path) -> "Lessons | None":
        kept = read_json(path)
        if not kept:
            return None
        model = cls([])
        model.index = {name: i for i, name in enumerate(kept["poids"])}
        model.weights, model.squares = np.array(list(kept["poids"].values())), kept["ampleurs"]
        return model


def usable(trades: pd.DataFrame) -> pd.DataFrame:
    """Sans les trades pris sur une cotation figée (écart nul), triés par ouverture."""
    trades = trades[(trades["ecart_pct"] > 0) & trades["brut_pct"].notna() & trades["fermeture_utc"].notna()].sort_values("ouverture_utc", kind="stable")
    return trades.assign(fermeture_utc=pd.to_datetime(trades["fermeture_utc"], utc=True))


def fit(trades: pd.DataFrame, cfg: dict, prior: Lessons | None = None) -> Lessons | None:
    """Les leçons d'un journal. Avec une amorce (prior), un journal vide ou mince prévoit déjà ce qu'elle prévoyait."""
    trades = usable(trades)
    if trades.empty:
        return prior
    cells = features(trades, cfg)
    model = Lessons(sorted({name for row in cells for name in row} | set(prior.index if prior else ())), prior)
    model.learn(cells, trades)
    return model


def forecast(model: Lessons, trades: list[dict], cfg: dict) -> None:
    """Note sur chaque trade qui s'ouvre (explore.open_trade) le gain brut que les trades passés font attendre."""
    table = pd.DataFrame(trades).assign(ouverture_utc=lambda t: pd.to_datetime(t["ouverture"], utc=True),
                                        sens=lambda t: t["direction"].map({1: "achat", -1: "vente"}))
    for trade, value in zip(trades, model.expect(features(table, cfg), table["marche"])):
        trade["prevu_pct"] = round(float(value), 4)


def walk(trades: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Rejoue l'apprentissage jour par jour : chaque trade reçoit la prévision et le verdict de sa case connus le matin même,
    d'après les seuls trades clos avant ce jour-là. Le premier jour ne sert qu'à apprendre."""
    trades, rules = usable(trades).reset_index(drop=True), cfg["review"]
    opened, closed = (trades[name].dt.tz_convert(explore.PARIS).dt.normalize() for name in ("ouverture_utc", "fermeture_utc"))
    cells = features(trades, cfg)
    model = Lessons(sorted({name for row in cells for name in row}))
    expected, t = np.full(len(trades), np.nan), np.full(len(trades), np.nan)
    box = pd.Series(list(zip((explore.tier(s, cfg) for s in trades["ecart_pct"]), trades["idee"], trades["classe"])))
    tally: dict = {}                        # par case : essais, somme et somme des carrés de leurs résultats nets
    by_open, by_close = opened.groupby(opened).groups, closed.groupby(closed).groups
    for day in sorted({*by_open, *by_close}):
        rows = by_open.get(day, [])
        if len(rows) and model.weights is not None:
            expected[rows] = model.expect([cells[i] for i in rows], trades.loc[rows, "marche"])
            t[rows] = [_t(tally.get(box[i]), rules["min_groups"]) for i in rows]
        rows = by_close.get(day, [])
        if len(rows):
            part = trades.loc[rows]
            model.learn([cells[i] for i in rows], part)
            for (name, _), value in part.groupby([box[rows], part["ouverture_utc"].dt.floor(f"{rules['bucket_minutes']}min")])["resultat_pct"].mean().items():
                n, s, s2 = tally.get(name, (0, 0.0, 0.0))
                tally[name] = (n + 1, s + value, s2 + value * value)
    out = trades.assign(jour=opened, prevu_pct=expected, t_case=t)
    return out[out["prevu_pct"].notna()]


def cold_starts(trades: pd.DataFrame, cfg: dict, every: int = 40, span: int = 20, warm: int = 120) -> pd.DataFrame:
    """Ce que vaut l'amorce : à plusieurs dates de l'historique, un journal neuf démarre, une fois de zéro, une fois amorcé par
    les leçons des seuls trades clos avant cette date. Pendant `span` jours chaque trade reçoit la prévision du matin, puis le
    journal apprend ses propres trades clos. Une ligne par départ, par bras et par règle de choix : « lecons » (gain prévu
    au-dessus de l'écart) et « tete » (le dixième des trades du jour au meilleur gain net prévu, ceux qui partiraient en ordres)."""
    trades = usable(trades).reset_index(drop=True)
    opened, closed = (trades[name].dt.tz_convert(explore.PARIS).dt.normalize() for name in ("ouverture_utc", "fermeture_utc"))
    cells = features(trades, cfg)
    names = sorted({name for row in cells for name in row})
    by_open, by_close = opened.groupby(opened).groups, closed.groupby(closed).groups
    days = sorted({*by_open, *by_close})
    history, rows = Lessons(names), []
    for k, day in enumerate(days):
        if k >= warm and (k - warm) % every == 0 and history.weights is not None:
            prior = Lessons(names)
            prior.weights, prior.squares = history.weights.copy(), dict(history.squares)   # ce qu'un fichier de leçons garde : poids et ampleurs
            for arm, model in (("zéro", Lessons(names)), ("amorce", Lessons(names, prior))):
                expected = pd.Series(np.nan, index=trades.index)
                for later in days[k:k + span]:
                    mine = by_open.get(later, [])
                    if len(mine) and model.weights is not None:
                        expected[mine] = model.expect([cells[i] for i in mine], trades.loc[mine, "marche"])
                    done = [i for i in by_close.get(later, []) if opened[i] >= day]      # le journal neuf ne connaît que ses propres trades
                    if done:
                        model.learn([cells[i] for i in done], trades.loc[done])
                part = trades[(opened >= day) & (opened <= days[min(k + span, len(days)) - 1])]
                net = (expected - trades["ecart_pct"])[part.index]
                head = net.groupby(opened[part.index]).transform(lambda day_net: day_net >= day_net.quantile(0.9)) & net.notna()
                for rule, taken in (("lecons", net > 0), ("tete", head)):
                    took = part[taken]
                    rows.append({"depart": f"{day:%Y-%m-%d}", "bras": arm, "regle": rule, "trades": len(took), "offerts": len(part),
                                 "net_pct": float(took["resultat_pct"].mean()) if len(took) else float("nan"), "somme_pct": float(took["resultat_pct"].sum()),
                                 "brut_pct": float(took["brut_pct"].mean()) if len(took) else float("nan")})
        mine = by_close.get(day, [])
        if len(mine):
            history.learn([cells[i] for i in mine], trades.loc[mine])
    return pd.DataFrame(rows)


def cold_lines(table: pd.DataFrame) -> list[str]:
    """Le tableau de cold_starts en clair : par règle et par bras, le total sur tous les départs, puis le détail."""
    if table.empty:
        return ["Amorce : pas assez de jours pour un seul départ."]
    lines = ["Amorce : un journal neuf qui part de zéro ou des leçons de l'historique d'avant, sur les jours qui suivent chaque départ.", "",
             "| Règle | Bras | Départs | Trades pris | sur | Net moyen | t (un essai par départ) | Brut moyen | Somme des nets |", "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for (rule, arm), part in table.groupby(["regle", "bras"], sort=False):
        trades = part["trades"].sum()
        mean = lambda name: (part[name] * part["trades"]).sum() / trades if trades else float("nan")
        lines.append(f"| {rule} | {arm} | {len(part)} | {trades} | {part['offerts'].sum()} | {mean('net_pct'):+.4f} % | {explore.t_stat(part['net_pct'].dropna()):+.1f} | "
                     f"{mean('brut_pct'):+.4f} % | {part['somme_pct'].sum():+.1f} % |")
    wide = table.pivot_table(index=["regle", "depart"], columns="bras", values=["trades", "net_pct"], sort=False)
    lines += ["", "| Règle | Départ | Trades zéro | Net zéro | Trades amorce | Net amorce |", "|---|---|---:|---:|---:|---:|"]
    lines += [f"| {rule} | {day} | {row[('trades', 'zéro')]:.0f} | {row[('net_pct', 'zéro')]:+.4f} % | {row[('trades', 'amorce')]:.0f} | {row[('net_pct', 'amorce')]:+.4f} % |"
              for (rule, day), row in wide.iterrows()]
    return lines


def _t(cell: tuple | None, needed: int) -> float:
    n, s, s2 = cell or (0, 0.0, 0.0)
    spread = (s2 - s * s / n) / (n - 1) if n >= max(needed, 2) else 0.0
    return s / n / math.sqrt(spread / n) if spread > 0 else float("nan")


def compare(walked: pd.DataFrame, cfg: dict) -> list[dict]:
    """Ce que chaque façon de choisir aurait donné. Le t compte un essai par jour."""
    rules = cfg["review"]
    chosen = {"tout": walked["prevu_pct"].notna(), "couper": ~(walked["t_case"] <= rules["cut_t"]), "garder": walked["t_case"] >= rules["keep_t"],
              "lecons": walked["prevu_pct"] > walked["ecart_pct"]}
    middle = walked["jour"].min() + (walked["jour"].max() - walked["jour"].min()) / 2 if len(walked) else None
    rows = []
    for name, mask in chosen.items():
        part = walked[mask]
        rows.append({"regle": name, "trades": len(part), "net_pct": float(part["resultat_pct"].mean()), "brut_pct": float(part["brut_pct"].mean()),
                     "ecart_pct": float(part["ecart_pct"].mean()), "gagnants": float((part["resultat_pct"] > 0).mean()),
                     "t": explore.t_stat(part.groupby("jour")["resultat_pct"].mean()), "t_brut": explore.t_stat(part.groupby("jour")["brut_pct"].mean()),
                     "debut": float(part.loc[part["jour"] < middle, "resultat_pct"].mean()), "fin": float(part.loc[part["jour"] >= middle, "resultat_pct"].mean())})
    return rows


def calibration(walked: pd.DataFrame, slices: int = 5) -> list[dict]:
    """Les trades rangés du pire au meilleur gain net prévu, et ce qu'ils ont donné : dit si la prévision sait classer."""
    net = walked["prevu_pct"] - walked["ecart_pct"]
    return [{"prevu": float(net[rows].mean()), "net": float(part["resultat_pct"].mean()), "brut_prevu": float(part["prevu_pct"].mean()),
             "brut": float(part["brut_pct"].mean()), "trades": len(part), "ecart": float(part["ecart_pct"].mean())}
            for rows, part in ((part.index, part) for _, part in walked.groupby(pd.qcut(net.rank(method="first"), slices, labels=False)))]


# --- Rapport ---------------------------------------------------------------------

def report_lines(trades: pd.DataFrame, cfg: dict) -> list[str]:
    fr = explore._fr
    lines, table = [], paths(trades)
    if table:
        lines += ["", "## Parcours : ce que les trades ont valu en route", "",
                  "« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été "
                  "gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le "
                  "miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : "
                  "1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.", "",
                  "| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        lines += [f"| {r['idee']} | {r['trades']} | {r['perdants'] * 100:.0f} % | {r['jamais'] * 100:.0f} % | {r['rendu'] * 100:.0f} % | {fr(r['garde'] * 100, 0, False)} % | "
                  f"{fr(r['mieux_pct'])} % | {fr(-r['pire_pct'])} % | {fr(r['rapport'], 2, False)} |" for r in table]
    walked = walk(trades, cfg) if len(trades) else trades
    if not len(walked):
        return lines
    lines += ["", "## Adaptation : ce qu'apprendre des trades passés aurait donné", "",
              "Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de "
              "chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. "
              "Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, "
              "un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.", "",
              "| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    lines += [f"| {POLICIES[r['regle']]} | {r['trades']} | " + (f"{fr(r['net_pct'])} % | {fr(r['t'], 1)} | {fr(r['brut_pct'])} % | {fr(r['t_brut'], 1)} | {fr(r['ecart_pct'], 3, False)} % | "
              f"{r['gagnants'] * 100:.0f} % | {fr(r['debut'])} % | {fr(r['fin'])} % |" if r["trades"] else "| | | | | | | |") for r in compare(walked, cfg)]
    if len(walked) >= 50:
        lines += ["", "Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.", "",
                  "| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |", "|---:|---:|---:|---:|---:|---:|"]
        lines += [f"| {fr(r['prevu'])} % | {fr(r['net'])} % | {fr(r['brut_prevu'])} % | {fr(r['brut'])} % | {fr(r['ecart'], 3, False)} % | {r['trades']} |" for r in calibration(walked)]
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trades", help="journal de trades (csv, comme trades.csv.gz du rejeu)")
    parser.add_argument("--amorce", action="store_true", help="mesure l'amorce d'un journal neuf par les leçons de l'historique, à la place du rapport")
    parser.add_argument("--garder", help="fichier où écrire les leçons de tous ces trades")
    args = parser.parse_args()
    trades = pd.read_csv(args.trades) if args.trades else explore.load_trades()
    trades["ouverture_utc"] = pd.to_datetime(trades["ouverture_utc"], utc=True)
    cfg = explore.load_config()
    if args.garder:
        fit(trades, cfg).save(Path(args.garder))
    print("\n".join(cold_lines(cold_starts(trades, cfg)) if args.amorce else report_lines(trades, cfg)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

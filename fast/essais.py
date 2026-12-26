"""Essais sur l'apprentissage de l'explorateur, sur les trades du rejeu et ses cours à la minute.

Usage : python -m fast.essais [--data DOSSIER] [--sans-arbres]    (après python -m fast.replay --mode run, qui écrit trades.csv.gz)

Trois mesures, demandées le 26 décembre 2026 (Ben : apprendre mieux et plus vite). Rien ne change dans ce que le bot trade.

  ampleur   les leçons (fast/apprendre.py) mêlent l'ampleur habituelle d'un marché à celle de tous les marchés, que
            quelques cryptos tirent vers le haut : le gain prévu d'un marché calme est gonflé. Essai : partir de
            l'ampleur de sa classe d'actifs. Mesuré aussi sur des journaux neufs (vingt jours, un départ tous les
            quarante) et sur le dixième des trades de chaque jour au meilleur gain net prévu.
  durées    chaque signal noté avec plusieurs sorties à la fois : la durée de l'idée, deux, quatre et huit fois plus,
            et un jour. La durée de chaque idée est choisie sur la première moitié des mois, jugée sur la seconde.
  arbres    un apprenant qui voit les combinaisons (arbres de décision renforcés) à la place d'une case par contexte,
            réappris tous les trente jours sur les seuls trades déjà clos. Demande scikit-learn, qui n'est pas dans
            requirements.txt : sans lui, passer --sans-arbres.

Les réglages sont fixés ici d'avance, pas d'après les résultats.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from . import apprendre, explore, replay

PARIS = explore.PARIS
DAY = 1440
BASE = "durée de l'idée"
HORIZONS = {BASE: 1, "x 2": 2, "x 4": 4, "x 8": 8, "un jour": None}   # None : un jour, quelle que soit l'idée
# Financement d'une nuit chez IG, en % de la position (fiche tarifaire lue le 26 décembre 2026) : 25 % par an sur les
# cryptos, 3 % par an de frais sur le reste. Le taux de référence, payé par l'achat et rendu à la vente, n'est pas compté.
NIGHT_PCT = {"CRYPTOCURRENCIES": 25 / 365}
OTHER_NIGHT_PCT = 3 / 365
TREES = {"max_iter": 200, "learning_rate": 0.05, "max_leaf_nodes": 15, "min_samples_leaf": 200, "l2_regularization": 1.0, "random_state": 0}


# --- Ampleur ---------------------------------------------------------------------

class ByClass(apprendre.Lessons):
    """Leçons dont l'ampleur d'un marché part de celle de sa classe d'actifs, pas de celle de tous les marchés."""

    kinds: dict = {}   # marché → classe : connu d'avance, ce n'est pas une information sur la suite

    def learn(self, cells, trades):
        for kind, value in zip(trades["classe"], trades["brut_pct"].to_numpy(float)):
            total, count = self.squares.get("classe " + kind, (0.0, 0))
            self.squares["classe " + kind] = (total + value * value, count + 1)
        super().learn(cells, trades)

    def scale(self, markets):
        def usual(name):
            total, count = self.squares.get("classe " + self.kinds.get(name, "?"), self.squares.get("", (0.0, 0)))
            return total / count if total else 1.0
        found = ((name, self.squares.get(name, (0.0, 0))) for name in markets)
        return np.sqrt([(s + apprendre.SCALE_PRIOR * usual(name)) / (n + apprendre.SCALE_PRIOR) for name, (s, n) in found])


def young(trades: pd.DataFrame, cfg: dict, learner=None, every: int = 40, span: int = 20) -> pd.DataFrame:
    """Des journaux neufs, un tous les `every` jours : chacun n'apprend que de ses propres trades, pendant `span` jours.
    Rend leurs trades prévus, bout à bout : ce que vaut une façon d'apprendre tant que le journal est jeune."""
    trades = apprendre.usable(trades)
    day = trades["ouverture_utc"].dt.tz_convert(PARIS).dt.normalize()
    parts = [trades[(day >= start) & (day < start + pd.Timedelta(days=span))] for start in pd.date_range(day.min(), day.max(), freq=f"{every}D")]
    return pd.concat([apprendre.walk(part, cfg, learner) for part in parts if len(part)], ignore_index=True)


def head(walked: pd.DataFrame) -> pd.DataFrame:
    """Le dixième des trades de chaque jour au meilleur gain net prévu : ceux à qui les ordres iraient d'abord."""
    net = walked["prevu_pct"] - walked["ecart_pct"]
    return walked[net.groupby(walked["jour"]).transform(lambda day: day >= day.quantile(0.9)).to_numpy()]


def _heads(**walks: pd.DataFrame) -> list[str]:
    fr = explore._fr
    return ["Le dixième des trades de chaque jour au meilleur gain net prévu (ceux à qui les ordres vont d'abord) :", "",
            "| Choix | Trades | Net moyen | t | Brut moyen | Écart moyen |", "|---|---:|---:|---:|---:|---:|",
            *(f"| {name.replace('_', ' ')} | {len(part)} | {fr(float(part['resultat_pct'].mean()))} % | {fr(explore.t_stat(part.groupby('jour')['resultat_pct'].mean()), 1)} | "
              f"{fr(float(part['brut_pct'].mean()))} % | {fr(float(part['ecart_pct'].mean()), 3, False)} % |" for name, part in ((n, head(w)) for n, w in walks.items()))]


# --- Durées ----------------------------------------------------------------------

def _minutes(stamps: pd.Series) -> np.ndarray:
    return ((stamps - pd.Timestamp(0, tz="UTC")) // pd.Timedelta(minutes=1)).to_numpy()


def nights(start: np.ndarray, end: np.ndarray) -> np.ndarray:
    """Nuits passées en position : IG compte le financement à 23 h, heure de Paris."""
    day = lambda minutes: ((pd.to_datetime(minutes * 60, unit="s", utc=True).tz_convert(PARIS) - pd.Timedelta(hours=23))
                           .tz_localize(None).to_numpy().astype("datetime64[D]").astype("int64"))
    return day(end) - day(start)


def horizons(trades: pd.DataFrame, markets: dict, cfg: dict) -> pd.DataFrame:
    """Un rang par trade : le net (en %, écart payé et nuits financées) de la même entrée gardée chaque durée de HORIZONS.
    Marché fermé à l'heure de sortie : la sortie attend son premier cours suivant. Vide quand les cours s'arrêtent avant."""
    holds = {idea["name"]: int(idea["hold"]) for idea in cfg["ideas"]}
    parts = []
    for epic, part in trades[trades["idee"].isin(holds)].groupby("marche"):
        m = markets.get(epic)
        if m is None:
            continue
        stamps, start, hold = m["minute"], _minutes(part["ouverture_utc"]), part["idee"].map(holds).to_numpy()
        way, entry = part["sens"].map({"achat": 1.0, "vente": -1.0}).to_numpy(), part["entree"].to_numpy(float)
        out = part[["idee", "classe", "ouverture_utc", "resultat_pct"]].copy()
        for label, times in HORIZONS.items():
            at = np.searchsorted(stamps, start + (hold * times if times else DAY), side="left")
            known = at < len(stamps)
            at = np.minimum(at, len(stamps) - 1)
            leave = m["mid"][at] - way * m["spread"][at] / 2          # prix de sortie : acheteur pour un achat, vendeur pour une vente
            cost = nights(start, stamps[at]) * NIGHT_PCT.get(m["kind"], OTHER_NIGHT_PCT)
            out[label] = np.where(known, way * (leave / entry - 1) * 100 - cost, np.nan)
        parts.append(out)
    return pd.concat(parts) if parts else pd.DataFrame(columns=["idee", "classe", "ouverture_utc", "resultat_pct", *HORIZONS])


def chosen(compared: pd.DataFrame) -> list[dict]:
    """Par idée : le net de chaque durée, la durée choisie sur la première moitié des jours, et ce qu'elle donne sur la seconde."""
    compared = compared.dropna(subset=list(HORIZONS))
    if compared.empty:
        return []
    day = compared["ouverture_utc"].dt.tz_convert(PARIS).dt.normalize()
    late = day >= day.min() + (day.max() - day.min()) / 2
    rows = []
    for name, part in compared.groupby("idee"):
        early, after = part[~late.loc[part.index]], part[late.loc[part.index]]
        if early.empty or after.empty:
            continue
        best = early[list(HORIZONS)].mean().idxmax()
        rows.append({"idee": name, "trades": len(part), **{label: float(part[label].mean()) for label in HORIZONS}, "choisie": best,
                     "avant": float(early[best].mean()), "apres": float(after[best].mean()), "apres_base": float(after[BASE].mean()),
                     "t": explore.t_stat(after.groupby(day.loc[after.index])[best].mean()), "trades_apres": len(after),
                     "somme": float(after[best].sum()), "somme_base": float(after[BASE].sum())})
    return rows


# --- Arbres ----------------------------------------------------------------------

def boosted(trades: pd.DataFrame, cfg: dict, every: int = 30, first: int = 90) -> pd.DataFrame:
    """Gain brut prévu par des arbres renforcés, réappris tous les `every` jours sur les seuls trades clos avant. Rend les
    trades prévus, comme apprendre.walk et avec les mêmes rangs. Les `first` premiers jours ne servent qu'à apprendre."""
    from sklearn.ensemble import HistGradientBoostingRegressor   # essai seulement : pas dans requirements.txt

    trades = apprendre.usable(trades).reset_index(drop=True)
    number = lambda name: pd.to_numeric(trades[name], errors="coerce")
    way, local = trades["sens"].map({"achat": 1.0, "vente": -1.0}), trades["ouverture_utc"].dt.tz_convert(PARIS)
    names = ["idee", "classe", "marche", "sens"]
    x = pd.DataFrame({**{name: pd.factorize(trades[name])[0] for name in names},
                      "ecart": number("ecart_pct"), "force": number("force"), "mouvement": number("mouvement_pct") * way,
                      "habituel": number("habituel_pct"), "ecarts": number("mouvement_pct").abs() / number("ecart_pct"),
                      "jour": number("jour_pct") * way, "heure": local.dt.hour + local.dt.minute / 60, "semaine": local.dt.weekday,
                      "duree": trades["idee"].map({idea["name"]: float(idea["hold"]) for idea in cfg["ideas"]})})
    opened, closed = (stamps.dt.tz_localize(None).dt.normalize() for stamps in (local, trades["fermeture_utc"].dt.tz_convert(PARIS)))
    weight = 1.0 / trades.groupby(["idee", trades["ouverture_utc"].dt.floor("15min")])["brut_pct"].transform("size")
    square, expected = trades["brut_pct"] ** 2, np.full(len(trades), np.nan)
    for begin in pd.date_range(opened.min() + pd.Timedelta(days=first), opened.max(), freq=f"{every}D"):
        past, ahead = closed < begin, (opened >= begin) & (opened < begin + pd.Timedelta(days=every))
        if not ahead.any() or past.sum() < 1000:
            continue
        # Ampleur de chaque marché d'après les trades déjà clos, partie de celle de sa classe (comme ByClass).
        by_class, by_market = square[past].groupby(trades.loc[past, "classe"]).mean(), square[past].groupby(trades.loc[past, "marche"]).agg(["sum", "size"])
        usual = trades["classe"].map(by_class).fillna(square[past].mean())
        scale = np.sqrt((trades["marche"].map(by_market["sum"]).fillna(0.0) + apprendre.SCALE_PRIOR * usual)
                        / (trades["marche"].map(by_market["size"]).fillna(0.0) + apprendre.SCALE_PRIOR))
        # Au-delà de 255 valeurs (les 980 marchés du direct) la bibliothèque ne prend plus une colonne comme une liste de noms : elle reste un numéro.
        model = HistGradientBoostingRegressor(categorical_features=[name for name in names if x[name].max() < 255], **TREES)
        model.fit(x[past], np.clip(trades.loc[past, "brut_pct"] / scale[past], -apprendre.CLIP, apprendre.CLIP), sample_weight=weight[past])
        expected[ahead] = model.predict(x[ahead]) * scale[ahead]
    out = trades.assign(jour=opened.dt.tz_localize(PARIS), prevu_pct=expected, t_case=np.nan)
    return out[out["prevu_pct"].notna()]


# --- Rapport ---------------------------------------------------------------------

def _policy(name: str, walked: pd.DataFrame, cfg: dict, rule: str = "lecons") -> str:
    fr = explore._fr
    r = next(row for row in apprendre.compare(walked, cfg) if row["regle"] == rule)
    if not r["trades"]:
        return f"| {name} | 0 | | | | | | | | |"
    return (f"| {name} | {r['trades']} | {fr(r['net_pct'])} % | {fr(r['t'], 1)} | {fr(r['brut_pct'])} % | {fr(r['t_brut'], 1)} | "
            f"{fr(r['ecart_pct'], 3, False)} % | {r['gagnants'] * 100:.0f} % | {fr(r['debut'])} % | {fr(r['fin'])} % |")


def _slices(walked: pd.DataFrame) -> list[str]:
    fr = explore._fr
    return ["| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |", "|---:|---:|---:|---:|---:|---:|",
            *(f"| {fr(r['prevu'])} % | {fr(r['net'])} % | {fr(r['brut_prevu'])} % | {fr(r['brut'])} % | {fr(r['ecart'], 3, False)} % | {r['trades']} |"
              for r in apprendre.calibration(walked))]


def report(trades: pd.DataFrame, markets: dict, cfg: dict, trees: bool = True) -> str:
    fr = explore._fr
    head = ["| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    lines = ["# Essais sur l'apprentissage de l'explorateur", "", f"{len(trades)} trades du rejeu. Chaque jour est prévu avec les seuls trades clos avant. Le t compte un essai par jour."]

    ByClass.kinds = dict(zip(trades["marche"], trades["classe"]))
    plain, by_class = apprendre.walk(trades, cfg), apprendre.walk(trades, cfg, learner=ByClass)
    lines += ["", "## Ampleur : celle de tous les marchés, ou celle de la classe d'actifs", "", *head, _policy("Tout prendre", plain, cfg, "tout"),
              _policy("Leçons, ampleur de tous les marchés (en place)", plain, cfg), _policy("Leçons, ampleur de la classe", by_class, cfg),
              "", "Ampleur de la classe, trades rangés du pire au meilleur gain net prévu :", "", *_slices(by_class),
              "", *_heads(Ampleur_de_tous_les_marchés=plain, Ampleur_de_la_classe=by_class)]
    fresh, fresh_class = young(trades, cfg), young(trades, cfg, ByClass)
    lines += ["", "### Journal neuf : les vingt premiers jours, un départ tous les quarante jours", "", *head, _policy("Tout prendre", fresh, cfg, "tout"),
              _policy("Leçons, ampleur de tous les marchés (en place)", fresh, cfg), _policy("Leçons, ampleur de la classe", fresh_class, cfg),
              "", *_heads(Ampleur_de_tous_les_marchés=fresh, Ampleur_de_la_classe=fresh_class)]

    if trees:
        grown = boosted(trades, cfg)
        same = plain.index.intersection(grown.index)
        lines += ["", "## Arbres : un apprenant qui voit les combinaisons", "",
                  f"Réappris tous les 30 jours, à partir du 90e. Les trois lignes portent sur les mêmes {len(same)} trades.", "", *head,
                  _policy("Tout prendre", plain.loc[same], cfg, "tout"), _policy("Leçons, ampleur de la classe", by_class.loc[by_class.index.intersection(same)], cfg),
                  _policy("Arbres", grown.loc[same], cfg), "", "Arbres, trades rangés du pire au meilleur gain net prévu :", "", *_slices(grown.loc[same])]

    compared = horizons(trades, markets, cfg)
    rows = chosen(compared)
    if rows:
        late = sum(r["trades_apres"] for r in rows)
        lines += ["", "## Durées : la même entrée gardée plus longtemps", "",
                  f"{len(compared.dropna(subset=list(HORIZONS)))} trades comparables. Net moyen par trade, écart payé et nuits financées. Contrôle : la durée de l'idée "
                  f"recalculée donne {fr(float(compared[BASE].mean()))} % par trade, le rejeu {fr(float(compared['resultat_pct'].mean()))} %.", "",
                  "| Idée | Trades | " + " | ".join(HORIZONS) + " | Choisie (1re moitié) | Net 1re moitié | Net 2e moitié | t | 2e moitié, durée de l'idée |",
                  "|---|---:|" + "---:|" * len(HORIZONS) + "---|---:|---:|---:|---:|"]
        lines += [f"| {r['idee']} | {r['trades']} | " + " | ".join(f"{fr(r[label])} %" for label in HORIZONS)
                  + f" | {r['choisie']} | {fr(r['avant'])} % | {fr(r['apres'])} % | {fr(r['t'], 1)} | {fr(r['apres_base'])} % |" for r in rows]
        lines += ["", f"Toutes les idées sur la seconde moitié ({late} trades) : {fr(sum(r['somme'] for r in rows) / late)} % par trade avec la durée choisie "
                  f"sur la première, {fr(sum(r['somme_base'] for r in rows) / late)} % avec la durée de l'idée."]
    return "\n".join([*lines, ""])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", default=str(replay.DATA_DIR))
    parser.add_argument("--sans-arbres", action="store_true")
    args = parser.parse_args()
    trades = pd.read_csv(Path(args.data) / "trades.csv.gz")
    trades["ouverture_utc"] = pd.to_datetime(trades["ouverture_utc"], utc=True)
    print(report(trades, replay.load(Path(args.data)), replay.config(), trees=not args.sans_arbres))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Suivi de tendance sur plusieurs jours, testé sur les bougies journalières de Capital.com.

Usage : python -m fast.trend

Règle fixée avant de regarder les résultats, sans réglage par marché :
  - tendance = moyenne des signes du rendement sur 1, 3, 6 et 12 mois ;
  - taille = tendance x min(1, 10 % / volatilité annuelle du marché), chaque
    marché recevant une part égale du capital, donc jamais plus de 100 % engagé ;
  - positions revues tous les cinq jours de bourse.
Coûts : demi-écart achat-vente sur chaque montant échangé, et frais de nuit
aux taux publiés aujourd'hui par l'API, appliqués à tout l'historique.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from .backtest import max_drawdown, num, pct
from .universe import DATA_DIR, UNIVERSE

OUT = Path(__file__).resolve().parent / "RESULTATS-tendance.md"
HORIZONS = (21, 63, 126, 252)
VOL_WINDOW, TARGET_VOL, REBALANCE = 60, 0.10, 5
NIGHTS_PER_TRADING_DAY = 365 / 252
GROUPS = {
    "Indices, matières premières et devises": ("Indices", "Matières premières", "Devises"),
    "Actions (choisies aujourd'hui pour leur volatilité)": ("Actions",),
    "Crypto": ("Crypto",),
}


def load_daily(data_dir: Path = DATA_DIR) -> pd.DataFrame:
    """Clôtures journalières de tous les marchés, sur un calendrier commun de jours ouvrés."""
    closes = {}
    for epic, *_ in UNIVERSE:
        path = data_dir / "jour" / f"{epic}.csv"
        if not path.exists():
            continue
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        series = frame["close"]
        series.index = series.index.tz_localize(None).normalize()
        series = series[series.index.dayofweek < 5]  # la courte séance du dimanche soir se retrouve dans le lundi
        closes[epic] = series[~series.index.duplicated(keep="last")]
    return pd.DataFrame(closes).sort_index()


def spreads(data_dir: Path = DATA_DIR) -> dict[str, float]:
    """Écart achat-vente médian de chaque marché, mesuré en séance sur les bougies de 30 minutes."""
    out = {}
    for epic, *_ in UNIVERSE:
        path = data_dir / f"{epic}.csv"
        if path.exists():
            frame = pd.read_csv(path, index_col=0)
            out[epic] = float((frame["spread"] / frame["close"]).median())
    return out


def night_rates(data_dir: Path = DATA_DIR) -> dict[str, tuple[float, float]]:
    """Frais de nuit (acheteur, vendeur) en fraction du montant par nuit. Négatif = payé."""
    path = data_dir / "marches.json"
    if not path.exists():
        return {}
    out = {}
    for epic, row in json.loads(path.read_text(encoding="utf-8")).items():
        fee = row.get("frais_nuit") or {}
        if "longRate" in fee:
            out[epic] = (float(fee["longRate"]) / 100, float(fee["shortRate"]) / 100)
    return out


def trend_signal(closes: pd.DataFrame) -> pd.DataFrame:
    signs = [np.sign(closes / closes.shift(h) - 1) for h in HORIZONS]
    signal = sum(signs) / len(HORIZONS)
    return signal.where(closes.shift(max(HORIZONS)).notna())


def weights(closes: pd.DataFrame, long_only: bool = False, hold: bool = False) -> pd.DataFrame:
    """Part du capital sur chaque marché, décidée à la clôture et tenue cinq jours."""
    returns = closes.pct_change(fill_method=None)
    vol = returns.rolling(VOL_WINDOW, min_periods=VOL_WINDOW).std() * np.sqrt(252)
    signal = trend_signal(closes)
    if hold:
        signal = signal.notna().astype(float).where(signal.notna())
    elif long_only:
        signal = signal.clip(lower=0)
    scaled = signal * (TARGET_VOL / vol).clip(upper=1.0)
    active = scaled.notna().sum(axis=1).replace(0, np.nan)
    target = scaled.div(active, axis=0)
    kept = target.iloc[::REBALANCE].reindex(target.index).ffill()
    return kept.fillna(0.0)


def simulate(closes: pd.DataFrame, w: pd.DataFrame, spread: dict, rates: dict | None) -> pd.Series:
    """Rendement net du portefeuille, jour par jour."""
    returns = closes.pct_change(fill_method=None).fillna(0.0)
    held = w.shift(1).fillna(0.0)
    gross = (held * returns).sum(axis=1)
    traded = w.diff().abs().fillna(w.abs())
    cost = sum(traded[c] * spread.get(c, 0.0) / 2 for c in w.columns)
    night = 0.0
    if rates:
        night = sum(
            (held[c].clip(lower=0) * rates[c][0] + (-held[c]).clip(lower=0) * rates[c][1]) * NIGHTS_PER_TRADING_DAY
            for c in w.columns if c in rates
        )
    return gross - cost + night


def stats(net: pd.Series) -> dict:
    net = net[net.ne(0).cumsum() > 0]
    equity = (1 + net).cumprod()
    years = len(net) / 252
    yearly = (1 + net).groupby(net.index.year).prod() - 1
    return {
        "start": net.index[0], "end": net.index[-1], "total": float(equity.iloc[-1] - 1),
        "per_year": float(equity.iloc[-1] ** (1 / years) - 1), "vol": float(net.std(ddof=1) * np.sqrt(252)),
        "drawdown": max_drawdown(equity), "t": float(net.mean() / net.std(ddof=1) * np.sqrt(len(net))),
        "losing_years": int((yearly < 0).sum()), "years": int(len(yearly)), "worst_year": float(yearly.min()),
        "since_2024": float((1 + net[net.index >= "2024-01-01"]).prod() - 1),
    }


def run(data_dir: Path = DATA_DIR) -> list[dict]:
    closes_all, spread, rates = load_daily(data_dir), spreads(data_dir), night_rates(data_dir)
    kinds = {row[0]: row[2] for row in UNIVERSE}
    results = []
    for label, wanted in GROUPS.items():
        cols = [c for c in closes_all.columns if kinds[c] in wanted]
        if not cols:
            continue
        closes = closes_all[cols].dropna(how="all")
        closes = closes.ffill(limit=5)
        variants = {
            "Tendance, achat et vente": weights(closes),
            "Tendance, achat seul": weights(closes, long_only=True),
            "Tout garder, même taille": weights(closes, hold=True),
        }
        for name, w in variants.items():
            exposure = float(w.abs().sum(axis=1)[w.abs().sum(axis=1) > 0].mean())
            turnover = float(w.diff().abs().sum(axis=1).sum() / (len(w) / 252))
            for costs, r in (("sans frais de nuit", None), ("avec frais de nuit", rates)):
                results.append({"group": label, "markets": len(cols), "rule": name, "costs": costs,
                                "exposure": exposure, "turnover": turnover, **stats(simulate(closes, w, spread, r))})
    return results


def to_markdown(results: list[dict]) -> str:
    lines = [
        "# Suivi de tendance sur plusieurs jours",
        "",
        "Règle fixée à l'avance, la même pour tous les marchés : tendance mesurée sur 1, 3, 6 et 12 mois, taille réduite "
        "quand le marché est agité, positions revues tous les cinq jours, jamais plus de 100 % du capital engagé (pas de levier). "
        "Bougies journalières de Capital.com. L'écart achat-vente est déduit à chaque échange. Les frais de nuit sont ceux "
        "publiés aujourd'hui par l'API, appliqués à tout l'historique : c'est une approximation, ils étaient plus bas quand les taux étaient bas.",
        "",
        "« Tout garder » est le repère : les mêmes marchés, la même taille, sans regarder la tendance.",
        "",
    ]
    for group in dict.fromkeys(r["group"] for r in results):
        rows = [r for r in results if r["group"] == group]
        first = rows[0]
        lines += [
            f"## {group}",
            "",
            f"{first['markets']} marchés, du {first['start']:%d/%m/%Y} au {first['end']:%d/%m/%Y}.",
            "",
            "| Règle | Frais | Par an | Total | Volatilité | Pire baisse | Années perdantes | Pire année | Depuis 2024 | t | Capital engagé | Rotation par an |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in rows:
            lines.append(
                f"| {r['rule']} | {r['costs']} | {pct(r['per_year'])} | {pct(r['total'])} | {num(r['vol'] * 100)} % | {pct(r['drawdown'])} | "
                f"{r['losing_years']} sur {r['years']} | {pct(r['worst_year'])} | {pct(r['since_2024'])} | {num(r['t'])} | "
                f"{num(r['exposure'] * 100, 0)} % | {num(r['turnover'] * 100, 0)} % |"
            )
        lines.append("")
    lines += [
        "## Limites",
        "",
        "- Les actions ont été choisies aujourd'hui parce qu'elles ont beaucoup bougé : leur résultat passé est embelli par ce choix.",
        "- Prix milieu de Capital.com en clôture de journée, exécution supposée à ce prix moins le demi-écart.",
        "- Les frais de nuit d'aujourd'hui (environ 8 % par an pour un acheteur d'indice américain) surestiment le coût des années 2015 à 2021.",
        "- D'après la grille tarifaire européenne de Capital.com, une position sans levier ne paierait pas de frais de nuit. À vérifier sur le compte démo.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    text = to_markdown(run())
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

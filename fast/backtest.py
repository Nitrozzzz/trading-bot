"""Backtest des règles rapides sur des cours intraday réels, frais inclus.

Usage : python -m fast.backtest [--data fast/data] [--out fast]
Position de 100 % du capital, sans levier. Résultats dans fast/RESULTATS.md.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from . import rules
from .fetch import DATA_DIR, load
from .files import publish

# Coût d'un aller-retour, en fraction du montant traité.
INDEX_COSTS = {"sans frais": 0.0, "spread 0,01 %": 0.0001, "spread 0,03 %": 0.0003}
CRYPTO_COSTS = {"sans frais": 0.0, "frais 0,20 %": 0.002, "frais 0,50 %": 0.005}

INDEX_RULES = {
    "Momentum intraday (zone de bruit)": lambda b: rules.noise_area(b),
    "Première bougie reprise sur la dernière": rules.first_to_last,
    "Cassure de la première bougie": rules.range_breakout,
}
CRYPTO_RULES = {
    "Momentum intraday (zone de bruit), achat seul": lambda b: rules.noise_area(b, allow_short=False),
    "Cassure de canal 24/12 bougies": lambda b: rules.channel(b, 24, 12).clip(lower=0.0),
    "Moyennes mobiles 12/48 bougies": lambda b: rules.ema_cross(b).clip(lower=0.0),
}
DATASETS = [  # (fichier, libellé, règles, coûts)
    ("SPY_1h", "S&P 500 (SPY), bougies d'une heure", INDEX_RULES, INDEX_COSTS),
    ("QQQ_1h", "Nasdaq 100 (QQQ), bougies d'une heure", INDEX_RULES, INDEX_COSTS),
    ("SPY_5m", "S&P 500 (SPY), bougies de 30 minutes", INDEX_RULES, INDEX_COSTS),
    ("QQQ_5m", "Nasdaq 100 (QQQ), bougies de 30 minutes", INDEX_RULES, INDEX_COSTS),
    ("US500_30m", "US 500 en CFD (Capital.com), bougies de 30 minutes, séance de New York", INDEX_RULES, INDEX_COSTS),
    ("US100_30m", "US Tech 100 en CFD (Capital.com), bougies de 30 minutes, séance de New York", INDEX_RULES, INDEX_COSTS),
    ("BTC-EUR_1h", "Bitcoin, bougies d'une heure", CRYPTO_RULES, CRYPTO_COSTS),
    ("ETH-EUR_1h", "Ether, bougies d'une heure", CRYPTO_RULES, CRYPTO_COSTS),
    ("BTC-EUR_15m", "Bitcoin, bougies de 15 minutes", CRYPTO_RULES, CRYPTO_COSTS),
    ("ETH-EUR_15m", "Ether, bougies de 15 minutes", CRYPTO_RULES, CRYPTO_COSTS),
]


def resample(bars: pd.DataFrame, rule: str) -> pd.DataFrame:
    """Regroupe des bougies fines en bougies plus longues, jour par jour."""
    grouped = bars.resample(rule, origin="start_day", offset="30min" if rule == "30min" else None)
    out = grouped.agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
    return out.dropna(subset=["close"])


def simulate(close: pd.Series, position: pd.Series, round_trip_cost: float) -> pd.Series:
    """Rendement net par bougie. Chaque changement de position paie la moitié
    du coût d'un aller-retour par unité échangée."""
    held = position.reindex(close.index).fillna(0.0)
    earned = close.pct_change().shift(-1).fillna(0.0)
    traded = held.diff().abs()
    traded.iloc[0] = abs(held.iloc[0])
    return held * earned - traded * round_trip_cost / 2


def trades(close: pd.Series, position: pd.Series) -> pd.Series:
    """Rendement brut de chaque trade (suite de bougies de même position)."""
    held = position.reindex(close.index).fillna(0.0)
    earned = held * close.pct_change().shift(-1).fillna(0.0)
    run = (held != held.shift()).cumsum()
    active = held != 0
    if not active.any():
        return pd.Series(dtype=float)
    return (1 + earned[active]).groupby(run[active]).prod() - 1


def max_drawdown(equity: pd.Series) -> float:
    return float((equity / equity.cummax() - 1).min())


def summarize(bars: pd.DataFrame, position: pd.Series, costs: dict[str, float]) -> dict:
    close = bars["close"]
    years = max((close.index[-1] - close.index[0]).total_seconds() / (365.25 * 86400), 1e-9)
    per_trade = trades(close, position)
    row = {
        "trades": int(len(per_trade)),
        "trades_per_week": len(per_trade) / (years * 52.18),
        "win_rate": float((per_trade > 0).mean()) if len(per_trade) else 0.0,
        "avg_trade": float(per_trade.mean()) if len(per_trade) else 0.0,
        "years": years,
        "hold": float(close.iloc[-1] / close.iloc[0] - 1),
        "net": {},
        "drawdown": {},
    }
    for label, cost in costs.items():
        net = simulate(close, position, cost)
        equity = (1 + net).cumprod()
        row["net"][label] = float(equity.iloc[-1] - 1)
        row["drawdown"][label] = max_drawdown(equity)
        if label == list(costs)[1]:
            row["yearly"] = ((1 + net).groupby(net.index.year).prod() - 1).to_dict()
    return row


def session_split(bars: pd.DataFrame) -> tuple[float, float]:
    """Rendement cumulé d'un porteur passif, en séance puis hors séance."""
    days = pd.Series(bars.index.date, index=bars.index)
    first_open = bars["open"].groupby(days).first()
    last_close = bars["close"].groupby(days).last()
    in_session = float((last_close / first_open).prod() - 1)
    overnight = float((first_open / last_close.shift(1)).dropna().prod() - 1)
    return in_session, overnight


def run_all(data_dir: Path) -> list[dict]:
    results = []
    for name, label, rule_set, costs in DATASETS:
        path = data_dir / f"{name}.csv"
        if not path.exists():
            continue
        bars = load(name, data_dir)
        if name.endswith("_5m"):
            bars = resample(bars, "30min")
        if name.startswith("US"):  # CFD coté presque 24 h/24 : on garde la séance régulière
            bars = bars.between_time("09:30", "15:59")
        if len(bars) < 200:
            continue
        for rule_name, rule in rule_set.items():
            row = summarize(bars, rule(bars), costs)
            row.update(dataset=label, rule=rule_name, start=bars.index[0], end=bars.index[-1], costs=list(costs))
            row["split"] = session_split(bars) if rule_set is INDEX_RULES else None
            row["spread"] = float((bars["spread"] / bars["close"]).median()) if "spread" in bars else None
            results.append(row)
    return results


def pct(value: float, digits: int = 1) -> str:
    return f"{value * 100:+.{digits}f} %".replace(".", ",")


def num(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def to_markdown(results: list[dict]) -> str:
    lines = [
        "# Règles rapides : résultats du backtest",
        "",
        "Position de 100 % du capital à chaque trade, sans levier, sans réinvestir autrement que par le capital courant. "
        "Le coût est celui d'un aller-retour complet. « Gain moyen par trade » est mesuré avant frais : "
        "c'est le chiffre à comparer au coût.",
        "",
        "Un backtest décrit le passé avec des règles choisies aujourd'hui. Il ne prédit pas la suite.",
    ]
    for dataset in dict.fromkeys(r["dataset"] for r in results):
        rows = [r for r in results if r["dataset"] == dataset]
        first = rows[0]
        costs = first["costs"]
        lines += [
            "",
            f"## {dataset}",
            "",
            f"Du {first['start']:%d/%m/%Y} au {first['end']:%d/%m/%Y}. "
            f"Acheter et garder sur la période : {pct(first['hold'])}.",
            "",
            "| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | "
            + " | ".join(f"Résultat, {c}" for c in costs)
            + f" | Pire baisse, {costs[-1]} |",
            "| --- | --- | --- | --- | --- | " + " | ".join("---" for _ in costs) + " | --- |",
        ]
        for r in rows:
            lines.append(
                f"| {r['rule']} | {r['trades']} | {num(r['trades_per_week'])} | {r['win_rate'] * 100:.0f} % | "
                f"{pct(r['avg_trade'], 3)} | "
                + " | ".join(pct(r["net"][c]) for c in costs)
                + f" | {pct(r['drawdown'][costs[-1]])} |"
            )
        if first.get("spread") is not None:
            lines += ["", f"Spread médian mesuré sur ces bougies : {num(first['spread'] * 100, 4)} % du prix."]
        if first["split"]:
            lines += [
                "",
                f"Porteur passif sur la période : {pct(first['split'][0])} pendant les séances, "
                f"{pct(first['split'][1])} entre la clôture et l'ouverture suivante. "
                "Une règle qui sort chaque soir ne touche pas la seconde part.",
            ]
        years = sorted(first.get("yearly", {}))
        if len(years) >= 2:
            lines += [
                "",
                f"Année par année, {costs[1]} :",
                "",
                "| Règle | " + " | ".join(str(y) for y in years) + " |",
                "| --- | " + " | ".join("---" for _ in years) + " |",
            ]
            lines += [f"| {r['rule']} | " + " | ".join(pct(r["yearly"].get(y, 0.0)) for y in years) + " |" for r in rows]
    lines += [
        "",
        "## Limites",
        "",
        "- Cours gratuits de Yahoo Finance et de Bitvavo : près de trois ans en bougies d'une heure pour les ETF américains, "
        "soixante séances seulement en bougies de 30 minutes. C'est trop court pour conclure sur une règle.",
        "- Le momentum intraday est une version simplifiée de la règle publiée : décision à chaque clôture de bougie, "
        "sortie au retour dans la zone de bruit, taille fixe. L'article utilise des cours à la minute, un stop suiveur "
        "et un levier ajusté à la volatilité.",
        "- Les ETF servent de substitut aux CFD sur indice. Le spread réel d'un CFD varie dans la journée, "
        "et une position gardée la nuit paie un financement.",
        "- Les ordres sont supposés exécutés au cours de clôture de la bougie. En réel, le prix obtenu s'en écarte.",
        "- Six règles testées sur les mêmes données : la meilleure du lot a de bonnes chances de l'être par hasard.",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default=str(DATA_DIR))
    parser.add_argument("--out", default=str(DATA_DIR.parent))
    args = parser.parse_args()
    results = run_all(Path(args.data))
    if not results:
        print("Aucun fichier de cours dans", args.data)
        return 1
    publish(Path(args.out, "RESULTATS.md"), to_markdown(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Backtest : rejoue la stratégie sur l'historique avec le même code que le bot.

Chaque lundi (ou premier jour coté de la semaine), les signaux sont calculés sur
les cours arrêtés la veille, puis les ordres sont exécutés à la clôture du jour,
frais déduits. Le minimum par ordre du bot réel s'applique aussi ici, ce qui
compte beaucoup avec un petit capital.

Lancement : python -m bot.backtest --start 2017-01-01 --out backtest
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from . import data
from .config import ROOT, load_config
from .portfolio import plan_orders
from .strategy import target_weights


def simulate(
    cfg: dict,
    prices: dict[str, pd.DataFrame],
    capital: dict[str, float],
    start: pd.Timestamp,
    end: pd.Timestamp | None = None,
    variant: str | None = None,
    hold: dict[str, str] | None = None,
) -> dict:
    """Simule la stratégie, ou un achat conservé (`hold` : poche -> actif) comme repère."""
    cfg = copy.deepcopy(cfg)
    if variant:
        cfg["strategy"]["variant"] = variant
    risk = cfg["risk"]
    end = end or max(p.index.max() for p in prices.values())
    calendar = pd.date_range(start, end, freq="D")

    filled = {n: prices[n].reindex(calendar.union(prices[n].index)).ffill().reindex(calendar) for n in prices}
    cash = dict(capital)
    qty: dict[str, dict[str, float]] = {n: {} for n in prices}
    last_week: dict[str, tuple] = {}
    bought: set[str] = set()
    trades = 0
    costs = 0.0
    rows = []

    for day in calendar:
        row = {}
        for name, sleeve in cfg["sleeves"].items():
            if name not in prices:
                continue
            raw = prices[name]
            px = filled[name].loc[day]
            cost_rate = float(sleeve.get("cost_bps", 0)) / 10_000
            values = {a: q * px[a] for a, q in qty[name].items() if q > 0 and not math.isnan(px[a])}
            equity = cash[name] + sum(values.values())

            traded_today = day in raw.index and bool(raw.loc[day].notna().any())
            week = day.isocalendar()[:2]
            if traded_today and last_week.get(name) != week:
                last_week[name] = week
                if hold is not None:
                    weights = {}
                    aid = hold.get(name)
                    if aid and name not in bought and not math.isnan(px.get(aid, math.nan)):
                        weights = {aid: 1.0 - float(risk.get("cash_buffer", 0.0))}
                        bought.add(name)
                    orders = plan_orders(name, weights, equity, {}, cash[name], risk, cost_rate) if weights else []
                else:
                    history = raw[raw.index < day]
                    weights, _ = target_weights(
                        history, sleeve, cfg["strategy"], float(risk.get("cash_buffer", 0.0))
                    ) if not history.empty else ({}, {})
                    orders = plan_orders(name, weights, equity, values, cash[name], risk, cost_rate)
                for o in orders:
                    price = px.get(o.asset_id, math.nan)
                    if math.isnan(price) or price <= 0:
                        continue
                    held = qty[name].get(o.asset_id, 0.0)
                    if o.side == "buy":
                        value = min(o.value_eur, cash[name])
                        if value <= 0:
                            continue
                        fee = value * cost_rate
                        qty[name][o.asset_id] = held + (value - fee) / price
                        cash[name] -= value
                    else:
                        sold = held if o.close else min(held, o.value_eur / price)
                        if sold <= 0:
                            continue
                        value = sold * price
                        fee = value * cost_rate
                        qty[name][o.asset_id] = held - sold
                        cash[name] += value - fee
                    trades += 1
                    costs += fee
                values = {a: q * px[a] for a, q in qty[name].items() if q > 0 and not math.isnan(px[a])}
                equity = cash[name] + sum(values.values())
            row[name] = equity
        row["total"] = sum(row.values())
        rows.append(row)

    equity = pd.DataFrame(rows, index=calendar)
    return {"equity": equity, "trades": trades, "costs": costs}


def metrics(equity: pd.Series) -> dict:
    equity = equity.dropna()
    days = (equity.index[-1] - equity.index[0]).days
    start, end = float(equity.iloc[0]), float(equity.iloc[-1])
    rets = equity.pct_change().dropna()
    vol = float(rets.std(ddof=1)) * math.sqrt(365) if len(rets) > 1 else 0.0
    drawdown = equity / equity.cummax() - 1.0
    return {
        "start": start,
        "end": end,
        "cagr": (end / start) ** (365.0 / days) - 1.0 if days > 0 and start > 0 else 0.0,
        "vol": vol,
        "sharpe": float(rets.mean()) * 365 / vol if vol > 0 else 0.0,
        "max_drawdown": float(drawdown.min()),
        "worst_day": drawdown.idxmin().date().isoformat(),
    }


def yearly_returns(equity: pd.Series) -> pd.Series:
    yearly = equity.groupby(equity.index.year).last()
    first = pd.Series([float(equity.iloc[0])], index=[equity.index[0].year - 1])
    return pd.concat([first, yearly]).pct_change().dropna()


def _pct(x: float) -> str:
    return f"{x * 100:+.1f} %".replace(".", ",")


def _num(x: float, decimals: int = 2) -> str:
    return f"{x:.{decimals}f}".replace(".", ",")


def write_results(out: Path, runs: dict[str, dict], start: pd.Timestamp, cfg: dict, coverage: dict) -> str:
    out.mkdir(parents=True, exist_ok=True)
    end = next(iter(runs.values()))["equity"].index[-1]
    lines = [
        "# Résultats du backtest",
        "",
        f"Période : du {start.date().isoformat()} au {end.date().isoformat()}. "
        "Frais inclus, ordre minimum du bot appliqué, dividendes réinvestis.",
        "",
        "Un backtest décrit le passé avec des règles connues aujourd'hui. Il ne prédit pas la suite.",
        "",
        "| Scénario | Valeur finale | Rendement annuel | Volatilité | Pire baisse | Ratio de Sharpe | Ordres | Frais |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    table = {}
    for label, result in runs.items():
        m = metrics(result["equity"]["total"])
        table[label] = result["equity"]["total"]
        lines.append(
            f"| {label} | {_num(m['end'])} € | {_pct(m['cagr'])} | {_num(m['vol'] * 100, 1)} % "
            f"| {_pct(m['max_drawdown'])} | {_num(m['sharpe'])} | {result['trades']} | {_num(result['costs'])} € |"
        )
    lines += ["", "## Rendement par année", ""]
    years = pd.DataFrame({label: yearly_returns(series) for label, series in table.items()})
    lines.append("| Année | " + " | ".join(years.columns) + " |")
    lines.append("| --- | " + " | ".join("---" for _ in years.columns) + " |")
    for year, row in years.iterrows():
        lines.append(f"| {year} | " + " | ".join(_pct(v) if not np.isnan(v) else "" for v in row) + " |")

    kill = float(cfg["risk"]["kill_switch_drawdown"])
    lines += ["", "## Coupe-circuit", ""]
    for label, series in table.items():
        drawdown = series / series.cummax() - 1.0
        hit = drawdown[drawdown <= -kill]
        if hit.empty:
            lines.append(f"- {label} : jamais déclenché (seuil de {kill * 100:.0f} %).")
        else:
            lines.append(f"- {label} : aurait été déclenché le {hit.index[0].date().isoformat()}.")

    lines += ["", "## Historique disponible par actif", "", "| Actif | Premier cours | Dernier cours |", "| --- | --- | --- |"]
    for aid, (first, last) in coverage.items():
        lines.append(f"| {aid} | {first} | {last} |")
    lines.append("")

    text = "\n".join(lines)
    (out / "RESULTATS.md").write_text(text, encoding="utf-8")
    pd.DataFrame(table).round(2).to_csv(out / "equity.csv", index_label="date")
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Backtest de la stratégie")
    parser.add_argument("--start", default="2017-01-01")
    parser.add_argument("--out", default=str(ROOT / "backtest"))
    parser.add_argument("--prices-dir", help="relire les cours enregistrés au lieu de les télécharger")
    args = parser.parse_args(argv)

    cfg = load_config()
    today = dt.datetime.now(dt.timezone.utc).date()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    prices, capital, coverage, hold = {}, {}, {}, {}
    for name, sleeve in cfg["sleeves"].items():
        if args.prices_dir:
            prices[name] = pd.read_csv(Path(args.prices_dir) / f"prices_{name}.csv", index_col=0, parse_dates=True)
        else:
            prices[name] = data.sleeve_prices(sleeve, today, source="backtest")
            # Les cours utilisés sont gardés avec les résultats, pour pouvoir les rejouer.
            prices[name].round(6).to_csv(out / f"prices_{name}.csv", index_label="date")
        capital[name] = float((cfg.get("budget_eur") or {}).get(sleeve["broker"]) or 100.0)
        hold[name] = sleeve["assets"][0]["id"]
        for aid in prices[name].columns:
            series = prices[name][aid].dropna()
            coverage[aid] = (series.index[0].date().isoformat(), series.index[-1].date().isoformat())

    start = pd.Timestamp(args.start)
    runs = {
        "Tendance, tous les actifs (trend_all)": simulate(cfg, prices, capital, start, variant="trend_all"),
        "Tendance, les meilleurs seulement (top_n)": simulate(cfg, prices, capital, start, variant="top_n"),
        "Repère : acheter et garder MSCI World + Bitcoin": simulate(cfg, prices, capital, start, hold=hold),
    }
    print(write_results(out, runs, start, cfg, coverage))
    return 0


if __name__ == "__main__":
    sys.exit(main())

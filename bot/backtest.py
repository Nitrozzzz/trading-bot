"""Backtest : rejoue les règles sur l'historique avec le même code que le bot.

Chaque semaine, au premier jour coté, les signaux sont calculés sur les cours
arrêtés la veille, puis les ordres sont exécutés à la clôture du jour, frais
déduits. Le minimum par ordre du bot réel s'applique aussi ici, ce qui compte
avec un petit capital.

Les deux poches vivent sur deux comptes séparés : elles sont simulées chacune de
leur côté, puis additionnées pour former un profil.

Lancement : python -m bot.backtest --start 2017-01-01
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
from .brokers import PaperBroker
from .config import ROOT, load_config
from .models import Account, Position
from .portfolio import plan_orders
from .run import bot_capital
from .strategy import target_weights

VARIANTS = ("hold", "trend_all", "top_n")
VARIANT_LABELS = {
    "hold": "acheter et garder",
    "trend_all": "tendance, tous les actifs",
    "top_n": "tendance, les plus forts",
}
PROFILES = {
    "Mixte : ETF gardé, crypto en tendance": {"etf": "hold", "crypto": "trend_all"},
    "Actif : les tendances les plus fortes partout": {"etf": "top_n", "crypto": "top_n"},
    "Prudent : tout pondéré par la tendance": {"etf": "trend_all", "crypto": "trend_all"},
    "Passif : MSCI World et Bitcoin gardés": {"etf": "hold", "crypto": "hold"},
}
HISTORY_DAYS = 550  # assez pour 12 mois de tendance et la fenêtre de volatilité


def simulate(
    cfg: dict,
    prices: dict[str, pd.DataFrame],
    capital: dict[str, float],
    start: pd.Timestamp,
    end: pd.Timestamp | None = None,
    variants: dict[str, str] | None = None,
    targets: dict | None = None,
) -> dict:
    """Simule les poches présentes dans `prices`. `variants` remplace la règle d'une poche. `targets` garde les poids
    cibles déjà calculés, à partager entre simulations de mêmes cours et mêmes réglages."""
    cfg = copy.deepcopy(cfg)
    for name, variant in (variants or {}).items():
        cfg["sleeves"][name]["variant"] = variant
    risk = cfg["risk"]
    buffer = float(risk.get("cash_buffer", 0.0))
    end = end or max(p.index.max() for p in prices.values())
    calendar = pd.date_range(start, end, freq="D")
    targets = {} if targets is None else targets

    filled = {n: p.reindex(calendar.union(p.index)).ffill().reindex(calendar).to_dict("index") for n, p in prices.items()}
    quoted = {n: set(p.dropna(how="all").index) for n, p in prices.items()}
    books = {n: PaperBroker(n, None, {}, capital[n], float(cfg["sleeves"][n].get("cost_bps", 0)) / 10_000) for n in prices}
    last_week: dict[str, tuple] = {}
    trades, costs, rows = 0, 0.0, []

    for day in calendar:
        week = tuple(day.isocalendar()[:2])
        row = {}
        for name, book in books.items():
            px = filled[name][day]
            values = _values(book, px)
            if day in quoted[name] and last_week.get(name) != week:
                last_week[name] = week
                sleeve = cfg["sleeves"][name]
                key = (name, sleeve["variant"], day)
                if key not in targets:
                    # Strictement avant le jour de l'ordre : aucun cours du jour dans le signal.
                    raw = prices[name]
                    history = raw[(raw.index < day) & (raw.index >= day - pd.Timedelta(days=HISTORY_DAYS))]
                    targets[key] = target_weights(history, sleeve, cfg["strategy"], buffer)[0] if not history.empty else {}
                # Comme le bot : capital plafonné au budget, un gain encaissé n'est pas replacé au-delà.
                account = Account(book.cash, {a: Position(a, book.quantities[a], px[a], v) for a, v in values.items()})
                _, room, cash = bot_capital(account, (cfg.get("budget_eur") or {}).get(sleeve["broker"]), book.cash)
                for order in plan_orders(name, targets[key], room, values, cash, risk, book.cost_rate):
                    price = px.get(order.asset_id, math.nan)
                    fill = book.fill(order, 0.0 if math.isnan(price) else price)
                    if fill.status == "filled":
                        trades += 1
                        costs += fill.fee_eur
                values = _values(book, px)
            row[name] = book.cash + sum(values.values())
        row["total"] = sum(row.values())
        rows.append(row)

    return {"equity": pd.DataFrame(rows, index=calendar), "trades": trades, "costs": costs}


def _values(book: PaperBroker, px: dict[str, float]) -> dict[str, float]:
    return {a: q * px[a] for a, q in book.quantities.items() if not math.isnan(px[a])}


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
    }


def yearly_returns(equity: pd.Series) -> pd.Series:
    yearly = equity.groupby(equity.index.year).last()
    first = pd.Series([float(equity.iloc[0])], index=[equity.index[0].year - 1])
    return pd.concat([first, yearly]).pct_change().dropna()


def sleeve_curves(cfg: dict, prices: dict, capital: dict, start, end=None, targets: dict | None = None) -> dict:
    """Courbe de chaque poche pour chaque règle : {poche: {règle: résultat}}."""
    return {name: {v: simulate(cfg, {name: prices[name]}, capital, start, end, {name: v}, targets) for v in VARIANTS}
            for name in prices}


def profile_total(curves: dict, profile: dict[str, str]) -> pd.Series:
    return sum(curves[name][variant]["equity"][name] for name, variant in profile.items())


def rolling_windows(cfg: dict, prices: dict, capital: dict, start: pd.Timestamp, last: pd.Timestamp,
                    targets: dict | None = None) -> dict:
    """Pour chaque profil : résultat et point le plus bas de chaque période de 12 mois."""
    stake = sum(capital.values())
    finals = {label: [] for label in PROFILES}
    lows = {label: [] for label in PROFILES}
    starts = pd.date_range(start, last - pd.DateOffset(years=1), freq="MS")
    for s in starts:
        end = s + pd.DateOffset(years=1) - pd.Timedelta(days=1)
        curves = sleeve_curves(cfg, prices, capital, s, end, targets)
        for label, profile in PROFILES.items():
            total = profile_total(curves, profile)
            finals[label].append(float(total.iloc[-1]) / stake - 1.0)
            lows[label].append(float(total.min()) / stake - 1.0)
    return {"starts": starts, "finals": finals, "lows": lows}


def _pct(x: float, decimals: int = 1) -> str:
    return f"{x * 100:+.{decimals}f} %".replace(".", ",")


def _num(x: float, decimals: int = 2) -> str:
    return f"{x:.{decimals}f}".replace(".", ",")


def write_results(out: Path, cfg: dict, prices: dict, capital: dict, start: pd.Timestamp) -> str:
    out.mkdir(parents=True, exist_ok=True)
    last = max(p.index.max() for p in prices.values())
    stake = sum(capital.values())
    floor = float(cfg["risk"]["kill_switch_floor"])
    targets: dict = {}
    full = sleeve_curves(cfg, prices, capital, start, None, targets)
    windows = rolling_windows(cfg, prices, capital, start, last, targets)
    n = len(windows["starts"])

    lines = [
        "# Résultats du backtest",
        "",
        f"Cours du {start.date().isoformat()} au {last.date().isoformat()}. Mise de {_num(stake, 0)} €, dont "
        + " et ".join(f"{_num(capital[s], 0)} € en {s}" for s in capital)
        + ". Frais inclus, ordre minimum et budget du bot appliqués (un gain encaissé n'est pas replacé au-delà du "
        "budget), dividendes réinvestis.",
        "",
        "Un backtest décrit le passé avec des règles choisies aujourd'hui. Il ne prédit pas la suite.",
        "",
        "## Sur 12 mois",
        "",
        f"{n} périodes de 12 mois, une par mois de départ entre {windows['starts'][0].strftime('%m/%Y')} "
        f"et {windows['starts'][-1].strftime('%m/%Y')}. Résultats en pourcentage de la mise.",
        "",
        "| Profil | Résultat médian | Pire résultat | 1 fois sur 10 sous | 1 fois sur 10 au-dessus de "
        "| Périodes perdantes | Creux le plus bas en cours de route |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for label in PROFILES:
        f = pd.Series(windows["finals"][label])
        low = pd.Series(windows["lows"][label])
        lines.append(
            f"| {label} | {_pct(f.median())} | {_pct(f.min())} | {_pct(f.quantile(0.1))} "
            f"| {_pct(f.quantile(0.9))} | {_num((f < 0).mean() * 100, 0)} % | {_pct(low.min())} |"
        )

    lines += [
        "",
        "## Sur toute la période, poche par poche",
        "",
        "| Poche | Règle | Valeur finale | Rendement annuel | Pire baisse depuis un sommet | Ordres | Frais |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for name in prices:
        for variant in VARIANTS:
            result = full[name][variant]
            m = metrics(result["equity"][name])
            lines.append(
                f"| {name} | {VARIANT_LABELS[variant]} | {_num(m['end'])} € | {_pct(m['cagr'])} "
                f"| {_pct(m['max_drawdown'])} | {result['trades']} | {_num(result['costs'])} € |"
            )

    totals = {label: profile_total(full, profile) for label, profile in PROFILES.items()}
    lines += ["", "## Année par année, sans remise à zéro", "",
              "Rendement de chaque année civile pour une mise placée au départ et laissée en place.", ""]
    years = pd.DataFrame({label: yearly_returns(series) for label, series in totals.items()})
    lines.append("| Année | " + " | ".join(years.columns) + " |")
    lines.append("| --- | " + " | ".join("---" for _ in years.columns) + " |")
    for year, row in years.iterrows():
        lines.append(f"| {year} | " + " | ".join(_pct(v) if not np.isnan(v) else "" for v in row) + " |")

    lines += ["", "## Coupe-circuit", "",
              f"Le bot vend tout et s'arrête si la valeur passe sous {_num(floor * 100, 0)} % de la mise. "
              f"Sur les {n} périodes de 12 mois :", ""]
    for label in PROFILES:
        low = pd.Series(windows["lows"][label])
        hits = int((low <= floor - 1.0).sum())
        verdict = "jamais déclenché" if hits == 0 else f"déclenché sur {hits} périodes"
        lines.append(f"- {label} : {verdict}, point le plus bas à {_pct(low.min())} de la mise.")

    crypto_name = next((s for s, sl in cfg["sleeves"].items() if sl["broker"] == "bitvavo"), None)
    bias = ""
    if crypto_name in prices and len(cfg["sleeves"][crypto_name]["assets"]) > 2:
        reduced = copy.deepcopy(cfg)
        kept = cfg["sleeves"][crypto_name]["assets"][:2]
        reduced["sleeves"][crypto_name]["assets"] = kept
        ids = [a["id"] for a in kept]
        alt = simulate(reduced, {crypto_name: prices[crypto_name][ids]}, capital, start, None,
                       {crypto_name: "trend_all"})
        base = metrics(full[crypto_name]["trend_all"]["equity"][crypto_name])["cagr"]
        without = metrics(alt["equity"][crypto_name])["cagr"]
        bias = (f" Avec {' et '.join(ids)} seulement, la poche crypto en tendance fait {_pct(without)} par an "
                f"au lieu de {_pct(base)}.")

    lines += [
        "",
        "## Limites de ce test",
        "",
        "- La période est très favorable : les marchés d'actions et le Bitcoin ont fortement monté. "
        "Rien ne dit que la suite ressemblera à ça.",
        f"- Les {n} périodes de 12 mois se chevauchent. Elles reposent sur une dizaine d'années de cours, "
        "trop peu pour départager deux profils aux résultats proches.",
        "- Les cryptos de la liste ont été choisies aujourd'hui, en sachant qu'elles ont survécu et monté."
        + bias,
        "- Les ordres sont supposés exécutés au cours de clôture. En réel, le prix obtenu s'en écarte.",
        "- Les impôts ne sont pas comptés.",
        "",
        "## Historique disponible par actif",
        "",
        "| Actif | Premier cours | Dernier cours |",
        "| --- | --- | --- |",
    ]
    for name in prices:
        for aid in prices[name].columns:
            series = prices[name][aid].dropna()
            lines.append(f"| {aid} | {series.index[0].date().isoformat()} | {series.index[-1].date().isoformat()} |")
    lines.append("")

    text = "\n".join(lines)
    (out / "RESULTATS.md").write_text(text, encoding="utf-8")
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Backtest des règles du bot")
    parser.add_argument("--start", default="2017-01-01")
    parser.add_argument("--out", default=str(ROOT / "backtest"))
    parser.add_argument("--prices-dir", help="relire les cours enregistrés au lieu de les télécharger")
    args = parser.parse_args(argv)

    cfg = load_config()
    today = dt.datetime.now(dt.timezone.utc).date()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    prices, capital = {}, {}
    for name, sleeve in cfg["sleeves"].items():
        if args.prices_dir:
            prices[name] = pd.read_csv(Path(args.prices_dir) / f"prices_{name}.csv", index_col=0, parse_dates=True)
        else:
            prices[name] = data.sleeve_prices(sleeve, today, source="backtest")
            # Les cours utilisés sont gardés avec les résultats, pour pouvoir les rejouer.
            prices[name].round(6).to_csv(out / f"prices_{name}.csv", index_label="date")
        capital[name] = float((cfg.get("budget_eur") or {}).get(sleeve["broker"]) or 100.0)

    print(write_results(out, cfg, prices, capital, pd.Timestamp(args.start)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Élargit le test de la règle de momentum intraday à d'autres marchés Capital.com.

Usage : python -m fast.universe --mode markets|fetch|backtest

  markets   lecture seule : règles de chaque marché (taille minimale, stop, marge)
  fetch     bougies de 30 minutes de chaque marché, séance locale seulement
  daily     bougies journalières de chaque marché, sur douze ans si l'API les a
  backtest  la règle de zone de bruit sur chaque marché, au spread mesuré

Chaque marché est testé sur sa propre séance, avec la même règle et les mêmes
réglages que l'US Tech 100. Aucun réglage n'est ajusté marché par marché.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

from . import rules
from .backtest import max_drawdown, num, pct, simulate, trades

DATA_DIR = Path(__file__).resolve().parent / "data" / "univers"
OUT = Path(__file__).resolve().parent / "RESULTATS-univers.md"
NY, PARIS, LONDON = "America/New_York", "Europe/Paris", "Europe/London"

UNIVERSE = [  # (epic, nom, classe, fuseau, première bougie, dernière bougie)
    ("US100", "US Tech 100", "Indices", NY, "09:30", "15:30"),
    ("US500", "US 500", "Indices", NY, "09:30", "15:30"),
    ("US30", "Wall Street 30", "Indices", NY, "09:30", "15:30"),
    ("RTY", "US Russell 2000", "Indices", NY, "09:30", "15:30"),
    ("DE40", "Allemagne 40", "Indices", PARIS, "09:00", "17:00"),
    ("FR40", "France 40", "Indices", PARIS, "09:00", "17:00"),
    ("EU50", "Europe 50", "Indices", PARIS, "09:00", "17:00"),
    ("UK100", "UK 100", "Indices", LONDON, "08:00", "16:00"),
    ("GOLD", "Or", "Matières premières", NY, "09:30", "15:30"),
    ("SILVER", "Argent", "Matières premières", NY, "09:30", "15:30"),
    ("OIL_CRUDE", "Pétrole WTI", "Matières premières", NY, "09:30", "15:30"),
    ("NATURALGAS", "Gaz naturel", "Matières premières", NY, "09:30", "15:30"),
    ("EURUSD", "EUR/USD", "Devises", LONDON, "08:00", "16:30"),
    ("GBPUSD", "GBP/USD", "Devises", LONDON, "08:00", "16:30"),
    ("USDJPY", "USD/JPY", "Devises", LONDON, "08:00", "16:30"),
    ("BTCUSD", "Bitcoin", "Crypto", NY, "09:30", "15:30"),
    ("ETHUSD", "Ether", "Crypto", NY, "09:30", "15:30"),
    ("TSLA", "Tesla", "Actions", NY, "09:30", "15:30"),
    ("NVDA", "Nvidia", "Actions", NY, "09:30", "15:30"),
    ("AMD", "AMD", "Actions", NY, "09:30", "15:30"),
    ("PLTR", "Palantir", "Actions", NY, "09:30", "15:30"),
    ("COIN", "Coinbase", "Actions", NY, "09:30", "15:30"),
    ("MSTR", "MicroStrategy", "Actions", NY, "09:30", "15:30"),
    ("SMCI", "Super Micro Computer", "Actions", NY, "09:30", "15:30"),
    ("SHOP", "Shopify", "Actions", NY, "09:30", "15:30"),
]
BY_EPIC = {row[0]: row for row in UNIVERSE}


def _client(env: dict):
    from .capital import CapitalClient

    keys = [env.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    return CapitalClient(*keys) if all(keys) else None


def discover(client, out: Path) -> dict:
    """Règles de chaque marché, écrites dans marches.json."""
    found = {}
    for epic, name, *_ in UNIVERSE:
        try:
            details = client.market(epic)
        except Exception as exc:
            print(f"{epic}: introuvable ({exc})")
            continue
        if not details or "instrument" not in details:
            print(f"{epic}: introuvable ({client.last_miss})")
            continue
        rules_, instrument, snap = details.get("dealingRules", {}), details.get("instrument", {}), details.get("snapshot", {})
        row = {
            "nom": instrument.get("name"),
            "type": instrument.get("type"),
            "devise": instrument.get("currency"),
            "marge": instrument.get("marginFactor"),
            "garanti_possible": instrument.get("guaranteedStopAllowed"),
            "taille_min": (rules_.get("minDealSize") or {}).get("value"),
            "pas": (rules_.get("minSizeIncrement") or {}).get("value"),
            "stop_garanti_min": rules_.get("minGuaranteedStopDistance"),
            "stop_min": rules_.get("minStopOrProfitDistance"),
            "frais_nuit": instrument.get("overnightFee"),
            "etat": snap.get("marketStatus"),
            "achat": snap.get("offer"),
            "vente": snap.get("bid"),
        }
        found[epic] = row
        print(f"{epic}: {json.dumps(row, ensure_ascii=False)}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "marches.json").write_text(json.dumps(found, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return found


def session_only(frame: pd.DataFrame, zone: str, first: str, last: str) -> pd.DataFrame:
    """Garde les bougies de la séance locale. L'index reste en UTC."""
    local = frame.tz_convert(zone).between_time(first, last)
    return local.tz_convert("UTC")


def fetch(client, out: Path, now: pd.Timestamp, days: int = 1100, only: list[str] | None = None) -> int:
    out.mkdir(parents=True, exist_ok=True)
    failures = 0
    for epic, name, _, zone, first, last in UNIVERSE:
        if only and epic not in only:
            continue
        try:
            frame = client.candles(epic, "MINUTE_30", now - pd.Timedelta(days=days), now)
        except Exception as exc:
            print(f"{epic}: échec ({exc})")
            failures += 1
            continue
        client.misses = {}
        if frame.empty:
            print(f"{epic}: aucune donnée")
            failures += 1
            continue
        kept = session_only(frame, zone, first, last)
        kept.to_csv(out / f"{epic}.csv", float_format="%.7g")
        spread = (kept["spread"] / kept["close"]).median() * 100
        print(f"{epic}: {len(kept)} bougies de séance sur {len(frame)}, du {kept.index[0]} au {kept.index[-1]}, spread médian {spread:.4f} %")
    return failures


def fetch_daily(client, out: Path, now: pd.Timestamp, years: int = 12, only: list[str] | None = None) -> int:
    """Bougies journalières de chaque marché, aussi loin que l'API remonte, dans jour/."""
    target = out / "jour"
    target.mkdir(parents=True, exist_ok=True)
    failures = 0
    for epic, *_ in UNIVERSE:
        if only and epic not in only:
            continue
        try:
            frame = client.candles(epic, "DAY", now - pd.Timedelta(days=365 * years), now)
        except Exception as exc:
            print(f"{epic}: échec ({exc})")
            failures += 1
            continue
        client.misses = {}
        if frame.empty:
            print(f"{epic}: aucune donnée journalière")
            failures += 1
            continue
        frame.to_csv(target / f"{epic}.csv", float_format="%.7g")
        spread = (frame["spread"] / frame["close"]).median() * 100
        print(f"{epic}: {len(frame)} jours, du {frame.index[0]:%Y-%m-%d} au {frame.index[-1]:%Y-%m-%d}, spread médian en clôture {spread:.4f} %")
    return failures


def load(epic: str, data_dir: Path = DATA_DIR) -> pd.DataFrame:
    frame = pd.read_csv(data_dir / f"{epic}.csv", index_col=0)
    frame.index = pd.to_datetime(frame.index, utc=True)
    _, _, _, zone, first, last = BY_EPIC[epic]
    return frame.tz_convert(zone).between_time(first, last)


def evaluate(bars: pd.DataFrame, lookback: int = 14) -> dict:
    """La règle de zone de bruit sur un marché, au spread mesuré sur ses propres cotations."""
    close = bars["close"]
    position = rules.noise_area(bars, lookback)
    spread = float((bars["spread"] / close).median())
    per_trade = trades(close, position)
    days = pd.Series(bars.index.date, index=bars.index)
    row = {"spread": spread, "trades": int(len(per_trade)), "avg_trade": float(per_trade.mean()) if len(per_trade) else 0.0,
           "win_rate": float((per_trade > 0).mean()) if len(per_trade) else 0.0,
           "start": bars.index[0], "end": bars.index[-1], "sessions": int(days.nunique()),
           "hold": float(close.iloc[-1] / close.iloc[0] - 1),
           "in_market": float((position != 0).groupby(days).any().mean())}
    first_open = bars["open"].groupby(days).first()
    row["day_range"] = float(((bars["high"].groupby(days).max() - bars["low"].groupby(days).min()) / first_open).median())
    for label, cost in (("gross", 0.0), ("net", spread), ("net2", 2 * spread)):
        net = simulate(close, position, cost)
        equity = (1 + net).cumprod()
        row[label] = float(equity.iloc[-1] - 1)
        if label == "net":
            daily = (1 + net).groupby(days).prod() - 1
            row["daily"] = daily
            row["drawdown"] = max_drawdown(equity)
            row["t"] = float(daily.mean() / daily.std(ddof=1) * np.sqrt(len(daily))) if daily.std(ddof=1) > 0 else 0.0
            half = len(daily) // 2
            row["first_half"] = float((1 + daily.iloc[:half]).prod() - 1)
            row["second_half"] = float((1 + daily.iloc[half:]).prod() - 1)
            years = max((bars.index[-1] - bars.index[0]).total_seconds() / (365.25 * 86400), 1e-9)
            row["per_year"] = float((1 + row["net"]) ** (1 / years) - 1)
            row["best_day"] = float(daily.max())
    return row


def basket(rows: list[dict]) -> dict | None:
    """Panier à parts égales, rééquilibré chaque jour, de tous les marchés donnés."""
    if not rows:
        return None
    table = pd.DataFrame({r["epic"]: r["daily"] for r in rows})
    table.index = pd.to_datetime(table.index)
    daily = table.mean(axis=1, skipna=True).dropna()
    equity = (1 + daily).cumprod()
    years = max((daily.index[-1] - daily.index[0]).days / 365.25, 1e-9)
    return {"markets": len(rows), "net": float(equity.iloc[-1] - 1), "per_year": float(equity.iloc[-1] ** (1 / years) - 1),
            "drawdown": max_drawdown(equity), "t": float(daily.mean() / daily.std(ddof=1) * np.sqrt(len(daily)))}


def run(data_dir: Path = DATA_DIR) -> list[dict]:
    results = []
    for epic, name, kind, *_ in UNIVERSE:
        if not (data_dir / f"{epic}.csv").exists():
            continue
        bars = load(epic, data_dir)
        if bars["close"].groupby(bars.index.date).ngroups < 60:
            continue
        results.append({"epic": epic, "name": name, "kind": kind, **evaluate(bars)})
    return results


def to_markdown(results: list[dict]) -> str:
    lines = [
        "# La règle de momentum intraday sur d'autres marchés",
        "",
        "Même règle et mêmes réglages que sur l'US Tech 100 (zone de bruit, 14 jours, bougies de 30 minutes, rien gardé "
        "hors séance), appliqués à chaque marché sur sa propre séance. Position de 100 % du capital, sans levier. "
        "Le coût retenu est le spread médian mesuré en séance sur les cotations de Capital.com. La colonne « spread doublé » "
        "montre ce qui reste si l'exécution réelle coûte deux fois plus.",
        "",
        "t mesure si le résultat se distingue du hasard : en dessous de 2, on ne peut pas l'affirmer.",
        "",
    ]
    for kind in dict.fromkeys(r["kind"] for r in results):
        rows = [r for r in results if r["kind"] == kind]
        lines += [
            f"## {kind}",
            "",
            "| Marché | Séances | Amplitude d'un jour | Spread | Trades | Gain moyen par trade, avant frais | Sans frais | Au spread mesuré | Par an | Spread doublé | Pire baisse | t | 1re moitié | 2de moitié | Acheter et garder |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in rows:
            lines.append(
                f"| {r['name']} | {r['sessions']} | {num(r['day_range'] * 100)} % | {num(r['spread'] * 100, 3)} % | {r['trades']} | "
                f"{pct(r['avg_trade'], 3)} | {pct(r['gross'])} | {pct(r['net'])} | {pct(r['per_year'])} | {pct(r['net2'])} | "
                f"{pct(r['drawdown'])} | {num(r['t'])} | {pct(r['first_half'])} | {pct(r['second_half'])} | {pct(r['hold'])} |"
            )
        lines.append("")
    lines += ["## Paniers à parts égales", "",
              "Tous les marchés d'un groupe, sans choisir les gagnants après coup, rééquilibrés chaque jour.", "",
              "| Panier | Marchés | Au spread mesuré | Par an | Pire baisse | t |", "| --- | --- | --- | --- | --- | --- |"]
    groups = {"Tous les marchés": results}
    groups.update({kind: [r for r in results if r["kind"] == kind] for kind in dict.fromkeys(r["kind"] for r in results)})
    for label, rows in groups.items():
        b = basket(rows)
        if b:
            lines.append(f"| {label} | {b['markets']} | {pct(b['net'])} | {pct(b['per_year'])} | {pct(b['drawdown'])} | {num(b['t'])} |")
    winners = [r for r in results if r["t"] >= 2]
    lines += [
        "",
        "## Limites",
        "",
        f"- {len(results)} marchés testés, {len(winners)} avec t au-dessus de 2. Sur autant de marchés, un ou deux peuvent passer ce seuil par hasard. "
        "Garder après coup les seuls gagnants donne un résultat flatteur qui ne se reproduit pas forcément.",
        "- Trois ans d'historique seulement (les bougies de 30 minutes de Capital.com commencent en janvier 2024).",
        "- Le spread médian sous-estime le coût aux moments agités, où la règle trade justement. Le stop garanti exigé sur le compte n'est pas simulé.",
        "- Pour les marchés cotés presque 24 h/24 (or, pétrole, devises, crypto), la « séance » est un choix : New York pour les matières premières et la crypto, Londres pour les devises.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["markets", "fetch", "daily", "backtest"], default="backtest")
    parser.add_argument("--data", default=str(DATA_DIR))
    parser.add_argument("--only", default="", help="epics séparés par des virgules")
    args = parser.parse_args()
    data_dir = Path(args.data)
    if args.mode == "backtest":
        results = run(data_dir)
        text = to_markdown(results)
        OUT.write_text(text, encoding="utf-8")
        print(text)
        return 0
    client = _client(dict(os.environ))
    if client is None:
        print("Clé démo Capital.com absente des secrets")
        return 1
    if args.mode == "markets":
        discover(client, data_dir)
        return 0
    only = [e for e in args.only.split(",") if e]
    if args.mode == "daily":
        discover(client, data_dir)
        fetch_daily(client, data_dir, pd.Timestamp.now(tz="UTC").floor("h"), only=only or None)
        return 0
    discover(client, data_dir)
    fetch(client, data_dir, pd.Timestamp.now(tz="UTC").floor("h"), only=only or None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

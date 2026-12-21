"""Télécharge des cours intraday réels pour le backtest des règles rapides.

Sources gratuites et sans compte : Yahoo Finance pour les ETF américains,
Bitvavo pour la crypto. Les fichiers vont dans fast/data/. Les CFD sur indice
viennent de fast/universe.py (fast/data/univers/).
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import pandas as pd
import requests

from .files import read_bars, save_bars

BITVAVO_URL = "https://api.bitvavo.com/v2"
COLUMNS = ["open", "high", "low", "close", "volume"]
DATA_DIR = Path(__file__).resolve().parent / "data"

YAHOO_SETS = [  # (symbole, intervalle, période maximale servie par Yahoo)
    ("SPY", "1h", "730d"),
    ("QQQ", "1h", "730d"),
    ("SPY", "5m", "60d"),
    ("QQQ", "5m", "60d"),
]
BITVAVO_SETS = [  # (marché, intervalle, jours d'historique)
    ("BTC-EUR", "1h", 1460),
    ("ETH-EUR", "1h", 1460),
    ("BTC-EUR", "15m", 365),
    ("ETH-EUR", "15m", 365),
]


def bitvavo_candles(
    market: str,
    interval: str,
    start: pd.Timestamp,
    end: pd.Timestamp | None = None,
    session: requests.Session | None = None,
    pause: float = 0.25,
) -> pd.DataFrame:
    """Bougies OHLCV entre start et end (UTC), en remontant par pages de 1 440."""
    http = session or requests.Session()
    start_ms = int(start.timestamp() * 1000)
    end_ms = int((end or pd.Timestamp.now(tz="UTC")).timestamp() * 1000)
    rows: list[list] = []
    while end_ms > start_ms:
        response = http.get(
            f"{BITVAVO_URL}/{market}/candles",
            params={"interval": interval, "limit": 1440, "start": start_ms, "end": end_ms},
            timeout=30,
        )
        response.raise_for_status()
        batch = response.json()
        if not batch:
            break
        rows.extend(batch)
        oldest = min(int(row[0]) for row in batch)
        if oldest >= end_ms or len(batch) < 1440:
            break
        end_ms = oldest - 1
        time.sleep(pause)
    if not rows:
        return pd.DataFrame(columns=COLUMNS)
    frame = pd.DataFrame(rows, columns=["ts", *COLUMNS])
    frame["ts"] = pd.to_datetime(frame["ts"].astype("int64"), unit="ms", utc=True)
    frame = frame.drop_duplicates("ts").set_index("ts").sort_index()
    return frame.astype(float)


def yahoo_intraday(symbol: str, interval: str, period: str) -> pd.DataFrame:
    """Bougies intraday de la séance régulière, heure de New York."""
    import yfinance as yf

    raw = yf.download(
        symbol, interval=interval, period=period, auto_adjust=True, prepost=False, progress=False, threads=False
    )
    if raw is None or raw.empty:
        return pd.DataFrame(columns=COLUMNS)
    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = raw.columns.get_level_values(0)
    frame = raw.rename(columns=str.lower)[COLUMNS].dropna(subset=["close"])
    if frame.index.tz is None:
        frame.index = frame.index.tz_localize("UTC")
    frame.index = frame.index.tz_convert("America/New_York")
    frame.index.name = "ts"
    return frame.astype(float)


def load(name: str, data_dir: Path = DATA_DIR) -> pd.DataFrame:
    """Relit un fichier écrit par main()."""
    frame = read_bars(data_dir / f"{name}.csv")
    if not name.startswith(("BTC", "ETH", "SOL")):
        frame.index = frame.index.tz_convert("America/New_York")
    return frame


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(DATA_DIR))
    out = Path(parser.parse_args().out)
    now = pd.Timestamp.now(tz="UTC").floor("h")
    failures = sum(save_bars(out / f"{symbol}_{interval}.csv", lambda: yahoo_intraday(symbol, interval, period))
                   for symbol, interval, period in YAHOO_SETS)
    failures += sum(save_bars(out / f"{market}_{interval}.csv", lambda: bitvavo_candles(market, interval, now - pd.Timedelta(days=days), now))
                    for market, interval, days in BITVAVO_SETS)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

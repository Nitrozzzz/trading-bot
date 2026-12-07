"""Cours de clôture quotidiens.

Trading 212 ne fournit aucun historique de prix : les ETF passent par Yahoo
Finance (source gratuite et non officielle), avec Stooq en secours. La crypto
passe par les bougies publiques de Bitvavo en réel, et par Yahoo pour le
backtest, qui a besoin d'un historique plus long.
"""

from __future__ import annotations

import datetime as dt
import io
import time

import pandas as pd
import requests

BITVAVO_URL = "https://api.bitvavo.com/v2"
STOOQ_URL = "https://stooq.com/q/d/l/"


class DataError(RuntimeError):
    pass


def _retry(fn, attempts: int = 3, wait: float = 5.0):
    last: Exception | None = None
    for i in range(attempts):
        try:
            return fn()
        except Exception as exc:  # la source est externe, tout peut casser
            last = exc
            if i < attempts - 1:
                time.sleep(wait * (i + 1))
    raise DataError(str(last))


def yahoo_closes(symbols: list[str], start: str | None = None) -> pd.DataFrame:
    """Clôtures ajustées (dividendes réinvestis), une colonne par symbole."""
    import yfinance as yf

    def fetch():
        kwargs = dict(interval="1d", auto_adjust=True, progress=False, threads=False)
        if start:
            raw = yf.download(symbols, start=start, **kwargs)
        else:
            raw = yf.download(symbols, period="max", **kwargs)
        if raw is None or raw.empty:
            raise DataError(f"Yahoo ne renvoie rien pour {symbols}")
        closes = raw["Close"]
        if isinstance(closes, pd.Series):
            closes = closes.to_frame(symbols[0])
        closes.index = pd.to_datetime(closes.index).tz_localize(None).normalize()
        return closes

    return _retry(fetch)


def stooq_closes(symbol: str, session: requests.Session | None = None) -> pd.Series:
    http = session or requests

    def fetch():
        resp = http.get(STOOQ_URL, params={"s": symbol.lower(), "i": "d"}, timeout=30)
        resp.raise_for_status()
        frame = pd.read_csv(io.StringIO(resp.text))
        if "Close" not in frame.columns or frame.empty:
            raise DataError(f"Stooq ne renvoie rien pour {symbol}")
        series = frame.set_index(pd.to_datetime(frame["Date"]))["Close"].astype(float)
        return series.sort_index()

    return _retry(fetch)


def bitvavo_closes(market: str, limit: int = 1000, session: requests.Session | None = None) -> pd.Series:
    http = session or requests

    def fetch():
        resp = http.get(
            f"{BITVAVO_URL}/{market}/candles", params={"interval": "1d", "limit": limit}, timeout=30
        )
        resp.raise_for_status()
        rows = resp.json()
        if not rows:
            raise DataError(f"Bitvavo ne renvoie aucune bougie pour {market}")
        index = pd.to_datetime([int(r[0]) for r in rows], unit="ms").normalize()
        return pd.Series([float(r[4]) for r in rows], index=index).sort_index()

    return _retry(fetch)


def sleeve_prices(sleeve: dict, today: dt.date, source: str = "live") -> pd.DataFrame:
    """Cours d'une poche, une colonne par identifiant d'actif, sans la journée en cours."""
    assets = sleeve["assets"]
    columns: dict[str, pd.Series] = {}

    if sleeve["broker"] == "bitvavo" and source == "live":
        for asset in assets:
            columns[asset["id"]] = bitvavo_closes(asset["market"])
    else:
        symbols = [a["yahoo"] for a in assets]
        try:
            frame = yahoo_closes(symbols)
            for asset in assets:
                if asset["yahoo"] in frame.columns:
                    columns[asset["id"]] = frame[asset["yahoo"]].dropna()
        except DataError:
            if source != "live":
                raise
        for asset in assets:
            if asset["id"] not in columns or columns[asset["id"]].empty:
                columns[asset["id"]] = stooq_closes(asset["yahoo"])

    prices = pd.DataFrame(columns).sort_index()
    # La bougie du jour est incomplète : les signaux n'utilisent que des journées finies.
    prices = prices[prices.index < pd.Timestamp(today)]
    if prices.empty:
        raise DataError("aucun cours exploitable")
    return prices


def check_freshness(prices: pd.DataFrame, today: dt.date, max_age_days: int) -> None:
    """Refuse des cours trop vieux ou aberrants plutôt que de trader dessus."""
    for column in prices.columns:
        series = prices[column].dropna()
        if series.empty:
            raise DataError(f"{column} : aucun cours")
        age = (pd.Timestamp(today) - series.index[-1]).days
        if age > max_age_days:
            raise DataError(f"{column} : dernier cours vieux de {age} jours")
        if (series <= 0).any():
            raise DataError(f"{column} : cours négatif ou nul")


def last_prices(prices: pd.DataFrame) -> dict[str, float]:
    return {c: float(prices[c].dropna().iloc[-1]) for c in prices.columns if prices[c].notna().any()}

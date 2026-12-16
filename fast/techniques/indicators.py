"""Indicateurs communs aux techniques. Tableaux numpy en entrée et en sortie, de même longueur ; la valeur à l'indice
i ne lit que les bougies 0 à i. NaN tant que l'historique manque."""

from __future__ import annotations

import numpy as np
import pandas as pd


def shift(x: np.ndarray, k: int = 1) -> np.ndarray:
    """La valeur d'il y a k bougies (NaN, ou faux pour des booléens, au début)."""
    x = np.asarray(x)
    out = np.zeros(len(x), dtype=bool) if x.dtype == bool else np.full(len(x), np.nan)
    if k < len(x):
        out[k:] = x[:len(x) - k]
    return out


def sma(x: np.ndarray, n: int) -> np.ndarray:
    return pd.Series(x).rolling(n, min_periods=n).mean().to_numpy()


def ema(x: np.ndarray, n: int) -> np.ndarray:
    return pd.Series(x).ewm(span=n, adjust=False, min_periods=n).mean().to_numpy()


def wilder(x: np.ndarray, n: int) -> np.ndarray:
    """Moyenne lissée de Wilder (celle du RSI, de l'ATR et de l'ADX)."""
    return pd.Series(x).ewm(alpha=1 / n, adjust=False, min_periods=n).mean().to_numpy()


def stdev(x: np.ndarray, n: int) -> np.ndarray:
    return pd.Series(x).rolling(n, min_periods=n).std(ddof=0).to_numpy()


def highest(x: np.ndarray, n: int) -> np.ndarray:
    """Plus haut des n dernières bougies, la bougie courante comprise."""
    return pd.Series(x).rolling(n, min_periods=n).max().to_numpy()


def lowest(x: np.ndarray, n: int) -> np.ndarray:
    return pd.Series(x).rolling(n, min_periods=n).min().to_numpy()


def rsi(close: np.ndarray, n: int) -> np.ndarray:
    change = np.diff(close, prepend=close[0])
    up, down = wilder(np.maximum(change, 0), n), wilder(np.maximum(-change, 0), n)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(down > 0, 100 - 100 / (1 + up / down), np.where(up > 0, 100.0, np.where(np.isnan(up), np.nan, 50.0)))


def true_range(high: np.ndarray, low: np.ndarray, close: np.ndarray) -> np.ndarray:
    before = shift(close)
    before[0] = close[0]
    return np.maximum(high, before) - np.minimum(low, before)


def atr(high: np.ndarray, low: np.ndarray, close: np.ndarray, n: int) -> np.ndarray:
    return wilder(true_range(high, low, close), n)


def adx(high: np.ndarray, low: np.ndarray, close: np.ndarray, n: int = 14) -> np.ndarray:
    up, down = np.diff(high, prepend=high[0]), -np.diff(low, prepend=low[0])
    plus, minus = np.where((up > down) & (up > 0), up, 0.0), np.where((down > up) & (down > 0), down, 0.0)
    scale = wilder(true_range(high, low, close), n)
    with np.errstate(divide="ignore", invalid="ignore"):
        di_plus, di_minus = 100 * wilder(plus, n) / scale, 100 * wilder(minus, n) / scale
        dx = np.where(di_plus + di_minus > 0, 100 * np.abs(di_plus - di_minus) / (di_plus + di_minus), 0.0)
    return wilder(np.where(np.isnan(scale), 0.0, dx), n) + 0 * scale   # NaN tant que l'ATR n'existe pas


def ibs(high: np.ndarray, low: np.ndarray, close: np.ndarray) -> np.ndarray:
    """Place de la clôture dans la bougie : 0 au plus bas, 1 au plus haut."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(high > low, (close - low) / (high - low), np.nan)


def weekday(b) -> np.ndarray:
    """Jour de la semaine où chaque bougie se termine (0 = lundi), en UTC."""
    return ((b.tend - 1) // 1440 + 3) % 7

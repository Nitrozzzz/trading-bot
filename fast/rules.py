"""Règles de trading rapide testées. Chaque règle rend une position par bougie.

La position décidée à la clôture d'une bougie est tenue jusqu'à la clôture de
la suivante : +1 acheteur, -1 vendeur, 0 hors marché. Aucune règle ne regarde
une donnée postérieure à la bougie où elle décide.
"""

from __future__ import annotations

from itertools import pairwise

import numpy as np
import pandas as pd


def _days(bars: pd.DataFrame) -> pd.Series:
    return pd.Series(bars.index.date, index=bars.index)


def _flat_on_last_bar(position: pd.Series, days: pd.Series) -> pd.Series:
    last = days != days.shift(-1)
    return position.where(~last, 0.0)


def noise_bounds(bars: pd.DataFrame, lookback: int = 14) -> pd.DataFrame:
    """Bornes haute et basse de la zone de bruit pour chaque bougie.

    L'écart habituel entre l'ouverture du jour et le cours à la même heure est
    mesuré sur les `lookback` jours précédents, jamais sur le jour même.
    """
    days = _days(bars)
    slots = bars.index.hour * 60 + bars.index.minute
    day_open = bars["open"].groupby(days).transform("first")
    last_close = bars["close"].groupby(days).last()
    prev_close = days.map(last_close.shift(1)).fillna(day_open)
    move = (bars["close"] / day_open - 1).abs()
    table = pd.DataFrame({"day": days, "slot": slots, "move": move}).pivot(index="day", columns="slot", values="move")
    usual = table.rolling(lookback, min_periods=lookback // 2).mean().shift(1)   # une séance écourtée (24 décembre) ne vide pas l'après-midi des suivantes
    usual.iloc[:lookback] = np.nan
    sigma = usual.to_numpy()[usual.index.get_indexer(days), usual.columns.get_indexer(slots)]
    return pd.DataFrame(
        {"upper": np.maximum(day_open, prev_close) * (1 + sigma), "lower": np.minimum(day_open, prev_close) * (1 - sigma)}
    )


def noise_area(bars: pd.DataFrame, lookback: int = 14, allow_short: bool = True, flat_overnight: bool = True) -> pd.Series:
    """Momentum intraday de Zarattini, Aziz et Barbon (2024), version simplifiée.

    Le prix qui sort de la zone de bruit donne le sens de la position, qui est
    coupée dès qu'il y rentre.
    """
    bounds = noise_bounds(bars, lookback)
    position = pd.Series(0.0, index=bars.index)
    position[bars["close"] > bounds["upper"]] = 1.0
    if allow_short:
        position[bars["close"] < bounds["lower"]] = -1.0
    position[bounds["upper"].isna()] = 0.0
    return _flat_on_last_bar(position, _days(bars)) if flat_overnight else position


def noise_area_exit(bars: pd.DataFrame, lookback: int = 14, confirm: int = 1, margin: float = 0.0, hold: bool = False,
                    flat_overnight: bool = True) -> pd.Series:
    """La règle de zone de bruit avec une sortie plus large. L'entrée ne change pas : le cours sort de la zone.

    confirm : bougies de suite dans la zone avant de couper (1 : la règle en place).
    margin : la position n'est coupée que si le cours est rentré de cette part de la largeur de la zone (0 : dès la frontière).
    hold : la position est gardée jusqu'à la fin de la séance, sauf si le cours sort de l'autre côté (elle se retourne).
    Avec flat_overnight, tout est fermé sur la dernière bougie du jour (le bot en direct le fait lui-même)."""
    bounds = noise_bounds(bars, lookback)
    close, upper, lower = bars["close"].to_numpy(), bounds["upper"].to_numpy(), bounds["lower"].to_numpy()
    days = bars.index.date
    out = np.zeros(len(bars))
    side, inside = 0.0, 0
    for i in range(len(bars)):
        if i == 0 or days[i] != days[i - 1]:
            side, inside = 0.0, 0
        if upper[i] != upper[i]:           # pas encore assez d'historique pour la zone
            side = 0.0
        elif close[i] > upper[i] or close[i] < lower[i]:
            side, inside = (1.0 if close[i] > upper[i] else -1.0), 0
        elif side != 0.0 and not hold:
            depth = margin * (upper[i] - lower[i])
            if (side > 0 and close[i] <= upper[i] - depth) or (side < 0 and close[i] >= lower[i] + depth):
                inside += 1
                if inside >= confirm:
                    side, inside = 0.0, 0
            else:
                inside = 0
        out[i] = side
    position = pd.Series(out, index=bars.index)
    return _flat_on_last_bar(position, _days(bars)) if flat_overnight else position


def day_slices(index: pd.DatetimeIndex) -> list[tuple[int, int]]:
    dates = index.date
    cuts = [0, *(np.flatnonzero(dates[1:] != dates[:-1]) + 1), len(dates)]
    return list(pairwise(cuts))


def range_breakout(bars: pd.DataFrame, range_bars: int = 1, flat_last: bool = True) -> pd.Series:
    """Cassure de la plage des `range_bars` premières bougies du jour : un seul
    trade par jour, dans le sens de la première sortie, coupé si le prix repasse
    de l'autre côté.
    `flat_last=False` sert au bot en séance, qui coupe lui-même à la clôture."""
    high, low, close = (bars[c].to_numpy() for c in ("high", "low", "close"))
    out = np.zeros(len(bars))
    for a, b in day_slices(bars.index):
        end = b - 1 if flat_last else b
        if end - a < range_bars + 1:
            continue
        top, bottom = high[a:a + range_bars].max(), low[a:a + range_bars].min()
        side, done = 0.0, False
        for i in range(a + range_bars, end):
            if side == 0.0 and not done:
                side = 1.0 if close[i] > top else -1.0 if close[i] < bottom else 0.0
            elif (side > 0 and close[i] < bottom) or (side < 0 and close[i] > top):
                side, done = 0.0, True
            out[i] = side
    return pd.Series(out, index=bars.index)


def open_drive(bars: pd.DataFrame, flat_last: bool = True) -> pd.Series:
    """Le sens pris depuis la clôture de la séance précédente jusqu'à la fin de la
    première bougie est gardé toute la séance, à plat sur la dernière bougie.
    `flat_last=False` sert au bot en séance, qui coupe lui-même à la clôture."""
    close = bars["close"].to_numpy()
    out = np.zeros(len(bars))
    previous = None
    for a, b in day_slices(bars.index):
        if previous is not None and (b - a >= 3 or not flat_last):
            out[a:b - 1 if flat_last else b] = np.sign(close[a] / previous - 1)
        previous = close[b - 1]
    return pd.Series(out, index=bars.index)


def channel(bars: pd.DataFrame, entry: int = 48, exit_: int = 24) -> pd.Series:
    """Cassure de canal dans les deux sens : entrée au-delà de l'extrême des
    `entry` bougies précédentes, sortie au-delà de l'extrême opposé des `exit_` précédentes."""
    close = bars["close"].to_numpy()
    top = bars["high"].rolling(entry).max().shift(1).to_numpy()
    bottom = bars["low"].rolling(entry).min().shift(1).to_numpy()
    leave_long = bars["low"].rolling(exit_).min().shift(1).to_numpy()
    leave_short = bars["high"].rolling(exit_).max().shift(1).to_numpy()
    out = np.zeros(len(bars))
    held = 0.0
    for i in range(len(bars)):
        if (held > 0 and close[i] < leave_long[i]) or (held < 0 and close[i] > leave_short[i]):
            held = 0.0
        if held == 0.0:
            held = 1.0 if close[i] > top[i] else -1.0 if close[i] < bottom[i] else 0.0
        out[i] = held
    return pd.Series(out, index=bars.index)


def ema_cross(bars: pd.DataFrame, fast: int = 12, slow: int = 48) -> pd.Series:
    """Acheteur quand la moyenne courte est au-dessus de la longue, vendeur sinon."""
    close = bars["close"]
    position = np.sign(close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean())
    position.iloc[:slow] = 0.0
    return position


def band_fade(bars: pd.DataFrame, window: int = 48, width: float = 2.0) -> pd.Series:
    """Retour à la moyenne : contre le mouvement quand le cours sort de la bande à
    `width` écarts-types autour de la moyenne de `window` bougies, sortie à la moyenne."""
    close = bars["close"]
    mean = close.rolling(window).mean()
    deviation = close.rolling(window).std()
    c, m = close.to_numpy(), mean.to_numpy()
    hi, lo = (mean + width * deviation).to_numpy(), (mean - width * deviation).to_numpy()
    out = np.zeros(len(bars))
    held = 0.0
    for i in range(len(bars)):
        if (held > 0 and c[i] >= m[i]) or (held < 0 and c[i] <= m[i]):
            held = 0.0
        if held == 0.0:
            held = 1.0 if c[i] < lo[i] else -1.0 if c[i] > hi[i] else 0.0
        out[i] = held
    return pd.Series(out, index=bars.index)


def first_to_last(bars: pd.DataFrame) -> pd.Series:
    """Gao, Han, Li et Zhou (2018) : le sens de la première bougie du jour,
    mesuré depuis la clôture de la veille, est repris sur la dernière bougie."""
    close = bars["close"].to_numpy()
    out = np.zeros(len(bars))
    for (_, previous), (a, b) in pairwise(day_slices(bars.index)):
        if b - a >= 3:
            out[b - 2] = np.sign(close[a] / close[previous - 1] - 1)
    return pd.Series(out, index=bars.index)

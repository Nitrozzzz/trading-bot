"""Signaux de tendance et poids cibles.

Chaque poche suit une règle, choisie dans config.yaml :
- hold      : acheter les actifs listés et les garder ;
- trend_all : tenir chaque actif en proportion du nombre d'horizons (1, 3, 6,
              12 mois) sur lesquels son prix a monté, avec une taille inverse à
              sa volatilité ;
- top_n     : ne tenir que les N actifs au momentum le plus fort.
Ce qui n'est pas investi reste en liquidités.

Le même code sert au backtest et au bot réel : il ne regarde que les cours
qu'on lui passe, jamais au-delà de la dernière date fournie.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

VOL_FLOOR = 0.01


def asset_signals(
    series: pd.Series, lookbacks: list[int], vol_window: int, periods_per_year: int
) -> dict | None:
    """Signaux d'un actif à sa dernière date, ou None si l'historique est insuffisant."""
    s = series.dropna()
    if len(s) < vol_window + 1:
        return None
    last_date = s.index[-1]
    if (last_date - s.index[0]).days < max(lookbacks):
        return None
    last = float(s.iloc[-1])
    if last <= 0:
        return None

    momentum = []
    for lb in lookbacks:
        ref = s.asof(last_date - pd.Timedelta(days=int(lb)))
        if pd.isna(ref) or ref <= 0:
            return None
        momentum.append(last / float(ref) - 1.0)

    rets = s.pct_change().dropna().iloc[-vol_window:]
    vol = float(rets.std(ddof=1)) * math.sqrt(periods_per_year)
    if not np.isfinite(vol):
        return None
    vol = max(vol, VOL_FLOOR)

    return {
        "last": last,
        "last_date": last_date,
        "momentum": momentum,
        "score": float(np.mean(momentum)),
        "strength": float(np.mean([m > 0 for m in momentum])),
        "vol": vol,
    }


def target_weights(
    prices: pd.DataFrame, sleeve: dict, strat: dict, cash_buffer: float = 0.0
) -> tuple[dict[str, float], dict[str, dict]]:
    """Poids cibles d'une poche (parts du capital de la poche, somme <= 1).

    `prices` : une colonne par identifiant d'actif, cours de clôture quotidiens.
    Renvoie (poids, signaux) ; les signaux servent au rapport.
    """
    lookbacks = [int(x) for x in strat["lookbacks_days"]]
    vol_window = int(strat["vol_window_days"])
    ppy = int(sleeve["periods_per_year"])
    max_weight = float(sleeve["max_weight"])
    asset_ids = [a["id"] for a in sleeve["assets"]]

    signals: dict[str, dict] = {}
    for aid in asset_ids:
        if aid not in prices.columns:
            continue
        sig = asset_signals(prices[aid], lookbacks, vol_window, ppy)
        if sig is not None:
            signals[aid] = sig

    weights = {aid: 0.0 for aid in asset_ids}
    variant = sleeve.get("variant") or strat.get("variant")
    if variant == "hold":
        for aid, share in (sleeve.get("hold") or {}).items():
            if aid in prices.columns and prices[aid].notna().any():
                weights[aid] = float(share)
    elif not signals:
        return weights, signals
    elif variant == "trend_all":
        inv_vol = {aid: 1.0 / sig["vol"] for aid, sig in signals.items()}
        total_inv = sum(inv_vol.values())
        for aid, sig in signals.items():
            base = inv_vol[aid] / total_inv
            weights[aid] = min(base * sig["strength"], max_weight)
    elif variant == "top_n":
        n = int(sleeve.get("top_n", 3))
        candidates = [
            aid for aid, sig in signals.items() if sig["strength"] >= 0.5 and sig["score"] > 0
        ]
        candidates.sort(key=lambda aid: signals[aid]["score"], reverse=True)
        for aid in candidates[:n]:
            weights[aid] = min(1.0 / n, max_weight)
    else:
        raise ValueError(f"variante inconnue : {variant}")

    total = sum(weights.values())
    limit = 1.0 - cash_buffer
    if total > limit > 0:
        weights = {aid: w * limit / total for aid, w in weights.items()}
    return weights, signals

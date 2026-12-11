"""Idées demandées par Ben le 10 décembre 2026 (« teste tout »), mesurées sur les cours
à 30 minutes déjà dans le dépôt : mêmes cours, mêmes frais et mêmes périodes que le tour
des marchés (sélection 2024-2025, contrôle 2026). Aucune clé, aucun ordre.

    python -m fast.ideas        # écrit fast/RESULTATS-idees.md

1. La dernière demi-heure reprend le sens de la première (Gao, Han, Li et Zhou, 2018).
2. La même, les seuls jours agités (première demi-heure plus forte que d'habitude).
3. Taille réglée sur la volatilité, pour les quatre règles du compte Règles.
7. Zone de bruit : une sortie plus large (deux bougies de suite, marge sous la frontière, fin de séance).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from . import rules, scan

OUT = Path(__file__).resolve().parent / "RESULTATS-idees.md"
INDICES = ["US500", "US100", "US30", "RTY", "DE40", "FR40", "EU50", "UK100"]
HELD = [  # les quatre règles du compte Règles : marché, séance, règle
    ("US100", "New York", "zone de bruit", rules.noise_area),
    ("DE40", "Europe", "zone de bruit", rules.noise_area),
    ("GOLD", "New York", "sens de l'ouverture", scan.open_drive),
    ("USDJPY", "Londres", "cassure de la première demi-heure", scan.range_breakout),
]


def first_to_last_volatile(bars: pd.DataFrame, window: int = 60, quantile: float = 2 / 3) -> pd.Series:
    """first_to_last, les seuls jours où la première bougie a bougé plus que les deux tiers
    des `window` jours précédents. Le seuil ne regarde que le passé."""
    base = rules.first_to_last(bars)
    close = bars["close"]
    days = pd.Series(bars.index.date, index=bars.index)
    first = close.groupby(days.values).first()
    move = (first / close.groupby(days.values).last().shift(1) - 1).abs()
    limit = move.shift(1).rolling(window, min_periods=window // 2).quantile(quantile)
    busy = (move > limit).reindex(days.values).to_numpy()
    return base.where(busy, 0.0)


def volatility_weights(bars: pd.DataFrame, fast: int = 20, low: float = 0.25, high: float = 4.0) -> pd.Series:
    """Poids du jour : volatilité habituelle du marché divisée par celle des `fast` derniers jours.
    Tout est connu la veille. Les jours calmes pèsent plus, les jours agités moins."""
    close = bars["close"]
    daily = close.groupby(close.index.date).last().pct_change()
    recent = daily.rolling(fast, min_periods=fast).std().shift(1)
    usual = recent.expanding(min_periods=fast).median()
    weights = (usual / recent).clip(low, high).fillna(1.0)
    weights.index = pd.to_datetime(weights.index)
    return weights


def noise_area_exit(bars: pd.DataFrame, lookback: int = 14, confirm: int = 1, margin: float = 0.0, hold: bool = False) -> pd.Series:
    """La règle de zone de bruit avec une sortie plus large. L'entrée ne change pas : le cours sort de la zone.

    confirm : bougies de suite dans la zone avant de couper (1 : la règle en place).
    margin : la position n'est coupée que si le cours est rentré de cette part de la largeur de la zone (0 : dès la frontière).
    hold : la position est gardée jusqu'à la fin de la séance, sauf si le cours sort de l'autre côté (elle se retourne).
    Dans tous les cas, tout est fermé sur la dernière bougie du jour."""
    bounds = rules.noise_bounds(bars, lookback)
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
    return rules._flat_on_last_bar(position, rules._days(bars))


EXITS = [  # variante, réglages
    ("règle en place : coupe dès que le cours rentre dans la zone", {}),
    ("coupe après 2 bougies de suite dans la zone", {"confirm": 2}),
    ("coupe après 3 bougies de suite dans la zone", {"confirm": 3}),
    ("coupe si le cours est rentré de 10 % de la largeur de la zone", {"margin": 0.10}),
    ("coupe si le cours est rentré de 25 % de la largeur de la zone", {"margin": 0.25}),
    ("garde jusqu'à la fin de la séance", {"hold": True}),
]


def session(epic: str, label: str | None = None) -> pd.DataFrame | None:
    found, _ = scan.frames(epic)
    for name, bars in found:
        if label is None or name == label:
            return bars
    return None


def measure(daily: pd.Series) -> dict:
    out = {}
    for key, keep in (("sel", daily.index < scan.CONTROL_FROM), ("ctl", daily.index >= scan.CONTROL_FROM)):
        part = daily[keep]
        out[f"{key}_year"] = float(part.sum() / scan._years(part)) if len(part) else float("nan")
        out[f"{key}_t"] = scan.t_stat(part) if len(part) else float("nan")
    total = daily.cumsum()
    out["fall"] = float((total - total.cummax()).min()) if len(total) else 0.0
    return out


def run() -> dict:
    momentum, sizing = [], []
    for epic in INDICES:
        bars = session(epic)
        if bars is None:
            continue
        for label, rule in (("tous les jours", rules.first_to_last), ("jours agités", first_to_last_volatile)):
            row = scan.evaluate(bars, rule(bars))
            momentum.append({"epic": epic, "variante": label, **{k: row[k] for k in ("trades", "win_rate", "sel_year", "sel_t", "ctl_year", "ctl_t", "fall")}})
    for epic, label, name, rule in HELD:
        bars = session(epic, label)
        if bars is None:
            continue
        daily = scan.evaluate(bars, rule(bars))["daily"]
        weights = volatility_weights(bars).reindex(daily.index).fillna(1.0)
        for variant, series in (("taille fixe", daily), ("taille selon la volatilité", daily * weights)):
            sizing.append({"epic": epic, "regle": name, "variante": variant, "poids_moyen": float(weights.mean()) if variant != "taille fixe" else 1.0,
                           **measure(series)})
    exits = []
    for epic, label in (("DE40", "Europe"), ("US100", "New York")):
        bars = session(epic, label)
        if bars is None:
            continue
        base = None
        for name, settings in EXITS:
            row = scan.evaluate(bars, noise_area_exit(bars, **settings))
            daily = row["daily"]
            base = daily if base is None else base
            gap = daily - base           # le même jour, la variante moins la règle en place
            exits.append({"epic": epic, "variante": name, **{k: row[k] for k in ("trades", "win_rate", "avg_trade", "sel_year", "sel_t", "ctl_year", "ctl_t", "fall")},
                          "pire_jour": float(daily.min()), "gros_perdants": int((daily < -0.01).sum()),
                          "ecart_t": scan.t_stat(gap) if settings else float("nan"),
                          "par_an": {int(year): float(total) for year, total in daily.groupby(daily.index.year).sum().items()}})
    return {"momentum": momentum, "sizing": sizing, "exits": exits}


def fr(value: float, digits: int = 1, sign: bool = True) -> str:
    if value != value:
        return "n. d."
    return (f"{value:+.{digits}f}" if sign else f"{value:.{digits}f}").replace(".", ",")


def to_markdown(result: dict) -> str:
    lines = ["# Idées testées à la demande de Ben (10 décembre 2026)", "",
             "Cours à 30 minutes de Capital.com, spread coté payé à chaque trade, sans levier. Sélection : 2024-2025. Contrôle : 2026. "
             "Une idée ne compte que si elle est positive sur les deux périodes, avec un t d'au moins 2 sur la première. "
             "Ce sont des backtests : l'écart d'exécution n'y est pas.", "",
             "## 1 et 2. La dernière demi-heure reprend le sens de la première", "",
             "Gao, Han, Li et Zhou (2018) l'ont mesuré sur l'ETF du S&P 500 de 1993 à 2013, et plus fort les jours agités. "
             "« Jours agités » : première demi-heure plus forte que les deux tiers des 60 jours précédents.", "",
             "| Marché | Variante | Trades | Gagnants | Par an, 2024-2025 | t | Par an, 2026 | t | Pire baisse |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in result["momentum"]:
        lines.append(f"| {r['epic']} | {r['variante']} | {r['trades']} | {r['win_rate'] * 100:.0f} % | {fr(r['sel_year'] * 100)} % | {fr(r['sel_t'])} | "
                     f"{fr(r['ctl_year'] * 100)} % | {fr(r['ctl_t'])} | {fr(r['fall'] * 100)} % |")
    lines += ["", "## 3. Taille réglée sur la volatilité", "",
              "Les quatre règles du compte Règles, à taille fixe puis avec une taille qui baisse quand le marché s'agite "
              "(volatilité habituelle divisée par celle des 20 derniers jours, entre 0,25 et 4, connue la veille).", "",
              "| Marché | Règle | Variante | Poids moyen | Par an, 2024-2025 | t | Par an, 2026 | t | Pire baisse |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in result["sizing"]:
        lines.append(f"| {r['epic']} | {r['regle']} | {r['variante']} | {fr(r['poids_moyen'], 2, False)} | {fr(r['sel_year'] * 100)} % | {fr(r['sel_t'])} | "
                     f"{fr(r['ctl_year'] * 100)} % | {fr(r['ctl_t'])} | {fr(r['fall'] * 100)} % |")
    if result.get("exits"):
        lines += ["", "## 7. Zone de bruit : une sortie plus large (demande de Ben du 10 décembre)", "",
                  "La règle en place coupe la position dès que le cours rentre dans la zone de bruit. Le 10 décembre, sur l'Allemagne 40, "
                  "elle a ainsi fait cinq trades pour -132 points au total ; la vente de 9 h 30 gardée jusqu'à 17 h 30 aurait fini à +247 points. "
                  "Un jour ne prouve rien : voici les mêmes entrées avec des sorties plus larges sur trois ans. « Écart avec la règle en place » "
                  "est le t de la différence de gain, jour par jour, entre la variante et la règle en place : en dessous de 2, la différence "
                  "peut venir du hasard.", "",
                  "| Marché | Sortie | Trades | Gagnants | Par an, 2024-2025 | t | Par an, 2026 | t | Écart avec la règle en place (t) | Pire jour | Jours à plus de 1 % de perte |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in result["exits"]:
            lines.append(f"| {r['epic']} | {r['variante']} | {r['trades']} | {r['win_rate'] * 100:.0f} % | {fr(r['sel_year'] * 100)} % | {fr(r['sel_t'])} | "
                         f"{fr(r['ctl_year'] * 100)} % | {fr(r['ctl_t'])} | {fr(r['ecart_t'])} | {fr(r['pire_jour'] * 100)} % | {r['gros_perdants']} |")
        years = sorted({year for r in result["exits"] for year in r["par_an"]})
        lines += ["", "Gain de chaque année (somme des rendements, sans levier) :", "",
                  "| Marché | Sortie | " + " | ".join(str(y) for y in years) + " |", "|---|---|" + "---:|" * len(years)]
        for r in result["exits"]:
            lines.append(f"| {r['epic']} | {r['variante']} | " + " | ".join(f"{fr(r['par_an'].get(y, float('nan')) * 100)} %" for y in years) + " |")
        lines += ["", "Lecture : sur l'Allemagne 40, garder la position jusqu'à la fin de la séance fait mieux que la règle en place chacune des "
                  "trois années, et couper après deux bougies aussi sur deux années sur trois. Mais aucun écart n'atteint un t de 2 : l'avantage "
                  "n'est pas établi, il est seulement du bon côté. En échange, les mauvais jours sont plus gros (pire jour doublé). Sur l'US Tech 100, "
                  "rien de net en 2024-2025, mieux en 2026. Le stop garanti du bot (2,5 %) et l'écart d'exécution ne sont pas dans ce calcul."]
    lines += ["", "## Restent à tester", "",
              "- 4. Annonces macro américaines (inflation, emploi, Fed) : suivre la première réaction, ou éviter ces jours-là.",
              "- 5. Limite d'exposition par groupe de marchés liés : comparée sur les trades du rejeu, jamais imposée.",
              "- 6. Sorties comparées sur les mêmes entrées : heure fixe, stop fixe, stop suiveur, moitié au premier objectif.", ""]
    return "\n".join(lines)


def main() -> int:
    text = to_markdown(run())
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Idées demandées par Ben le 10 décembre 2026 (« teste tout »), mesurées sur les cours
à 30 minutes déjà dans le dépôt : mêmes cours, mêmes frais et mêmes périodes que le tour
des marchés (sélection 2024-2025, contrôle 2026). Aucune clé, aucun ordre.

    python -m fast.ideas        # écrit fast/RESULTATS-idees.md

1. La dernière demi-heure reprend le sens de la première (Gao, Han, Li et Zhou, 2018).
2. La même, les seuls jours agités (première demi-heure plus forte que d'habitude).
3. Taille réglée sur la volatilité, pour les quatre règles du compte Règles.
4. Annonces macro américaines : suivre la première réaction, ou éviter ces jours-là.
7. Zone de bruit : une sortie plus large (deux bougies de suite, marge sous la frontière, fin de séance).
Les idées 5 et 6 (limite par groupe de marchés, sorties comparées) sont dans fast/exits.py, sur les cours à la minute du rejeu.
"""
from __future__ import annotations

from datetime import date, time as clock_time
from pathlib import Path

import numpy as np
import pandas as pd

from . import rules, scan, universe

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


EXITS = [  # variante, réglages
    ("règle en place : coupe dès que le cours rentre dans la zone", {}),
    ("coupe après 2 bougies de suite dans la zone", {"confirm": 2}),
    ("coupe après 3 bougies de suite dans la zone", {"confirm": 3}),
    ("coupe si le cours est rentré de 10 % de la largeur de la zone", {"margin": 0.10}),
    ("coupe si le cours est rentré de 25 % de la largeur de la zone", {"margin": 0.25}),
    ("garde jusqu'à la fin de la séance", {"hold": True}),
]


# --- 4. Annonces macro américaines : dates de publication réelles, relevées le 11 décembre 2026 ---
# Inflation et emploi : archives des communiqués du BLS (le nom de chaque fichier porte sa date de publication) et
# page des dates révisées après les fermetures de l'administration de 2025 et 2026. L'inflation d'octobre 2025 et
# l'emploi d'octobre 2025 n'ont pas été publiés. Fed : calendrier des réunions, communiqué à 14 h le dernier jour.
MACRO_SOURCES = ["https://www.bls.gov/bls/news-release/cpi.htm", "https://www.bls.gov/bls/news-release/empsit.htm",
                 "https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm", "https://www.bls.gov/schedule/news_release/cpi.htm",
                 "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"]
_days = lambda text: [date.fromisoformat(part) for part in text.split()]
MACRO = {   # nom : (heure de New York, jours)
    "inflation": ("08:30", _days(
        "2024-01-11 2024-02-13 2024-03-12 2024-04-10 2024-05-15 2024-06-12 2024-07-11 2024-08-14 2024-09-11 2024-10-10 2024-11-13 2024-12-11 "
        "2025-01-15 2025-02-12 2025-03-12 2025-04-10 2025-05-13 2025-06-11 2025-07-15 2025-08-12 2025-09-11 2025-10-24 2025-12-18 "
        "2026-01-13 2026-02-13 2026-03-11 2026-04-10 2026-05-12 2026-06-10 2026-07-14 2026-08-12 2026-09-11 2026-10-14 2026-11-10 2026-12-10")),
    "emploi": ("08:30", _days(
        "2024-01-05 2024-02-02 2024-03-08 2024-04-05 2024-05-03 2024-06-07 2024-07-05 2024-08-02 2024-09-06 2024-10-04 2024-11-01 2024-12-06 "
        "2025-01-10 2025-02-07 2025-03-07 2025-04-04 2025-05-02 2025-06-06 2025-07-03 2025-08-01 2025-09-05 2025-11-20 2025-12-16 "
        "2026-01-09 2026-02-11 2026-03-06 2026-04-03 2026-05-08 2026-06-05 2026-07-02 2026-08-07 2026-09-04 2026-10-02 2026-11-06 2026-12-04")),
    "Fed": ("14:00", _days(
        "2024-01-31 2024-03-20 2024-05-01 2024-06-12 2024-07-31 2024-09-18 2024-11-07 2024-12-18 "
        "2025-01-29 2025-03-19 2025-05-07 2025-06-18 2025-07-30 2025-09-17 2025-10-29 2025-12-10 "
        "2026-01-28 2026-03-18 2026-04-29 2026-06-17 2026-07-29 2026-09-16 2026-10-28 2026-12-09")),
}
MACRO_MARKETS = ["US500", "US100", "GOLD", "EURUSD", "USDJPY"]   # fixés avant de lire les résultats
NEW_YORK = "America/New_York"


def macro_frame(epic: str) -> pd.DataFrame | None:
    """Bougies à 30 minutes à l'heure de New York : toutes les heures quand le dépôt les a, sinon la séance."""
    frame = scan.load_all_hours(epic) if epic in scan.ALL_HOURS else None
    if frame is None:
        try:
            frame = scan._clean(universe.load(epic))
        except (OSError, KeyError, ValueError):
            return None
    return frame.tz_convert(NEW_YORK)


def reaction_trades(frame: pd.DataFrame, days: list[date], at: str, until: str = "16:00") -> pd.Series:
    """Suivre la première réaction à une annonce. La bougie de l'annonce donne le sens ; la position est prise à
    sa clôture et gardée jusqu'à `until`, heure de New York. Quand le marché est fermé à l'heure de l'annonce, la
    réaction se lit sur la première bougie de la séance, depuis la clôture de la veille. Rend le gain net de
    chaque annonce, spread coté payé à l'entrée et à la sortie."""
    out = {}
    by_day = {day: bars for day, bars in frame.groupby(frame.index.date)}
    for day in days:
        bars = by_day.get(day)
        if bars is None or len(bars) < 2:
            continue
        start = pd.Timestamp.combine(day, clock_time.fromisoformat(at)).tz_localize(NEW_YORK)
        end = pd.Timestamp.combine(day, clock_time.fromisoformat(until)).tz_localize(NEW_YORK)
        if start in bars.index:
            react = bars.loc[start]
            move = react["close"] / react["open"] - 1
        elif start < bars.index[0]:
            before = frame[frame.index < bars.index[0]]
            if before.empty:
                continue
            start, react = bars.index[0], bars.iloc[0]
            move = react["close"] / before["close"].iloc[-1] - 1
        else:
            continue
        held = bars[(bars.index > start) & (bars.index < end)]
        if held.empty or move == 0:
            continue
        entry, leave = float(react["close"]), float(held["close"].iloc[-1])
        cost = (float(react["spread"]) / entry + float(held["spread"].iloc[-1]) / leave) / 2
        out[pd.Timestamp(day)] = float(np.sign(move)) * (leave / entry - 1) - cost
    return pd.Series(out, dtype=float)


def _event_stats(gains: pd.Series) -> dict:
    parts = {"sel": gains[gains.index < scan.CONTROL_FROM], "ctl": gains[gains.index >= scan.CONTROL_FROM], "tout": gains}
    return {key: {"n": int(len(part)), "moyen": float(part.mean()) if len(part) else float("nan"), "t": scan.t_stat(part) if len(part) > 2 else float("nan"),
                  "gagnants": float((part > 0).mean()) if len(part) else float("nan")} for key, part in parts.items()}


def macro_study() -> dict:
    """Idée 4 : suivre la première réaction aux annonces, puis ce que valent les règles du compte Règles ces jours-là."""
    follow = []
    for name, (at, days) in MACRO.items():
        pooled = []
        for epic in MACRO_MARKETS:
            frame = macro_frame(epic)
            if frame is None:
                continue
            gains = reaction_trades(frame, days, at)
            pooled.append(gains.rename(epic))
            follow.append({"annonce": name, "epic": epic, **_event_stats(gains)})
        if pooled:   # les cinq marchés ensemble : une annonce compte pour un essai
            together = pd.concat(pooled, axis=1, sort=True).mean(axis=1).dropna()
            follow.append({"annonce": name, "epic": "les cinq ensemble", **_event_stats(together)})
    every = sorted({pd.Timestamp(day) for _, days in MACRO.values() for day in days})
    avoid = []
    for epic, label, name, rule in HELD:
        bars = session(epic, label)
        if bars is None:
            continue
        daily = scan.evaluate(bars, rule(bars))["daily"]
        on, off = daily[daily.index.isin(every)], daily[~daily.index.isin(every)]
        spread = np.sqrt(on.var(ddof=1) / len(on) + off.var(ddof=1) / len(off)) if len(on) > 2 and len(off) > 2 else float("nan")
        avoid.append({"epic": epic, "regle": name, "jours_annonce": int(len(on)), "moyen_annonce": float(on.mean()) if len(on) else float("nan"),
                      "moyen_autres": float(off.mean()) if len(off) else float("nan"),
                      "ecart_t": float((on.mean() - off.mean()) / spread) if spread == spread and spread > 0 else float("nan"),
                      "annonce_t": scan.t_stat(on),
                      "annonce_sel": float(on[on.index < scan.CONTROL_FROM].mean()), "annonce_ctl": float(on[on.index >= scan.CONTROL_FROM].mean()),
                      "tous": measure(daily), "sans": measure(off)})
    return {"follow": follow, "avoid": avoid}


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
            row = scan.evaluate(bars, rules.noise_area_exit(bars, **settings))
            daily = row["daily"]
            base = daily if base is None else base
            gap = daily - base           # le même jour, la variante moins la règle en place
            exits.append({"epic": epic, "variante": name, **{k: row[k] for k in ("trades", "win_rate", "avg_trade", "sel_year", "sel_t", "ctl_year", "ctl_t", "fall")},
                          "pire_jour": float(daily.min()), "gros_perdants": int((daily < -0.01).sum()),
                          "ecart_t": scan.t_stat(gap) if settings else float("nan"),
                          "par_an": {int(year): float(total) for year, total in daily.groupby(daily.index.year).sum().items()}})
    return {"momentum": momentum, "sizing": sizing, "exits": exits, "macro": macro_study()}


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
    macro = result.get("macro")
    if macro:
        counts = ", ".join(f"{len(days)} publications pour {'la ' if name == 'Fed' else chr(108) + chr(39)}{name}" for name, (_, days) in MACRO.items())
        lines += ["", "## 4. Annonces macro américaines (inflation, emploi, Fed)", "",
                  f"Dates réelles de publication de janvier 2024 à décembre 2026, reports dus aux fermetures de l'administration compris : {counts}. "
                  "Inflation et emploi sortent à 8 h 30 à New York (14 h 30 à Paris), la décision de la Fed à 14 h (20 h à Paris).", "",
                  "### Suivre la première réaction", "",
                  "La bougie de 30 minutes de l'annonce donne le sens ; la position est prise à sa clôture et gardée jusqu'à 16 h à New York. "
                  "Sur les indices, fermés à 8 h 30 dans nos données, la réaction se lit sur la première bougie de la séance depuis la clôture de la veille. "
                  "Cinq marchés fixés d'avance, spread payé. Gain net moyen par annonce :", "",
                  "| Annonce | Marché | Annonces, 2024-2025 | Gain moyen | t | Annonces, 2026 | Gain moyen | t | Gagnants, tout |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
        for r in macro["follow"]:
            lines.append(f"| {r['annonce']} | {r['epic']} | {r['sel']['n']} | {fr(r['sel']['moyen'] * 100, 3)} % | {fr(r['sel']['t'])} | {r['ctl']['n']} | "
                         f"{fr(r['ctl']['moyen'] * 100, 3)} % | {fr(r['ctl']['t'])} | {r['tout']['gagnants'] * 100:.0f} % |")
        solid = [r for r in macro["follow"] if r["sel"]["t"] == r["sel"]["t"] and r["sel"]["t"] >= 2 and r["ctl"]["moyen"] > 0]
        lines += ["", ("Lignes positives sur les deux périodes avec un t d'au moins 2 sur la première : "
                       + " ; ".join(f"{r['annonce']}, {r['epic']}" for r in solid) + "." if solid else
                       "Aucune ligne n'est positive sur les deux périodes avec un t d'au moins 2 sur la première : suivre la première réaction "
                       "ne rapporte rien de mesurable. Avec une trentaine d'annonces par ligne, seul un effet très fort se verrait."),
                  "", "### Éviter ces jours-là", "",
                  "Les quatre règles du compte Règles, les jours d'annonce (les trois types réunis) et les autres jours. « Écart » est le t de "
                  "la différence entre les deux moyennes.", "",
                  "| Marché | Règle | Jours d'annonce | Gain moyen ces jours-là | t | Gain moyen les autres jours | Écart (t) | Par an, tous les jours, 2024-2025 | 2026 | Par an sans les jours d'annonce, 2024-2025 | 2026 |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in macro["avoid"]:
            lines.append(f"| {r['epic']} | {r['regle']} | {r['jours_annonce']} | {fr(r['moyen_annonce'] * 100, 3)} % | {fr(r['annonce_t'])} | "
                         f"{fr(r['moyen_autres'] * 100, 3)} % | {fr(r['ecart_t'])} | {fr(r['tous']['sel_year'] * 100)} % | {fr(r['tous']['ctl_year'] * 100)} % | "
                         f"{fr(r['sans']['sel_year'] * 100)} % | {fr(r['sans']['ctl_year'] * 100)} % |")
        better = [r for r in macro["avoid"] if r["ecart_t"] == r["ecart_t"] and r["ecart_t"] >= 2]
        worse = [r for r in macro["avoid"] if r["ecart_t"] == r["ecart_t"] and r["ecart_t"] <= -2]
        lines += ["", ("Règles nettement meilleures les jours d'annonce (écart d'au moins 2) : " + ", ".join(r["epic"] for r in better) + ". Les en priver "
                       "leur retirerait une grande part de leur gain. " if better else "")
                  + ("Règles nettement moins bonnes les jours d'annonce : " + ", ".join(r["epic"] for r in worse) + "." if worse else
                     "Aucune règle n'est nettement moins bonne ces jours-là : rien ne justifie de les éviter."),
                  "", "Sources : " + ", ".join(MACRO_SOURCES) + "."]
    lines += ["", "## 5 et 6. Limite par groupe de marchés, sorties comparées", "",
              "Ces deux comparaisons demandent les cours à la minute : elles sont faites par le rejeu de l'explorateur, "
              "dans fast/RESULTATS-sorties.md.", ""]
    return "\n".join(lines)


def main() -> int:
    text = to_markdown(run())
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

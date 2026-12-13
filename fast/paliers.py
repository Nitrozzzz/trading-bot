"""La sortie par paliers de la vidéo Kasper Trading, plaquée sur les trois règles du bot complet (DE40, or, USD/JPY).

    python -m fast.paliers

Écrit fast/RESULTATS-paliers.md. Aucune clé, aucun ordre. Demande de Ben du 13 décembre 2026 : « le but c'est pas de
gagner le maximum, mais de sécuriser des gains ».

Les paliers : quand le gain atteint 1 fois le « risque », le stop passe au prix d'entrée ; à 2 fois, les deux tiers de
la position sont vendus ; le reste suit la règle (ici : jusqu'à la fin de la séance). L'entrée ne change pas, et une
position sortie à l'entrée n'est pas reprise avant le signal suivant de la règle.

Le « risque » de la vidéo est la distance au stop. Nos trois règles n'ont qu'un stop garanti à 2,5 %, bien plus loin
que ce qu'un marché fait dans une séance : avec lui les paliers ne se déclenchent presque jamais. Ils sont donc aussi
mesurés avec un risque à l'échelle de la séance : 20 %, 33 % et 50 % de l'amplitude habituelle (plus haut moins plus
bas, moyenne des 14 séances précédentes). 20 % est l'échelle de la vidéo (stop de 13 à 16 $ sur un or qui bouge de 60 à
80 $ par jour). Ces échelles ont été fixées avant de lire un résultat.

Prix : cours milieu, demi-écart payé à chaque achat ou vente, comme fast/scan.py. Dans une même bougie, la sortie à
l'entrée passe avant la vente partielle, et le stop remonté ne joue qu'à partir de la bougie suivante.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from . import ideas, rules, scan
from .killzone import BREAKEVEN, PARTIAL, PARTIAL_AT

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "RESULTATS-paliers.md"
LOOKBACK = 14
SCALES = [0.2, 1 / 3, 0.5]
HELD = [   # les trois règles du bot complet (fast/markets.yaml) : marché, séance, nom, règle
    ("DE40", "Europe", "zone de bruit, gardée jusqu'à la fin de séance", lambda bars: rules.noise_area_exit(bars, hold=True)),
    ("GOLD", "New York", "sens de l'ouverture", scan.open_drive),
    ("USDJPY", "Londres", "cassure de la première demi-heure", scan.range_breakout),
]


def usual_range(bars: pd.DataFrame) -> pd.Series:
    """Amplitude habituelle d'une séance en part du prix, connue avant la séance : moyenne des LOOKBACK précédentes."""
    days = pd.Series(bars.index.date, index=bars.index)
    by_day = bars.groupby(days.to_numpy())
    span = (by_day["high"].max() - by_day["low"].min()) / by_day["open"].first()
    return days.map(span.rolling(LOOKBACK, min_periods=LOOKBACK).mean().shift(1))


def trades(bars: pd.DataFrame, position: pd.Series, unit: np.ndarray) -> pd.DataFrame:
    """Chaque trade de la règle (bougies de suite dans le même sens), avec et sans paliers. `unit` : le risque en part
    du prix à la bougie d'entrée (inf : pas de palier). Gains en part du prix d'entrée, écart payé."""
    o, h, l, c, sp = (bars[k].to_numpy(float) for k in ("open", "high", "low", "close", "spread"))
    held = position.to_numpy(float)
    n, rows = len(c), []
    for i in np.flatnonzero((held != 0) & (np.r_[0.0, held[:-1]] != held)):
        s, entry, risk = held[i], c[i], unit[i] * c[i]
        end = next((j for j in range(i + 1, n) if held[j] != s), n - 1)     # la règle sort à la clôture de cette bougie
        left, gain, cost, armed, issue = 1.0, 0.0, sp[i] / 2, False, "règle"
        for j in range(i + 1, end + 1):
            best, worst = (h[j], l[j]) if s > 0 else (l[j], h[j])
            price = None
            if armed and s * (worst - entry) <= 0:
                price = o[j] if s * (o[j] - entry) <= 0 else entry          # bougie ouverte au-delà : sorti à l'ouverture
                issue = "entrée" if left == 1.0 else "partiel puis entrée"
            else:
                if left == 1.0 and s * (best - entry) >= PARTIAL_AT * risk:
                    level = entry + s * PARTIAL_AT * risk
                    sold = o[j] if s * (o[j] - level) >= 0 else level
                    gain, cost, left, issue = PARTIAL * s * (sold - entry), cost + PARTIAL * sp[j] / 2, 1.0 - PARTIAL, "partiel puis règle"
                armed = armed or s * (best - entry) >= BREAKEVEN * risk
                if j == end:
                    price = c[j]
            if price is not None:
                gain, cost = gain + left * s * (price - entry), cost + left * sp[j] / 2
                break
        plain = s * (c[end] - entry) - (sp[i] + sp[end]) / 2
        rows.append({"jour": pd.Timestamp(bars.index[i].date()), "net": (gain - cost) / entry, "regle": plain / entry, "issue": issue})
    return pd.DataFrame(rows, columns=["jour", "net", "regle", "issue"])


def study() -> list[dict]:
    stop = yaml.safe_load((ROOT / "markets.yaml").read_text(encoding="utf-8"))["defaults"]["stop_distance_pct"] / 100
    out = []
    for epic, label, name, rule in HELD:
        bars = ideas.session(epic, label)
        if bars is None:
            continue
        usual = usual_range(bars)
        position = rule(bars).where(usual.notna(), 0.0)     # mêmes trades pour toutes les variantes
        days = pd.DatetimeIndex(sorted(set(pd.to_datetime(bars.index.date))))
        variants = [(f"paliers, risque = stop garanti de {stop * 100:.1f} %".replace(".", ","), np.full(len(bars), stop))]
        variants += [(f"paliers, risque = {scale * 100:.0f} % de l'amplitude habituelle", (usual * scale).to_numpy()) for scale in SCALES]
        base = None
        for variant, unit in [("la règle seule", np.full(len(bars), np.inf)), *variants]:
            found = trades(bars, position, unit)
            daily = found.groupby("jour")["net"].sum().reindex(days, fill_value=0.0)
            base = daily if base is None else base
            gap = daily - base
            total = daily.cumsum()
            early, late = gap[gap.index < scan.CONTROL_FROM], gap[gap.index >= scan.CONTROL_FROM]
            out.append({"epic": epic, "regle": name, "variante": variant, "trades": int(len(found)),
                        "gagnants": float((found["net"] > 0).mean()), **ideas.measure(daily),
                        "pire_jour": float(daily.min()), "ecart_t_sel": scan.t_stat(early), "ecart_t_ctl": scan.t_stat(late),
                        "a_l_entree": float(found["issue"].isin(["entrée", "partiel puis entrée"]).mean()),
                        "partiel": float(found["issue"].str.startswith("partiel").mean()),
                        "risque_moyen": float(np.nanmean(np.where(np.isfinite(unit), unit, np.nan))) if np.isfinite(unit).any() else float("nan")})
    return out


def fr(value: float, digits: int = 1, sign: bool = True) -> str:
    return ideas.fr(value, digits, sign)


def to_markdown(rows: list[dict]) -> str:
    lines = [
        "# La sortie par paliers plaquée sur nos trois règles",
        "",
        "Demande de Ben du 13 décembre 2026, après la vidéo Kasper Trading : sécuriser des gains plutôt que viser le maximum. "
        "Ce fichier est écrit par `python -m fast.paliers`. Aucun ordre n'est passé, rien n'est changé dans les bots.",
        "",
        f"Les paliers : à +{BREAKEVEN:.0f} fois le risque le stop passe au prix d'entrée, à +{PARTIAL_AT:.0f} fois les deux tiers sont vendus, "
        "le reste suit la règle jusqu'à sa sortie. L'entrée ne change pas. Cours à 30 minutes du dépôt, écart payé, périodes "
        "2024-2025 puis 2026. Dans une même bougie la sortie à l'entrée passe avant la vente partielle, et le stop remonté ne "
        "joue qu'à la bougie suivante.",
        "",
        "Le risque de la vidéo est la distance au stop. Nos règles n'ont qu'un stop garanti à 2,5 %, hors de portée d'une séance : "
        "les paliers sont donc aussi mesurés avec un risque de 20 %, 33 % et 50 % de l'amplitude habituelle de la séance "
        "(moyenne des 14 précédentes). 20 % est l'échelle de la vidéo. Échelles fixées avant tout résultat.",
        "",
        "Lecture : « par an » additionne les gains par jour à taille fixe, sans levier. « Écart » : le t de la différence, jour "
        "par jour, avec la règle seule ; au-delà de 2 ou sous -2 elle ne s'explique plus bien par le hasard. Avec douze lignes "
        "de paliers, une sur vingt passe la barre par chance.",
        "",
    ]
    for epic in dict.fromkeys(r["epic"] for r in rows):
        group = [r for r in rows if r["epic"] == epic]
        lines += [f"## {epic} : {group[0]['regle']}", "",
                  "| Sortie | Risque moyen | Trades | Gagnants | Par an 2024-2025 | t | Par an 2026 | t | Pire jour | Écart 2024-2025 | Écart 2026 | Sortis à l'entrée | Deux tiers vendus |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in group:
            alone = r["variante"] == "la règle seule"
            lines.append(f"| {r['variante']} | {'' if alone else fr(r['risque_moyen'] * 100, 2, False) + ' %'} | {r['trades']} | {r['gagnants'] * 100:.0f} % | "
                         f"{fr(r['sel_year'] * 100)} % | {fr(r['sel_t'])} | {fr(r['ctl_year'] * 100)} % | {fr(r['ctl_t'])} | {fr(r['pire_jour'] * 100, 2)} % | "
                         f"{'' if alone else fr(r['ecart_t_sel'])} | {'' if alone else fr(r['ecart_t_ctl'])} | {r['a_l_entree'] * 100:.0f} % | {r['partiel'] * 100:.0f} % |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    text = to_markdown(study())
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

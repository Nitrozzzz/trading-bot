"""La méthode de la vidéo « Si tu as seulement 50 € pour trader, fais ça chaque matin » (Kasper Trading, TikTok,
19 octobre 2026), envoyée par Ben le 13 décembre 2026, mise en règle et mesurée.

    python -m fast.killzone             # version approchée en bougies de 30 minutes du dépôt (2024-2026)
    python -m fast.killzone --minute    # ajoute les cours à la minute du rejeu (fast/data/replay) : bougies de 5, 10 et 15 minutes

Écrit fast/RESULTATS-killzone.md et fast/data/killzone.csv. Aucune clé, aucun ordre.

Ce que la vidéo montre sur l'or en bougies de 10 minutes, traduit en règle :
  1. Les niveaux. Un creux est le plus bas des 3 heures de chaque côté, un sommet le plus haut. Ils comptent 3 jours
     de cotation (la fenêtre de son graphique). Les stops des autres dorment juste derrière.
  2. Les fenêtres. Il n'entre que de 4 h à 6 h, de 10 h à 12 h et de 16 h à 18 h, heure de Paris.
  3. L'entrée. Le cours passe sous un creux encore intact. La vidéo achète alors dans une zone tracée à l'œil juste
     dessous, ce qui ne se code pas à l'identique. Deux entrées la remplacent :
       « reprise »        achat à l'ouverture qui suit la première clôture repassée au-dessus du creux, stop un écart
                          sous le plus bas du passage (son achat rejoué du 21 septembre) ;
       « sous le creux »  ordre d'achat posé d'avance 0,15 % sous le creux, stop 0,30 % sous l'ordre (ses ordres
                          réels des 21 et 22 septembre : zone 5 à 7 $ sous le creux, stop 10 à 16 $ plus bas).
  4. L'objectif : un écart sous le plus haut sommet encore intact, à 2 fois le risque au moins (environ 4 chez lui).
  5. La sortie par paliers : à +1 fois le risque le stop remonte au prix d'entrée, à +2 fois les deux tiers sont
     vendus, le dernier tiers court jusqu'à l'objectif.
La vente est le miroir exact. Les réglages ont été fixés avant de lire un résultat, d'après la vidéo, et aucun n'a
été retouché ensuite.

Prix : les bougies sont au cours milieu. On achète au prix vendeur et on vend au prix acheteur, l'écart est donc
payé une fois par aller-retour. Dans une même bougie le stop de départ passe avant tout le reste (choix prudent), et
le stop remonté à l'entrée ne joue qu'à partir de la bougie suivante (choix qui ne l'est pas). Dans la bougie où un
ordre à cours limité est servi, seule la clôture vient sûrement après l'achat : elle seule compte pour les paliers.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from . import explore, fvg
from .files import publish
from .fvg import dates, fr

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "RESULTATS-killzone.md"
SUMMARY = ROOT / "data" / "killzone.csv"

PIVOT_MIN = 180           # un niveau : le plus bas (ou le plus haut) des 3 heures de chaque côté
LOOKBACK_MIN = 3 * 1440   # un niveau compte 3 jours de cotation
SWEEP_MIN = 120           # l'entrée suit de 2 heures au plus le passage sous le creux
HOLD_MIN = 1440           # la position est fermée au cours du moment après 24 heures
HOURS = (4, 5, 10, 11, 16, 17)   # heures de Paris où l'entrée est permise : 4-6 h, 10-12 h, 16-18 h
UNDER = 0.0015            # entrée « sous le creux » : ordre 0,15 % sous le creux
STOP_PCT = 0.003          # et stop 0,30 % sous l'ordre
BUFFER = 1.0              # stop un écart sous le plus bas, objectif un écart sous le sommet
MIN_RISK = 3.0            # distance entre l'entrée et le stop d'au moins trois écarts (comme l'explorateur)
MIN_REWARD = 2.0          # le sommet visé est à 2 fois le risque au moins
FIXED_REWARD = 4.0        # le ratio annoncé dans la vidéo
BREAKEVEN = 1.0           # à +1 fois le risque, le stop remonte au prix d'entrée
PARTIAL_AT = 2.0          # à +2 fois le risque,
PARTIAL = 2 / 3           # les deux tiers sont vendus
STEPS = [5, 10, 15]
VIDEO_RULES = ("reprise, fenêtres, sommet, paliers", "sous le creux, fenêtres, sommet, paliers")
VARIANTS = [   # nom, entrée, fenêtres exigées, objectif, sortie par paliers
    (VIDEO_RULES[0], "reprise", True, "sommet", True),
    (VIDEO_RULES[1], "sous", True, "sommet", True),
    ("reprise, fenêtres, 4 fois le risque, sans palier", "reprise", True, "fixe", False),     # ce que les paliers apportent
    ("sous le creux, fenêtres, 4 fois le risque, sans palier", "sous", True, "fixe", False),
    ("reprise, toute heure, sommet, paliers", "reprise", False, "sommet", True),              # ce que les fenêtres apportent
    ("sous le creux, toute heure, sommet, paliers", "sous", False, "sommet", True),
]
ISSUES = ["stop", "entrée", "partiel puis entrée", "objectif", "durée"]
VIDEO = {"marche": "GOLD", "fenetres": [("2026-09-21 13:30", "2026-09-21 15:00"), ("2026-09-22 07:00", "2026-09-22 09:30")],   # UTC
         "rejoue": {"entree": 4337.14, "stop": 4321.156, "objectif": 4399.37, "gain_en_risques": 1.54},
         "reel": {"entree": 4326.07, "stop": 4317.80}}


def setups(o, h, l, c, sp, last, step: int) -> list[dict]:
    """Les occasions d'achat des deux entrées, triées par bougie d'entrée (`fill`, celle dont l'heure doit tomber
    dans une fenêtre). `signal` est la bougie où l'achat se décide. Rien ne lit une bougie postérieure à l'entrée."""
    n = len(c)
    pivot, lookback, sweep = max(1, PIVOT_MIN // step), LOOKBACK_MIN // step, max(1, SWEEP_MIN // step)
    if n < 2 * pivot + 3:
        return []
    lows, highs = fvg._pivots(l, pivot), fvg._pivots(-h, pivot)
    low_hit, high_hit = fvg._pierced(l, lows, pivot, lookback), fvg._pierced(-h, highs, pivot, lookback)
    half = sp / 2

    def top(d: int) -> float:
        """Le plus haut sommet connu à la bougie d et encore intact, un écart en dessous (nan s'il n'y en a pas)."""
        a, b = np.searchsorted(highs, d - lookback), np.searchsorted(highs, d - pivot, side="right")
        levels = h[highs[a:b]][high_hit[a:b] > d]
        return float(levels.max() - BUFFER * sp[d]) if len(levels) else float("nan")

    out = {}     # deux creux percés par le même passage donnent la même reprise : gardée une fois
    for j, k in zip(lows[low_hit < n].tolist(), low_hit[low_hit < n].tolist()):     # chaque creux percé, à la bougie k
        level, end = l[j], min(k + sweep, n - 1)
        back = np.flatnonzero(c[k:end + 1] > level)
        if len(back) and k + back[0] < n - 1 and not last[k:k + back[0] + 1].any():
            i = k + int(back[0])
            entry, stop = float(o[i + 1] + half[i + 1]), float(l[k:i + 1].min() - BUFFER * sp[i])
            if entry - stop >= MIN_RISK * sp[i]:     # dernier écart connu avant l'achat
                out["reprise", i + 1, stop] = {"mode": "reprise", "signal": i, "fill": i + 1, "entree": entry, "stop": stop,
                                               "sommet": top(i), "at_open": True}
        entry = float(level - abs(level) * UNDER)
        stop = entry - abs(entry) * STOP_PCT
        hit = np.flatnonzero(l[k:end + 1] + half[k:end + 1] <= entry)
        if len(hit) and not last[k:k + hit[0]].any():
            f = k + int(hit[0])
            if entry - stop >= MIN_RISK * sp[f - 1]:
                out["sous", f, stop] = {"mode": "sous", "signal": f, "fill": f, "entree": entry, "stop": stop,
                                        "sommet": top(f - 1), "at_open": False}
    return sorted(out.values(), key=lambda s: s["fill"])


def play(o, h, l, c, sp, last, s: dict, target: float, manage: bool, hold: int) -> dict:
    """La position de la bougie d'entrée à sa sortie complète. `sortie` est le prix moyen des ventes."""
    n = len(c)
    half = sp / 2
    fill, entry, stop = s["fill"], s["entree"], s["stop"]
    at_open = s["at_open"] or o[fill] + half[fill] <= entry     # servi à l'ouverture : toute la bougie vient après l'achat
    paid = o[fill] + half[fill] if at_open else entry
    risk = entry - stop
    left, banked, reached = 1.0, 0.0, False     # part encore en position, ventes déjà faites, +1 risque déjà atteint
    for j in range(fill, min(fill + hold, n - 1) + 1):
        # Ordre à cours limité servi en cours de bougie : de cette bougie, seule la clôture vient sûrement après l'achat.
        after = j > fill or at_open
        bid_open, bid_high = (o[j] if after else -np.inf) - half[j], (h[j] if after else c[j]) - half[j]
        price = issue = None
        if l[j] - half[j] <= stop:
            price = min(stop, bid_open) if after else stop     # bougie ouverte sous le stop : sorti à l'ouverture
            issue = "stop" if not reached else "entrée" if left == 1.0 else "partiel puis entrée"
        else:
            if manage and left == 1.0 and bid_high >= entry + PARTIAL_AT * risk:
                banked, left = PARTIAL * max(entry + PARTIAL_AT * risk, bid_open), 1.0 - PARTIAL
            if bid_high >= target:
                price, issue = max(target, bid_open), "objectif"
            elif manage and bid_high >= entry + BREAKEVEN * risk:
                # shortcut: le stop remonté ne joue qu'à la bougie suivante, lire les minutes si ce cas pèse.
                reached, stop = True, max(stop, entry)
            if price is None and (last[j] or j == fill + hold or j == n - 1):
                price, issue = c[j] - half[j], "durée"
        if price is not None:
            return {"ouverture": fill, "fermeture": j, "entree": paid, "sortie": banked + left * price, "issue": issue, "ecart": sp[fill]}
    raise AssertionError("la boucle ferme toujours la position")


def trades_of(bars: pd.DataFrame, step: int, epic: str = "", kind: str = "", label: str = "") -> pd.DataFrame:
    """Tous les trades des variantes sur un marché, achats et ventes, une position à la fois par variante."""
    m = fvg.prepare(bars, step)
    o, h, l, c, sp, last, stamps = (m[k] for k in ("open", "high", "low", "close", "spread", "last", "stamps"))
    window = np.isin(stamps.tz_convert(explore.PARIS).hour, HOURS)
    sides = {"achat": (o, h, l, c), "vente": (-o, -l, -h, -c)}     # la vente : les mêmes cours, signe inversé
    # Plusieurs ordres servis dans la même bougie : le plus haut est touché le premier, c'est lui qui est pris.
    # shortcut: l'ordre du dessous est ignoré même si le premier a déjà été stoppé au-dessus de lui dans la bougie, lire les minutes si ce cas pèse.
    found = sorted(((side, s) for side, prices in sides.items() for s in setups(*prices, sp, last, step)),
                   key=lambda x: (x[1]["fill"], -x[1]["entree"]))
    rows = []
    for name, mode, need_window, goal, manage in VARIANTS:
        busy = -1
        for side, s in found:
            if s["fill"] <= busy or s["mode"] != mode or (need_window and not window[s["fill"]]):
                continue
            risk = s["entree"] - s["stop"]
            target = s["sommet"] if goal == "sommet" else s["entree"] + FIXED_REWARD * risk
            if not target >= s["entree"] + MIN_REWARD * risk:     # aussi faux quand il n'y a pas de sommet
                continue
            done = play(*sides[side], sp, last, s, target, manage, HOLD_MIN // step)
            busy = done["fermeture"]
            gain, base = done["sortie"] - done["entree"], abs(done["entree"])
            rows.append({"ouverture_utc": stamps[done["ouverture"]], "fermeture_utc": stamps[done["fermeture"]], "marche": epic,
                         "classe": kind, "bougie": label, "idee": name, "sens": side, "entree": base, "stop": abs(s["stop"]),
                         "objectif": abs(target), "sortie": abs(done["sortie"]), "issue": done["issue"],
                         "ecart_pct": done["ecart"] / base * 100, "resultat_pct": gain / base * 100,
                         "brut_pct": (gain + done["ecart"]) / base * 100, "r": gain / risk, "vise_r": (target - s["entree"]) / risk})
    return pd.DataFrame(rows)


def video_check(markets: dict[str, tuple[str, pd.DataFrame]], step: int) -> list[dict]:
    """Ce que la règle trouve sur l'or aux deux moments montrés dans la vidéo, sans condition d'heure."""
    if VIDEO["marche"] not in markets:
        return []
    bars = markets[VIDEO["marche"]][1]
    m = fvg.prepare(fvg.resample(bars, step) if step < 30 else bars, step)
    prices = [m[k] for k in ("open", "high", "low", "close", "spread", "last")]
    rows = []
    for s in setups(*prices, step):
        stamp = m["stamps"][s["fill"]]
        if s["sommet"] == s["sommet"] and any(pd.Timestamp(a, tz="UTC") <= stamp <= pd.Timestamp(b, tz="UTC") for a, b in VIDEO["fenetres"]):
            done = play(*prices, s, s["sommet"], True, HOLD_MIN // step)
            rows.append({"heure_utc": stamp, **s, "issue": done["issue"], "r": (done["sortie"] - done["entree"]) / (s["entree"] - s["stop"])})
    return rows


# --- Rapport ---

def endings(trades: pd.DataFrame, by: list[str]) -> list[str]:
    """Par groupe : ratio visé, ratio encaissé et part de chaque fin de trade."""
    lines = ["| " + " | ".join(fvg.TITLES[n] for n in by) + " | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | "
             "Deux tiers vendus puis entrée | Objectif | Durée |", "|" + "---|" * len(by) + "---:|---:|---:|---:|---:|---:|---:|---:|"]
    for key, group in trades.groupby(by, sort=False):
        lines.append(f"| {' | '.join(key)} | {len(group)} | {fr(group['vise_r'].mean(), 1, False)} | {fr(group['r'].mean(), 2)} | " +
                     " | ".join(f"{(group['issue'] == name).mean() * 100:.0f} %" for name in ISSUES) + " |")
    return lines + [""]


def _section(trades: pd.DataFrame, review: dict, periods: tuple[pd.Timestamp, str, str], first: list[str]) -> list[str]:
    board = lambda part, by: fvg.markdown_table(part, by, review, periods)
    lines = board(trades, first)
    several = trades["marche"].nunique() > 1  # un seul marché : les tableaux par classe et par marché répéteraient le premier
    if several:
        lines += ["Par classe d'actifs, les deux versions de la vidéo :", "", *board(trades[trades["idee"].isin(VIDEO_RULES)], first + ["classe"])]
    gold = trades[trades["marche"] == VIDEO["marche"]]
    if len(gold):
        if several:
            lines += ["L'or seul (le marché de la vidéo) :", "", *board(gold, first)]
        lines += ["Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. "
                  "Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :", "", *endings(gold, first)]
    if several or not len(gold):
        lines += ["Tous les marchés :", "", *endings(trades, first)]
    return lines


def to_markdown(half: pd.DataFrame, minute: pd.DataFrame, check: list[dict], check_step: int, review: dict, counts: dict) -> str:
    v = VIDEO
    lines = [
        "# La méthode de la vidéo Kasper Trading (or, 50 €), mise en règle et mesurée",
        "",
        "Vidéo TikTok du 19 octobre 2026 envoyée par Ben le 13 décembre 2026 : sur l'or en bougies de 10 minutes, l'auteur trace "
        "chaque matin les derniers creux et sommets, attend que le cours casse un creux pendant une de ses trois fenêtres horaires, "
        "achète dans une zone juste dessous, vise le plus haut sommet encore intact et sort par paliers. Ce fichier est écrit par "
        "`python -m fast.killzone`. Aucun ordre n'est passé.",
        "",
        "## La règle",
        "",
        f"1. Les niveaux. Un creux est le plus bas des {PIVOT_MIN // 60} heures de chaque côté, un sommet le plus haut. Un niveau compte "
        f"{LOOKBACK_MIN // 1440} jours de cotation.",
        "2. Les fenêtres : 4 h à 6 h, 10 h à 12 h, 16 h à 18 h, heure de Paris. C'est l'heure de l'achat qui compte.",
        "3. L'entrée, après le passage du cours sous un creux encore intact. La zone d'achat de la vidéo est tracée à l'œil : "
        "elle ne se code pas à l'identique. Deux entrées la remplacent. « Reprise » : achat à l'ouverture qui suit la première "
        "clôture repassée au-dessus du creux, stop un écart sous le plus bas du passage. « Sous le creux » : ordre d'achat posé "
        f"d'avance {fr(UNDER * 100, 2, False)} % sous le creux, stop {fr(STOP_PCT * 100, 2, False)} % sous l'ordre. L'entrée suit de "
        f"{SWEEP_MIN // 60} heures au plus la bougie du passage. Quand plusieurs ordres sont servis dans la même bougie, le plus haut, "
        "touché le premier, est celui qui est pris.",
        f"4. L'objectif : un écart sous le plus haut sommet encore intact, à {fr(MIN_REWARD, 0, False)} fois le risque au moins.",
        f"5. Les paliers : à +{fr(BREAKEVEN, 0, False)} fois le risque le stop remonte au prix d'entrée, à +{fr(PARTIAL_AT, 0, False)} fois "
        "les deux tiers sont vendus, le dernier tiers court jusqu'à l'objectif.",
        "",
        "La vente est le miroir. Six versions : les deux entrées de la vidéo, les mêmes avec un objectif fixe à "
        f"{fr(FIXED_REWARD, 0, False)} fois le risque et sans palier (pour voir ce que les paliers apportent), et les mêmes à toute heure "
        "(pour voir ce que les fenêtres apportent). Une position à la fois par marché et par version, fermée à la clôture de "
        f"la bougie ouverte {HOLD_MIN // 60} heures après l'entrée, ou avant une coupure de plus de deux heures (les ordres « sous le creux » "
        f"restent posés pendant la coupure). Le risque vaut au moins {fr(MIN_RISK, 0, False)} fois l'écart achat-vente. Réglages fixés avant "
        "tout résultat d'après la vidéo, jamais retouchés. Une relecture du 13 décembre 2026 a corrigé quatre points de calcul sans "
        "toucher aux réglages : l'ordre des exécutions dans une bougie, l'heure testée sur l'achat, la clôture de la bougie d'entrée, "
        "l'écart connu avant l'achat.",
        "",
        "Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Dans une même bougie le stop de départ passe "
        "avant tout le reste (choix prudent), mais le stop remonté à l'entrée ne joue qu'à la bougie suivante (choix qui ne l'est pas). "
        "Dans la bougie où un ordre « sous le creux » est servi, seule la clôture compte pour les paliers. Une bougie de 30 minutes de "
        "l'or est du même ordre que le risque : l'ordre des cours à l'intérieur, que ces données ne donnent pas, y décide d'une bonne "
        "part des trades. Pour l'or, les bougies de 5 minutes font foi. Les frais de nuit et la prime du stop garanti de Capital.com "
        "ne sont pas comptés.",
        "",
        f"Limites. Les réglages de l'entrée « sous le creux » ({fr(UNDER * 100, 2, False)} % et {fr(STOP_PCT * 100, 2, False)} %) viennent des deux "
        "ordres montrés dans la vidéo, qui sont dans la période mesurée : ces deux gains ne sont pas une preuve indépendante. L'entrée "
        "« reprise » prend souvent un stop plus serré que ceux de la vidéo (10 à 16 $). La zone tracée à l'œil et la vente « quand le "
        "gain me satisfait » ne se mesurent pas : le test juge la partie mécanique de la méthode.",
        "",
        f"Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À {fr(review['keep_t'], 0, False)} ou plus "
        "une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, "
        "une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.",
        "",
    ]
    if check:
        lines += ["## Contrôle : la règle retrouve-t-elle les trades de la vidéo ?", "",
                  f"Vidéo, lundi 21 septembre 2026 vers 16 h 10 à Paris, achat rejoué après coup : entrée {fr(v['rejoue']['entree'], 2, False)}, "
                  f"stop {fr(v['rejoue']['stop'], 2, False)}, objectif {fr(v['rejoue']['objectif'], 2, False)}, deux tiers vendus puis sortie à l'entrée, "
                  f"soit {fr(v['rejoue']['gain_en_risques'], 2)} fois le risque. Son ordre réel du même jour : entrée {fr(v['reel']['entree'], 2, False)}, "
                  f"stop {fr(v['reel']['stop'], 2, False)}. Deuxième exemple, mardi 22 vers 10 h : achat vers 4 299, stop 4 285,60. "
                  f"Ce que la règle voit sur l'or en bougies de {check_step} minutes à ces deux moments, sans condition d'heure :", "",
                  "| Heure de Paris | Entrée | Prix | Stop | Sommet visé | Issue | Gain en risques |", "|---|---|---:|---:|---:|---|---:|"]
        for r in check:
            lines.append(f"| {r['heure_utc'].tz_convert(explore.PARIS):%d/%m %H h %M} | {r['mode']} | {fr(r['entree'], 2, False)} | "
                         f"{fr(r['stop'], 2, False)} | {fr(r['sommet'], 2, False)} | {r['issue']} | {fr(r['r'], 2)} |")
        lines.append("")
    if len(half):
        lines += ["## Version approchée en bougies de 30 minutes, depuis 2024", "",
                  f"{counts.get('half', 0)} marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; "
                  f"séance du marché pour les indices et les actions), {dates(half)} : {len(half)} trades. "
                  "Périodes : 2024-2025 puis 2026. La vidéo travaille en 10 et 15 minutes : ces bougies de 30 minutes sont plus grossières.", "",
                  *_section(half, review, fvg.YEARS, ["idee"])]
    if len(minute):
        lines += ["## Bougies de 5, 10 et 15 minutes, cours à la minute du rejeu", "",
                  f"Marchés : {', '.join(sorted(minute['marche'].unique()))}. D{dates(minute)[1:]}, jour et nuit : "
                  f"{len(minute)} trades. Périodes : première et deuxième moitié.", "", *_section(minute, review, fvg.halves(minute), ["idee", "bougie"])]
    if not len(half) and not len(minute):
        lines += ["Aucun trade.", ""]
    return "\n".join(lines)


def main() -> int:
    half_markets, minute_data = fvg.load_markets(__doc__)
    review = explore.load_config()["review"]
    half, minute = fvg.study(half_markets, [30], trades_of), fvg.study(minute_data, STEPS, trades_of)
    check, check_step = (video_check(minute_data, 10), 10) if minute_data else (video_check(half_markets, 30), 30)
    text = to_markdown(half, minute, check, check_step, review, {"half": len(half_markets), "minute": len(minute_data)})
    publish(OUT, text, SUMMARY, fvg.summary({"30 min": half, "minute": minute}, ["idee", "bougie", "classe"], review))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

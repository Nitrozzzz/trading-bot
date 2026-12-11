"""Deux comparaisons après coup sur les trades du rejeu (idées 5 et 6 demandées par Ben le 10 décembre 2026).

Rien n'est imposé au bot : les mêmes entrées, rejouées avec d'autres sorties, puis avec une limite
par groupe de marchés liés. Les cours à la minute viennent du rejeu (fast/replay.py), qui appelle ce
module et écrit fast/RESULTATS-sorties.md.

Sorties comparées (idée 6). Chaque trade garde son entrée, au prix coté, écart payé. Sa sortie change :
  heure fixe            la sortie en place : après la durée de l'idée
  stop fixe             coupe si le cours part d'un mouvement habituel contre la position
  stop suiveur          coupe si le cours recule d'un mouvement habituel depuis son meilleur niveau
  objectif              encaisse dès que le cours a fait un mouvement habituel dans le bon sens
  moitié à l'objectif   la moitié encaissée à l'objectif, l'autre gardée jusqu'à l'heure
  objectif 2, stop 1    objectif à deux mouvements habituels, stop à un
  durée doublée         garde deux fois plus longtemps
Le « mouvement habituel » est celui du marché sur la durée de l'idée, mesuré sur les quatre heures
d'avant l'entrée. Les seuils sont regardés à chaque minute, au cours de clôture de la minute.

Limite par groupe (idée 5). Les marchés liés (indices américains, pétrole, crypto, etc.) portent souvent
le même pari. La limite refuse un trade quand le groupe a déjà K positions nettes dans le même sens.
"""

from __future__ import annotations

import math
from datetime import datetime, time as clock_time

import numpy as np
import pandas as pd

from . import explore

PARIS = explore.PARIS
LOOKBACK_MINUTES = 240      # le mouvement habituel se mesure sur les quatre heures d'avant l'entrée
MIN_BARS = 30               # en dessous, pas de mesure : le trade sort de la comparaison
VARIANTS = ["heure fixe", "stop fixe", "stop suiveur", "objectif", "moitié à l'objectif", "objectif 2, stop 1", "durée doublée"]
FOLLOW = {"elan-5", "elan-15", "elan-60", "cassure", "ecart-suivi", "meneurs"}

# Groupes de marchés liés. Le signe dit dans quel sens un achat pèse sur le pari commun du groupe :
# acheter EURUSD, c'est vendre du dollar.
GROUPS = {
    "indices américains": {"US100": 1, "US500": 1, "US30": 1, "RTY": 1},
    "indices européens": {"DE40": 1, "FR40": 1, "UK100": 1, "EU50": 1},
    "indices asiatiques": {"J225": 1, "HK50": 1},
    "dollar": {"EURUSD": -1, "GBPUSD": -1, "AUDUSD": -1, "NZDUSD": -1, "USDCAD": 1, "USDCHF": 1, "USDJPY": 1},
    "devises croisées": {"EURGBP": 1, "EURJPY": 1, "GBPJPY": 1},
    "métaux": {"GOLD": 1, "SILVER": 1, "PLATINUM": 1, "COPPER": 1},
    "pétrole": {"OIL_CRUDE": 1, "OIL_BRENT": 1},
    "crypto": {"BTCUSD": 1, "ETHUSD": 1, "SOLUSD": 1, "XRPUSD": 1, "COIN": 1, "MSTR": 1},
    "actions américaines": {"NVDA": 1, "TSLA": 1, "AAPL": 1, "MSFT": 1, "AMZN": 1, "META": 1, "GOOGL": 1, "AMD": 1, "PLTR": 1, "NFLX": 1},
}
GROUP_OF = {epic: (name, sign) for name, members in GROUPS.items() for epic, sign in members.items()}


def _minute(stamp) -> int:
    """Minute depuis 1970 (UTC), comme dans les tableaux de cours du rejeu."""
    stamp = pd.Timestamp(stamp)
    stamp = stamp.tz_localize("UTC") if stamp.tzinfo is None else stamp.tz_convert("UTC")
    return int(stamp.timestamp()) // 60


def usual_move(market: dict, start: int, hold: int) -> float | None:
    """Mouvement habituel du marché sur `hold` minutes, mesuré sur les quatre heures d'avant `start`."""
    stamps = market["minute"]
    low, high = int(np.searchsorted(stamps, start - LOOKBACK_MINUTES)), int(np.searchsorted(stamps, start, side="right"))
    if high - low < MIN_BARS:
        return None
    steps = np.diff(np.log(market["mid"][low:high]))
    spread = float(steps.std(ddof=1)) if len(steps) > 1 else 0.0
    return spread * math.sqrt(hold) if spread > 0 else None


def outcomes(trade: dict, market: dict, hold: int, day_end: int) -> dict | None:
    """Résultat net (en %) du trade pour chaque sortie, ou None s'il ne peut pas être comparé."""
    start, planned = _minute(trade["ouverture_utc"]), _minute(trade["fermeture_utc"])
    longest = max(planned, min(start + 2 * hold, day_end))
    sigma = usual_move(market, start, hold)
    if sigma is None or planned <= start:
        return None
    stamps = market["minute"]
    at = np.searchsorted(stamps, np.arange(start, longest + 1), side="right") - 1
    if at[0] < 0:
        return None
    mids, spreads = market["mid"][at], market["spread"][at]
    way = 1.0 if trade["sens"] == "achat" else -1.0
    entry = float(trade["entree"])
    move = way * (mids / mids[0] - 1)                      # mouvement dans le sens de la position, depuis l'entrée
    leave = mids - way * spreads / 2                       # prix de sortie : acheteur pour un achat, vendeur pour une vente
    net = (leave / entry - 1 if way > 0 else 1 - leave / entry) * 100
    n = planned - start

    def first(mask: np.ndarray) -> int:
        hits = np.flatnonzero(mask[1:n + 1])
        return int(hits[0]) + 1 if len(hits) else n

    best = np.maximum.accumulate(np.maximum(move, 0.0))
    target = first(move >= sigma)
    return {"heure fixe": float(net[n]),
            "stop fixe": float(net[first(move <= -sigma)]),
            "stop suiveur": float(net[first(move <= best - sigma)]),
            "objectif": float(net[target]),
            "moitié à l'objectif": float((net[target] + net[n]) / 2),
            "objectif 2, stop 1": float(net[first((move >= 2 * sigma) | (move <= -sigma))]),
            "durée doublée": float(net[-1])}


def compare_exits(trades: pd.DataFrame, markets: dict, cfg: dict) -> pd.DataFrame:
    """Un rang par trade comparable : idée, heure d'ouverture, et le résultat de chaque sortie."""
    holds = {idea["name"]: int(idea["hold"]) for idea in cfg["ideas"]}
    closes = clock_time.fromisoformat(cfg["end"])
    rows = []
    for trade in trades.to_dict("records"):
        market, hold = markets.get(trade["marche"]), holds.get(trade["idee"])
        if market is None or not hold:
            continue
        opened = pd.Timestamp(trade["ouverture_utc"])
        opened = opened.tz_localize("UTC") if opened.tzinfo is None else opened
        day_end = int(datetime.combine(opened.tz_convert(PARIS).date(), closes, PARIS).timestamp()) // 60
        result = outcomes(trade, market, hold, day_end)
        if result is not None:
            rows.append({"idee": trade["idee"], "classe": trade["classe"], "ouverture_utc": opened, **result})
    return pd.DataFrame(rows, columns=["idee", "classe", "ouverture_utc", *VARIANTS])


def _bucket_t(values: pd.Series, stamps: pd.Series, minutes: int) -> float:
    """t d'une série de résultats, les trades ouverts dans le même quart d'heure comptant pour un seul essai."""
    buckets = values.groupby(stamps.dt.floor(f"{minutes}min")).mean()
    spread = buckets.std(ddof=1) if len(buckets) > 1 else float("nan")
    return float(buckets.mean() / (spread / math.sqrt(len(buckets)))) if spread == spread and spread > 0 else float("nan")


def exits_table(compared: pd.DataFrame, bucket_minutes: int = 15) -> list[dict]:
    """Par idée puis toutes idées confondues : net moyen de chaque sortie, et t de son écart avec l'heure fixe."""
    rows = []
    groups = [(name, part) for name, part in compared.groupby("idee")] + [("toutes les idées", compared)]
    for name, part in groups:
        if part.empty:
            continue
        row = {"idee": name, "trades": int(len(part)), "net": {}, "ecart_t": {}}
        for variant in VARIANTS:
            row["net"][variant] = float(part[variant].mean())
            row["ecart_t"][variant] = (_bucket_t(part[variant] - part["heure fixe"], part["ouverture_utc"], bucket_minutes)
                                       if variant != "heure fixe" else float("nan"))
        row["t"] = {variant: _bucket_t(part[variant], part["ouverture_utc"], bucket_minutes) for variant in VARIANTS}
        rows.append(row)
    return rows


def group_caps(trades: pd.DataFrame, caps=(None, 3, 2, 1)) -> list[dict]:
    """Le même carnet de trades avec une limite de positions nettes par groupe de marchés liés.
    Les idées de suivi et les idées de retour sont deux carnets : chaque signal ouvre l'une et son contraire."""
    rows = []
    frame = trades.assign(ouvre=pd.to_datetime(trades["ouverture_utc"], utc=True), ferme=pd.to_datetime(trades["fermeture_utc"], utc=True))
    frame = frame.sort_values("ouvre", kind="stable")
    for label, part in (("idées de suivi", frame[frame["idee"].isin(FOLLOW)]), ("idées de retour", frame[~frame["idee"].isin(FOLLOW)])):
        if part.empty:
            continue
        for cap in caps:
            live: list[tuple] = []          # (fermeture, groupe, sens signé)
            kept = []
            for trade in part.itertuples():
                live = [item for item in live if item[0] > trade.ouvre]
                group, sign = GROUP_OF.get(trade.marche, (trade.marche, 1))
                signed = sign * (1 if trade.sens == "achat" else -1)
                held = sum(item[2] for item in live if item[1] == group)
                if cap is not None and abs(held + signed) > cap:
                    continue
                live.append((trade.ferme, group, signed))
                kept.append((trade.ouvre, trade.resultat_pct))
            results = pd.Series([r for _, r in kept], index=pd.DatetimeIndex([o for o, _ in kept])) if kept else pd.Series(dtype=float)
            daily = results.groupby(results.index.tz_convert(PARIS).date).sum() if len(results) else results
            spread = daily.std(ddof=1) if len(daily) > 1 else float("nan")
            rows.append({"carnet": label, "limite": cap, "trades": int(len(results)), "net_pct": float(results.mean()) if len(results) else float("nan"),
                         "jour_moyen": float(daily.mean()) if len(daily) else float("nan"), "jour_ecart": float(spread),
                         "pire_jour": float(daily.min()) if len(daily) else float("nan"),
                         "t": float(daily.mean() / (spread / math.sqrt(len(daily)))) if spread == spread and spread > 0 else float("nan")})
    return rows


def to_markdown(trades: pd.DataFrame, compared: pd.DataFrame, table: list[dict], caps: list[dict]) -> str:
    fr = explore._fr
    lines = ["# Sorties comparées et limite par groupe, sur les trades du rejeu", ""]
    if trades.empty or compared.empty:
        return "\n".join(lines + ["Aucun trade à comparer.", ""])
    first, last = pd.to_datetime(trades["ouverture_utc"], utc=True).min(), pd.to_datetime(trades["ouverture_utc"], utc=True).max()
    lines += [f"Rejeu du {first.tz_convert(PARIS):%d/%m/%Y} au {last.tz_convert(PARIS):%d/%m/%Y} : {len(trades)} trades, dont {len(compared)} "
              f"comparables (il faut quatre heures de cours avant l'entrée). Chaque trade est noté au prix coté, écart payé. "
              f"Ce sont des comparaisons après coup : rien n'est imposé au bot.", "",
              "## Sorties comparées sur les mêmes entrées", "",
              "Le « mouvement habituel » est celui du marché sur la durée de l'idée, mesuré sur les quatre heures d'avant l'entrée. "
              "Stop fixe : coupe à un mouvement habituel contre la position. Stop suiveur : coupe à un mouvement habituel sous le meilleur "
              "niveau atteint. Objectif : encaisse à un mouvement habituel de gain. Les seuils sont regardés à chaque clôture de minute.", "",
              "Net moyen par trade :", "",
              "| Idée | Trades | " + " | ".join(v.capitalize() for v in VARIANTS) + " |", "|---|---:|" + "---:|" * len(VARIANTS)]
    lines += [f"| {r['idee']} | {r['trades']} | " + " | ".join(f"{fr(r['net'][v])} %" for v in VARIANTS) + " |" for r in table]
    others = [v for v in VARIANTS if v != "heure fixe"]
    lines += ["", "Écart avec la sortie à heure fixe, en t (les trades du même quart d'heure comptent pour un essai). Au-delà de 2 ou en "
              "dessous de -2, l'écart ne s'explique plus bien par le hasard ; avec autant de cases, quelques-unes le passent quand même par chance :", "",
              "| Idée | " + " | ".join(v.capitalize() for v in others) + " |", "|---|" + "---:|" * len(others)]
    lines += [f"| {r['idee']} | " + " | ".join(fr(r["ecart_t"][v], 1) for v in others) + " |" for r in table]
    whole = next((r for r in table if r["idee"] == "toutes les idées"), None)
    if whole:
        best = max(VARIANTS, key=lambda v: whole["net"][v])
        winning = [v for v in VARIANTS if whole["net"][v] > 0]
        lines += ["", f"Toutes idées confondues, la meilleure sortie est « {best} » ({fr(whole['net'][best])} % par trade, contre "
                  f"{fr(whole['net']['heure fixe'])} % à heure fixe). "
                  + ("Sorties au net positif : " + ", ".join(winning) + "." if winning else "Aucune sortie ne rend le net positif : l'écart payé reste plus gros que ce que la sortie fait gagner.")]
    lines += ["", "## Limite par groupe de marchés liés", "",
              "Un trade est refusé quand son groupe (indices américains, indices européens, dollar, métaux, pétrole, crypto, actions "
              "américaines, etc.) a déjà ce nombre de positions nettes dans le même sens. Chaque signal ouvre une idée de suivi et son "
              "contraire : les deux carnets sont donc mesurés à part. Les gains par jour additionnent les trades à taille égale.", "",
              "| Carnet | Limite par groupe | Trades | Net moyen par trade | Gain moyen par jour | Écart type par jour | Pire jour | t |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
    lines += [f"| {r['carnet']} | {'aucune' if r['limite'] is None else r['limite']} | {r['trades']} | {fr(r['net_pct'])} % | {fr(r['jour_moyen'], 2)} % | "
              f"{fr(r['jour_ecart'], 2, False)} % | {fr(r['pire_jour'], 2)} % | {fr(r['t'], 1)} |" for r in caps]
    for label in dict.fromkeys(r["carnet"] for r in caps):
        free = next((r for r in caps if r["carnet"] == label and r["limite"] is None), None)
        tight = next((r for r in caps if r["carnet"] == label and r["limite"] == 1), None)
        if free and tight and free["trades"]:
            lines += ["", f"{label.capitalize()} : avec une position nette par groupe, {tight['trades']} trades au lieu de {free['trades']}, "
                      f"net moyen {fr(tight['net_pct'])} % contre {fr(free['net_pct'])} %, pire jour {fr(tight['pire_jour'], 2)} % contre "
                      f"{fr(free['pire_jour'], 2)} %."]
    return "\n".join(lines + [""])


def report(trades: pd.DataFrame, markets: dict, cfg: dict) -> str:
    compared = compare_exits(trades, markets, cfg)
    return to_markdown(trades, compared, exits_table(compared, cfg["review"]["bucket_minutes"]), group_caps(trades))

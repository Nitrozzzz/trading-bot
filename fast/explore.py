"""Bot explorateur : plusieurs idées à la fois, sur tous les marchés, en démo.

Usage : python -m fast.explore --mode check|session|review [--until HH:MM]

  check    lecture seule : combien de marchés, par classe d'actifs, à quel écart
  session  lit tous les marchés chaque minute et note les trades de chaque idée
  review   classe les idées d'après les trades notés

Chaque minute, le bot lit la cotation de tous les marchés de Capital.com en
une seule requête. Pour chaque marché il tient à jour le mouvement habituel
sur 5, 15 et 60 minutes, le plus haut et le plus bas du jour, et l'état ouvert
ou fermé. Une idée (fast/explore.yaml) se déclenche quand ce qu'elle guette
arrive : un mouvement inhabituel, un record du jour franchi, une réouverture
loin de la clôture de la veille. Chaque idée existe dans les deux sens, suivre
ou prendre à contre-pied, parce qu'on ne sait pas d'avance lequel gagne.

Un trade est noté au prix coté à la minute où l'idée se déclenche : achat au
prix vendeur, vente au prix acheteur. L'écart est donc payé, comme sur le
compte. Il sort après la durée prévue par l'idée, au prix coté à ce moment.
La revue compte ensuite, par idée et par classe d'actifs, ce que ces trades
ont donné, et dit quelles idées couper et lesquelles méritent d'être confirmées.

Ce n'est pas une règle prouvée, c'est un banc d'essai. Le bot n'apprend pas
tout seul : il mesure, la revue classe, et les idées sont corrigées d'après
ce classement.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import time
from collections import deque
from datetime import datetime, time as clock_time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from .capital import CapitalClient, CapitalError

PARIS = ZoneInfo("Europe/Paris")
UTC = ZoneInfo("UTC")
ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "explore.yaml"
STATE_DIR = ROOT / "state" / "explore"
REPORT = ROOT / "RESULTATS-exploration.md"
EARLY_MINUTES = 90     # un passage lancé plus tôt que cela avant l'heure de début s'arrête
GRACE_MINUTES = 15     # marché fermé à l'heure de sortie : on attend ce délai, puis on sort au dernier cours vu
NEAR_SECONDS = 45      # une mesure passée sert si elle est à moins de 45 secondes de l'heure voulue
TRADE_FIELDS = ["ouverture_utc", "fermeture_utc", "marche", "classe", "idee", "sens", "force", "mouvement_pct",
                "ecart_pct", "entree", "sortie", "brut_pct", "resultat_pct", "reel", "note"]
CLASS_NAMES = {"INDICES": "Indices", "CURRENCIES": "Devises", "COMMODITIES": "Matières premières",
               "CRYPTOCURRENCIES": "Crypto", "SHARES": "Actions"}


def load_config(path: Path = CONFIG) -> dict:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    names = [idea["name"] for idea in cfg["ideas"]]
    if len(set(names)) != len(names):
        raise ValueError("Deux idées portent le même nom")
    for idea in cfg["ideas"]:
        if idea["kind"] not in ("move", "breakout", "gap") or idea["side"] not in ("follow", "fade"):
            raise ValueError(f"Idée mal décrite : {idea['name']}")
    return cfg


def _number(row: dict, key: str) -> float | None:
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return None


def quote(row: dict) -> dict | None:
    """Cotation utilisable d'une ligne de marché, ou None si elle est incomplète."""
    bid, offer = _number(row, "bid"), _number(row, "offer")
    if not row.get("epic") or bid is None or offer is None or not 0 < bid <= offer:
        return None
    mid = (bid + offer) / 2
    return {"epic": row["epic"], "kind": row.get("instrumentType") or "", "bid": bid, "offer": offer, "mid": mid,
            "spread": (offer - bid) / mid, "open": row.get("marketStatus") == "TRADEABLE",
            "change": _number(row, "percentageChange") or 0.0, "high": _number(row, "high"), "low": _number(row, "low")}


class Tape:
    """Mémoire des cours. Pour chaque marché : les mesures récentes, le mouvement
    habituel par fenêtre, les records du jour et l'état ouvert ou fermé."""

    def __init__(self, windows, warmup: int = 30, memory: int = 200):
        self.windows = sorted(set(windows))
        self.warmup, self.memory = warmup, memory
        self.keep = timedelta(minutes=max(self.windows, default=5) + 3)
        self.series: dict[str, deque] = {}
        self.usual: dict[str, dict[int, list[float]]] = {}   # marché -> fenêtre -> [mesures, variance]
        self.extremes: dict[str, dict] = {}
        self.was_open: dict[str, bool] = {}
        self.last: dict[str, dict] = {}                      # dernière cotation vue marché ouvert

    @staticmethod
    def _past(series, now: datetime, minutes: int) -> float | None:
        target = now - timedelta(minutes=minutes)
        best = None
        for stamp, mid in series:
            gap = (stamp - target).total_seconds()
            if gap > NEAR_SECONDS:
                break
            if gap >= -NEAR_SECONDS and (best is None or abs(gap) < best[0]):
                best = (abs(gap), mid)
        return best[1] if best else None

    def _extreme(self, q: dict, now: datetime):
        """Record du jour franchi : (sens, âge du record en minutes, dépassement). Sinon None."""
        mid, ext = q["mid"], self.extremes.get(q["epic"])
        if ext is None:
            self.extremes[q["epic"]] = {"hi": max(mid, q["high"] or mid), "lo": min(mid, q["low"] or mid), "hi_at": now, "lo_at": now}
            return None
        if mid > ext["hi"]:
            broke = (1, (now - ext["hi_at"]).total_seconds() / 60, mid / ext["hi"] - 1)
            ext["hi"], ext["hi_at"] = mid, now
            return broke
        if mid < ext["lo"]:
            broke = (-1, (now - ext["lo_at"]).total_seconds() / 60, 1 - mid / ext["lo"])
            ext["lo"], ext["lo_at"] = mid, now
            return broke
        return None

    def add(self, q: dict, now: datetime) -> dict:
        """Ajoute une mesure et rend ce qu'elle montre : mouvements par fenêtre
        (rendement, nombre de fois le mouvement habituel), record franchi, réouverture.
        Un mouvement est jugé avec l'habituel d'avant cette mesure."""
        epic = q["epic"]
        known, was_open = epic in self.was_open, self.was_open.get(epic, False)
        self.was_open[epic] = q["open"]
        seen = {"moves": {}, "broke": None, "reopened": False}
        if not q["open"]:
            self.series.pop(epic, None)      # un mouvement ne se mesure pas à travers une fermeture
            self.extremes.pop(epic, None)
            return seen
        seen["reopened"] = known and not was_open
        self.last[epic] = q
        series = self.series.setdefault(epic, deque())
        usual = self.usual.setdefault(epic, {})
        for window in self.windows:
            past = self._past(series, now, window)
            if past is None:
                continue
            ret = q["mid"] / past - 1
            count, var = usual.get(window, (0, 0.0))
            judged = count >= self.warmup and var > 0
            seen["moves"][window] = (ret, ret / math.sqrt(var) if judged else None)
            square = min(ret * ret, 25 * var) if judged else ret * ret   # un saut ne devient pas l'habitude d'un coup
            usual[window] = [count + 1, var + max(1 / self.memory, 1 / (count + 1)) * (square - var)]
        series.append((now, q["mid"]))
        while now - series[0][0] > self.keep:
            series.popleft()
        seen["broke"] = self._extreme(q, now)
        return seen

    def save(self, state_dir: Path) -> None:
        """Garde le mouvement habituel de chaque marché, pour que le passage suivant ne reparte pas de zéro."""
        state_dir.mkdir(parents=True, exist_ok=True)
        with (state_dir / "usuel.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["marche", *[f"{kind}{w}" for w in self.windows for kind in ("n", "pct")]])
            for epic in sorted(self.usual):
                cells = [self.usual[epic].get(w, (0, 0.0)) for w in self.windows]
                if max(count for count, _ in cells) < self.warmup:
                    continue
                writer.writerow([epic, *[value for count, var in cells
                                         for value in (min(int(count), self.memory), f"{math.sqrt(var) * 100:.4g}")]])

    def load(self, state_dir: Path) -> None:
        path = state_dir / "usuel.csv"
        if not path.exists():
            return
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                try:
                    self.usual[row["marche"]] = {w: [int(row[f"n{w}"]), (float(row[f"pct{w}"]) / 100) ** 2]
                                                 for w in self.windows if row.get(f"n{w}") not in (None, "", "0")}
                except (KeyError, ValueError):
                    continue


def triggers(ideas: list[dict], q: dict, seen: dict, min_move_spreads: float) -> list[dict]:
    """Les idées que cette mesure déclenche sur ce marché."""
    found = []
    floor = min_move_spreads * q["spread"]   # un mouvement plus petit ne paie pas l'écart

    def signal(idea, direction, strength, move):
        way = 1 if idea["side"] == "follow" else -1
        found.append({"idea": idea["name"], "epic": q["epic"], "kind": q["kind"], "direction": way * (1 if direction > 0 else -1),
                      "strength": float(strength), "move": float(move), "hold": idea["hold"]})

    for idea in ideas:
        if idea["kind"] == "move":
            ret, times = seen["moves"].get(idea["window"], (0.0, None))
            if times is not None and abs(times) >= idea["z"] and abs(ret) >= floor:
                signal(idea, ret, abs(times), ret)
        elif idea["kind"] == "breakout" and seen["broke"]:
            direction, age, size = seen["broke"]
            if age >= idea["quiet"] and size >= q["spread"]:
                signal(idea, direction, size / q["spread"] if q["spread"] else size, direction * size)
        elif idea["kind"] == "gap" and seen["reopened"]:
            change = q["change"] / 100
            if abs(q["change"]) >= idea["min_pct"] and abs(change) >= floor:
                signal(idea, change, abs(q["change"]), change)
    return found


def _utc(moment: datetime) -> str:
    return f"{moment.astimezone(UTC):%Y-%m-%d %H:%M:%S}"


def open_trade(sig: dict, q: dict, now: datetime) -> dict:
    """Trade noté au prix coté : un achat paie le prix vendeur, une vente reçoit le prix acheteur."""
    return {"idee": sig["idea"], "marche": q["epic"], "classe": q["kind"], "direction": sig["direction"],
            "ouverture": now.isoformat(), "sortie_prevue": (now + timedelta(minutes=sig["hold"])).isoformat(),
            "entree": q["offer"] if sig["direction"] > 0 else q["bid"], "milieu": q["mid"],
            "force": round(sig["strength"], 2), "mouvement_pct": round(sig["move"] * 100, 4),
            "ecart_pct": round(q["spread"] * 100, 4), "reel": False}


def close_trade(trade: dict, q: dict, now: datetime, state_dir: Path, note: str = "") -> dict:
    """Ferme un trade au prix coté et l'écrit dans le journal du jour de son ouverture."""
    way = trade["direction"]
    leave = q["bid"] if way > 0 else q["offer"]
    net = leave / trade["entree"] - 1 if way > 0 else 1 - leave / trade["entree"]
    opened = datetime.fromisoformat(trade["ouverture"])
    row = {"ouverture_utc": _utc(opened), "fermeture_utc": _utc(now), "marche": trade["marche"], "classe": trade["classe"],
           "idee": trade["idee"], "sens": "achat" if way > 0 else "vente", "force": trade["force"],
           "mouvement_pct": trade["mouvement_pct"], "ecart_pct": trade["ecart_pct"], "entree": trade["entree"], "sortie": leave,
           "brut_pct": round(way * (q["mid"] / trade["milieu"] - 1) * 100, 4), "resultat_pct": round(net * 100, 4),
           "reel": int(bool(trade.get("reel"))), "note": note}
    state_dir.mkdir(parents=True, exist_ok=True)
    path = state_dir / f"trades-{opened.astimezone(UTC):%Y-%m-%d}.csv"
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=TRADE_FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
    return row


def load_book(state_dir: Path) -> dict:
    path = state_dir / "ouverts.json"
    if not path.exists():
        return {}
    return {(t["idee"], t["marche"]): t for t in json.loads(path.read_text(encoding="utf-8"))}


def save_book(state_dir: Path, book: dict) -> None:
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "ouverts.json").write_text(json.dumps(list(book.values()), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def cycle(cfg: dict, tape: Tape, book: dict, rows: list[dict], now: datetime, state_dir: Path, final: bool = False) -> dict:
    """Une lecture de tous les marchés : sorties dues, puis entrées des idées déclenchées."""
    classes = set(cfg["classes"])
    quotes, candidates = {}, []
    for row in rows:
        if row.get("instrumentType") not in classes:
            continue
        q = quote(row)
        if q is None:
            continue
        quotes[q["epic"]] = q
        seen = tape.add(q, now)
        if q["open"] and q["spread"] * 100 <= cfg["max_spread_pct"]:
            candidates += triggers(cfg["ideas"], q, seen, cfg["min_move_spreads"])
    counts = {"marches": len(quotes), "ouverts": sum(q["open"] for q in quotes.values()), "sorties": 0, "entrees": 0}
    for key, trade in list(book.items()):
        due = datetime.fromisoformat(trade["sortie_prevue"])
        if now < due and not final:
            continue
        q, note = quotes.get(trade["marche"]), "fin de séance" if now < due else ""
        if q is None or not q["open"]:
            if not final and now < due + timedelta(minutes=GRACE_MINUTES):
                continue
            q, note = tape.last.get(trade["marche"]), "marché fermé : dernier cours vu"
            if q is None:   # jamais vu ouvert dans ce passage : le trade sort à son prix d'entrée, écart payé
                half = trade["milieu"] * trade["ecart_pct"] / 200
                q, note = {"bid": trade["milieu"] - half, "offer": trade["milieu"] + half, "mid": trade["milieu"]}, "marché fermé : sans cours"
        row = close_trade(trade, q, now, state_dir, note)
        del book[key]
        counts["sorties"] += 1
        print(f"{now:%H:%M} sortie {row['idee']} {row['marche']} {row['sens']} : {row['resultat_pct']:+.3f} % {note}".rstrip())
    if not final:
        taken: dict[tuple, int] = {}
        for sig in sorted(candidates, key=lambda s: -s["strength"]):
            group = (sig["idea"], sig["kind"])
            if (sig["idea"], sig["epic"]) in book or taken.get(group, 0) >= cfg["per_cycle"]:
                continue
            taken[group] = taken.get(group, 0) + 1
            trade = open_trade(sig, quotes[sig["epic"]], now)
            book[(sig["idea"], sig["epic"])] = trade
            counts["entrees"] += 1
            print(f"{now:%H:%M} entrée {sig['idea']} {sig['epic']} {'achat' if sig['direction'] > 0 else 'vente'} à {trade['entree']}"
                  f" | mouvement {trade['mouvement_pct']:+.3f} % | force {trade['force']} | écart {trade['ecart_pct']} %")
    return counts


def run_session(client, cfg: dict, state_dir: Path = STATE_DIR, until: clock_time | None = None,
                clock=lambda: datetime.now(PARIS), sleep=time.sleep) -> None:
    now = clock()
    if now.weekday() >= 5:
        print("Week-end : pas de séance")
        return
    starts = datetime.combine(now.date(), clock_time.fromisoformat(cfg["start"]), PARIS)
    ends = datetime.combine(now.date(), clock_time.fromisoformat(cfg["end"]), PARIS)
    stop = ends if until is None else min(ends, datetime.combine(now.date(), until, PARIS))
    if now < starts - timedelta(minutes=EARLY_MINUTES):
        print(f"Lancé trop tôt ({now:%H:%M}, début à {starts:%H:%M}) : rien à faire")
        return
    if now >= stop:
        print(f"Lancé après {stop:%H:%M} : rien à faire")
        return
    if now < starts:
        sleep((starts - now).total_seconds())
    tape = Tape([idea["window"] for idea in cfg["ideas"] if idea["kind"] == "move"], cfg["warmup"], cfg["memory"])
    tape.load(state_dir)
    book = load_book(state_dir)
    print(f"Départ : {len(book)} trades ouverts repris, mouvement habituel connu pour {len(tape.usual)} marchés")
    beat, totals = clock(), {"sorties": 0, "entrees": 0}
    while (now := clock()) < stop:
        try:
            counts = cycle(cfg, tape, book, client.all_markets(), now, state_dir)
            totals = {k: totals[k] + counts[k] for k in totals}
            if now >= beat:
                print(f"{now:%H:%M} | {counts['marches']} marchés lus, {counts['ouverts']} ouverts | trades en cours : {len(book)}"
                      f" | depuis le départ : {totals['entrees']} entrées, {totals['sorties']} sorties")
                beat = now + timedelta(minutes=15)
        except Exception as exc:   # une lecture ratée ne doit pas arrêter la séance
            print(f"{clock():%H:%M:%S} erreur : {type(exc).__name__} {exc}")
        save_book(state_dir, book)
        sleep(max(1.0, cfg["cycle_seconds"] - (clock() - now).total_seconds()))
    if stop >= ends:   # fin de journée : tout sort, au cours du moment ou au dernier cours vu
        try:
            rows = client.all_markets()
        except Exception as exc:
            print(f"dernière lecture ratée : {type(exc).__name__} {exc}")
            rows = []
        cycle(cfg, tape, book, rows, clock(), state_dir, final=True)
    save_book(state_dir, book)
    tape.save(state_dir)
    print(f"Arrêt à {clock():%H:%M} : {totals['entrees']} entrées, {totals['sorties']} sorties, {len(book)} trades laissés au passage suivant")


# --- Revue -------------------------------------------------------------------

def load_trades(state_dir: Path = STATE_DIR) -> pd.DataFrame:
    frames = [pd.read_csv(path) for path in sorted(state_dir.glob("trades-*.csv"))]
    if not frames:
        return pd.DataFrame(columns=TRADE_FIELDS)
    trades = pd.concat(frames, ignore_index=True)
    trades["ouverture_utc"] = pd.to_datetime(trades["ouverture_utc"], utc=True)
    return trades


def measure(trades: pd.DataFrame, review: dict) -> dict:
    """Bilan d'un groupe de trades. Des trades ouverts dans le même quart d'heure
    se ressemblent (un même mouvement de marché en déclenche des dizaines) : ils
    comptent pour un seul essai dans le t."""
    buckets = trades.groupby(trades["ouverture_utc"].dt.floor(f"{review['bucket_minutes']}min"))["resultat_pct"].mean()
    spread = buckets.std(ddof=1) if len(buckets) > 1 else float("nan")
    t = buckets.mean() / (spread / math.sqrt(len(buckets))) if spread and spread == spread and spread > 0 else float("nan")
    if len(buckets) < review["min_groups"] or t != t:
        verdict = "trop tôt"
    elif t <= review["cut_t"]:
        verdict = "à couper"
    elif t >= review["keep_t"]:
        verdict = "à confirmer"
    else:
        verdict = "rien de net"
    return {"trades": int(len(trades)), "groupes": int(len(buckets)), "net_pct": float(trades["resultat_pct"].mean()),
            "brut_pct": float(trades["brut_pct"].mean()), "ecart_pct": float(trades["ecart_pct"].mean()),
            "gagnants": float((trades["resultat_pct"] > 0).mean()), "t": float(t), "verdict": verdict}


def review(trades: pd.DataFrame, cfg: dict) -> dict:
    rules = cfg["review"]
    by_idea = [{"idee": idea, **measure(group, rules)} for idea, group in trades.groupby("idee")]
    by_cell = [{"idee": idea, "classe": kind, **measure(group, rules)} for (idea, kind), group in trades.groupby(["idee", "classe"])]
    days = trades.assign(jour=trades["ouverture_utc"].dt.strftime("%Y-%m-%d")) if len(trades) else trades.assign(jour=[])
    by_day = [{"jour": day, "trades": int(len(group)), "net_pct": float(group["resultat_pct"].mean()),
               "gagnants": float((group["resultat_pct"] > 0).mean())} for day, group in days.groupby("jour")]
    order = lambda r: (-(r["t"] if r["t"] == r["t"] else -99), r["idee"])
    return {"ideas": sorted(by_idea, key=order), "cells": sorted(by_cell, key=order), "days": by_day}


def _fr(value: float, digits: int = 3, sign: bool = True) -> str:
    if value != value:
        return "n. d."
    return f"{value:+.{digits}f}".replace(".", ",") if sign else f"{value:.{digits}f}".replace(".", ",")


def to_markdown(result: dict, trades: pd.DataFrame, cfg: dict) -> str:
    rules = cfg["review"]
    lines = ["# Exploration : ce que donnent les idées", ""]
    if not len(trades):
        return "\n".join(lines + ["Aucun trade noté pour l'instant.", ""])
    first, last = trades["ouverture_utc"].min(), trades["ouverture_utc"].max()
    lines += [
        f"Du {first.tz_convert(PARIS):%d/%m/%Y %H:%M} au {last.tz_convert(PARIS):%d/%m/%Y %H:%M} (heure de Paris) : "
        f"{len(trades)} trades sur {trades['marche'].nunique()} marchés, {int(trades['reel'].sum())} passés en ordres réels sur le compte démo.",
        "",
        "Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix "
        "acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.",
        "",
        f"Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant "
        f"{rules['min_groups']} essais. « À couper » : t de {_fr(rules['cut_t'], 1, False)} ou moins. « À confirmer » : t de "
        f"{_fr(rules['keep_t'], 1, False)} ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.",
        "",
        "## Par idée", "",
        "| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    row = lambda r, head: (f"| {head} | {r['trades']} | {r['groupes']} | {_fr(r['net_pct'])} % | {_fr(r['brut_pct'])} % | "
                           f"{_fr(r['ecart_pct'], 3, False)} % | {r['gagnants'] * 100:.0f} % | {_fr(r['t'], 1)} | {r['verdict']} |")
    lines += [row(r, r["idee"]) for r in result["ideas"]]
    lines += ["", "## Par idée et classe d'actifs", "",
              "| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    lines += [row(r, f"{r['idee']}, {CLASS_NAMES.get(r['classe'], r['classe']).lower()}") for r in result["cells"]]
    lines += ["", "## Par jour", "", "| Jour | Trades | Net moyen | Gagnants |", "|---|---:|---:|---:|"]
    lines += [f"| {d['jour']} | {d['trades']} | {_fr(d['net_pct'])} % | {d['gagnants'] * 100:.0f} % |" for d in result["days"]]
    return "\n".join(lines) + "\n"


def write_review(cfg: dict, state_dir: Path = STATE_DIR, report: Path = REPORT) -> dict:
    trades = load_trades(state_dir)
    result = review(trades, cfg)
    report.write_text(to_markdown(result, trades, cfg), encoding="utf-8")
    scores = {f"{r['idee']}|{r['classe']}": {k: (None if isinstance(v, float) and v != v else v) for k, v in r.items() if k not in ("idee", "classe")}
              for r in result["cells"]}
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "scores.json").write_text(json.dumps(scores, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return result


# --- Lecture seule -----------------------------------------------------------

def check(client, cfg: dict, state_dir: Path) -> None:
    started = time.monotonic()
    rows = client.all_markets()
    print(f"Tous les marchés : {len(rows)} lignes lues en {time.monotonic() - started:.1f} s")
    if rows:
        print("Champs d'une ligne :", sorted(rows[0]))
    table: dict[str, dict] = {}
    for row in rows:
        cell = table.setdefault(row.get("instrumentType") or "?", {"marchés": 0, "cotés": 0, "ouverts": 0, "écarts": []})
        cell["marchés"] += 1
        q = quote(row)
        if q is None:
            continue
        cell["cotés"] += 1
        if q["open"]:
            cell["ouverts"] += 1
            cell["écarts"].append(q["spread"] * 100)
    for kind, cell in sorted(table.items()):
        spreads = sorted(cell.pop("écarts"))
        cheap = sum(s <= cfg["max_spread_pct"] for s in spreads)
        median = f"{spreads[len(spreads) // 2]:.3f} %" if spreads else "n. d."
        print(f"  {kind} : {cell} | écart médian {median} | {cheap} sous {cfg['max_spread_pct']} %", "| suivie" if kind in cfg["classes"] else "| ignorée")
    states: dict[str, int] = {}
    for row in rows:
        states[str(row.get("marketStatus"))] = states.get(str(row.get("marketStatus")), 0) + 1
    print("États :", states)
    for epic in ("US100", "AAPL", "BTCUSD"):
        try:
            details = client.market(epic)
            print(f"  {epic} | horaires : {(details.get('instrument') or {}).get('openingHours')} | règles : "
                  f"{ {k: (details.get('dealingRules') or {}).get(k) for k in ('minDealSize', 'minGuaranteedStopDistance')} }"
                  f" | stop garanti possible : {(details.get('instrument') or {}).get('guaranteedStopAllowed')}")
        except CapitalError as exc:
            print(f"  {epic} : {exc}")
    print("Trades ouverts notés :", len(load_book(state_dir)), "| trades clos notés :", len(load_trades(state_dir)))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "review"], default="check")
    parser.add_argument("--until", help="heure de fin de ce passage, à Paris (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_DIR))
    args = parser.parse_args()
    cfg = load_config()
    state_dir = Path(args.state_dir)
    if args.mode == "review":
        result = write_review(cfg, state_dir)
        print(to_markdown(result, load_trades(state_dir), cfg))
        return 0
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return 1
    client = CapitalClient(*keys, account=cfg.get("account"))
    if args.mode == "check":
        check(client, cfg, state_dir)
    else:
        run_session(client, cfg, state_dir, clock_time.fromisoformat(args.until) if args.until else None)
        write_review(cfg, state_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

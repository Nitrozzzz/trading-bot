"""Bilan du soir des bots en démo : lit les journaux du dépôt et les passages GitHub, dit s'il y a une anomalie et écrit le message pour Ben.

Usage : python -m fast.bilan [--jour AAAA-MM-JJ]     (après git pull ; la commande gh doit marcher)

Première ligne : RAS, ANOMALIE, EN COURS ou PAS DE SÉANCE. Avec RAS, le message peut partir tel quel. Ne passe aucun ordre.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

PARIS, UTC = ZoneInfo("Europe/Paris"), ZoneInfo("UTC")
FAST = Path(__file__).resolve().parent
NORMAL = {"rien", "achat", "vente", "fermeture"}
SLOW_SECONDS = 20   # délai médian entre la clôture d'une bougie et sa ligne au journal : 13 s un jour normal, 24 s le 29 décembre 2026 (connexion en panne)
# Lignes des journaux de passage à faire lire : lecture du compte ou des cours ratée, plantage, position oubliée.
WARNINGS = re.compile(r"protection illisible|réponses décalées relues|bougies manquantes|historique troué|refusée par le courtier pendant la lecture"
                      r"|Traceback|Positions (?:encore ouvertes|restées ouvertes)|fermeture impossible")


def gh(path: str) -> str:
    return subprocess.run(["gh", "api", f"repos/Nitrozzzz/trading-bot/actions/{path}"], capture_output=True, text=True, check=True).stdout


def paris(stamp: str) -> datetime:
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(PARIS)


def euros(value: float) -> str:
    return f"{value:+.2f} €".replace(".", ",").replace("+0,00", "0,00").replace("-0,00", "0,00")


def rows_of(state: Path, epic: str) -> list[dict]:
    path = state / epic / "journal.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as handle:
        return [{**row, "heure": datetime.fromisoformat(row["heure_utc"]).replace(tzinfo=UTC).astimezone(PARIS)} for row in csv.DictReader(handle)]


def read_journals(state: Path, names: dict, day: date) -> tuple[list[str], list[str]]:
    """Trades du jour et anomalies des journaux de décision."""
    trades, odd, delays = [], [], []
    for epic, name in names.items():
        rows, opened = rows_of(state, epic), None
        for row in rows:
            if row["heure"].date() != day:
                continue
            delays.append(row["heure"].minute % 30 * 60 + row["heure"].second)
            if row["action"] in ("achat", "vente"):
                opened = row
            elif row["action"] in ("fermeture", "position disparue"):
                start = f"{opened['action']} {opened['heure']:%H:%M} à {opened['prix_obtenu']}" if opened else "ouverture inconnue"
                trades.append(f"{name} : {start}, fermé {row['heure']:%H:%M} à {row['prix_obtenu'] or '?'}, {row['resultat'] or '?'} (devise du marché)")
                opened = None
            if row["action"] not in NORMAL or (row["action"] == "fermeture" and row["note"] not in ("", "fin de séance")):
                odd.append(f"{name}, {row['heure']:%H:%M} : {row['action']}{', ' + row['note'] if row['note'] else ''}")
        opening = [row["heure"].date() for row in rows if row["action"] in ("achat", "vente")]
        if opening and opening[0] == day:
            odd.append(f"{name} : premier ordre chez IG, à recouper une fois (audit.yml, account=regles, epics={epic}, close=false)")
    if delays and statistics.median(delays) > SLOW_SECONDS:
        odd.append(f"décisions lentes : {statistics.median(delays):.0f} s en médiane après la clôture des bougies, 13 d'habitude")
    return trades, odd


def read_runs(day: date, get=gh) -> tuple[bool, list[str]]:
    """Passages GitHub du jour : (séance finie, anomalies)."""
    odd = []
    session = None
    for run in json.loads(get("workflows/engine.yml/runs?per_page=15"))["workflow_runs"]:
        if paris(run["created_at"]).date() == day:
            jobs = json.loads(get(f"runs/{run['id']}/jobs"))["jobs"]
            if run["status"] != "completed" or any(job["name"] == "apres-midi" and job["conclusion"] != "skipped" for job in jobs):   # une lecture (check) n'a que le job du matin
                session = run
                break
    if session is None:
        odd.append("aucune séance lancée aujourd'hui : lire l'étape « Lancer la séance du bot à règles » du relais de 8 h d'explore.yml")
    else:
        if session["status"] != "completed":
            return False, []
        for job in jobs:
            if job["conclusion"] not in ("success", "skipped"):
                odd.append(f"job {job['name']} : {job['conclusion']} (passage {session['id']}, job {job['id']})")
            elif job["name"] == "secours" and job["conclusion"] != "skipped":
                odd.append("le job de secours a dû tourner")
            if job["conclusion"] != "skipped":
                hits = [line for line in get(f"jobs/{job['id']}/logs").splitlines() if WARNINGS.search(line)]
                if hits:
                    odd.append(f"journal du job {job['name']}, {len(hits)} ligne(s) à lire, la première : {hits[0][:300]}")
    explorer = [run for run in json.loads(get("workflows/explore.yml/runs?per_page=10"))["workflow_runs"]]
    if day == datetime.now(PARIS).date() and not any(run["status"] != "completed" for run in explorer):
        odd.append("l'explorateur est arrêté : sans lui, pas de séance demain matin. Le relancer (explore.yml, mode session)")
    for run in explorer[:2]:
        for job in json.loads(get(f"runs/{run['id']}/jobs"))["jobs"]:
            if job["completed_at"] and job["conclusion"] not in ("success", "skipped", None) and paris(job["completed_at"]).date() == day:
                odd.append(f"explorateur, job {job['name']} : {job['conclusion']} (job {job['id']})")
    return True, odd


def report(day: date, evenings: dict, names: dict, explorer: dict) -> tuple[str, list[str]]:
    """Le message pour Ben et les anomalies du solde du soir."""
    today, odd = evenings[day.isoformat()], []
    balance = lambda evening: {**dict.fromkeys(names, 0.0), **evening["realise_eur"]}
    earlier = [evenings[key] for key in sorted(evenings) if key < day.isoformat()]
    now, before = balance(today), balance(earlier[-1] if earlier else {"realise_eur": {}})
    change = {epic: now[epic] - before[epic] for epic in names}
    moved = [f"{names[epic]} {euros(value)}" for epic, value in sorted(change.items(), key=lambda item: -abs(item[1])) if abs(value) >= 0.005]
    text = (f"Bot complet : {euros(sum(change.values()))} virtuels aujourd'hui ({', '.join(moved)})." if moved else "Bot complet : aucun trade terminé aujourd'hui.")
    text += f" Depuis le départ chez IG : {euros(sum(now.values()))}."
    if day.weekday() == 4:
        monday = (day - timedelta(days=4)).isoformat()
        start = [evenings[key] for key in sorted(evenings) if key < monday]
        text += f" Sur la semaine : {euros(sum(now.values()) - sum(balance(start[-1]).values() if start else [0.0]))}."
    if today["restantes"]:
        odd.append(f"position encore ouverte ce soir : {', '.join(today['restantes'])} ; le lancement de demain est bloqué tant que soirs.json le dit")
    elif not today["compte_illisible"]:
        text += " Tout est fermé ce soir."
    if today["compte_illisible"]:
        odd.append(f"compte illisible ce soir ({today['compte_illisible']}) : lancer engine.yml en mode soir pour relire les positions")
    if today["fermees_apres_coup"]:
        odd.append(f"position laissée par la séance, fermée après coup : {', '.join(today['fermees_apres_coup'])}")
    if explorer.get("jour") == day.isoformat() and explorer["ordres"]:
        text += f"\n\nExplorateur : {explorer['ordres']} ordres, {euros(explorer['resultat_eur'])}."
    return text, odd


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--jour", type=date.fromisoformat, default=datetime.now(PARIS).date())
    day = parser.parse_args().jour
    config = yaml.safe_load((FAST / "markets.yaml").read_text(encoding="utf-8"))
    names, state = {m["epic"]: m["name"] for m in config["markets"]}, FAST / "state" / "ig"
    if day.weekday() >= 5 or day in (config.get("jours_sans_seance") or []) or config.get("pause"):
        print("PAS DE SÉANCE", config.get("pause") or "")
        return 0
    done, odd = read_runs(day)
    if not done:
        print("EN COURS : la séance tourne encore, relancer ce bilan dans dix minutes")
        return 0
    trades, more = read_journals(state, names, day)
    evenings = json.loads((state / "soirs.json").read_text(encoding="utf-8"))
    text = ""
    if day.isoformat() in evenings:
        explorer = json.loads((FAST / "state" / "explore-ig" / "ordres.json").read_text(encoding="utf-8"))
        text, last = report(day, evenings, names, explorer)
        more += last
    else:
        more.append("pas de solde du soir dans soirs.json : le job « cloture » n'a pas tourné ou n'a rien enregistré")
    odd += more
    print("ANOMALIE" if odd else "RAS", *odd, sep="\n- ")
    print("\nTrades :", *(trades or ["aucun"]), sep="\n- ")
    print(f"\nMessage :\n{text or 'à écrire, le solde manque'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Lance la séance du jour du bot à règles (engine.yml), depuis le relais de 8 h de l'explorateur.

Usage : python -m fast.lancer     (GH_TOKEN et GITHUB_REPOSITORY dans l'environnement)

Ne lance rien hors de la fenêtre du matin, ni quand une raison de ne pas partir existe (voir obstacle). Une position restée
ouverte bloque le départ : la régler, puis lancer engine.yml en mode soir, qui relit le compte et lève le blocage.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

import yaml

from . import demo, engine
from .files import read_json

WINDOW = ("07:40", "09:20")   # première décision à 9 h 30, heure de Paris ; engine.py refuse de partir plus de deux heures avant


def obstacle(now: datetime, runs: list[dict], config: dict, root: Path = engine.STATE_ROOT) -> str:
    """Pourquoi la séance ne part pas maintenant ; "" si elle peut partir."""
    if now.weekday() >= 5:
        return "week-end"
    if not WINDOW[0] <= f"{now:%H:%M}" <= WINDOW[1]:
        return f"{now:%H:%M}, hors de la fenêtre du matin"
    if config.get("pause"):
        return f"en pause : {config['pause']}"
    if now.date() in (config.get("jours_sans_seance") or []):
        return "jour sans séance"
    busy = [run["id"] for run in runs if run["status"] != "completed"]
    if busy:
        return f"un passage tourne déjà ({busy[0]})"
    evenings = read_json(root / "soirs.json")
    left = evenings[max(evenings)]["restantes"] if evenings else []
    left = sorted({*left, *(m["epic"] for m in config["markets"] if demo.engaged(demo.load_state(root / m["epic"])))})
    return f"position restée ouverte hier soir : {', '.join(left)}" if left else ""


def github(path: str, body: dict | None = None, tries: int = 4, sleep=time.sleep) -> dict:
    request = urllib.request.Request(
        f"{os.environ.get('GITHUB_API_URL', 'https://api.github.com')}/repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/engine.yml/{path}",
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"})
    for left in reversed(range(tries)):
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return json.loads(answer.read() or b"{}")
        except (urllib.error.URLError, TimeoutError) as exc:
            if not left:
                raise
            print("GitHub ne répond pas, nouvel essai :", exc)
            sleep(20)


def main() -> int:
    config = yaml.safe_load(demo.MARKETS_FILE.read_text(encoding="utf-8"))
    reason = obstacle(datetime.now(engine.PARIS), github("runs?per_page=10")["workflow_runs"], config)
    if not reason:
        github("dispatches", {"ref": "main", "inputs": {"mode": "session"}})
    print("Bot à règles :", f"pas de lancement, {reason}" if reason else "séance du jour lancée")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

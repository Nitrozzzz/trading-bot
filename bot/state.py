"""État du bot, conservé dans le dépôt entre deux passages."""

from __future__ import annotations

import csv
import datetime as dt
import json
import shutil
from pathlib import Path

from .models import Fill

JOURNAL_FIELDS = [
    "timestamp", "broker", "mode", "sleeve", "asset", "side", "reason", "status",
    "quantity", "price", "value_eur", "fee_eur", "ref", "message",
]
EQUITY_FIELDS = ["date", "total", "t212", "bitvavo"]


def new_state(modes: dict) -> dict:
    return {
        "modes": dict(modes),
        "started": None,
        "initial_equity": None,
        "stake": None,
        "stake_declared": None,
        "peak_equity": 0.0,
        "halted": False,
        "halt_reason": "",
        "selling": [],  # comptes que le coupe-circuit n'a pas fini de vider
        "ledger": {},   # par compte à budget : argent sorti pour acheter, dernières quantités lues
        "last_rebalance": {},
        "last_run": None,
    }


def load_state(state_dir: Path, modes: dict, now: dt.datetime) -> dict:
    """Charge l'état. Un changement de mode (simulé, démo, réel) repart de zéro
    et range l'ancien état dans un dossier d'archive. Deux choses restent : l'arrêt,
    que seule une relance manuelle lève, et le suivi d'un vrai compte dont le mode
    n'a pas changé (un portefeuille simulé, lui, est archivé et repart de zéro)."""
    path = state_dir / "state.json"
    if not path.exists():
        return new_state(modes)
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("modes") != dict(modes):
        archive = state_dir / "archive" / now.strftime("%Y%m%dT%H%M%S")
        archive.mkdir(parents=True, exist_ok=True)
        for item in state_dir.iterdir():
            if item.name != "archive":
                shutil.move(str(item), str(archive / item.name))
        same = {b for b, mode in modes.items() if mode != "paper" and state["modes"].get(b) == mode}
        state = new_state(modes) | {
            "halted": state["halted"],
            "halt_reason": state["halt_reason"],
            "selling": [b for b in state.get("selling", []) if b in same],
            "ledger": {b: book for b, book in state.get("ledger", {}).items() if b in same},
        }
        save_state(state_dir, state)  # tout de suite : un passage à blanc n'écrit rien et l'arrêt serait perdu
    return state


def save_state(state_dir: Path, state: dict) -> None:
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "state.json").write_text(
        json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False), encoding="utf-8"
    )


def _append(path: Path, fields: list[str], row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    is_new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow(row)


def log_fill(state_dir: Path, now: dt.datetime, broker: str, mode: str, fill: Fill) -> None:
    order = fill.order
    _append(state_dir / "journal.csv", JOURNAL_FIELDS, {
        "timestamp": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "broker": broker,
        "mode": mode,
        "sleeve": order.sleeve,
        "asset": order.asset_id,
        "side": order.side,
        "reason": order.reason,
        "status": fill.status,
        "quantity": f"{fill.quantity:.8f}",
        "price": f"{fill.price:.6f}",
        "value_eur": f"{(fill.value_eur or order.value_eur):.2f}",
        "fee_eur": f"{fill.fee_eur:.4f}",
        "ref": fill.broker_ref,
        "message": fill.message,
    })


def log_equity(state_dir: Path, today: dt.date, capitals: dict[str, float]) -> None:
    """Une ligne par jour : un second passage le même jour remplace la première."""
    path = state_dir / "equity.csv"
    rows = read_csv(path)
    rows = [r for r in rows if r["date"] != today.isoformat()]
    rows.append({
        "date": today.isoformat(),
        "total": f"{sum(capitals.values()):.2f}",
        "t212": f"{capitals.get('t212', 0.0):.2f}",
        "bitvavo": f"{capitals.get('bitvavo', 0.0):.2f}",
    })
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=EQUITY_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

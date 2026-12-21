"""Ordres des bots en démo : position alignée sur une cible, journal, état d'un marché.

fast/engine.py et fast/news.py s'en servent. Lancé seul (python -m fast.demo) : lecture seule des positions
ouvertes et des ordres récents sur les marchés des bots.

Un bot ne touche qu'aux positions qu'il a ouvertes lui-même. Aucun ordre ne part
ailleurs que sur le serveur de démonstration (fast/capital.py).
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from .capital import CapitalClient, CapitalError, client_from_env
from .files import append_row, read_json, write_json

NY = ZoneInfo("America/New_York")
ROOT = Path(__file__).resolve().parent
MARKETS_FILE = ROOT / "markets.yaml"
JOURNAL_FIELDS = ["heure_utc", "bougie_ny", "marche", "cours", "borne_haute", "borne_basse", "cible", "action", "taille", "prix_obtenu", "resultat", "note"]


def load_state(state_dir: Path) -> dict:
    return read_json(state_dir / "demo.json", {"deals": {}, "realized": 0.0, "realized_eur": 0.0, "day": None, "day_pnl": 0.0,
                                               "halted": False, "halt_reason": ""})


def save_state(state_dir: Path, state: dict) -> None:
    write_json(state_dir / "demo.json", state)


def engine_epics() -> set[str]:
    """Marchés du bot complet."""
    return {m["epic"] for m in yaml.safe_load(MARKETS_FILE.read_text(encoding="utf-8")).get("markets") or []}


def log(state_dir: Path, now: datetime, cfg: dict, info: dict, action: str, **extra) -> None:
    append_row(state_dir / "journal.csv", JOURNAL_FIELDS, {
        "heure_utc": f"{now.astimezone(ZoneInfo('UTC')):%Y-%m-%d %H:%M:%S}",
        "bougie_ny": f"{info['bar']:%Y-%m-%d %H:%M}" if info.get("bar") is not None else "",
        "marche": cfg["epic"],
        "cours": info.get("close", ""),
        "borne_haute": round(info["upper"], 2) if info.get("upper") == info.get("upper") and info.get("upper") is not None else "",
        "borne_basse": round(info["lower"], 2) if info.get("lower") == info.get("lower") and info.get("lower") is not None else "",
        "cible": info.get("target", ""),
        "action": action,
        "taille": extra.get("size", ""),
        "prix_obtenu": extra.get("level", ""),
        "resultat": extra.get("pnl", ""),
        "note": extra.get("note", info.get("reason", "")),
    })


def min_size(details: dict) -> float:
    rule = (details.get("dealingRules") or {}).get("minDealSize") or {}
    value = rule.get("value") if isinstance(rule, dict) else rule
    if not value:
        raise CapitalError("Taille minimale du marché introuvable")
    return float(value)


def position_size(cfg: dict, details: dict, price: float, fx: float) -> float:
    """Taille de la position : celle de la configuration, sinon la mise de
    référence multipliée par le levier voulu, arrondie au pas du marché."""
    if cfg.get("size"):
        return float(cfg["size"])
    smallest = min_size(details)
    step_rule = (details.get("dealingRules") or {}).get("minSizeIncrement") or {}
    step = float(step_rule.get("value") or smallest) if isinstance(step_rule, dict) else smallest
    wanted = cfg["stake_eur"] * cfg.get("leverage", 1.0) * fx / price
    return max(smallest, round(int(wanted / step + 1e-9) * step, 6))


def usd_per_eur(client: CapitalClient, currency: str) -> float:
    """Taux pour ramener un résultat en euros. 1.0 si le marché cote déjà en euros."""
    if currency == "EUR":
        return 1.0
    try:
        snap = client.market(f"EUR{currency}").get("snapshot", {})
        return (float(snap["bid"]) + float(snap["offer"])) / 2
    except Exception:
        return 1.0


def my_positions(client: CapitalClient, cfg: dict, state: dict) -> list[dict]:
    return [p for p in client.positions() if p["market"]["epic"] == cfg["epic"] and p["position"]["dealId"] in state["deals"]]


def close_all(client: CapitalClient, cfg: dict, state: dict, state_dir: Path, now: datetime, info: dict, note: str = "") -> None:
    for held in my_positions(client, cfg, state):
        deal_id = held["position"]["dealId"]
        entry = state["deals"][deal_id]
        confirm = client.close_position(deal_id)
        level = confirm.get("level")
        if confirm.get("dealStatus") != "ACCEPTED" or level is None:
            log(state_dir, now, cfg, info, "fermeture refusée", size=entry["size"], note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
            continue
        sign = 1.0 if entry["direction"] == "BUY" else -1.0
        pnl = (float(level) - entry["level"]) * entry["size"] * sign
        state["realized"] = round(state["realized"] + pnl, 4)
        state["realized_eur"] = round(state["realized_eur"] + pnl / entry.get("fx", 1.0), 4)
        state["day_pnl"] = round(state["day_pnl"] + pnl, 4)
        del state["deals"][deal_id]
        log(state_dir, now, cfg, info, "fermeture", size=entry["size"], level=level, pnl=round(pnl, 2), note=note)
    save_state(state_dir, state)


def sync(client: CapitalClient, cfg: dict, state: dict, state_dir: Path, now: datetime, info: dict) -> None:
    """Aligne la position du bot sur la cible."""
    today = f"{pd.Timestamp(now).tz_convert(NY):%Y-%m-%d}"
    if state.get("day") != today:
        state.update(day=today, day_pnl=0.0)
    held = my_positions(client, cfg, state)
    gone = set(state["deals"]) - {p["position"]["dealId"] for p in held}
    for deal_id in gone:  # stop de secours touché ou position fermée à la main
        entry = state["deals"].pop(deal_id)
        log(state_dir, now, cfg, info, "position disparue", size=entry["size"], note="fermée hors du bot, résultat non compté")
    current = 0.0
    if held:
        current = 1.0 if held[0]["position"]["direction"] == "BUY" else -1.0
    target = info.get("target")
    if target is None:
        log(state_dir, now, cfg, info, "attente")
        save_state(state_dir, state)
        return
    if state["halted"]:
        target, info = 0.0, {**info, "target": 0.0, "reason": state["halt_reason"]}
    if target == current:
        log(state_dir, now, cfg, info, "rien")
        save_state(state_dir, state)
        return
    if current != 0.0:
        close_all(client, cfg, state, state_dir, now, info)
    floor_loss = cfg["stake_eur"] * (1 - cfg["kill_switch_floor"])
    if not state["halted"] and state["realized_eur"] <= -floor_loss:
        state.update(halted=True, halt_reason=f"coupe-circuit : perte cumulée de {-state['realized_eur']:.2f} €")
        log(state_dir, now, cfg, info, "arrêt", note=state["halt_reason"])
        target = 0.0
    if target != 0.0 and not my_positions(client, cfg, state):
        details = client.market(cfg["epic"])
        currency = (details.get("instrument") or {}).get("currency", "USD")
        fx = usd_per_eur(client, currency)
        price = info["close"]
        size = position_size(cfg, details, price, fx)
        notional = size * price
        if notional > cfg["max_notional"]:
            log(state_dir, now, cfg, info, "refus", size=size, note=f"position de {notional:.0f} au-dessus du plafond")
        elif state["day_pnl"] <= -cfg["max_daily_loss_pct"] / 100 * notional:
            log(state_dir, now, cfg, info, "refus", size=size, note="perte maximale du jour atteinte")
        else:
            before = {p["position"]["dealId"] for p in client.positions()}
            confirm = client.open_position(
                cfg["epic"], "BUY" if target > 0 else "SELL", size,
                round(price * cfg["stop_distance_pct"] / 100, 1), cfg.get("guaranteed_stop", False),
            )
            opened = [p for p in client.positions() if p["market"]["epic"] == cfg["epic"] and p["position"]["dealId"] not in before]
            if confirm.get("dealStatus") != "ACCEPTED" or not opened:
                log(state_dir, now, cfg, info, "ouverture refusée", size=size, note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
            else:
                position = opened[0]["position"]
                state["deals"][position["dealId"]] = {
                    "direction": position["direction"],
                    "size": float(position["size"]),
                    "level": float(position["level"]),
                    "opened": f"{now:%Y-%m-%d %H:%M}",
                    "fx": fx,
                }
                log(state_dir, now, cfg, info, "achat" if target > 0 else "vente", size=position["size"], level=position["level"])
    save_state(state_dir, state)


def status(client, watched: set[str], hours: float = 3.0) -> int:
    """Lecture seule : positions et ordres récents sur les marchés du bot.

    Le compte sert aussi à des trades manuels et les journaux d'exécution sont
    lisibles par tous dans un dépôt public : le reste du compte (solde, autres
    marchés) n'est pas affiché, seulement compté."""
    held = client.positions()
    mine = [p for p in held if p.get("market", {}).get("epic") in watched]
    print(f"Positions ouvertes sur les marchés du bot : {len(mine)} (autres marchés : {len(held) - len(mine)})")
    for item in mine:
        pos, market = item.get("position", {}), item.get("market", {})
        print("  ", {"marche": market.get("epic"), "sens": pos.get("direction"), "taille": pos.get("size"), "prix": pos.get("level"),
                    "ouverte_utc": pos.get("createdDateUTC"), "resultat": pos.get("upl"), "stop": pos.get("stopLevel")})
    try:
        rows = [r for r in client.activity(int(hours * 3600)) if r.get("epic") in watched]
    except CapitalError as exc:
        print("Historique indisponible :", exc)
        return 0
    print(f"Ordres des {hours:g} dernières heures sur ces marchés : {len(rows)}")
    for row in sorted(rows, key=lambda r: r.get("dateUTC", "")):
        details = row.get("details") or {}
        if row.get("type") != "POSITION":
            continue
        print("  ", {"heure_utc": row.get("dateUTC"), "marche": row.get("epic"), "statut": row.get("status"),
                    "sens": details.get("direction"), "taille": details.get("size"), "prix": details.get("level")})
    try:
        moves = [t for t in client.transactions(int(hours * 3600)) if t.get("instrumentName") in watched]
        print(f"Mouvements d'argent sur ces marchés : {len(moves)}")
        for row in moves:
            print("  ", {k: row.get(k) for k in ("dateUtc", "instrumentName", "transactionType", "size", "currency", "note")})
        print("Mode de couverture :", client.preferences().get("hedgingMode"))
    except Exception as exc:  # lecture seule : une rubrique en panne ne bloque pas les autres
        print("Mouvements indisponibles :", exc)
    return 0


if __name__ == "__main__":
    raise SystemExit(status(client_from_env(), engine_epics() | {"US500"}))   # US500 : le suivi des posts (fast/news.yaml)

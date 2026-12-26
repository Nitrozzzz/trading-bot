"""Ordres des bots en démo : position alignée sur une cible, journal, état d'un marché.

fast/engine.py et fast/news.py s'en servent.

Un bot ne touche qu'aux positions qu'il a ouvertes lui-même. Aucun ordre ne part
ailleurs que sur le serveur de démonstration (fast/capital.py).
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from .capital import CapitalClient, CapitalError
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


def engaged(state: dict) -> bool:
    """Le bot tient une position, ou attend encore la réponse à un ordre."""
    return bool(state["deals"] or state.get("order"))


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
    """Taux pour ramener un résultat en euros. 1.0 si le marché cote déjà en euros. Un taux illisible lève une erreur :
    pas d'ordre, plutôt qu'une position en yens comptée comme des euros."""
    if currency == "EUR":
        return 1.0
    snap = client.market(f"EUR{currency}").get("snapshot") or {}
    if not snap.get("bid") or not snap.get("offer"):
        raise CapitalError(f"Taux de change EUR{currency} illisible")
    return (float(snap["bid"]) + float(snap["offer"])) / 2


def my_positions(client: CapitalClient, cfg: dict, state: dict) -> list[dict]:
    """Positions du bot sur ce marché. L'ordre envoyé dont la réponse s'est perdue ou tarde (state["order"]) se reconnaît
    à son sens et à sa taille, parmi les positions apparues depuis : la sienne entre alors dans l'état."""
    held = [p for p in client.positions() if p["market"]["epic"] == cfg["epic"]]
    order = state.get("order")
    for position in [p["position"] for p in held] if order else []:
        if (position["dealId"] not in order["before"] and position["direction"] == order["direction"]
                and abs(float(position["size"]) - order["size"]) < 1e-9):
            state["deals"][position["dealId"]] = {"direction": position["direction"], "size": float(position["size"]), "level": float(position["level"]),
                                                  "opened": order["opened"], "fx": order["fx"]}
            del state["order"]
            break
    mine = [p for p in held if p["position"]["dealId"] in state["deals"]]
    for position in [p["position"] for p in mine]:   # encore sur le compte : son stop aussi, même si une fermeture ratée l'a retiré de l'état
        state["deals"][position["dealId"]]["stop"] = position.get("stopLevel")
    return mine


def settle(state: dict, deal_id: str, level: float) -> float:
    """Sort une position de l'état et compte son résultat au prix `level`. Rend ce résultat, dans la devise du marché."""
    entry = state["deals"].pop(deal_id)
    pnl = (level - entry["level"]) * entry["size"] * (1.0 if entry["direction"] == "BUY" else -1.0)
    state["realized"] = round(state["realized"] + pnl, 4)
    state["realized_eur"] = round(state["realized_eur"] + pnl / entry.get("fx", 1.0), 4)
    state["day_pnl"] = round(state["day_pnl"] + pnl, 4)
    return round(pnl, 2)


def close_all(client: CapitalClient, cfg: dict, state: dict, state_dir: Path, now: datetime, info: dict, note: str = "") -> None:
    for held in my_positions(client, cfg, state):
        deal_id = held["position"]["dealId"]
        entry = state["deals"][deal_id]
        stop = entry.pop("stop", None)   # si la réponse se perd, la position disparue ne sera pas prise pour un stop touché
        save_state(state_dir, state)
        confirm = client.close_position(deal_id)
        level = confirm.get("level")
        if confirm.get("dealStatus") != "ACCEPTED":
            entry["stop"] = stop
            log(state_dir, now, cfg, info, "fermeture refusée", size=entry["size"], note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
        elif level is None:   # fermée, prix non rendu : gardée dans l'état, elle passerait pour un stop touché à la décision suivante
            del state["deals"][deal_id]
            log(state_dir, now, cfg, info, "fermeture", size=entry["size"], note="prix servi inconnu, résultat non compté")
        else:
            log(state_dir, now, cfg, info, "fermeture", size=entry["size"], level=level, pnl=settle(state, deal_id, float(level)), note=note)
    save_state(state_dir, state)


def sync(client: CapitalClient, cfg: dict, state: dict, state_dir: Path, now: datetime, info: dict) -> None:
    """Aligne la position du bot sur la cible."""
    today = f"{pd.Timestamp(now).tz_convert(NY):%Y-%m-%d}"
    if state.get("day") != today:
        state.update(day=today, day_pnl=0.0)
    held = my_positions(client, cfg, state)
    state.pop("order", None)   # un ordre qui n'a rien ouvert depuis la décision d'avant n'ouvrira plus rien
    for deal_id in set(state["deals"]) - {p["position"]["dealId"] for p in held}:
        # Stop garanti touché : servi à son niveau exact, sa perte compte pour le coupe-circuit. Fermée à la main, ce chiffre est faux.
        size, stop = state["deals"][deal_id]["size"], state["deals"][deal_id].get("stop")
        if stop:
            log(state_dir, now, cfg, info, "position disparue", size=size, level=stop, pnl=settle(state, deal_id, float(stop)), note="comptée au niveau du stop garanti")
        else:
            del state["deals"][deal_id]
            log(state_dir, now, cfg, info, "position disparue", size=size, note="fermée hors du bot, résultat non compté")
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
    if target != 0.0 and not state["deals"]:   # vide, sauf fermeture refusée juste au-dessus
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
            side = "BUY" if target > 0 else "SELL"
            state["order"] = {"direction": side, "size": size, "fx": fx, "opened": f"{now:%Y-%m-%d %H:%M}",
                              "before": [p["position"]["dealId"] for p in client.positions() if p["market"]["epic"] == cfg["epic"]]}
            save_state(state_dir, state)   # avant l'envoi : si la réponse se perd, la position se retrouve à la décision suivante
            confirm = client.open_position(cfg["epic"], side, size, float(f"{price * cfg['stop_distance_pct'] / 100:.4g}"), cfg.get("guaranteed_stop", False))
            opened = my_positions(client, cfg, state)   # le compte fait foi, pas la confirmation : elle peut tarder
            if opened:
                position = opened[0]["position"]
                log(state_dir, now, cfg, info, "achat" if target > 0 else "vente", size=position["size"], level=position["level"])
            else:
                if confirm.get("dealStatus") == "REJECTED":
                    del state["order"]
                log(state_dir, now, cfg, info, "ouverture refusée", size=size, note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
    save_state(state_dir, state)

"""Bot de démonstration : momentum intraday sur un CFD d'indice, compte démo Capital.com.

Usage : python -m fast.demo --mode check|once|flatten|selftest|session|demonstration [--until HH:MM]

  check    lecture seule : règles du marché et décision du moment, aucun ordre
  once     une décision sur la dernière bougie close, ordres compris
  flatten  ferme les positions ouvertes par le bot
  selftest essai technique : ouvre la plus petite position possible et la referme aussitôt
  session  suit la séance de New York : une décision à chaque clôture de bougie
           de 30 minutes, de 10 h à 15 h 30, puis tout fermer à 16 h
  status   lecture seule : positions ouvertes et ordres récents du compte
  demonstration  allers-retours à la taille minimale sur un autre marché, pour
           voir des ordres passer ; hors règle, hors comptes du bot

Le bot ne touche qu'aux positions qu'il a ouvertes lui-même. Il refuse de
passer un ordre ailleurs que sur le serveur de démonstration.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import time
from datetime import datetime, time as clock_time
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from . import rules
from .capital import CapitalClient, CapitalError

NY = ZoneInfo("America/New_York")
ROOT = Path(__file__).resolve().parent
STATE_DIR = ROOT / "state"
SESSION_OPEN, LAST_BAR, SESSION_CLOSE = clock_time(9, 30), clock_time(15, 30), clock_time(16, 0)
JOURNAL_FIELDS = ["heure_utc", "bougie_ny", "marche", "cours", "borne_haute", "borne_basse", "cible", "action", "taille", "prix_obtenu", "resultat", "note"]


def load_config(path: Path = ROOT / "config.yaml") -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_state(state_dir: Path) -> dict:
    path = state_dir / "demo.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"deals": {}, "realized": 0.0, "realized_eur": 0.0, "day": None, "day_pnl": 0.0, "halted": False, "halt_reason": ""}


def save_state(state_dir: Path, state: dict) -> None:
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "demo.json").write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def log(state_dir: Path, now: datetime, cfg: dict, info: dict, action: str, file: str = "journal.csv", **extra) -> None:
    state_dir.mkdir(parents=True, exist_ok=True)
    path = state_dir / file
    new = not path.exists()
    row = {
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
    }
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=JOURNAL_FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
    print(" | ".join(f"{k}={v}" for k, v in row.items() if v != ""))


def session_bars(client: CapitalClient, cfg: dict, now: datetime, days: int = 35) -> pd.DataFrame:
    """Bougies de la séance régulière de New York sur les derniers jours."""
    end = pd.Timestamp(now).tz_convert("UTC")
    raw = client.candles(cfg["epic"], cfg["resolution"], end - pd.Timedelta(days=days), end)
    if raw.empty:
        return raw
    return raw.tz_convert(NY).between_time("09:30", "15:59")


def decide(bars: pd.DataFrame, now: datetime, cfg: dict, expected_bar: pd.Timestamp | None = None) -> dict:
    """Position voulue après la dernière bougie close. `target` vaut None quand
    la donnée manque : le bot garde alors ce qu'il a."""
    width = pd.Timedelta(minutes=cfg["bar_minutes"])
    closed = bars[bars.index + width <= pd.Timestamp(now)] if len(bars) else bars
    if closed.empty or closed.index[-1].date() != pd.Timestamp(now).tz_convert(NY).date():
        return {"target": 0.0, "bar": None, "reason": "pas de bougie de séance aujourd'hui"}
    last = closed.index[-1]
    info = {"bar": last, "close": float(closed["close"].iloc[-1])}
    if expected_bar is not None and last != expected_bar:
        return {**info, "target": None, "reason": f"bougie de {expected_bar:%H:%M} pas encore publiée"}
    bounds = rules.noise_bounds(closed, cfg["lookback_days"]).iloc[-1]
    info.update(upper=float(bounds["upper"]), lower=float(bounds["lower"]))
    if last.time() >= LAST_BAR:
        return {**info, "target": 0.0, "reason": "fin de séance"}
    if pd.isna(bounds["upper"]):
        return {**info, "target": 0.0, "reason": "historique insuffisant"}
    target = float(rules.noise_area(closed, cfg["lookback_days"], flat_overnight=False).iloc[-1])
    return {**info, "target": target, "reason": ""}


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


def selftest(client: CapitalClient, cfg: dict, state_dir: Path, now: datetime) -> int:
    """Ouvre la taille minimale puis la referme, pour vérifier la chaîne d'ordres.
    Le résultat de cet essai n'entre pas dans les comptes du bot."""
    details = client.market(cfg["epic"])
    snap = details.get("snapshot", {})
    if snap.get("marketStatus") != "TRADEABLE":
        print("Marché fermé :", snap.get("marketStatus"))
        return 1
    mid = (float(snap["bid"]) + float(snap["offer"])) / 2
    info = {"bar": None, "close": round(mid, 2), "target": 1.0}
    size = min_size(details)
    before = {p["position"]["dealId"] for p in client.positions()}
    try:
        confirm = client.open_position(
            cfg["epic"], "BUY", size, round(mid * cfg["stop_distance_pct"] / 100, 1), cfg.get("guaranteed_stop", False)
        )
    except CapitalError as exc:
        log(state_dir, now, cfg, info, "essai : ouverture refusée", size=size, note=str(exc))
        return 1
    opened = [p for p in client.positions() if p["market"]["epic"] == cfg["epic"] and p["position"]["dealId"] not in before]
    if confirm.get("dealStatus") != "ACCEPTED" or not opened:
        log(state_dir, now, cfg, info, "essai : ouverture refusée", size=size, note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
        return 1
    position = opened[0]["position"]
    log(state_dir, now, cfg, info, "essai : achat", size=position["size"], level=position["level"], note="essai technique")
    closed = client.close_position(position["dealId"])
    left = [p for p in client.positions() if p["position"]["dealId"] == position["dealId"]]
    ok = closed.get("dealStatus") == "ACCEPTED" and not left
    pnl = round((float(closed["level"]) - float(position["level"])) * float(position["size"]), 4) if closed.get("level") is not None else ""
    log(state_dir, now, cfg, {**info, "target": 0.0}, "essai : fermeture" if ok else "essai : fermeture refusée", size=position["size"], level=closed.get("level", ""), pnl=pnl, note="essai technique")
    return 0 if ok else 1


def demonstration(client, cfg, state_dir, until: clock_time | None = None, clock=lambda: datetime.now(NY), sleep=time.sleep, hold: int = 300, gap: int = 180) -> int:
    """Allers-retours à la taille minimale, pour voir des ordres passer sur le compte.

    Ce n'est pas la règle du bot : le sens suit simplement le dernier mouvement
    du cours. Le marché est différent de celui du bot, pour ne jamais toucher à
    ses positions, et tout est noté dans demonstration.csv, hors de ses comptes."""
    epic = cfg.get("show_epic", "US500")
    if epic == cfg["epic"]:
        raise CapitalError("La démonstration doit utiliser un autre marché que le bot")
    show = {**cfg, "epic": epic}
    start = clock()
    end = datetime.combine(start.date(), until, tzinfo=NY) if until else start + pd.Timedelta(minutes=60)
    previous, failures = None, 0
    while clock() + pd.Timedelta(seconds=hold) <= end and failures < 3:
        details = client.market(epic)
        snap = details.get("snapshot", {})
        if snap.get("marketStatus") != "TRADEABLE":
            print("Marché fermé :", snap.get("marketStatus"))
            return 1
        mid = (float(snap["bid"]) + float(snap["offer"])) / 2
        direction = "SELL" if previous is not None and mid < previous else "BUY"
        previous = mid
        info = {"bar": None, "close": round(mid, 2), "target": 1.0 if direction == "BUY" else -1.0}
        size = min_size(details)
        before = {p["position"]["dealId"] for p in client.positions()}
        try:
            confirm = client.open_position(epic, direction, size, round(mid * cfg["stop_distance_pct"] / 100, 1), cfg.get("guaranteed_stop", False))
        except CapitalError as exc:
            confirm = {"dealStatus": "REJECTED", "rejectReason": str(exc)}
        opened = [p for p in client.positions() if p["market"]["epic"] == epic and p["position"]["dealId"] not in before]
        if confirm.get("dealStatus") != "ACCEPTED" or not opened:
            log(state_dir, clock(), show, info, "démonstration : ouverture refusée", file="demonstration.csv", size=size, note=str(confirm.get("rejectReason", confirm.get("dealStatus", ""))))
            failures += 1
            sleep(gap)
            continue
        position = opened[0]["position"]
        log(state_dir, clock(), show, info, "démonstration : " + ("achat" if direction == "BUY" else "vente"), file="demonstration.csv", size=position["size"], level=position["level"], note="hors test")
        try:
            sleep(hold)
        finally:
            closed = client.close_position(position["dealId"])
            sign = 1 if direction == "BUY" else -1
            pnl = round(sign * (float(closed["level"]) - float(position["level"])) * float(position["size"]), 4) if closed.get("level") is not None else ""
            ok = closed.get("dealStatus") == "ACCEPTED"
            log(state_dir, clock(), show, {**info, "close": closed.get("level", ""), "target": 0.0}, "démonstration : fermeture" if ok else "démonstration : fermeture refusée", file="demonstration.csv", size=position["size"], level=closed.get("level", ""), pnl=pnl, note="hors test")
        if not ok:
            return 1
        if clock() + pd.Timedelta(seconds=gap + hold) > end:
            break
        sleep(gap)
    return 0 if failures < 3 else 1


def status(client, cfg: dict, hours: float = 3.0) -> int:
    """Lecture seule : positions et ordres récents sur les marchés du bot.

    Le compte sert aussi à des trades manuels et les journaux d'exécution sont
    lisibles par tous dans un dépôt public : le reste du compte (solde, autres
    marchés) n'est pas affiché, seulement compté."""
    watched = {cfg["epic"], cfg.get("show_epic"), *cfg.get("markets", [])} - {None}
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


def decision_times(day: datetime, bar_minutes: int) -> list[datetime]:
    """Heures de décision du jour (New York) : chaque clôture de bougie, puis la clôture de séance."""
    start = datetime.combine(day.date(), SESSION_OPEN, tzinfo=NY)
    end = datetime.combine(day.date(), SESSION_CLOSE, tzinfo=NY)
    times = list(pd.date_range(start, end, freq=f"{bar_minutes}min").to_pydatetime())
    return times[1:]


def run_session(client, cfg, state_dir, until: clock_time | None = None, clock=lambda: datetime.now(NY), sleep=time.sleep) -> None:
    now = clock()
    if now.weekday() >= 5:
        print("Week-end : pas de séance")
        return
    width = pd.Timedelta(minutes=cfg["bar_minutes"])
    for moment in decision_times(now, cfg["bar_minutes"]):
        if until is not None and moment.time() > until:
            break
        now = clock()
        if now > moment + pd.Timedelta(minutes=5):
            continue  # décision déjà passée : on attend la suivante
        if now < moment:
            sleep((moment - now).total_seconds() + 5)
        expected = pd.Timestamp(moment) - width
        state = load_state(state_dir)
        info = {"target": None, "bar": None, "reason": "aucune donnée"}
        for _ in range(8):  # la bougie met quelques secondes à être publiée
            try:
                info = decide(session_bars(client, cfg, clock(), days=35), clock(), cfg, expected_bar=expected)
            except CapitalError as exc:
                info = {"target": None, "bar": None, "reason": str(exc)}
            if info["target"] is not None:
                break
            sleep(10)
        if moment.time() >= SESSION_CLOSE:
            info = {**info, "target": 0.0, "reason": "fin de séance"}
        try:
            sync(client, cfg, state, state_dir, clock(), info)
        except CapitalError as exc:
            log(state_dir, clock(), cfg, info, "erreur", note=str(exc))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "once", "flatten", "selftest", "session", "demonstration", "status"], default="check")
    parser.add_argument("--until", help="dernière décision à traiter, heure de New York (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_DIR))
    args = parser.parse_args()
    cfg = load_config()
    extra = ROOT / "markets.yaml"  # marchés du bot complet
    listed = [m["epic"] for m in (yaml.safe_load(extra.read_text(encoding="utf-8")).get("markets") or [])] if extra.exists() else []
    if args.mode in ("session", "once") and cfg["epic"] in listed:
        # Le compte compense deux ordres opposés sur un même marché : un seul bot par marché.
        print(f"{cfg['epic']} est passé dans le bot complet : le test de base ne prend plus de position")
        return 0
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return 1
    client = CapitalClient(*keys)
    state_dir = Path(args.state_dir)
    now = datetime.now(NY)
    if args.mode == "session":
        until = clock_time.fromisoformat(args.until) if args.until else None
        run_session(client, cfg, state_dir, until)
        return 0
    if args.mode == "selftest":
        return selftest(client, cfg, state_dir, now)
    if args.mode == "status":
        return status(client, {**cfg, "markets": listed})   # les marchés du bot complet sont suivis par le même état
    if args.mode == "demonstration":
        return demonstration(client, cfg, state_dir, clock_time.fromisoformat(args.until) if args.until else None)
    state = load_state(state_dir)
    if args.mode == "flatten":
        close_all(client, cfg, state, state_dir, now, {"bar": None, "target": 0.0}, note="fermeture demandée")
        return 0
    info = decide(session_bars(client, cfg, now), now, cfg)
    if args.mode == "check":
        details = client.market(cfg["epic"])
        print("Règles du marché :", json.dumps(details.get("dealingRules", {}), ensure_ascii=False))
        instrument = details.get("instrument", {})
        print("Instrument :", {k: instrument.get(k) for k in ("epic", "currency", "lotSize", "marginFactor", "marginFactorUnit", "type")})
        print("Cotation :", {k: details.get("snapshot", {}).get(k) for k in ("marketStatus", "bid", "offer", "scalingFactor")})
        print("Comptes :", [{k: a.get(k) for k in ("accountType", "currency", "preferred", "status")} for a in client.accounts()])
        print("Décision :", {k: (f"{v:%Y-%m-%d %H:%M}" if k == "bar" and v is not None else v) for k, v in info.items()})
        print("Positions du bot :", len(my_positions(client, cfg, state)))
        end = pd.Timestamp(now).tz_convert("UTC")
        raw = client.candles(cfg["epic"], cfg["resolution"], end - pd.Timedelta(days=3), end)
        print("Dernières bougies (UTC) :", [f"{t:%m-%d %H:%M}" for t in raw.index[-4:]], "sur", len(raw), "| vides :", client.misses, "| maintenant :", f"{end:%m-%d %H:%M}")
        return 0
    sync(client, cfg, state, state_dir, now, info)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

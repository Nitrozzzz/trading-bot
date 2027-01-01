"""Bot complet, en démo : plusieurs marchés, chacun avec sa règle et sa séance.

Usage : python -m fast.engine --mode check|session|soir|flatten [--until HH:MM]

  check    lecture seule : décision du moment sur chaque marché, aucun ordre
  session  suit les séances du jour : une décision à chaque clôture de bougie
           de chaque marché, tout fermé à la clôture de sa séance
  soir     après la séance : ferme ce qu'elle a laissé, relit le compte, note le solde du jour (fast/bilan.py le lit)
  flatten  ferme les positions ouvertes par ce bot

--until est une heure de Paris. L'état de chaque marché est sous fast/state/ig/.
"""

from __future__ import annotations

import argparse
import time
from datetime import date, datetime, time as clock_time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import yaml

from . import demo, guard as protections, rules
from .capital import CapitalError
from .files import read_json, write_json
from .ig import client_from_env

PARIS = ZoneInfo("Europe/Paris")
STATE_ROOT = demo.ROOT / "state" / "ig"   # fast/state/v2 : états et journaux du temps de Capital.com
EARLY_MINUTES = 120   # un passage ne démarre pas plus tôt que cela avant la première décision
HISTORY_DAYS = 35     # profondeur de l'historique lu avant chaque décision
MIN_SESSIONS = 0.7    # part des jours ouvrés de cet historique qui doivent avoir une séance, jours fériés déduits
MAX_BREAK_DAYS = 5    # au-delà (week-end et jours fériés compris), la séance précédente est trop ancienne pour servir de repère

# Règles disponibles : la position voulue à la dernière bougie close. Le bot coupe lui-même en fin de séance.
# Sorties de la règle de zone de bruit (réglage « exit » d'un marché), comparées dans fast/RESULTATS-idees.md.
EXITS = {
    "zone": {},                          # coupe dès que le cours rentre dans la zone
    "deux_bougies": {"confirm": 2},      # coupe après deux bougies de suite dans la zone
    "fin_de_seance": {"hold": True},     # garde jusqu'à la fin de la séance, se retourne si le cours sort de l'autre côté
}
RULES = {
    "noise_area": lambda bars, market: rules.noise_area_exit(bars, market["lookback_days"], flat_overnight=False,
                                                             **EXITS[market.get("exit") or "zone"]),
    "open_drive": lambda bars, market: rules.open_drive(bars, flat_last=False),
    "range_breakout": lambda bars, market: rules.range_breakout(bars, market.get("range_bars", 1), flat_last=False),
}


def load_markets(path: Path = demo.MARKETS_FILE, today: date | None = None) -> list[dict]:
    """Marchés du bot complet, réglages par défaut fusionnés. Un marché daté (`start`) n'est pas pris avant ce jour-là."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    today = today or datetime.now(PARIS).date()
    markets = []
    for row in data.get("markets") or []:
        market = {**data.get("defaults", {}), **row}
        if market.get("start") and today < date.fromisoformat(str(market["start"])):
            continue
        if market.setdefault("rule", "noise_area") not in RULES:
            raise CapitalError(f"{market['epic']} : règle inconnue ({market['rule']})")
        if (market.get("exit") or "zone") not in EXITS:
            raise CapitalError(f"{market['epic']} : sortie inconnue ({market['exit']})")
        if today in market.get("short_days", {}):
            market["close"] = market["short_days"][today]
        markets.append(market)
    return markets


def _zone(market: dict) -> ZoneInfo:
    return ZoneInfo(market["zone"])


def session_bars(client, market: dict, now: datetime, days: int = HISTORY_DAYS) -> pd.DataFrame:
    """Bougies de la séance locale du marché sur les derniers jours."""
    end = pd.Timestamp(now).tz_convert("UTC")
    raw = client.candles(market["epic"], market["resolution"], end - pd.Timedelta(days=days), end)
    if raw.empty:
        return raw
    return raw.tz_convert(_zone(market)).between_time(market["open"], market["last_bar"])


def decide(bars: pd.DataFrame, now: datetime, market: dict, expected_bar: pd.Timestamp | None = None) -> dict:
    """Position voulue après la dernière bougie close, sur la séance propre au marché. `target` vaut None quand la donnée
    manque : le bot garde alors ce qu'il a."""
    width = pd.Timedelta(minutes=market["bar_minutes"])
    closed = bars[bars.index + width <= pd.Timestamp(now)] if len(bars) else bars
    if closed.empty or closed.index[-1].date() != pd.Timestamp(now).tz_convert(_zone(market)).date():
        return {"target": 0.0, "bar": None, "reason": "pas de bougie de séance aujourd'hui"}
    last = closed.index[-1]
    info = {"bar": last, "close": float(closed["close"].iloc[-1])}
    if expected_bar is not None and last != expected_bar:
        return {**info, "target": None, "reason": f"bougie de {expected_bar:%H:%M} pas encore publiée"}
    name = market.get("rule", "noise_area")
    info["vu"] = seen(closed, now, market)
    hole = missing(closed, now, market)
    if hole:   # la règle ne décide pas sur un historique troué : on relit, et la position en cours ne bouge pas
        return {**info, "target": None, "reason": hole}
    bounds = rules.noise_bounds(closed, market["lookback_days"]).iloc[-1] if name == "noise_area" else None
    if bounds is not None:
        info.update(upper=float(bounds["upper"]), lower=float(bounds["lower"]))
    if last.time() >= clock_time.fromisoformat(market["last_bar"]):
        return {**info, "target": 0.0, "reason": "fin de séance"}
    if bounds is not None and pd.isna(bounds["upper"]):
        return {**info, "target": 0.0, "reason": "historique insuffisant"}
    return {**info, "target": float(RULES[name](closed, market).iloc[-1]), "reason": ""}


def _sessions(closed: pd.DataFrame, now: datetime, market: dict) -> tuple:
    """La séance du jour et la précédente, telles que la règle les reçoit."""
    today = pd.Timestamp(now).tz_convert(_zone(market)).date()
    dates = closed.index.date
    current, before = closed[dates == today], closed[dates < today]
    previous = before[before.index.date == before.index[-1].date()] if len(before) else before
    return today, current, previous


def seen(closed: pd.DataFrame, now: datetime, market: dict) -> str:
    """Résumé des bougies reçues, écrit dans le journal du passage à chaque décision : de quoi retrouver après coup
    ce que la règle a vu (séances, première bougie du jour, clôture de la veille)."""
    today, current, previous = _sessions(closed, now, market)
    parts = [f"{len(set(closed.index.date))} séances"]
    if len(current):
        parts.append(f"aujourd'hui {current.index[0]:%H:%M} à {current.index[-1]:%H:%M} ({len(current)} bougies, première clôture {float(current['close'].iloc[0]):g})")
    if len(previous):
        parts.append(f"précédente le {previous.index[-1]:%d/%m} jusqu'à {previous.index[-1]:%H:%M} ({len(previous)} bougies, clôture {float(previous['close'].iloc[-1]):g})")
    return ", ".join(parts)


def missing(closed: pd.DataFrame, now: datetime, market: dict) -> str:
    """Ce qui manque aux bougies reçues pour que la règle décide ; "" quand tout est là.

    Le 11 décembre 2026, l'or et l'USD/JPY ont pris six décisions contraires à leur règle : les mêmes cours, relus le
    soir, donnaient l'autre sens. Le sens pris suppose une autre première bougie du jour (ou, pour l'or, une autre clôture
    de la veille) que celle que le courtier rend après coup. La cause côté courtier n'est pas établie ; ce qui est sûr,
    c'est qu'une règle qui part de ces repères décide n'importe quoi sur un historique troué. Trois contrôles, donc :
    - la séance du jour sans trou, de l'ouverture à la dernière bougie close ;
    - assez de séances dans l'historique lu (une fenêtre entière perdue se voit là) ;
    - pour la règle open_drive, qui part de la clôture précédente : une séance précédente récente et sans trou depuis
      son ouverture. Une séance écourtée (veille de fête à New York) reste un repère valable, comme dans le backtest.
    Une fenêtre refusée par le courtier pendant la lecture se contrôle à part, dans step().
    """
    zone = _zone(market)
    today, current, previous = _sessions(closed, now, market)
    width = f"{market['bar_minutes']}min"
    start = datetime.combine(today, clock_time.fromisoformat(market["open"]), tzinfo=zone)
    absent = pd.date_range(start, closed.index[-1], freq=width).difference(current.index)
    if len(absent):
        return f"bougies manquantes aujourd'hui : {', '.join(f'{t:%H:%M}' for t in absent[:4])}{' …' if len(absent) > 4 else ''} ({len(absent)} sur {len(absent) + len(current)})"
    weekdays = int(np.busday_count(today - timedelta(days=HISTORY_DAYS - 1), today + timedelta(days=1)))
    days = len(set(closed.index.date))
    if days < MIN_SESSIONS * weekdays:
        return f"historique troué : {days} séances reçues pour {weekdays} jours ouvrés"
    if market.get("rule") == "open_drive":
        if not len(previous):
            return "pas de séance précédente dans l'historique"
        last = previous.index[-1]
        if (today - last.date()).days > MAX_BREAK_DAYS:
            return f"séance précédente trop ancienne ({last:%d/%m})"
        opening = datetime.combine(last.date(), clock_time.fromisoformat(market["open"]), tzinfo=zone)
        full = len(pd.date_range(opening, last, freq=width))
        if len(previous) < full:
            return f"séance précédente trouée ({last:%d/%m} : {len(previous)} bougies sur {full} jusqu'à {last:%H:%M})"
    return ""


def planned_size(client, market: dict, details: dict | None = None) -> dict:
    """Lecture seule : la taille que le bot prendrait maintenant sur ce marché, et ce qu'elle pèse en euros."""
    details = details or client.market(market["epic"])
    snap = details.get("snapshot") or {}
    price = (float(snap["bid"]) + float(snap["offer"])) / 2
    fx = demo.usd_per_eur(client, (details.get("instrument") or {}).get("currency", "USD"))
    size = demo.position_size(market, details, price, fx)
    return {"taille": size, "cours": round(price, 3), "change": round(fx, 4), "position_eur": round(size * price / fx),
            "plafond_ok": size * price <= market["max_notional"]}


def show_accounts(client, watched: set[str]) -> None:
    """Lecture seule : les comptes de l'identifiant par leur empreinte, celui de cette session et ses positions sur les
    marchés des bots. Aucune bascule vers un autre compte : chez IG elle invalide le jeton des autres sessions du même
    identifiant, donc celui d'un bot en séance (constaté le 26 décembre 2026)."""
    print("Comptes :", client.account_tags())
    print("Compte choisi pour les bots à règles :", client.account or "celui que le courtier ouvre par défaut")
    held = [p.get("market", {}).get("epic") for p in client.positions()]
    print("Compte de cette session :", client.active_account(), "| positions ouvertes :", len(held), "dont marchés des bots :", sorted(e for e in held if e in watched))


def decision_times(now: datetime, market: dict) -> list[datetime]:
    """Heures de décision du jour : chaque clôture de bougie, jusqu'à la clôture de la séance."""
    zone = _zone(market)
    day = pd.Timestamp(now).tz_convert(zone).date()
    start = datetime.combine(day, clock_time.fromisoformat(market["open"]), tzinfo=zone)
    end = datetime.combine(day, clock_time.fromisoformat(market["close"]), tzinfo=zone)
    return list(pd.date_range(start, end, freq=f"{market['bar_minutes']}min").to_pydatetime())[1:]


def guarded(client, market: dict, state: dict, info: dict, watch) -> dict:
    """Passe une nouvelle position par les protections (fast/guard.py). Un refus ramène la cible à zéro :
    pas d'ouverture, et une position en cours dans le même sens n'est jamais touchée."""
    held = demo.my_positions(client, market, state)
    current = 0.0 if not held else (1.0 if held[0]["position"]["direction"] == "BUY" else -1.0)
    if not info.get("target") or info["target"] == current:
        return info
    try:
        details = client.market(market["epic"])
        snap = details.get("snapshot") or {}
        bid, offer = float(snap["bid"]), float(snap["offer"])
        mid = (bid + offer) / 2
        refusal = watch.entry({"epic": market["epic"], "direction": info["target"], "notional_eur": planned_size(client, market, details)["position_eur"],
                               "spread_pct": (offer - bid) / mid * 100, "mid": mid})
    except Exception as exc:   # dans le doute, le mode « on » refuse ; le mode « observe » ne bloque jamais rien
        refusal = f"lecture impossible ({type(exc).__name__})" if watch.cfg["mode"] == "on" else ""
    return {**info, "target": 0.0, "reason": f"protections : {refusal}"} if refusal else info


def closing(moment: datetime, market: dict) -> bool:
    return pd.Timestamp(moment).tz_convert(_zone(market)).time() >= clock_time.fromisoformat(market["close"])


def step(client, market: dict, state_dir: Path, moment: datetime, clock, sleep, watch=None) -> bool:
    """Une décision sur un marché, ordres compris. watch : les protections, ou None quand elles sont coupées.
    Rend vrai si les cours ont pu être lus."""
    expected = pd.Timestamp(moment) - pd.Timedelta(minutes=market["bar_minutes"])
    state = demo.load_state(state_dir)
    info = {"target": None, "bar": None, "reason": "aucune donnée"}
    for _ in range(1 if closing(moment, market) else 8):  # la bougie met quelques secondes à être publiée ; à la clôture tout ferme, quels que soient les cours
        refused = sum((getattr(client, "misses", None) or {}).values())
        try:
            info = decide(session_bars(client, market, clock()), clock(), market, expected_bar=expected)
        except Exception as exc:   # coupure réseau comprise : une lecture ratée ne doit pas arrêter la séance, surtout position ouverte
            info = {"target": None, "bar": None, "reason": f"{type(exc).__name__} {exc}"}
        if info["target"] is not None and sum((getattr(client, "misses", None) or {}).values()) > refused:
            # Le courtier a refusé une fenêtre de cette lecture : elle est passée pour vide, l'historique est peut-être troué.
            info = {**info, "target": None, "reason": "une fenêtre de l'historique refusée par le courtier pendant la lecture"}
        if info["target"] is not None:
            break
        sleep(10)
    if info.get("vu") or info["target"] is None:   # ce que la règle a reçu, pour pouvoir relire une décision après coup
        empty = getattr(client, "misses", None)
        print(f"{market['epic']} | bougies reçues : {info.get('vu') or 'aucune'} | fenêtre de {getattr(client, 'window_bars', '?')} bougies"
              + (f" | réponses vides : {empty}" if empty else "") + (f" | réponses décalées relues : {client.shifted}" if getattr(client, "shifted", 0) else "")
              + (f" | {info['reason']}" if info["target"] is None else ""))
    if info["target"] == 0.0 and info.get("bar") is None and state["deals"]:
        # Aucune bougie du jour alors que le bot tient une position : c'est l'historique qui manque, pas la séance.
        info = {**info, "target": None, "reason": "cours du jour illisibles, position gardée"}
    if closing(moment, market):
        info = {**info, "target": 0.0, "reason": "fin de séance"}
    for wait in (30, 60, 120, 240, 0) if closing(moment, market) else (0,):   # à la clôture, le bot insiste : après elle plus rien ne ferme avant le lendemain
        try:
            if watch is not None:
                info = guarded(client, market, state, info, watch)
            before = set(state["deals"])
            demo.sync(client, market, state, state_dir, clock(), info)
            for deal in set(state["deals"]) - before if watch is not None else ():
                entry = state["deals"][deal]
                watch.filled(market["epic"], 1.0 if entry["direction"] == "BUY" else -1.0, info["close"], entry["level"])
        except Exception as exc:
            demo.log(state_dir, clock(), market, info, "erreur", note=f"{type(exc).__name__} {exc}")
        if not wait or not demo.engaged(state):
            break
        sleep(wait)
    return info.get("bar") is not None or info.get("reason") == "pas de bougie de séance aujourd'hui"


def run_session(client, markets: list[dict], root: Path = STATE_ROOT, until: clock_time | None = None,
                clock=lambda: datetime.now(PARIS), sleep=time.sleep, watch=None) -> int:
    """Suit les séances du jour. Rend 1, pour que le passage finisse rouge, si aucune décision n'a pu lire les cours
    ou si une position reste ouverte après la clôture de son marché."""
    now = clock()
    if now.weekday() >= 5:
        print("Week-end : pas de séance")
        return 0
    events = sorted(((moment, market) for market in markets for moment in decision_times(now, market)), key=lambda e: e[0])
    if events and now < events[0][0] - pd.Timedelta(minutes=EARLY_MINUTES):
        # Un passage lancé des heures trop tôt serait coupé par la limite de durée en pleine séance : il s'arrête là.
        print(f"Lancé trop tôt ({now:%H:%M}, première décision à {events[0][0]:%H:%M}) : rien à faire")
        return 0
    read = []
    for moment, market in events:
        if until is not None and pd.Timestamp(moment).tz_convert(PARIS).time() > until:
            break
        now = clock()
        if now > moment + pd.Timedelta(minutes=5) and not (closing(moment, market) and demo.engaged(demo.load_state(root / market["epic"]))):
            continue  # décision déjà passée : on attend la suivante, sauf une clôture qui laisserait une position ouverte
        if now < moment:
            sleep((moment - now).total_seconds() + 5)
        read.append(step(client, market, root / market["epic"], moment, clock, sleep, watch))
    left = [m["epic"] for m in markets if closing(clock(), m) and demo.engaged(demo.load_state(root / m["epic"]))]
    if left:
        print("Positions encore ouvertes après la clôture :", left)
    if read and not any(read):
        print("Aucune décision n'a pu lire les cours pendant ce passage")
    return int(bool(left) or bool(read and not any(read)))


def flatten(client, markets: list[dict], root: Path, now: datetime) -> list[str]:
    """Ferme les positions ouvertes par ce bot. Rend les marchés où il en reste une."""
    failed = []
    for market in markets:
        state_dir = root / market["epic"]
        state = demo.load_state(state_dir)
        try:   # une panne sur un marché n'empêche pas de fermer les suivants
            demo.close_all(client, market, state, state_dir, now, {"bar": None, "target": 0.0}, note="fermeture demandée")
        except Exception as exc:
            print(market["epic"], ": fermeture impossible,", type(exc).__name__, exc)
        if demo.engaged(state):
            failed.append(market["epic"])
    if failed:
        print("Positions restées ouvertes :", failed)
    return failed


def evening(client, markets: list[dict], root: Path, now: datetime, watched: set[str]) -> int:
    """Fin de journée : ce que la tâche du soir faisait à la main. Une position oubliée par la séance est fermée, le compte
    est relu, et le solde de chaque marché est noté dans soirs.json. Rend 1 s'il reste une position ou si le compte est illisible.
    Une position d'un marché des bots laissée dans « restantes » empêche le lancement du lendemain (fast/lancer.py)."""
    left = [m for m in markets if demo.engaged(demo.load_state(root / m["epic"]))]
    failed = flatten(client, left, root, now) if left else []
    try:
        held, unread = sorted(e for p in client.positions() if (e := p["market"]["epic"]) in watched), ""
    except Exception as exc:
        held, unread = [], f"{type(exc).__name__} {exc}"
    evenings = read_json(root / "soirs.json")
    evenings[f"{now:%Y-%m-%d}"] = {"realise_eur": {m["epic"]: demo.load_state(root / m["epic"])["realized_eur"] for m in markets},
                                   "fermees_apres_coup": [m["epic"] for m in left], "restantes": sorted({*failed, *held}), "compte_illisible": unread}
    write_json(root / "soirs.json", evenings)
    print("Soir :", evenings[f"{now:%Y-%m-%d}"])
    return int(bool(failed or held or unread))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "soir", "flatten"], default="check")
    parser.add_argument("--until", help="dernière décision à traiter, heure de Paris (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_ROOT))
    args = parser.parse_args()
    markets = load_markets(today=date.max if args.mode == "check" else None)   # la lecture montre aussi les marchés pas encore démarrés
    root = Path(args.state_dir)
    client = client_from_env(folder=root / "bougies")   # bougies gardées d'un passage à l'autre : 10 000 points d'historique par semaine
    now = datetime.now(PARIS)
    watched = {"US500", *(m["epic"] for m in markets)}
    if args.mode == "session":
        return run_session(client, markets, root, clock_time.fromisoformat(args.until) if args.until else None,
                           watch=protections.start(client, root))   # en démo elles observent sans bloquer (fast/protections.yaml)
    if args.mode == "soir":
        return evening(client, markets, root, now, watched)
    if args.mode == "flatten":
        return int(bool(flatten(client, markets, root, now)))
    show_accounts(client, watched)
    for market in markets:
        bars = session_bars(client, market, now)
        info = decide(bars, now, market)
        shown = {k: (f"{v:%Y-%m-%d %H:%M}" if k == "bar" and v is not None else v) for k, v in info.items()}
        print(market["epic"], "| règle :", market["rule"], "| décision :", shown, "| positions du bot :", len(demo.my_positions(client, market, demo.load_state(root / market["epic"]))))
        print("   taille prévue :", planned_size(client, market))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

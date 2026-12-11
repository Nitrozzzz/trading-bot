"""Bot complet, en démo : plusieurs marchés, chacun avec sa règle et sa séance.

Usage : python -m fast.engine --mode check|session|flatten [--until HH:MM]

  check    lecture seule : décision du moment sur chaque marché, aucun ordre
  session  suit les séances du jour : une décision à chaque clôture de bougie
           de chaque marché, tout fermé à la clôture de sa séance
  flatten  ferme les positions ouvertes par ce bot

--until est une heure de Paris. Ce bot est séparé du test de base
(fast/demo.py) : autres marchés, autres dossiers d'état sous fast/state/v2/.
"""

from __future__ import annotations

import argparse
import os
import time
from datetime import date, datetime, time as clock_time
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from . import demo, guard as protections, rules, scan
from .capital import CapitalClient, CapitalError

PARIS = ZoneInfo("Europe/Paris")
STATE_ROOT = demo.ROOT / "state" / "v2"
MARKETS_FILE = demo.ROOT / "markets.yaml"
EARLY_MINUTES = 120   # un passage ne démarre pas plus tôt que cela avant la première décision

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
    "open_drive": lambda bars, market: scan.open_drive(bars, flat_last=False),
    "range_breakout": lambda bars, market: scan.range_breakout(bars, market.get("range_bars", 1), flat_last=False),
}


def load_markets(path: Path = MARKETS_FILE, base_epic: str | None = None, today: date | None = None) -> list[dict]:
    """Marchés du bot complet, réglages par défaut fusionnés. Refuse le marché du
    test de base. Un marché daté (`start`) n'est pas pris avant ce jour-là."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    reserved = base_epic if base_epic is not None else demo.load_config()["epic"]
    today = today or datetime.now(PARIS).date()
    markets = []
    for row in data.get("markets") or []:
        market = {**data.get("defaults", {}), **row}
        if market.get("start") and today < date.fromisoformat(str(market["start"])):
            continue
        if market["epic"] == reserved:
            raise CapitalError(f"{reserved} est réservé au test de base")
        if market.setdefault("rule", "noise_area") not in RULES:
            raise CapitalError(f"{market['epic']} : règle inconnue ({market['rule']})")
        if (market.get("exit") or "zone") not in EXITS:
            raise CapitalError(f"{market['epic']} : sortie inconnue ({market['exit']})")
        markets.append(market)
    return markets


def _zone(market: dict) -> ZoneInfo:
    return ZoneInfo(market["zone"])


def session_bars(client, market: dict, now: datetime, days: int = 35) -> pd.DataFrame:
    """Bougies de la séance locale du marché sur les derniers jours."""
    end = pd.Timestamp(now).tz_convert("UTC")
    raw = client.candles(market["epic"], market["resolution"], end - pd.Timedelta(days=days), end)
    if raw.empty:
        return raw
    return raw.tz_convert(_zone(market)).between_time(market["open"], market["last_bar"])


def decide(bars: pd.DataFrame, now: datetime, market: dict, expected_bar: pd.Timestamp | None = None) -> dict:
    """Même décision que le test de base (demo.decide), sur la séance propre au marché."""
    width = pd.Timedelta(minutes=market["bar_minutes"])
    closed = bars[bars.index + width <= pd.Timestamp(now)] if len(bars) else bars
    if closed.empty or closed.index[-1].date() != pd.Timestamp(now).tz_convert(_zone(market)).date():
        return {"target": 0.0, "bar": None, "reason": "pas de bougie de séance aujourd'hui"}
    last = closed.index[-1]
    info = {"bar": last, "close": float(closed["close"].iloc[-1])}
    if expected_bar is not None and last != expected_bar:
        return {**info, "target": None, "reason": f"bougie de {expected_bar:%H:%M} pas encore publiée"}
    name = market.get("rule", "noise_area")
    bounds = rules.noise_bounds(closed, market["lookback_days"]).iloc[-1] if name == "noise_area" else None
    if bounds is not None:
        info.update(upper=float(bounds["upper"]), lower=float(bounds["lower"]))
    if last.time() >= clock_time.fromisoformat(market["last_bar"]):
        return {**info, "target": 0.0, "reason": "fin de séance"}
    if bounds is not None and pd.isna(bounds["upper"]):
        return {**info, "target": 0.0, "reason": "historique insuffisant"}
    return {**info, "target": float(RULES[name](closed, market).iloc[-1]), "reason": ""}


def planned_size(client, market: dict) -> dict:
    """Lecture seule : la taille que le bot prendrait maintenant sur ce marché, et ce qu'elle pèse en euros."""
    details = client.market(market["epic"])
    snap = details.get("snapshot") or {}
    price = (float(snap["bid"]) + float(snap["offer"])) / 2
    fx = demo.usd_per_eur(client, (details.get("instrument") or {}).get("currency", "USD"))
    size = demo.position_size(market, details, price, fx)
    return {"taille": size, "cours": round(price, 3), "change": round(fx, 4), "position_eur": round(size * price / fx),
            "plafond_ok": size * price <= market["max_notional"]}


def last_sessions(bars: pd.DataFrame, count: int = 3) -> list[dict]:
    """Lecture seule : les dernières séances telles que la règle les voit (première et dernière bougie, clôtures).
    Sert à vérifier les repères d'une règle : clôture de la veille, première bougie du jour."""
    rows = []
    for a, b in scan._day_slices(bars.index)[-count:]:
        rows.append({"jour": f"{bars.index[a]:%Y-%m-%d}", "bougies": b - a, "premiere": f"{bars.index[a]:%H:%M}", "derniere": f"{bars.index[b - 1]:%H:%M}",
                     "cloture_premiere": round(float(bars["close"].iloc[a]), 4), "cloture_derniere": round(float(bars["close"].iloc[b - 1]), 4)})
    return rows


def show_accounts(client, keys: list[str], watched: set[str] | None = None) -> None:
    """Lecture seule : les comptes de l'identifiant par leur empreinte, celui que
    les bots utilisent, et un essai de bascule vers chacun. Aucun ordre.

    Deux bots sur deux comptes tournent en même temps : la bascule d'une
    session ne doit pas déplacer les autres. L'essai le vérifie. Pour chaque
    compte, seules les positions sur les marchés des bots sont nommées."""
    tags = client.account_tags()
    print("Comptes :", tags)
    print("Compte choisi pour les bots à règles :", client.account or "celui que Capital.com ouvre par défaut")
    mine = client.active_account()
    print("Compte de cette session :", mine)
    for row in tags:
        time.sleep(1.5)   # une connexion par seconde au plus
        try:
            other = CapitalClient(*keys, account=row["empreinte"])
            other.login()
            held = [p.get("market", {}).get("epic") for p in other.positions()]
            print("   bascule vers", row["empreinte"], ": possible" if other.active_account() == row["empreinte"] else ": la session reste ailleurs",
                  "| la première session n'a pas bougé :", client.active_account() == mine,
                  "| positions ouvertes :", len(held), "dont marchés des bots :", sorted(e for e in held if e in (watched or set())))
        except CapitalError as exc:
            print("   bascule vers", row["empreinte"], ": refusée,", exc)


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
        snap = client.market(market["epic"]).get("snapshot") or {}
        bid, offer = float(snap["bid"]), float(snap["offer"])
        mid = (bid + offer) / 2
        refusal = watch.entry({"epic": market["epic"], "direction": info["target"], "notional_eur": planned_size(client, market)["position_eur"],
                               "spread_pct": (offer - bid) / mid * 100, "mid": mid})
    except Exception as exc:   # dans le doute, le mode « on » refuse ; le mode « observe » ne bloque jamais rien
        refusal = f"lecture impossible ({type(exc).__name__})" if watch.cfg["mode"] == "on" else ""
    return {**info, "target": 0.0, "reason": f"protections : {refusal}"} if refusal else info


def step(client, market: dict, state_dir: Path, moment: datetime, clock, sleep, watch=None) -> None:
    """Une décision sur un marché, ordres compris. watch : les protections, ou None quand elles sont coupées."""
    expected = pd.Timestamp(moment) - pd.Timedelta(minutes=market["bar_minutes"])
    state = demo.load_state(state_dir)
    info = {"target": None, "bar": None, "reason": "aucune donnée"}
    for _ in range(8):  # la bougie met quelques secondes à être publiée
        try:
            info = decide(session_bars(client, market, clock()), clock(), market, expected_bar=expected)
        except CapitalError as exc:
            info = {"target": None, "bar": None, "reason": str(exc)}
        if info["target"] is not None:
            break
        sleep(10)
    if pd.Timestamp(moment).tz_convert(_zone(market)).time() >= clock_time.fromisoformat(market["close"]):
        info = {**info, "target": 0.0, "reason": "fin de séance"}
    try:
        if watch is not None:
            info = guarded(client, market, state, info, watch)
        before = set(state["deals"])
        demo.sync(client, market, state, state_dir, clock(), info)
        for deal in set(state["deals"]) - before if watch is not None else ():
            entry = state["deals"][deal]
            watch.filled(market["epic"], 1.0 if entry["direction"] == "BUY" else -1.0, info["close"], entry["level"])
    except CapitalError as exc:
        demo.log(state_dir, clock(), market, info, "erreur", note=str(exc))


def run_session(client, markets: list[dict], root: Path = STATE_ROOT, until: clock_time | None = None,
                clock=lambda: datetime.now(PARIS), sleep=time.sleep, watch=None) -> None:
    now = clock()
    if now.weekday() >= 5:
        print("Week-end : pas de séance")
        return
    events = sorted(((moment, market) for market in markets for moment in decision_times(now, market)), key=lambda e: e[0])
    if events and now < events[0][0] - pd.Timedelta(minutes=EARLY_MINUTES):
        # Un passage lancé des heures trop tôt serait coupé par la limite de durée en pleine séance : il s'arrête là.
        print(f"Lancé trop tôt ({now:%H:%M}, première décision à {events[0][0]:%H:%M}) : rien à faire")
        return
    for moment, market in events:
        if until is not None and pd.Timestamp(moment).tz_convert(PARIS).time() > until:
            break
        now = clock()
        if now > moment + pd.Timedelta(minutes=5):
            continue  # décision déjà passée : on attend la suivante
        if now < moment:
            sleep((moment - now).total_seconds() + 5)
        step(client, market, root / market["epic"], moment, clock, sleep, watch)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "flatten"], default="check")
    parser.add_argument("--until", help="dernière décision à traiter, heure de Paris (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_ROOT))
    args = parser.parse_args()
    markets = load_markets(today=date.max if args.mode == "check" else None)   # la lecture montre aussi les marchés pas encore démarrés
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return 1
    client = CapitalClient(*keys)
    root = Path(args.state_dir)
    now = datetime.now(PARIS)
    if args.mode == "check":
        show_accounts(client, keys, {demo.load_config()["epic"], "US500", *(m["epic"] for m in markets)})
    if args.mode == "session":
        run_session(client, markets, root, clock_time.fromisoformat(args.until) if args.until else None,
                    watch=protections.start(client, root))   # None en démo : protections coupées (fast/protections.yaml)
        return 0
    for market in markets:
        state_dir = root / market["epic"]
        state = demo.load_state(state_dir)
        if args.mode == "flatten":
            demo.close_all(client, market, state, state_dir, now, {"bar": None, "target": 0.0}, note="fermeture demandée")
            continue
        bars = session_bars(client, market, now)
        info = decide(bars, now, market)
        shown = {k: (f"{v:%Y-%m-%d %H:%M}" if k == "bar" and v is not None else v) for k, v in info.items()}
        print(market["epic"], "| règle :", market["rule"], "| décision :", shown, "| positions du bot :", len(demo.my_positions(client, market, state)))
        print("   séances vues :", last_sessions(bars))
        again = session_bars(client, market, datetime.now(PARIS))   # deux lectures de suite : les cours d'une bougie close ne devraient pas changer
        both = bars.index.intersection(again.index)
        moved = (bars.loc[both, "close"] - again.loc[both, "close"]).abs()
        print("   relecture :", len(both), "bougies communes,", int((moved > 0).sum()), "clôtures différentes, écart maximal", round(float(moved.max()), 4) if len(moved) else 0.0,
              "| signe de la règle par bougie aujourd'hui :", [int(v) for v in RULES[market["rule"]](bars, market).iloc[-last_sessions(bars, 1)[0]["bougies"]:]] if len(bars) else [])
        print("   taille prévue :", planned_size(client, market))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Bot complet, en démo : la règle de zone de bruit sur plusieurs marchés, chacun sur sa séance.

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
from datetime import datetime, time as clock_time
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from . import demo, rules
from .capital import CapitalClient, CapitalError

PARIS = ZoneInfo("Europe/Paris")
STATE_ROOT = demo.ROOT / "state" / "v2"
MARKETS_FILE = demo.ROOT / "markets.yaml"
EARLY_MINUTES = 120   # un passage ne démarre pas plus tôt que cela avant la première décision


def load_markets(path: Path = MARKETS_FILE, base_epic: str | None = None) -> list[dict]:
    """Marchés du bot complet, réglages par défaut fusionnés. Refuse le marché du test de base."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    reserved = base_epic if base_epic is not None else demo.load_config()["epic"]
    markets = []
    for row in data.get("markets") or []:
        market = {**data.get("defaults", {}), **row}
        if market["epic"] == reserved:
            raise CapitalError(f"{reserved} est réservé au test de base")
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
    bounds = rules.noise_bounds(closed, market["lookback_days"]).iloc[-1]
    info.update(upper=float(bounds["upper"]), lower=float(bounds["lower"]))
    if last.time() >= clock_time.fromisoformat(market["last_bar"]):
        return {**info, "target": 0.0, "reason": "fin de séance"}
    if pd.isna(bounds["upper"]):
        return {**info, "target": 0.0, "reason": "historique insuffisant"}
    target = float(rules.noise_area(closed, market["lookback_days"], flat_overnight=False).iloc[-1])
    return {**info, "target": target, "reason": ""}


def decision_times(now: datetime, market: dict) -> list[datetime]:
    """Heures de décision du jour : chaque clôture de bougie, jusqu'à la clôture de la séance."""
    zone = _zone(market)
    day = pd.Timestamp(now).tz_convert(zone).date()
    start = datetime.combine(day, clock_time.fromisoformat(market["open"]), tzinfo=zone)
    end = datetime.combine(day, clock_time.fromisoformat(market["close"]), tzinfo=zone)
    return list(pd.date_range(start, end, freq=f"{market['bar_minutes']}min").to_pydatetime())[1:]


def step(client, market: dict, state_dir: Path, moment: datetime, clock, sleep) -> None:
    """Une décision sur un marché, ordres compris."""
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
        demo.sync(client, market, state, state_dir, clock(), info)
    except CapitalError as exc:
        demo.log(state_dir, clock(), market, info, "erreur", note=str(exc))


def run_session(client, markets: list[dict], root: Path = STATE_ROOT, until: clock_time | None = None,
                clock=lambda: datetime.now(PARIS), sleep=time.sleep) -> None:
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
        step(client, market, root / market["epic"], moment, clock, sleep)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "flatten"], default="check")
    parser.add_argument("--until", help="dernière décision à traiter, heure de Paris (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_ROOT))
    args = parser.parse_args()
    markets = load_markets()
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return 1
    client = CapitalClient(*keys)
    root = Path(args.state_dir)
    now = datetime.now(PARIS)
    if args.mode == "session":
        run_session(client, markets, root, clock_time.fromisoformat(args.until) if args.until else None)
        return 0
    for market in markets:
        state_dir = root / market["epic"]
        state = demo.load_state(state_dir)
        if args.mode == "flatten":
            demo.close_all(client, market, state, state_dir, now, {"bar": None, "target": 0.0}, note="fermeture demandée")
            continue
        info = decide(session_bars(client, market, now), now, market)
        shown = {k: (f"{v:%Y-%m-%d %H:%M}" if k == "bar" and v is not None else v) for k, v in info.items()}
        print(market["epic"], "| décision :", shown, "| positions du bot :", len(demo.my_positions(client, market, state)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

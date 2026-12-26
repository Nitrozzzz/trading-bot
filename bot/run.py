"""Passage du bot : état des comptes, coupe-circuit, rééquilibrage hebdomadaire, rapport.

Lancement : python -m bot.run [--force] [--dry-run] [--resume]
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from pathlib import Path

import requests

from . import data
from .brokers import BitvavoBroker, BrokerError, PaperBroker, Trading212Broker
from .config import ROOT, load_config
from .models import Account, Fill, Order
from .portfolio import cap_buys, plan_orders
from .report import write_report
from .state import load_state, log_equity, log_fill, save_state
from .strategy import target_weights

UNSETTLED = {"pending", "rejected", "error"}


class LiveLockError(RuntimeError):
    pass


def bot_capital(account: Account, budget: float | None, own: float) -> tuple[float, float, float]:
    """Valeur du bot sur un compte, capital qu'il peut placer (plafonné au budget), liquidités qu'il peut engager.
    `own` : l'argent du bot sur ce compte (own_cash). Le reste du compte ne comble pas ses pertes."""
    invested = account.invested
    mine = max(0.0, min(account.cash + account.reserved, own))
    room = mine if budget is None else min(mine, max(0.0, budget - invested))
    return invested + mine, invested + room, min(room, account.cash)


def own_cash(state: dict, broker: str, account: Account, budget: float | None) -> float:
    """Argent du bot sur ce compte : son budget, achats déduits et ventes ajoutées. Sans budget, tout le compte est à lui.

    Achats et ventes se lisent dans les quantités que le courtier annonce, au prix du moment : un ordre en attente,
    refusé ou sans réponse ne compte que si la position a vraiment bougé.
    shortcut: une vente exécutée entre deux passages compte au prix de la dernière lecture, et les frais ne comptent
    pas ; prendre les montants des ordres si le budget grossit. Une division du titre passe pour un achat."""
    if budget is None:
        return account.cash + account.reserved
    now = {aid: [p.quantity, p.price] for aid, p in account.positions.items()}
    book = state.setdefault("ledger", {}).setdefault(broker, {"spent": min(budget, account.invested), "held": now})
    for aid in {*book["held"], *now}:
        before, last_price = book["held"].get(aid, (0.0, 0.0))
        quantity, price = now.get(aid, (0.0, last_price))
        book["spent"] += (quantity - before) * price
    book["held"] = now
    return budget - book["spent"]


def safe_execute(broker, order: Order, price_hint: float) -> Fill:
    """Un appel qui casse en route devient un ordre au sort inconnu, jamais un plantage."""
    try:
        return broker.execute(order, price_hint)
    except (BrokerError, requests.RequestException) as exc:
        return Fill(order, "error", message=str(exc)[:200])


def iso_week(day: dt.date) -> str:
    year, week, _ = day.isocalendar()
    return f"{year}-W{week:02d}"


def build_broker(cfg: dict, broker: str, sleeve: dict, prices: dict[str, float], state_dir: Path, env: dict):
    mode = cfg["mode"][broker]
    budget = (cfg.get("budget_eur") or {}).get(broker)
    cost_rate = float(sleeve.get("cost_bps", 0)) / 10_000

    if mode == "paper":
        return PaperBroker(broker, state_dir / f"paper_{broker}.json", prices, budget or 100.0, cost_rate)
    if mode == "live" and env.get("LIVE_TRADING") != "yes":
        raise LiveLockError(
            f"{broker} est en mode réel mais la variable LIVE_TRADING ne vaut pas 'yes' : aucun ordre"
        )
    if broker == "t212":
        key, secret = env.get("T212_API_KEY"), env.get("T212_API_SECRET")
        if not key or not secret:
            raise BrokerError("secrets T212_API_KEY et T212_API_SECRET absents")
        return Trading212Broker(key, secret, mode, sleeve["assets"], state_dir / "t212_instruments.json")
    key, secret = env.get("BITVAVO_API_KEY"), env.get("BITVAVO_API_SECRET")
    if not key or not secret:
        raise BrokerError("secrets BITVAVO_API_KEY et BITVAVO_API_SECRET absents")
    return BitvavoBroker(key, secret, sleeve["assets"], cfg.get("bitvavo", {}).get("operator_id", 1))


def run(
    cfg: dict,
    state_dir: Path,
    now: dt.datetime,
    env: dict,
    force: bool = False,
    dry_run: bool = False,
    resume: bool = False,
    price_loader=data.sleeve_prices,
    broker_factory=build_broker,
) -> int:
    """Renvoie 0 si tout s'est bien passé, 1 s'il faut regarder (erreur ou coupe-circuit)."""
    today = now.date()
    risk = cfg["risk"]
    state = load_state(state_dir, cfg["mode"], now)
    notes: list[str] = []
    problems = 0

    # 1. Cours, signaux et comptes de chaque poche.
    sleeves: dict[str, dict] = {}
    for name, sleeve in cfg["sleeves"].items():
        broker_name = sleeve["broker"]
        ctx = {"sleeve": sleeve, "broker_name": broker_name, "ok": False}
        sleeves[name] = ctx
        try:
            prices = price_loader(sleeve, today)
            data.check_freshness(prices, today, int(risk["max_data_age_days"]))
            ctx["last"] = data.last_prices(prices)
            ctx["weights"], ctx["signals"] = target_weights(
                prices, sleeve, cfg["strategy"], float(risk.get("cash_buffer", 0.0))
            )
            ctx["broker"] = broker_factory(cfg, broker_name, sleeve, ctx["last"], state_dir, env)
            ctx["account"] = ctx["broker"].account()
            # Un achat du bot attend encore l'ouverture : son argent est déjà engagé, et il faudra vendre ce qu'il rapporte.
            ctx["waiting"] = ctx["account"].reserved > 0 and bool(
                ctx["broker"].pending_tickers() & set(ctx["broker"].tickers().values()))
            held = state.get("ledger", {}).get(broker_name, {}).get("held", {})
            gone = [a for a, (quantity, price) in held.items() if a not in ctx["weights"] and quantity * price >= risk["min_trade_eur"]]
            if gone:   # le bot le croirait vendu, l'oublierait et rachèterait autant avec l'argent hors budget
                raise BrokerError(f"{', '.join(gone)} encore détenu mais retiré de la configuration : "
                                  "le remettre dans assets, sans part, et le bot le vendra")
            # Un actif que le courtier ne cote pas reste hors du portefeuille, sans bloquer les autres.
            listed = getattr(ctx["broker"], "tickers", None)
            if callable(listed):
                for aid in sorted(set(ctx["weights"]) - set(listed())):
                    if ctx["weights"][aid] > 0:
                        notes.append(f"{aid} introuvable chez {broker_name} : laissé de côté")
                    ctx["weights"][aid] = 0.0
            budget = (cfg.get("budget_eur") or {}).get(broker_name)
            there = [a for a, p in ctx["account"].positions.items() if p.value >= risk["min_trade_eur"]]
            fresh = not state.get("started") and broker_name not in state.get("ledger", {})
            if there and fresh and budget is not None and cfg["mode"][broker_name] != "paper":
                # premier contact avec un vrai compte : le bot prendrait ces lignes pour les siennes et pourrait les vendre.
                # Un portefeuille simulé, lui, ne contient que les achats du bot.
                raise BrokerError(f"{', '.join(there)} déjà détenu sur le compte avant le premier achat du bot : "
                                  "le vendre à la main ou le retirer de assets")
            ctx["value"], ctx["capital"], ctx["cash"] = bot_capital(
                ctx["account"], budget, own_cash(state, broker_name, ctx["account"], budget)
            )
            ctx["ok"] = True
        except (data.DataError, BrokerError, LiveLockError, KeyError, requests.RequestException) as exc:
            problems += 1
            notes.append(f"Poche {name} ignorée : {exc}")

    ready = {n: c for n, c in sleeves.items() if c["ok"]}
    all_ready = len(ready) == len(sleeves)
    total = sum(c["value"] for c in ready.values())
    min_trade, triggered = float(risk["min_trade_eur"]), False
    trial = "[essai] " if dry_run else ""   # un passage à blanc n'arrête rien, ne vend rien, ne relance rien : le rapport le dit

    # 2. Suivi du plus haut et coupe-circuit. Sans la vue complète des comptes,
    #    le total est faux : on ne juge pas la perte ce jour-là.
    #    Le coupe-circuit se mesure contre la mise, pas contre le plus haut : le
    #    backtest montre qu'un seuil sous le plus haut coupe le bot en plein
    #    marché normal dès que la crypto a monté.
    if resume and state.get("halted") and all_ready:
        # Relance après un coupe-circuit : la mise de référence repart de la valeur du jour, même si une mise est déclarée.
        state.update(halted=False, halt_reason="", selling=[], stake=round(total, 2), stake_declared=risk.get("deposited_eur"))
        notes.append(trial + "Bot relancé à la main après un arrêt.")
    if all_ready and total > 0:
        if not state.get("started"):
            state["started"] = today.isoformat()
            state["initial_equity"] = round(total, 2)
        declared = risk.get("deposited_eur")
        if declared and declared != state.get("stake_declared"):
            state["stake_declared"] = declared
            state["stake"] = float(declared)
        if not state.get("stake"):
            state["stake"] = round(total, 2)
        state["peak_equity"] = max(float(state.get("peak_equity") or 0.0), total)
        floor = float(risk["kill_switch_floor"]) * float(state["stake"])
        if not state["halted"] and total <= floor:
            state["halted"] = triggered = True
            state["selling"] = [ctx["broker_name"] for ctx in ready.values()]
            state["halt_reason"] = trial + (
                f"coupe-circuit du {today.isoformat()} : valeur de {total:.2f} € passée sous le plancher "
                f"de {floor:.2f} € ({float(risk['kill_switch_floor']) * 100:.0f} % de la mise)"
            )
            notes.append(trial + "Coupe-circuit déclenché : le bot vend tout et attend une relance manuelle.")
            problems += 1

    # Coupe-circuit : chaque passage retente les ventes d'un compte jusqu'à le relire vide (partie 4). Ensuite le bot
    # n'y touche plus, même si une ligne est rachetée à la main.
    selling = [] if dry_run else [(n, c) for n, c in ready.items() if c["broker_name"] in state.get("selling", [])]
    for name, ctx in selling:
        for pos in ctx["account"].positions.values():
            if pos.value < min_trade and not triggered:
                continue   # poussière invendable : essayée une fois, sans insister
            order = Order(name, pos.asset_id, "sell", pos.value, close=True, reason="coupe-circuit")
            fill = safe_execute(ctx["broker"], order, pos.price)
            log_fill(state_dir, now, ctx["broker_name"], ctx["broker"].mode, fill)
            ctx["traded"] = True
            if fill.status != "filled":
                problems += 1
                notes.append(f"{name} : vente de {pos.asset_id} {fill.status} ({fill.message}), nouvel essai au prochain passage")

    # 3. Rééquilibrage hebdomadaire, poche par poche.
    week = iso_week(today)
    if not state["halted"]:
        for name, ctx in ready.items():
            sleeve = ctx["sleeve"]
            done = state["last_rebalance"].get(name) == week
            market_open = sleeve["broker"] != "t212" or today.weekday() < 5
            if (done and not force) or not market_open:
                continue
            if ctx["waiting"]:
                problems += 1
                notes.append(f"{name} : un achat est encore en attente, rééquilibrage reporté")
                continue
            cost_rate = float(sleeve.get("cost_bps", 0)) / 10_000
            orders = plan_orders(
                name, ctx["weights"], ctx["capital"], ctx["account"].values(), ctx["cash"], risk, cost_rate
            )
            orders = cap_buys(orders, float(risk["max_daily_buys_eur"]))
            if dry_run:
                for o in orders:
                    notes.append(f"[essai] {name} : {o.side} {o.asset_id} {o.value_eur:.2f} € ({o.reason})")
                continue

            clean = True
            for order in orders:
                if order.side == "buy" and not clean:
                    notes.append(f"{name} : achat de {order.asset_id} reporté, un ordre n'est pas soldé")
                    continue
                fill = safe_execute(ctx["broker"], order, ctx["last"].get(order.asset_id, 0.0))
                log_fill(state_dir, now, ctx["broker_name"], ctx["broker"].mode, fill)
                ctx["traded"] = True
                if fill.status in UNSETTLED or (fill.status == "skipped" and order.side == "sell"):
                    clean = False
                    problems += 1
                    notes.append(f"{name} : ordre {order.side} {order.asset_id} {fill.status} ({fill.message})")
                    if fill.status == "error":
                        break  # sort inconnu : plus aucun ordre sur ce compte aujourd'hui
            if clean:
                state["last_rebalance"][name] = week

    # 4. Photo des comptes après les ordres, journal de valeur et rapport.
    snapshot: dict[str, dict] = {}
    for name, ctx in ready.items():
        try:
            # Sans ordre passé, la photo du début de passage est encore juste.
            account = ctx["broker"].account() if ctx.get("traded") else ctx["account"]
            if not ctx["waiting"] and not any(p.value >= min_trade for p in account.positions.values()):
                state["selling"] = [b for b in state.get("selling", []) if b != ctx["broker_name"]]
        except (BrokerError, requests.RequestException) as exc:
            problems += 1
            notes.append(f"Relecture du compte {ctx['broker_name']} impossible : {exc}")
            account = ctx["account"]
        budget = (cfg.get("budget_eur") or {}).get(ctx["broker_name"])
        value, *_ = bot_capital(account, budget, own_cash(state, ctx["broker_name"], account, budget))
        snapshot[ctx["broker_name"]] = {
            "capital": value,
            "cash": value - account.invested,
            "positions": account.positions,
            "signals": ctx["signals"],
            "weights": ctx["weights"],
        }

    state["last_run"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    if not dry_run:
        if all_ready:
            log_equity(state_dir, today, {b: s["capital"] for b, s in snapshot.items()})
        save_state(state_dir, state)
    print(write_report(state_dir, now, cfg, state, snapshot, notes))
    return 1 if problems else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Passage du bot de trading")
    parser.add_argument("--force", action="store_true", help="rééquilibrer même si la semaine est déjà faite")
    parser.add_argument("--dry-run", action="store_true", help="calculer les ordres sans les passer")
    parser.add_argument("--resume", action="store_true", help="relancer le bot après un coupe-circuit")
    parser.add_argument("--state-dir", default=str(ROOT / "state"))
    args = parser.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    return run(
        load_config(), Path(args.state_dir), now, dict(os.environ), args.force, args.dry_run, args.resume
    )


if __name__ == "__main__":
    sys.exit(main())

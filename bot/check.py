"""Vérifications sans aucun ordre : cours, correspondance des instruments, accès aux comptes.

Lancement : python -m bot.check
"""

from __future__ import annotations

import datetime as dt
import os
import sys
from pathlib import Path

import requests

from . import data
from .brokers import BrokerError
from .config import ROOT, load_config
from .run import LiveLockError, bot_capital, build_broker, own_cash


def main() -> int:
    cfg = load_config()
    env = dict(os.environ)
    today = dt.datetime.now(dt.timezone.utc).date()
    state_dir = Path(env.get("BOT_CHECK_DIR") or ROOT / "state" / "check")
    failures = 0

    for name, sleeve in cfg["sleeves"].items():
        broker_name = sleeve["broker"]
        mode = cfg["mode"][broker_name]
        print(f"\n== Poche {name} ({broker_name}, mode {mode}) ==")
        try:
            prices = data.sleeve_prices(sleeve, today)
            data.check_freshness(prices, today, int(cfg["risk"]["max_data_age_days"]))
        except data.DataError as exc:
            print(f"ECHEC cours : {exc}")
            failures += 1
            continue
        for asset in sleeve["assets"]:
            series = prices[asset["id"]].dropna()
            print(
                f"  {asset['id']:<7} {len(series):>5} cours, du {series.index[0].date()} "
                f"au {series.index[-1].date()}, dernier {series.iloc[-1]:.4f}"
            )

        if mode == "paper":
            print("  compte simulé : rien à vérifier côté courtier")
            continue
        try:
            broker = build_broker(cfg, broker_name, sleeve, data.last_prices(prices), state_dir, env)
            if broker_name == "t212":
                tickers = broker.tickers()
                for asset in sleeve["assets"]:
                    print(f"  {asset['id']:<7} {asset['isin']} -> {tickers.get(asset['id'], 'INTROUVABLE')}")
                    failures += asset["id"] not in tickers
            account = broker.account()
            budget = (cfg.get("budget_eur") or {}).get(broker_name)
            _, capital, cash = bot_capital(account, budget, own_cash({}, broker_name, account, budget))
            print(f"  liquidités du compte : {account.cash:.2f} EUR")
            print(f"  capital géré par le bot, pertes passées non déduites : {capital:.2f} EUR, dont {cash:.2f} EUR de liquidités")
            for aid, pos in account.positions.items():
                print(f"  position {aid} : {pos.quantity:.6f} pour {pos.value:.2f} EUR")
        except (BrokerError, LiveLockError, requests.RequestException) as exc:
            print(f"ECHEC courtier : {exc}")
            failures += 1

    print("\nTout est en ordre." if not failures else f"\n{failures} point(s) à corriger.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

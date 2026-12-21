"""Courtier simulé : mêmes ordres que le réel, exécutés sur un portefeuille fictif."""

from __future__ import annotations

import json
from pathlib import Path

from ..models import Account, Fill, Order, Position


class PaperBroker:
    mode = "paper"

    def __init__(
        self,
        name: str,
        state_path: Path | None,   # None : portefeuille en mémoire, pour le backtest
        prices: dict[str, float],
        initial_cash: float,
        cost_rate: float,
    ):
        self.name = name
        self.state_path = state_path
        self.prices = prices
        self.cost_rate = cost_rate
        if state_path and state_path.exists():
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
            self.cash = float(data["cash"])
            self.quantities = {k: float(v) for k, v in data["quantities"].items()}
        else:
            self.cash = float(initial_cash)
            self.quantities = {}

    def save(self) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"cash": round(self.cash, 6), "quantities": self.quantities}
        self.state_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    def account(self) -> Account:
        positions = {}
        for aid, qty in self.quantities.items():
            if qty <= 0:
                continue
            price = self.prices.get(aid)
            if price is None:
                raise KeyError(f"pas de prix pour {aid} dans le courtier simulé {self.name}")
            positions[aid] = Position(aid, qty, price, qty * price)
        return Account(cash=self.cash, positions=positions)

    def execute(self, order: Order, price_hint: float) -> Fill:
        fill = self.fill(order, self.prices.get(order.asset_id) or price_hint)
        if fill.status == "filled":
            self.save()
        return fill

    def fill(self, order: Order, price: float) -> Fill:
        """Exécute au prix donné, frais déduits, sans rien écrire sur le disque."""
        if not price or price <= 0:
            return Fill(order, "error", message="prix inconnu")
        held = self.quantities.get(order.asset_id, 0.0)

        if order.side == "buy":
            value = min(order.value_eur, self.cash)
            if value <= 0:
                return Fill(order, "skipped", message="liquidités insuffisantes")
            fee = value * self.cost_rate
            qty = (value - fee) / price
            self.cash -= value
            self.quantities[order.asset_id] = held + qty
        else:
            qty = held if order.close else min(held, order.value_eur / price)
            if qty <= 0:
                return Fill(order, "skipped", message="aucune position à vendre")
            value = qty * price
            fee = value * self.cost_rate
            self.cash += value - fee
            remaining = held - qty
            if remaining <= 1e-12:
                self.quantities.pop(order.asset_id, None)
            else:
                self.quantities[order.asset_id] = remaining

        return Fill(order, "filled", quantity=qty, price=price, value_eur=value, fee_eur=fee)

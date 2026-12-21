from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Position:
    asset_id: str
    quantity: float
    price: float  # dernier prix connu, en euros
    value: float  # valeur de la ligne, en euros


@dataclass
class Account:
    """Vue d'un compte limitée aux actifs que le bot gère."""

    cash: float
    positions: dict[str, Position] = field(default_factory=dict)
    reserved: float = 0.0  # argent bloqué par des achats en attente

    @property
    def invested(self) -> float:
        return sum(p.value for p in self.positions.values())

    def values(self) -> dict[str, float]:
        return {a: p.value for a, p in self.positions.items()}


@dataclass
class Order:
    sleeve: str
    asset_id: str
    side: str  # "buy" | "sell"
    value_eur: float
    close: bool = False  # vente de toute la ligne
    reason: str = ""


@dataclass
class Fill:
    order: Order
    status: str  # filled | pending | rejected | skipped | error
    quantity: float = 0.0
    price: float = 0.0
    value_eur: float = 0.0
    fee_eur: float = 0.0
    broker_ref: str = ""
    message: str = ""

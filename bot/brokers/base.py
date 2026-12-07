from __future__ import annotations

import math
from typing import Protocol

from ..models import Account, Fill, Order


class BrokerError(RuntimeError):
    pass


class Broker(Protocol):
    name: str
    mode: str

    def account(self) -> Account:
        """Liquidités disponibles et positions sur les actifs gérés par le bot."""
        ...

    def execute(self, order: Order, price_hint: float) -> Fill:
        """Passe un ordre au marché. Ne relance jamais un ordre dont le sort est inconnu."""
        ...


def round_down(value: float, decimals: int) -> float:
    factor = 10**decimals
    return math.floor(value * factor + 1e-9) / factor

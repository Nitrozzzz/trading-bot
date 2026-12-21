from __future__ import annotations

import math


class BrokerError(RuntimeError):
    pass


def round_down(value: float, decimals: int) -> float:
    factor = 10**decimals
    return math.floor(value * factor + 1e-9) / factor

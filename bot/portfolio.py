"""Passage des poids cibles aux ordres, avec les limites de taille."""

from __future__ import annotations

from .models import Order


def plan_orders(
    sleeve: str,
    weights: dict[str, float],
    capital: float,
    values: dict[str, float],
    cash: float,
    risk: dict,
    cost_rate: float = 0.0,
) -> list[Order]:
    """Ordres pour rapprocher le portefeuille des poids cibles.

    Les ventes passent avant les achats. Les achats sont réduits à ce que les
    liquidités permettent, et tout ordre sous le minimum est abandonné.
    """
    min_trade = float(risk["min_trade_eur"])
    band = max(min_trade, float(risk.get("rebalance_band", 0.0)) * capital)
    max_order = float(risk.get("max_order_eur", float("inf")))

    sells: list[Order] = []
    buys: list[Order] = []
    for aid in sorted(set(weights) | set(values)):
        target = max(0.0, weights.get(aid, 0.0)) * capital
        current = values.get(aid, 0.0)
        delta = target - current
        if target <= 0 and current > 0:
            # Sortie complète. Sous le minimum, la ligne est une poussière invendable.
            if current >= min_trade:
                sells.append(Order(sleeve, aid, "sell", current, close=True, reason="sortie"))
        elif delta <= -band:
            sells.append(Order(sleeve, aid, "sell", min(-delta, max_order), reason="allègement"))
        elif delta >= band:
            reason = "renforcement" if current > 0 else "entrée"
            buys.append(Order(sleeve, aid, "buy", min(delta, max_order), reason=reason))

    proceeds = sum(o.value_eur for o in sells) * (1.0 - cost_rate)
    available = max(0.0, cash + proceeds)
    needed = sum(o.value_eur for o in buys)
    if needed > available:
        scale = available / needed if needed > 0 else 0.0
        for o in buys:
            o.value_eur *= scale
    buys = [o for o in buys if o.value_eur >= min_trade]
    return sells + buys


def cap_buys(orders: list[Order], max_buys_eur: float) -> list[Order]:
    """Limite le total des achats d'une poche dans un passage. Les ventes ne sont jamais limitées."""
    kept: list[Order] = []
    spent = 0.0
    for o in orders:
        if o.side == "buy":
            if spent + o.value_eur > max_buys_eur:
                continue
            spent += o.value_eur
        kept.append(o)
    return kept

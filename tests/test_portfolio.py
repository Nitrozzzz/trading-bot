import pytest

from bot.models import Order
from bot.portfolio import cap_buys, plan_orders

RISK = {"min_trade_eur": 5, "rebalance_band": 0.03, "max_order_eur": 200}


def test_first_investment_buys_each_target():
    orders = plan_orders("etf", {"A": 0.3, "B": 0.2}, 100.0, {}, 100.0, RISK)
    assert [(o.asset_id, o.side, o.value_eur, o.reason) for o in orders] == [
        ("A", "buy", pytest.approx(30.0), "entrée"),
        ("B", "buy", pytest.approx(20.0), "entrée"),
    ]


def test_small_gaps_are_left_alone():
    orders = plan_orders("etf", {"A": 0.30}, 100.0, {"A": 27.0}, 73.0, RISK)
    assert orders == []
    # La bande est une part du capital : 20 € d'écart sur 1000 € restent en place, 40 € non.
    assert plan_orders("etf", {"A": 0.30}, 1000.0, {"A": 280.0}, 720.0, RISK) == []
    assert [o.value_eur for o in plan_orders("etf", {"A": 0.30}, 1000.0, {"A": 260.0}, 740.0, RISK)] == [pytest.approx(40.0)]
    # au-dessus du minimum par ordre, c'est la bande de 3 % du capital qui décide, dans les deux sens
    assert plan_orders("etf", {"A": 0.30, "B": 0.30}, 1000.0, {"A": 280.0, "B": 320.0}, 400.0, RISK) == []
    assert plan_orders("etf", {"A": 0.30}, 1000.0, {"A": 340.0}, 660.0, RISK) == [Order("etf", "A", "sell", 40.0, reason="allègement")]
    # L'écart minimal suit le capital : 25 € sur 1000 € restent sous les 3 %.
    assert plan_orders("etf", {"A": 0.30}, 1000.0, {"A": 275.0}, 725.0, RISK) == []


def test_a_gap_of_exactly_the_minimum_is_traded_and_a_trim_sells_only_the_excess():
    orders = plan_orders("etf", {"A": 0.30, "B": 0.30}, 100.0, {"A": 25.0, "B": 35.0}, 40.0, RISK)
    assert [(o.asset_id, o.side, o.value_eur, o.close, o.reason) for o in orders] == [
        ("B", "sell", 5.0, False, "allègement"),
        ("A", "buy", 5.0, False, "renforcement"),
    ]


def test_exit_sells_the_whole_line_before_any_buy():
    orders = plan_orders("etf", {"A": 0.0, "B": 0.5}, 100.0, {"A": 40.0}, 60.0, RISK)
    assert orders[0] == Order("etf", "A", "sell", 40.0, close=True, reason="sortie")
    assert orders[1].side == "buy" and orders[1].asset_id == "B"


def test_dust_below_minimum_is_not_sold():
    orders = plan_orders("etf", {"A": 0.0}, 100.0, {"A": 3.0}, 97.0, RISK)
    assert orders == []
    assert len(plan_orders("etf", {"A": 0.0}, 100.0, {"A": 5.0}, 95.0, RISK)) == 1   # au minimum pile, la ligne se vend


def test_a_line_without_target_is_sold():
    assert plan_orders("etf", {}, 100.0, {"A": 40.0}, 60.0, RISK) == [Order("etf", "A", "sell", 40.0, close=True, reason="sortie")]


def test_buys_are_scaled_to_available_cash():
    orders = plan_orders("etf", {"A": 0.5, "B": 0.5}, 100.0, {}, 40.0, RISK)
    assert sum(o.value_eur for o in orders) == pytest.approx(40.0)
    assert all(o.value_eur == pytest.approx(20.0) for o in orders)
    assert len(plan_orders("etf", {"A": 0.5, "B": 0.5}, 100.0, {}, 10.0, RISK)) == 2   # 5 € chacun : le minimum pile
    assert plan_orders("etf", {"A": 0.5, "B": 0.5}, 100.0, {}, 8.0, RISK) == []        # 4 € chacun : abandonnés


def test_sale_proceeds_fund_buys_net_of_costs():
    orders = plan_orders("etf", {"A": 0.0, "B": 0.9}, 100.0, {"A": 100.0}, 0.0, RISK, cost_rate=0.01)
    buy = next(o for o in orders if o.side == "buy")
    assert buy.value_eur == pytest.approx(90.0)
    tight = plan_orders("etf", {"A": 0.0, "B": 1.0}, 100.0, {"A": 100.0}, 0.0, RISK, cost_rate=0.01)
    assert next(o for o in tight if o.side == "buy").value_eur == pytest.approx(99.0)
    free = plan_orders("etf", {"A": 0.0, "B": 1.0}, 100.0, {"A": 100.0}, 0.0, RISK)   # sans frais annoncés
    assert free[1].value_eur == pytest.approx(100.0)


def test_orders_are_capped_but_exits_are_not():
    risk = dict(RISK, max_order_eur=50)
    orders = plan_orders("etf", {"A": 0.0, "B": 1.0}, 1000.0, {"A": 400.0}, 600.0, risk)
    assert orders[0].value_eur == 400.0 and orders[0].close
    assert orders[1].value_eur == 50.0


def test_cap_buys_never_drops_a_sell():
    orders = [
        Order("s", "A", "sell", 500.0, close=True),
        Order("s", "B", "buy", 60.0),
        Order("s", "C", "buy", 60.0),
        Order("s", "D", "buy", 40.0),
    ]
    kept = cap_buys(orders, 100.0)
    assert [o.asset_id for o in kept] == ["A", "B", "D"]   # C dépasse, D remplit le plafond au centime

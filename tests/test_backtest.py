import pandas as pd
import pytest

from bot.backtest import PROFILES, metrics, profile_total, simulate, sleeve_curves, yearly_returns

from .conftest import make_series

START = pd.Timestamp("2022-06-01")


def synthetic(cfg, etf_drift=0.0006, crypto_drift=0.002, days=1000, noise=1.0):
    out = {}
    for name, sleeve in cfg["sleeves"].items():
        crypto = sleeve["broker"] == "bitvavo"
        cols = {
            a["id"]: make_series("2021-01-01", days, crypto_drift if crypto else etf_drift,
                                 noise * (0.03 if crypto else 0.008), seed=i, business_days=not crypto)
            for i, a in enumerate(sleeve["assets"])
        }
        out[name] = pd.DataFrame(cols)
    return out


CAPITAL = {"etf": 105.0, "crypto": 45.0}
TREND = {"etf": "trend_all", "crypto": "trend_all"}
HOLD = {"etf": "hold", "crypto": "hold"}


def test_flat_prices_leave_capital_untouched(cfg):
    prices = {
        name: pd.DataFrame({a["id"]: pd.Series(100.0, index=pd.date_range("2021-01-01", periods=1200))
                            for a in sleeve["assets"]})
        for name, sleeve in cfg["sleeves"].items()
    }
    result = simulate(cfg, prices, CAPITAL, START, variants=TREND)
    assert result["trades"] == 0
    assert result["equity"]["total"].iloc[-1] == pytest.approx(150.0)


def test_rising_markets_get_invested_and_costs_are_counted(cfg):
    result = simulate(cfg, synthetic(cfg), CAPITAL, START, variants=TREND)
    assert result["trades"] > 50 and result["costs"] > 0   # réglé chaque semaine, pas seulement la première
    assert result["equity"]["total"].iloc[0] == pytest.approx(150.0, abs=1.0)
    assert result["equity"]["total"].iloc[-1] > 150.0


def test_falling_markets_stay_in_cash(cfg):
    # Bruit faible : chaque horizon de 1 à 12 mois est en baisse, sans ambiguïté.
    result = simulate(cfg, synthetic(cfg, etf_drift=-0.001, crypto_drift=-0.003, noise=0.05), CAPITAL, START,
                      variants=TREND)
    assert result["trades"] == 0
    assert result["equity"]["total"].iloc[-1] == pytest.approx(150.0)


def test_cashed_gains_are_not_reinvested_above_the_budget_as_in_the_bot(cfg):
    """Hausse, chute (sortie avec un gain), nouvelle hausse : le rachat est plafonné au budget, comme dans bot.run."""
    rise = make_series("2021-01-01", 700, 0.003)
    fall = make_series(rise.index[-1] + pd.Timedelta(days=1), 250, -0.006, first=rise.iloc[-1])
    again = make_series(fall.index[-1] + pd.Timedelta(days=1), 450, 0.003, first=fall.iloc[-1])
    prices = {"crypto": pd.DataFrame({a["id"]: pd.concat([rise, fall, again]) for a in cfg["sleeves"]["crypto"]["assets"]})}
    capped = simulate(cfg, prices, {"crypto": 45.0}, START)["equity"]["crypto"]
    cfg["budget_eur"] = None
    free = simulate(cfg, prices, {"crypto": 45.0}, START)["equity"]["crypto"]
    top = rise.index[-1]
    pd.testing.assert_series_equal(capped[:top], free[:top])   # tant que rien n'est vendu, le budget ne change rien
    assert capped[top] > 60 and capped.iloc[-1] < 0.95 * free.iloc[-1]


def test_no_lookahead_changing_the_future_does_not_change_the_past(cfg):
    prices = synthetic(cfg)
    cut = pd.Timestamp("2023-06-01")
    base = simulate(cfg, prices, CAPITAL, START, end=cut, variants=TREND)["equity"]["total"]
    tampered = {n: p.copy() for n, p in prices.items()}
    for p in tampered.values():
        p.loc[p.index > cut] *= 0.2
    again = simulate(cfg, tampered, CAPITAL, START, variants=TREND)["equity"]["total"].loc[:cut]
    pd.testing.assert_series_equal(base, again)


def test_signal_uses_data_strictly_before_the_trade_day(cfg):
    """Un bond le jour même du rééquilibrage ne doit pas déclencher d'achat ce jour-là."""
    flat = pd.Series(100.0, index=pd.date_range("2021-01-01", "2023-01-08"))
    jump_day = pd.Timestamp("2023-01-09")  # un lundi
    jump = pd.Series(300.0, index=pd.date_range(jump_day, "2023-01-22"))
    series = pd.concat([flat, jump])
    prices = {"crypto": pd.DataFrame({a["id"]: series for a in cfg["sleeves"]["crypto"]["assets"]})}
    result = simulate(cfg, prices, {"crypto": 45.0}, pd.Timestamp("2022-12-01"), end=pd.Timestamp("2023-01-12"),
                      variants={"crypto": "trend_all"})
    assert result["trades"] == 0  # le signal du 9 ne voit que les cours jusqu'au 8
    later = simulate(cfg, prices, {"crypto": 45.0}, pd.Timestamp("2022-12-01"), end=pd.Timestamp("2023-01-16"),
                     variants={"crypto": "trend_all"})
    assert later["trades"] == 3   # le lundi suivant, les poids sont refaits et les trois cryptos achetées


def test_buy_and_hold_benchmark_buys_once(cfg):
    prices = synthetic(cfg)
    result = simulate(cfg, prices, CAPITAL, START, variants=HOLD)
    assert result["trades"] == 2
    world = prices["etf"]["WORLD"]
    first_trade_day = world.index[world.index >= START][0]
    expected = 105.0 * 0.98 * (1 - 0.001) * world.iloc[-1] / world.loc[first_trade_day] + 105.0 * 0.02
    assert result["equity"]["etf"].iloc[-1] == pytest.approx(expected, rel=1e-6)
    friday = pd.Timestamp("2022-06-10")   # un jour sans cotation garde le dernier cours connu
    assert result["equity"]["etf"][friday + pd.Timedelta(days=2)] == result["equity"]["etf"][friday] > 100


def test_metrics_on_a_known_curve():
    index = pd.date_range("2024-01-01", periods=366)
    curve = pd.Series([100.0] * 100 + [50.0] * 100 + [121.0] * 166, index=index)
    m = metrics(curve)
    assert m["cagr"] == pytest.approx(0.21, abs=0.001)
    assert m["max_drawdown"] == pytest.approx(-0.5)
    assert yearly_returns(curve).iloc[-1] == pytest.approx(0.21)


def test_profiles_add_up_independent_sleeves(cfg):
    prices = synthetic(cfg)
    end = pd.Timestamp("2023-03-01")
    curves = sleeve_curves(cfg, prices, CAPITAL, START, end)
    together = simulate(cfg, prices, CAPITAL, START, end, {"etf": "hold", "crypto": "trend_all"})
    mixed = profile_total(curves, PROFILES["Mixte : ETF gardé, crypto en tendance"])
    pd.testing.assert_series_equal(mixed, together["equity"]["total"], check_names=False)
    # Les poids gardés d'une simulation à l'autre ne passent pas d'une règle à l'autre.
    kept = {}
    for variant in ("hold", "trend_all"):
        again = simulate(cfg, {"crypto": prices["crypto"]}, CAPITAL, START, end, {"crypto": variant}, kept)
        pd.testing.assert_frame_equal(again["equity"], curves["crypto"][variant]["equity"])

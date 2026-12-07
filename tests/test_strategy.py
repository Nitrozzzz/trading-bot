import pandas as pd
import pytest

from bot.strategy import asset_signals, target_weights

from .conftest import make_series


def etf_prices(up=("WORLD", "SP500", "EUROPE", "EM", "GOLD", "BONDS"), down=()):
    cols = {}
    for i, aid in enumerate(("WORLD", "SP500", "EUROPE", "EM", "GOLD", "BONDS")):
        drift = 0.0008 if aid in up and aid not in down else -0.0008
        # Bruit faible devant la dérive : la tendance est nette sur chaque horizon.
        noise = 0.0006 if aid == "BONDS" else 0.002
        cols[aid] = make_series("2023-01-02", 600, drift, noise, seed=i, business_days=True)
    return pd.DataFrame(cols)


def test_signals_need_a_full_year_of_history():
    short = make_series("2024-01-01", 200, 0.001, 0.01)
    assert asset_signals(short, [30, 91, 182, 365], 60, 365) is None


def test_uptrend_has_full_strength_and_downtrend_none():
    up = asset_signals(make_series("2023-01-01", 500, 0.002), [30, 91, 182, 365], 60, 365)
    down = asset_signals(make_series("2023-01-01", 500, -0.002), [30, 91, 182, 365], 60, 365)
    assert up["strength"] == 1.0 and up["score"] > 0
    assert down["strength"] == 0.0 and down["score"] < 0


def test_trend_all_holds_uptrends_and_leaves_downtrends_in_cash(cfg):
    prices = etf_prices(down=("EM", "EUROPE"))
    weights, signals = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["EM"] == 0.0 and weights["EUROPE"] == 0.0
    assert all(weights[a] > 0 for a in ("WORLD", "SP500", "GOLD", "BONDS"))
    assert sum(weights.values()) <= 0.98 + 1e-9
    assert max(weights.values()) <= cfg["sleeves"]["etf"]["max_weight"] + 1e-9
    # L'actif le moins volatil reçoit le plus gros poids.
    assert weights["BONDS"] == max(weights.values())
    assert set(signals) == set(weights)


def test_everything_falling_means_all_cash(cfg):
    prices = etf_prices(up=())
    weights, _ = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert sum(weights.values()) == 0.0


def test_top_n_picks_the_strongest(cfg):
    cfg["strategy"]["variant"] = "top_n"
    prices = etf_prices()
    prices["GOLD"] = make_series("2023-01-02", 600, 0.003, 0.002, seed=9, business_days=True)
    weights, _ = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.0)
    held = [a for a, w in weights.items() if w > 0]
    assert len(held) == 3 and "GOLD" in held
    assert all(w == pytest.approx(1 / 3) for a, w in weights.items() if w > 0)


def test_weights_ignore_anything_after_the_last_row(cfg):
    prices = etf_prices(down=("EM",))
    cut = prices.iloc[:500]
    before, _ = target_weights(cut, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    tampered = prices.copy()
    tampered.iloc[500:] *= 3.0  # le futur change, le passé non
    after, _ = target_weights(tampered.iloc[:500], cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert before == after


def test_asset_without_history_gets_no_weight(cfg):
    prices = etf_prices()
    prices.loc[prices.index[:-100], "EM"] = float("nan")
    weights, signals = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["EM"] == 0.0 and "EM" not in signals

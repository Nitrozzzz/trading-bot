import pandas as pd
import pytest

from bot import strategy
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
    # Au jour près : 365 jours entre le premier et le dernier cours, et un rendement de plus que la fenêtre de volatilité.
    assert asset_signals(short.reindex(pd.date_range("2024-01-01", periods=365)).ffill(), [30, 91, 182, 365], 60, 365) is None
    assert asset_signals(short.reindex(pd.date_range("2024-01-01", periods=366)).ffill(), [30, 91, 182, 365], 60, 365)
    assert asset_signals(short[:60], [30], 60, 365) is None and asset_signals(short[:61], [30], 60, 365)
    assert asset_signals(short[:61] / 1000, [30], 60, 365)   # un cours sous 1 € reste un cours


def test_uptrend_has_full_strength_and_downtrend_none():
    rising = make_series("2023-01-01", 500, 0.002)
    up = asset_signals(rising, [30, 91, 182, 365], 60, 365)
    down = asset_signals(make_series("2023-01-01", 500, -0.002), [30, 91, 182, 365], 60, 365)
    assert up["strength"] == 1.0 and up["score"] > 0 and up["last"] == rising.iloc[-1]
    assert down["strength"] == 0.0 and down["score"] < 0
    assert up["vol"] == 0.01   # hausse sans à-coup : le plancher évite un poids infini
    # 440 jours immobiles puis 60 jours à +1 % et -1 % en alternance : seule la fenêtre récente compte, en rythme annuel.
    wild = (pd.Series([1.0] * 440 + [1.01, 0.99] * 30, index=pd.date_range("2023-01-01", periods=500)).cumprod() * 100)
    assert asset_signals(wild, [30, 91, 182, 365], 60, 365)["vol"] == pytest.approx(0.01 * (60 / 59 * 365) ** 0.5)


def trend(cfg, variant="trend_all"):
    cfg["sleeves"]["etf"]["variant"] = variant
    return cfg


def test_trend_all_holds_uptrends_and_leaves_downtrends_in_cash(cfg):
    trend(cfg)
    prices = etf_prices(down=("EM", "EUROPE"))
    weights, signals = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["EM"] == 0.0 and weights["EUROPE"] == 0.0
    assert all(weights[a] > 0 for a in ("WORLD", "SP500", "GOLD", "BONDS"))
    assert sum(weights.values()) <= 0.98 + 1e-9
    assert max(weights.values()) <= cfg["sleeves"]["etf"]["max_weight"] + 1e-9
    # L'actif le moins volatil reçoit le plus gros poids.
    assert weights["BONDS"] == max(weights.values())
    assert set(signals) == set(weights)


@pytest.mark.parametrize("variant", ["trend_all", "top_n"])
def test_everything_falling_means_all_cash(cfg, variant):
    trend(cfg, variant)
    prices = etf_prices(up=())
    weights, _ = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert sum(weights.values()) == 0.0


def test_top_n_picks_the_strongest(cfg):
    trend(cfg, "top_n")
    prices = etf_prices()
    prices["GOLD"] = make_series("2023-01-02", 600, 0.003, 0.002, seed=9, business_days=True)
    weights, _ = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"])
    held = [a for a, w in weights.items() if w > 0]
    assert len(held) == 3 and "GOLD" in held
    assert all(w == pytest.approx(1 / 3) for a, w in weights.items() if w > 0)
    # Deux actifs seulement en hausse : un tiers chacun, la troisième place reste en liquidités.
    weights, _ = target_weights(etf_prices(up=("WORLD", "GOLD")), cfg["sleeves"]["etf"], cfg["strategy"])
    assert {a: round(w, 6) for a, w in weights.items() if w} == {"WORLD": 0.333333, "GOLD": 0.333333}


def test_top_n_wants_half_of_the_horizons_up_and_a_gain(cfg, monkeypatch):
    trend(cfg, "top_n")
    # (part des horizons en hausse, gain moyen) : il faut au moins la moitié des horizons, et un gain.
    seen = {"WORLD": (0.5, 0.01), "SP500": (0.25, 0.30), "EUROPE": (0.75, 0.0), "EM": (1.0, -0.2), "GOLD": (1.0, 0.2), "BONDS": (0.0, 0.5)}
    monkeypatch.setattr(strategy, "asset_signals", lambda series, *args: dict(
        zip(("strength", "score"), seen[series.name]), vol=0.1, momentum=[]))
    weights, _ = target_weights(etf_prices(), cfg["sleeves"]["etf"], cfg["strategy"])
    assert [a for a, w in weights.items() if w] == ["WORLD", "GOLD"]


def test_asset_without_history_gets_no_weight(cfg):
    trend(cfg)
    prices = etf_prices()
    prices.loc[prices.index[:-100], "EM"] = float("nan")
    weights, signals = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["EM"] == 0.0 and "EM" not in signals
    weights, _ = target_weights(prices.drop(columns="WORLD"), cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["WORLD"] == 0.0 and weights["SP500"] > 0   # une colonne absente n'arrête pas les suivantes


def test_hold_keeps_the_listed_assets_whatever_the_trend(cfg):
    cfg["sleeves"]["etf"]["variant"] = "hold"
    cfg["sleeves"]["etf"]["hold"] = {"WORLD": 1.0}
    weights, signals = target_weights(etf_prices(up=()), cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["WORLD"] == pytest.approx(0.98)  # au-dessus du plafond par actif, voulu pour cette règle
    assert sum(weights.values()) == pytest.approx(0.98)
    assert signals["WORLD"]["strength"] == 0.0  # les signaux restent calculés pour le rapport
    cfg["sleeves"]["etf"]["hold"] = {"WORLD": 0.5, "GOLD": 0.49}   # 99 % demandés, 98 % permis : chacun réduit d'autant
    weights, _ = target_weights(etf_prices(), cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert weights["WORLD"] == pytest.approx(0.5 * 0.98 / 0.99) and sum(weights.values()) == pytest.approx(0.98)


def test_hold_waits_for_an_asset_that_has_no_price_yet(cfg):
    cfg["sleeves"]["etf"]["variant"] = "hold"
    prices = etf_prices()
    prices["WORLD"] = float("nan")
    weights, _ = target_weights(prices, cfg["sleeves"]["etf"], cfg["strategy"], 0.02)
    assert sum(weights.values()) == 0.0

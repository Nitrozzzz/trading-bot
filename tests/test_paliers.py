import numpy as np
import pandas as pd
import pytest

from fast import paliers

SPREAD = 0.02
# Achat à la clôture de la bougie 0 (100,0), tenu jusqu'à la clôture de la bougie 5 par la règle.
BARS = [(100.0, 100.1, 99.9, 100.0), (100.0, 100.6, 99.95, 100.5), (100.5, 101.3, 100.4, 101.2),
        (101.2, 102.6, 101.1, 102.5), (102.5, 102.6, 100.8, 101.0), (101.0, 101.1, 99.9, 100.2)]


def frame(flip=None):
    rows = [(flip - o, flip - l, flip - h, flip - c) for o, h, l, c in BARS] if flip else BARS
    index = pd.date_range("2026-12-10 09:00", periods=len(rows), freq="30min", tz="Europe/Paris")
    return pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index).assign(spread=SPREAD)


def run(unit, flip=None):
    bars = frame(flip)
    position = pd.Series([1.0] * 5 + [0.0], index=bars.index) * (-1.0 if flip else 1.0)
    return paliers.trades(bars, position, np.full(len(bars), unit)).iloc[0]


def test_two_thirds_are_sold_at_twice_the_risk_and_the_rest_leaves_at_the_entry_price():
    trade = run(0.01)     # risque de 1,0 : +1 à la bougie 2, +2 à la bougie 3, retour sous l'entrée à la bougie 5
    assert trade["issue"] == "partiel puis entrée"
    assert trade["net"] == pytest.approx((2 / 3 * 2.0 - SPREAD) / 100.0)
    assert trade["regle"] == pytest.approx((100.2 - 100.0 - SPREAD) / 100.0)


def test_without_steps_the_trade_is_the_rule_alone_and_selling_mirrors_buying():
    assert run(np.inf)["net"] == pytest.approx(run(np.inf)["regle"])
    assert run(0.02)["issue"] == "entrée"     # +1 risque (102,0) atteint à la bougie 3, +2 jamais : sorti à l'entrée
    assert run(0.02)["net"] == pytest.approx(-SPREAD / 100.0)
    assert run(0.01, flip=200.0)["net"] == pytest.approx(run(0.01)["net"])


def test_usual_range_only_reads_earlier_sessions():
    days = pd.date_range("2026-01-05 09:00", periods=20, freq="B", tz="Europe/Paris")
    index = pd.DatetimeIndex([d + pd.Timedelta(minutes=30 * k) for d in days for k in range(2)])
    spans = np.repeat(np.arange(1.0, 21.0), 2)
    bars = pd.DataFrame({"open": 100.0, "high": 100.0 + spans, "low": 100.0, "close": 100.0, "spread": SPREAD}, index=index)
    usual = paliers.usual_range(bars)
    assert usual.iloc[:28].isna().all()                                   # il faut 14 séances avant
    assert usual.iloc[28] == pytest.approx(np.arange(1.0, 15.0).mean() / 100.0)   # la 15e ne lit que les 14 premières

import numpy as np
import pandas as pd
import pytest

from fast import paliers

SPREAD = 0.02
# Achat à la clôture de la bougie 0 (100,0), tenu jusqu'à la clôture de la bougie 5 par la règle.
BARS = [(100.0, 100.1, 99.9, 100.0), (100.0, 100.6, 99.95, 100.5), (100.5, 101.3, 100.4, 101.2),
        (101.2, 102.6, 101.1, 102.5), (102.5, 102.6, 100.8, 101.0), (101.0, 101.1, 99.9, 100.2)]


def frame(flip=None, bars=BARS):
    rows = [(flip - o, flip - l, flip - h, flip - c) for o, h, l, c in bars] if flip else bars
    index = pd.date_range("2026-12-10 09:00", periods=len(rows), freq="30min", tz="Europe/Paris")
    return pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index).assign(spread=SPREAD)


def run(unit, flip=None, bars=BARS):
    bars = frame(flip, bars)
    position = pd.Series([1.0] * (len(bars) - 1) + [0.0], index=bars.index) * (-1.0 if flip else 1.0)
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


def test_gaps_are_paid_at_the_open_and_a_raised_stop_waits_for_the_next_bar():
    first = (100.0, 100.1, 99.9, 100.0)     # entrée à 100,0, risque de 1,0
    # +1 à la bougie 1, bougie 2 ouverte au-dessus de +2 (deux tiers vendus à l'ouverture, 103), bougie 3 ouverte sous l'entrée (le reste sort à 99)
    gaps = [first, (100.0, 101.2, 99.95, 101.0), (103.0, 103.5, 102.8, 103.2), (99.0, 99.5, 98.5, 99.2)]
    for flip in (None, 200.0):
        assert run(0.01, flip, gaps)["net"] == pytest.approx((2 / 3 * 3.0 - 1 / 3 * 1.0 - SPREAD) / 100.0)
    # +1 puis retour sous l'entrée dans la même bougie : le stop remonté ne joue pas encore, la règle sort à la clôture suivante
    same = run(0.01, bars=[first, (100.0, 101.5, 99.5, 100.8), (100.8, 100.9, 100.2, 100.5)])
    assert same["issue"] == "règle" and same["net"] == pytest.approx((0.5 - SPREAD) / 100.0)
    # stop déjà remonté, puis une bougie qui touche +2 et l'entrée : la sortie à l'entrée passe avant la vente partielle
    both = run(0.01, bars=[first, (100.0, 101.2, 100.1, 101.0), (101.0, 102.5, 99.9, 100.1), (100.1, 100.2, 100.0, 100.1)])
    assert both["issue"] == "entrée" and both["net"] == pytest.approx(-SPREAD / 100.0)


def test_usual_range_only_reads_earlier_sessions():
    days = pd.date_range("2026-01-05 09:00", periods=20, freq="B", tz="Europe/Paris")
    index = pd.DatetimeIndex([d + pd.Timedelta(minutes=30 * k) for d in days for k in range(2)])
    spans = np.repeat(np.arange(1.0, 21.0), 2)
    bars = pd.DataFrame({"open": 100.0, "high": 100.0 + spans, "low": 100.0, "close": 100.0, "spread": SPREAD}, index=index)
    usual = paliers.usual_range(bars)
    assert usual.iloc[:28].isna().all()                                   # il faut 14 séances avant
    assert usual.iloc[28] == pytest.approx(np.arange(1.0, 15.0).mean() / 100.0)   # la 15e ne lit que les 14 premières

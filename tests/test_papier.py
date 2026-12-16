"""Le suivi sur le papier de la règle crypto : positions lues dans les trades de la règle, journal écrit."""
import numpy as np
import pandas as pd

from fast import papier, traders


def market(epic="BTCUSD"):
    """260 jours de hausse régulière, deux fortes baisses (premier achat), une troisième (deuxième achat), puis le rebond."""
    moves = [0.002] * 260 + [-0.05, -0.05, -0.03, 0.06, 0.06, 0.001, 0.001, 0.001]
    close = 100 * np.cumprod(1 + np.array(moves))
    index = pd.date_range("2026-01-01", periods=len(close), freq="1D", tz="UTC")
    frame = pd.DataFrame({"open": close, "high": close, "low": close, "close": close, "spread": 0.0}, index=index)
    return traders.bars_of(frame, epic, "CRYPTOCURRENCIES", 1440), index


def test_a_position_shows_its_buys_its_exit_and_its_result():
    b, index = market()
    table = papier.positions({"BTCUSD": b}, start=index[0])
    assert len(table) == 1
    row = table.iloc[0]
    assert row["achat"] == index[261] and row["achats"] == 2 and np.isclose(row["mise"], 0.3)   # 10 % puis 20 %
    assert row["sortie"] == index[264] and not row["ouverte"]
    assert b.c[262] < row["prix"] < b.c[261]   # prix moyen entre les deux achats
    assert 0.030 < row["net"] < 0.035         # 0,1 x 9 % + 0,2 x 12,4 %, moins les nuits
    text = papier.journal({"BTCUSD": b}, start=index[0])
    assert "| BTCUSD | 2026-09-19 | 2 | 30 % |" in text and "Positions fermées : 1" in text


def test_a_position_opened_before_the_first_followed_day_is_left_out():
    b, index = market()
    assert papier.positions({"BTCUSD": b}, start=index[262]).empty
    assert "Aucune position pour l'instant." in papier.journal({"BTCUSD": b}, start=index[262])

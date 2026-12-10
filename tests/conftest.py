import copy
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bot.config import load_config  # noqa: E402


@pytest.fixture
def cfg():
    return copy.deepcopy(load_config(Path(__file__).resolve().parent.parent / "config.yaml"))


def make_series(start: str, days: int, daily_return: float, noise: float = 0.0, seed: int = 0,
                business_days: bool = False, first: float = 100.0) -> pd.Series:
    """Série de cours synthétique : dérive constante plus bruit."""
    index = pd.bdate_range(start, periods=days) if business_days else pd.date_range(start, periods=days)
    rng = np.random.default_rng(seed)
    rets = daily_return + noise * rng.standard_normal(days)
    return pd.Series(first * np.cumprod(1.0 + rets), index=index)


@pytest.fixture
def series_factory():
    return make_series


@pytest.fixture(autouse=True)
def default_broker_account(monkeypatch, tmp_path):
    """Les tests ne lisent pas le compte choisi pour les vrais bots (fast/compte.yaml)."""
    from fast import capital

    monkeypatch.setattr(capital, "ACCOUNT_FILE", tmp_path / "pas-de-compte.yaml")

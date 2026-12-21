import json
import sys
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bot.config import load_config  # noqa: E402


@pytest.fixture
def cfg():
    return load_config(Path(__file__).resolve().parent.parent / "config.yaml")


def make_series(start: str, days: int, daily_return: float, noise: float = 0.0, seed: int = 0,
                business_days: bool = False, first: float = 100.0) -> pd.Series:
    """Série de cours synthétique : dérive constante plus bruit."""
    index = pd.bdate_range(start, periods=days) if business_days else pd.date_range(start, periods=days)
    rng = np.random.default_rng(seed)
    rets = daily_return + noise * rng.standard_normal(days)
    return pd.Series(first * np.cumprod(1.0 + rets), index=index)


class Clock:
    """L'heure d'un test : sleep() l'avance au lieu d'attendre."""

    def __init__(self, now):
        self.now, self.naps = now, 0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.now += timedelta(seconds=seconds)
        self.naps += 1


class Reply:
    """Une réponse HTTP factice."""

    def __init__(self, status=200, payload=None, headers=None, content=b"", text=""):
        self.status_code, self.payload, self.headers, self.content = status, payload, headers or {}, content
        self.text = text or json.dumps(payload)

    def json(self):
        return self.payload

    def raise_for_status(self):
        pass


@pytest.fixture(autouse=True)
def default_broker_account(monkeypatch, tmp_path):
    """Les tests ne lisent pas le compte choisi pour les vrais bots (fast/compte.yaml)."""
    from fast import capital

    monkeypatch.setattr(capital, "ACCOUNT_FILE", tmp_path / "pas-de-compte.yaml")

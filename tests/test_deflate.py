import pandas as pd

from fast.deflate import deflate, expected_max_z


def test_max_grows_with_trials():
    assert 1.5 < expected_max_z(10) < expected_max_z(1000) < 4


def test_deflate_subtracts_chance():
    d = deflate(pd.DataFrame({"sel_t": [1.0, 5.0, None]}))
    assert list(d["essais"]) == [2, 2] and d["t_degonfle"].iloc[1] > d["t_degonfle"].iloc[0]

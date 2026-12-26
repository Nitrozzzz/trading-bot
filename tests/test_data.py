import datetime as dt

import pandas as pd
import pytest

from bot import data

from .conftest import Reply

TODAY = dt.date(2026, 12, 7)


def test_live_crypto_prices_come_from_bitvavo_without_the_unfinished_day(cfg, monkeypatch):
    days = (("2026-12-07", "103"), ("2026-12-06", "102"), ("2026-12-05", "101"))   # le plus récent d'abord, comme Bitvavo
    candles = [[int(pd.Timestamp(day).timestamp() * 1000), "1", "2", "0.5", close, "10"] for day, close in days]
    calls = []
    monkeypatch.setattr(data.requests, "get", lambda url, params, timeout: calls.append((url, params)) or Reply(payload=candles))
    prices = data.sleeve_prices(cfg["sleeves"]["crypto"], TODAY)
    assert calls[0] == ("https://api.bitvavo.com/v2/BTC-EUR/candles", {"interval": "1d", "limit": 1000})
    assert list(prices.columns) == ["BTC", "ETH", "SOL"] and list(prices["BTC"]) == [101.0, 102.0]
    assert list(prices.index) == [pd.Timestamp("2026-12-05"), pd.Timestamp("2026-12-06")]


def test_a_source_is_tried_three_times_before_giving_up(monkeypatch):
    naps = []
    monkeypatch.setattr(data.time, "sleep", naps.append)
    monkeypatch.setattr(data.requests, "get", lambda url, params, timeout: Reply(payload=[]))
    with pytest.raises(data.DataError, match="aucune bougie pour BTC-EUR"):
        data.bitvavo_closes("BTC-EUR")
    assert naps == [5.0, 10.0]


def test_etf_prices_fall_back_to_stooq_asset_by_asset_for_the_live_bot_only(cfg, monkeypatch):
    stooq = "Date,Open,High,Low,Close,Volume\n2026-12-04,1,1,1,130.5,9\n2026-12-03,1,1,1,129.5,9\n"
    calls = []
    monkeypatch.setattr(data.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(data.requests, "get", lambda url, params, timeout: calls.append(params) or Reply(text=stooq))
    monkeypatch.setattr(data, "yahoo_closes", lambda symbols: pd.DataFrame(
        {"EUNL.DE": [128.0, 131.0], "SXR8.DE": [float("nan")] * 2}, index=pd.to_datetime(["2026-12-04", "2026-12-07"])))
    prices = data.sleeve_prices(cfg["sleeves"]["etf"], TODAY)
    assert list(prices["WORLD"].dropna()) == [128.0] and list(prices["SP500"]) == list(prices["GOLD"]) == [129.5, 130.5]
    assert calls[0] == {"s": "sxr8.de", "i": "d"} and len(calls) == 5   # tout sauf le MSCI World, que Yahoo a donné

    def down(symbols):
        raise data.DataError("Yahoo ne renvoie rien")

    monkeypatch.setattr(data, "yahoo_closes", down)
    assert list(data.sleeve_prices(cfg["sleeves"]["etf"], TODAY)["WORLD"]) == [129.5, 130.5]
    with pytest.raises(data.DataError, match="Yahoo"):   # le backtest ne mélange pas deux sources
        data.sleeve_prices(cfg["sleeves"]["etf"], TODAY, source="backtest")
    monkeypatch.setattr(data.requests, "get", lambda url, params, timeout: Reply(text="No data"))
    with pytest.raises(data.DataError, match="Stooq ne renvoie rien pour EUNL.DE"):
        data.sleeve_prices(cfg["sleeves"]["etf"], TODAY)


def test_yahoo_closes_are_adjusted_daily_closes_without_time_zone(monkeypatch):
    index = pd.DatetimeIndex(["2026-12-03", "2026-12-04"], tz="Europe/Berlin")
    frame = pd.DataFrame({("Close", "EUNL.DE"): [129.5, 130.5], ("Open", "EUNL.DE"): [1.0, 1.0]}, index=index)
    asked, answers = [], [frame, frame, frame[:0], frame[:0], frame[:0]]
    monkeypatch.setattr("yfinance.download", lambda symbols, **kwargs: asked.append(kwargs) or answers.pop(0).copy())
    monkeypatch.setattr(data.time, "sleep", lambda seconds: None)
    closes = data.yahoo_closes(["EUNL.DE"], start="2014-01-01")
    assert list(closes["EUNL.DE"]) == [129.5, 130.5] and list(closes.index) == [pd.Timestamp("2026-12-03"), pd.Timestamp("2026-12-04")]
    assert asked[0] == {"start": "2014-01-01", "interval": "1d", "auto_adjust": True, "progress": False, "threads": False}
    data.yahoo_closes(["EUNL.DE"])
    assert asked[1]["period"] == "max" and "start" not in asked[1]
    with pytest.raises(data.DataError, match="Yahoo ne renvoie rien"):   # trois réponses vides de suite
        data.yahoo_closes(["EUNL.DE"])
    assert answers == []


def test_prices_must_be_recent_and_positive():
    prices = pd.DataFrame({"A": [1.0, 2.0], "B": [1.0, float("nan")]}, index=pd.to_datetime(["2026-12-01", "2026-12-02"]))
    data.check_freshness(prices, TODAY, 6)   # B date du 1er : six jours, pile la limite
    with pytest.raises(data.DataError, match="B : dernier cours vieux de 6 jours"):
        data.check_freshness(prices, TODAY, 5)
    with pytest.raises(data.DataError, match="A : cours négatif ou nul"):
        data.check_freshness(prices.replace(1.0, 0.0), TODAY, 6)
    with pytest.raises(data.DataError, match="B : aucun cours"):
        data.check_freshness(prices.assign(B=float("nan")), TODAY, 6)
    assert data.last_prices(prices.assign(C=float("nan"))) == {"A": 2.0, "B": 1.0}

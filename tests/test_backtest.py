import pandas as pd
import pytest

from bot import backtest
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
    assert result["trades"] == 2 and cfg["sleeves"]["crypto"]["variant"] == "trend_all"   # la configuration reçue reste intacte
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
    # Trois points sur deux ans : le premier et le dernier comptent, pas leurs voisins.
    sharp = pd.Series([100.0, 150.0, 121.0], index=pd.to_datetime(["2022-01-01", "2022-07-01", "2024-01-01"]))
    assert metrics(sharp)["cagr"] == pytest.approx(0.1) and metrics(sharp)["end"] == 121.0
    assert list(yearly_returns(sharp).round(4).items()) == [(2022, 0.5), (2024, -0.1933)]
    assert metrics(sharp[:1])["cagr"] == 0.0   # un seul point : pas de rendement à annoncer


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


def test_the_report_is_written_from_downloaded_prices_and_replayed_from_saved_ones(tmp_path, monkeypatch):
    """Cours à 100, puis 80 le 16 octobre 2023, puis 50 le 15 décembre : seules les règles « garder » sont investies."""

    def falling(sleeve, today, source):
        days = pd.date_range("2021-01-01", "2024-01-31", freq="D" if sleeve["broker"] == "bitvavo" else "B")
        steps = pd.Series(100.0, index=days).where(days < "2023-10-16", 80.0).where(days < "2023-12-15", 50.0)
        return pd.DataFrame({a["id"]: steps for a in sleeve["assets"]})

    monkeypatch.setattr(backtest.data, "sleeve_prices", falling)
    assert backtest.main(["--start", "2022-10-01", "--out", str(tmp_path)]) == 0
    report = (tmp_path / "RESULTATS.md").read_text(encoding="utf-8")
    for line in (
        "Cours du 2022-10-01 au 2024-01-31. Mise de 150 €, dont 105 € en etf et 45 € en crypto.",
        "4 périodes de 12 mois, une par mois de départ entre 10/2022 et 01/2023.",
        # Une période finit avant les chutes (seuls les frais d'achat manquent), deux après la première, une après la seconde.
        "| Mixte : ETF gardé, crypto en tendance | -13,8 % | -34,3 % | -28,2 % | -4,2 % | 100 % | -34,3 % |",
        "| Passif : MSCI World et Bitcoin gardés | -19,7 % | -49,1 % | -40,3 % | -6,0 % | 100 % | -49,1 % |",
        "| Prudent : tout pondéré par la tendance | +0,0 % | +0,0 % | +0,0 % | +0,0 % | 0 % | +0,0 % |",
        "## Sur toute la période, poche par poche",
        "| etf | acheter et garder | 53,50 € | -39,7 % | -49,0 % | 1 | 0,10 € |",
        "| crypto | tendance, les plus forts | 45,00 € | +0,0 % | +0,0 % | 0 | 0,00 € |",
        "## Année par année, sans remise à zéro",
        "| Année | Mixte : ETF gardé, crypto en tendance | Actif : les tendances les plus fortes partout "
        "| Prudent : tout pondéré par la tendance | Passif : MSCI World et Bitcoin gardés |",
        "| 2022 | -0,1 % | +0,0 % | +0,0 % | -0,1 % |",
        "| 2023 | -34,3 % | +0,0 % | +0,0 % | -49,0 % |",
        "Le bot vend tout et s'arrête si la valeur passe sous 60 % de la mise. Sur les 4 périodes de 12 mois :",
        "- Mixte : ETF gardé, crypto en tendance : jamais déclenché, point le plus bas à -34,3 % de la mise.",
        "- Passif : MSCI World et Bitcoin gardés : déclenché sur 1 périodes, point le plus bas à -49,1 % de la mise.",
        "Avec BTC et ETH seulement, la poche crypto en tendance fait +0,0 % par an au lieu de +0,0 %.",
        "| SOL | 2021-01-01 | 2024-01-31 |",
    ):
        assert line in report
    assert backtest.main(["--start", "2023-01-01", "--out", str(tmp_path), "--prices-dir", str(tmp_path)]) == 0
    replay = (tmp_path / "RESULTATS.md").read_text(encoding="utf-8")
    assert "Cours du 2023-01-01 au 2024-01-31." in replay and "1 périodes de 12 mois" in replay
    assert "| etf | acheter et garder | 53,50 € | -46,4 % | -49,0 % | 1 | 0,10 € |" in replay   # même perte, sur moins de temps

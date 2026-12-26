import pandas as pd
import pytest

from fast import fvg

SPREAD = 0.02
# Une baisse sans trou jusqu'au creux de 99,0 (bougie 10), un balayage à 98,5 (bougie 16), une impulsion qui
# laisse un trou entre 99,3 et 99,8 (bougies 17 à 19), le retour à 99,8 (bougie 20), puis la hausse vers le
# sommet de 103,0 (bougie 3).
BARS = [
    (102.0, 102.4, 101.9, 102.3), (102.3, 102.6, 102.2, 102.5), (102.5, 102.8, 102.4, 102.7), (102.7, 103.0, 102.5, 102.6),
    (102.6, 102.8, 101.8, 101.9), (101.9, 102.6, 101.2, 101.3), (101.3, 102.0, 100.6, 100.7), (100.7, 101.4, 100.0, 100.1),
    (100.1, 100.8, 99.5, 99.6), (99.6, 100.2, 99.2, 99.3), (99.3, 99.8, 99.0, 99.6), (99.6, 100.0, 99.4, 99.9),
    (99.9, 100.2, 99.5, 100.0), (100.0, 100.3, 99.6, 99.8), (99.8, 100.0, 99.5, 99.6), (99.6, 99.8, 99.3, 99.4),
    (99.4, 99.5, 98.5, 98.7), (98.7, 99.3, 98.6, 99.2), (99.2, 100.6, 99.1, 100.5), (100.5, 100.9, 99.8, 100.8),
    (100.8, 100.9, 99.7, 100.2), (100.2, 101.0, 100.1, 100.9), (100.9, 102.0, 100.8, 101.9), (101.9, 103.2, 101.8, 103.1),
    (103.1, 103.3, 102.9, 103.0), (103.0, 103.2, 102.8, 103.0), (103.0, 103.1, 102.8, 102.9), (102.9, 103.1, 102.8, 103.0),
]


def frame(bars=BARS, start="2026-12-10 03:40", flip=None):
    rows = [(flip - o, flip - l, flip - h, flip - c) for o, h, l, c in bars] if flip else bars
    index = pd.date_range(start, periods=len(rows), freq="min", tz="UTC")
    return pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index).assign(spread=SPREAD)


def arrays(bars):
    m = fvg.prepare(bars, 1)
    return [m[k] for k in ("open", "high", "low", "close", "spread")], m


def test_setup_is_the_gap_left_after_a_swept_low_with_stop_under_the_low_and_target_under_the_intact_high():
    prices, m = arrays(frame())
    found = {s["i"]: s for s in fvg.setups(*prices, m["joined"])}
    assert 19 in found
    setup = found[19]
    assert setup["entree"] == pytest.approx(99.8)              # bord haut du trou
    assert setup["stop"] == pytest.approx(98.5 - SPREAD)       # un écart sous le plus bas du balayage
    assert setup["sommet"] == pytest.approx(103.0 - SPREAD)    # un écart sous le sommet intact
    assert setup["balayage"] is True                           # le creux de 99,0 a été percé puis repris
    # Aucun achat proposé avant que le trou soit formé : rien ne regarde l'avenir.
    assert all(i >= 19 for i in found)


def test_order_fills_on_the_return_into_the_gap_and_leaves_at_the_target():
    prices, m = arrays(frame())
    done = fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98)
    assert (done["ouverture"], done["fermeture"], done["issue"]) == (20, 23, "objectif")
    assert done["entree"] == pytest.approx(99.8) and done["sortie"] == pytest.approx(102.98)


def test_stop_wins_when_the_price_falls_and_an_unfilled_order_is_dropped():
    falling = list(BARS)
    falling[21] = (100.2, 100.3, 98.4, 98.6)
    prices, m = arrays(frame(falling))
    done = fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98)
    assert (done["fermeture"], done["issue"]) == (21, "stop") and done["sortie"] == pytest.approx(98.48)
    away = list(BARS)
    away[20] = (100.8, 101.2, 100.4, 101.1)     # le cours ne revient pas dans le trou et atteint l'objectif
    away[21] = (101.1, 101.9, 101.0, 101.8)
    prices, m = arrays(frame(away))
    assert fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98) is None


def test_position_is_closed_at_the_bid_after_the_holding_time_or_before_a_break():
    flat = list(BARS[:21]) + [(100.2, 100.4, 100.0, 100.2)] * 80
    prices, m = arrays(frame(flat))
    done = fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98)
    assert (done["fermeture"], done["issue"]) == (20 + fvg.HOLD, "durée") and done["sortie"] == pytest.approx(100.2 - SPREAD / 2)
    bars = frame(flat)
    bars.index = bars.index[:30].append(bars.index[30:] + pd.Timedelta(hours=5))     # coupure après la bougie 29
    prices, m = arrays(bars)
    assert fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98)["fermeture"] == 29
    bars.index = frame(flat).index[:20].append(frame(flat).index[20:] + pd.Timedelta(hours=5))     # coupure juste après le trou : l'ordre ne la passe pas
    prices, m = arrays(bars)
    assert fvg.play(*prices, m["last"], 19, 99.8, 98.48, 102.98) is None


def test_trades_pay_the_spread_and_the_sale_is_the_mirror_of_the_purchase():
    long = fvg.trades_of(frame(), 1, "GOLD", "COMMODITIES", "1 min")
    video = long[(long["idee"] == fvg.VARIANTS[0][0]) & (long["sens"] == "achat")]
    assert len(video) == 1
    trade = video.iloc[0]
    assert trade["resultat_pct"] == pytest.approx((102.98 - 99.8) / 99.8 * 100)
    assert trade["brut_pct"] - trade["resultat_pct"] == pytest.approx(trade["ecart_pct"]) and trade["ecart_pct"] == pytest.approx(SPREAD / 99.8 * 100)
    assert trade["r"] == pytest.approx((102.98 - 99.8) / (99.8 - 98.48))
    assert trade["ouverture_utc"] == pd.Timestamp("2026-12-10 04:00", tz="UTC")
    short = fvg.trades_of(frame(flip=200.0), 1, "GOLD", "COMMODITIES", "1 min")
    mirror = short[(short["idee"] == fvg.VARIANTS[0][0]) & (short["sens"] == "vente")]
    assert len(mirror) == 1 and mirror.iloc[0]["r"] == pytest.approx(trade["r"])
    assert mirror.iloc[0]["entree"] == pytest.approx(100.2) and mirror.iloc[0]["sortie"] == pytest.approx(97.02)
    # Une position à la fois par variante.
    for _, part in long.groupby("idee"):
        assert (part["ouverture_utc"].iloc[1:].to_numpy() > part["fermeture_utc"].iloc[:-1].to_numpy()).all()


def test_of_two_waiting_orders_the_first_filled_opens_the_position():
    # Deux trous de suite laissent deux ordres d'achat, à 100,6 (bougie 22) puis à 101,2 (bougie 23). Le cours revient
    # d'abord à 101,2 (bougie 25), puis à 100,6 (bougie 27) : garder le premier ordre, servi plus tard et moins cher,
    # supposerait connu à la bougie 25 que le cours descendra encore.
    bars = [(100.0, 100.1, 99.9, 100.0)] * 20 + [
        (100.0, 100.2, 99.9, 100.1), (100.1, 100.6, 100.1, 100.5), (100.6, 101.2, 100.6, 101.1), (101.2, 101.8, 101.2, 101.7),
        (101.7, 101.9, 101.21, 101.6), (101.6, 101.7, 101.1, 101.3), (101.3, 101.4, 100.9, 101.0), (101.0, 101.1, 100.5, 100.7),
    ] + [(100.7, 100.8, 100.6, 100.7)] * 70
    trades = fvg.trades_of(frame(bars, start="2026-03-02 08:00"), 1)
    buys = trades[(trades["idee"] == fvg.VARIANTS[2][0]) & (trades["sens"] == "achat")]
    assert list(buys["ouverture_utc"]) == [pd.Timestamp("2026-03-02 08:25", tz="UTC")] and buys.iloc[0]["entree"] == pytest.approx(101.2)
    # Les deux servis dans la même bougie (la 25 descend d'un trait à 100,5) : le plus haut est touché le premier.
    bars[25:28] = [(101.6, 101.7, 100.5, 100.7)] + [(100.7, 100.8, 100.6, 100.7)] * 2
    trades = fvg.trades_of(frame(bars, start="2026-03-02 08:00"), 1)
    buys = trades[(trades["idee"] == fvg.VARIANTS[2][0]) & (trades["sens"] == "achat")]
    assert list(buys["ouverture_utc"]) == [pd.Timestamp("2026-03-02 08:25", tz="UTC")] and buys.iloc[0]["entree"] == pytest.approx(101.2)


def test_a_gap_across_missing_minutes_is_not_a_setup_and_the_sweep_is_required_by_the_video_variants():
    bars = frame()
    bars.index = bars.index[:18].append(bars.index[18:] + pd.Timedelta(minutes=3))     # trois minutes sans cours dans l'impulsion
    prices, m = arrays(bars)
    assert 19 not in {s["i"] for s in fvg.setups(*prices, m["joined"])}
    quiet = list(BARS)
    quiet[16] = (99.4, 99.5, 99.05, 99.1)      # le creux de 99,0 n'est pas percé
    quiet[17] = (99.1, 99.3, 99.05, 99.2)
    prices, m = arrays(frame(quiet))
    found = {s["i"]: s for s in fvg.setups(*prices, m["joined"])}
    assert found[19]["balayage"] is False
    names = set(fvg.trades_of(frame(quiet), 1)["idee"])
    assert fvg.VARIANTS[2][0] in names and fvg.VARIANTS[0][0] not in names


def test_report_measures_each_variant_on_both_periods(tmp_path):
    trades = pd.concat([fvg.trades_of(frame(start=day), 1, "GOLD", "COMMODITIES", "1 min") for day in ("2026-11-02 03:40", "2026-12-10 03:40")])
    review = {"bucket_minutes": 15, "min_groups": 30, "cut_t": -2.0, "keep_t": 2.0}
    split = pd.Timestamp("2026-12-01", tz="UTC")
    rows = {r["idee"]: r for r in fvg.table(trades, ["idee"], review, split)}
    row = rows[fvg.VARIANTS[0][0]]
    assert row["trades"] == 2 and row["net_debut_pct"] == pytest.approx(row["net_fin_pct"]) and row["verdict"] == "trop tôt" and not row["tient"]
    text = fvg.to_markdown(pd.DataFrame(), trades, fvg.video_check({"GOLD": ("COMMODITIES", frame())}), review, {"minute": 1})
    assert "Contrôle" in text and "| 04 h 59 | 99,80 | 98,48 | 102,98 | oui | objectif | 102,98 |" in text
    assert "balayage, trou, objectif au sommet | 1 min | 2 |" in text and "L'or seul" in text
    assert "| Version | Bougie | Trades | Au stop | À l'objectif | À la durée |" in text and "objectif au sommet | 1 min | 2 | 0 % | 100 % | 0 % |" in text
    assert "Aucun trade" in fvg.to_markdown(pd.DataFrame(), pd.DataFrame(), [], review, {})


def test_video_order_is_served_only_if_the_ask_comes_back_to_the_entry_before_the_target(monkeypatch):
    markets = {"GOLD": ("COMMODITIES", frame())}
    review = {"bucket_minutes": 15, "min_groups": 30, "cut_t": -2.0, "keep_t": 2.0}
    trades = fvg.trades_of(frame(), 1, "GOLD", "COMMODITIES", "1 min")
    # Tracé à 3 h 59 (bougie 19) : le prix vendeur revient à 99,71 à 4 h 00, l'objectif est touché à 4 h 03.
    monkeypatch.setattr(fvg, "VIDEO", {**fvg.VIDEO, "trace": "2026-12-10 03:59", "entree": 99.8, "objectif": 102.98})
    order = fvg.video_order(markets)
    assert order["servi"] and order["plus_bas_vendeur"] == pytest.approx(99.71)
    assert order["heure_plus_bas"] == pd.Timestamp("2026-12-10 04:00", tz="UTC") and order["objectif_touche"] == pd.Timestamp("2026-12-10 04:03", tz="UTC")
    assert "le prix vendeur le plus bas a été 99,71 à 05 h 00, avant que l'objectif soit touché à 05 h 03. L'achat à 99,8 aurait été servi." in fvg.to_markdown(
        pd.DataFrame(), trades, [], review, {"minute": 1}, order)
    # Une entrée plus basse que le retour du cours : pas servi, la hausse se fait sans l'ordre.
    monkeypatch.setattr(fvg, "VIDEO", {**fvg.VIDEO, "entree": 99.5})
    missed = fvg.video_order(markets)
    assert not missed["servi"] and "l'ordre d'achat n'aurait pas été servi" in fvg.to_markdown(pd.DataFrame(), trades, [], review, {"minute": 1}, missed)
    assert fvg.video_order({}) is None


def test_minute_files_need_highs_and_lows_and_resampling_keeps_the_extremes(tmp_path):
    from fast import replay

    (tmp_path / "classes.json").write_text('{"GOLD": "COMMODITIES", "OLD": "INDICES"}', encoding="utf-8")
    frame().to_csv(tmp_path / "GOLD.csv.gz", compression="gzip")
    frame()[["close", "spread"]].to_csv(tmp_path / "OLD.csv.gz", compression="gzip")      # fichier d'avant : clôtures seules
    markets = fvg.minute_markets(tmp_path)
    assert list(markets) == ["GOLD"] and markets["GOLD"][0] == "COMMODITIES"
    five = fvg.resample(markets["GOLD"][1], 5)
    assert five.iloc[0]["high"] == 103.0 and five.iloc[0]["low"] == 101.8 and five.iloc[0]["open"] == 102.0 and five.iloc[0]["close"] == 101.9
    assert set(replay.load(tmp_path)) == {"GOLD", "OLD"}       # le rejeu lit les deux formats

    class History:
        def market(self, epic):
            return {"instrument": {"type": "INDICES"}}

        def candles(self, epic, resolution, start, end, old):
            index = pd.date_range(end - pd.Timedelta(minutes=3), periods=3, freq="min")
            return pd.DataFrame({"open": 1.0, "high": 2.0, "low": 0.5, "close": 1.5, "volume": 0.0, "spread": 0.02}, index=index)

    # Un fichier récent mais sans plus haut ni plus bas est retéléchargé en entier.
    replay.fetch(History(), tmp_path, frame().index[-1] + pd.Timedelta(hours=1), 2, ["OLD"])
    assert list(pd.read_csv(tmp_path / "OLD.csv.gz", index_col=0).columns) == ["open", "high", "low", "close", "volume", "spread"]
    assert set(fvg.minute_markets(tmp_path)) == {"GOLD", "OLD"}


def test_the_published_report_survives_a_run_without_minute_quotes(tmp_path, capsys):
    report = tmp_path / "report.md"
    fvg.finish(report, "complet", {"GOLD": ()})
    fvg.finish(report, "à moitié", {})
    assert report.read_text(encoding="utf-8") == "complet" and "à moitié" in capsys.readouterr().out

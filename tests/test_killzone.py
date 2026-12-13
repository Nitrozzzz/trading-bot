import pandas as pd
import pytest

from fast import fvg, killzone as kz
from tests.test_fvg import BARS, SPREAD, frame

# Mêmes bougies que test_fvg : creux de 99,0 (bougie 10) percé à 98,5 (bougie 16), première clôture repassée
# au-dessus à la bougie 17, hausse vers le sommet de 103,0 (bougie 3).
RISK = 99.21 - 98.48     # reprise : achat 99,21 (ouverture de la bougie 18, prix vendeur), stop 98,48


@pytest.fixture(autouse=True)
def small(monkeypatch):
    """Réglages réduits pour des bougies d'une minute : niveaux sur 3 bougies, passage de 5 bougies au plus."""
    for name, value in {"PIVOT_MIN": 3, "LOOKBACK_MIN": 240, "SWEEP_MIN": 5, "HOLD_MIN": 60}.items():
        monkeypatch.setattr(kz, name, value)


def found(bars, mode):
    m = fvg.prepare(bars, 1)
    prices = [m[k] for k in ("open", "high", "low", "close", "spread", "last")]
    return prices, [s for s in kz.setups(*prices, 1) if s["mode"] == mode]


def test_reprise_buys_the_open_after_the_first_close_back_above_the_swept_low_without_reading_ahead():
    prices, setups = found(frame(), "reprise")
    assert len(setups) == 1
    s = setups[0]
    assert (s["signal"], s["fill"]) == (17, 18)
    assert s["entree"] == pytest.approx(99.2 + SPREAD / 2)     # ouverture suivante, au prix vendeur
    assert s["stop"] == pytest.approx(98.5 - SPREAD)           # un écart sous le plus bas du passage
    assert s["sommet"] == pytest.approx(103.0 - SPREAD)        # un écart sous le plus haut sommet intact
    assert found(frame(BARS[:19]), "reprise")[1] == setups     # les bougies d'après l'entrée ne changent rien


def test_steps_move_the_stop_to_entry_sell_two_thirds_at_twice_the_risk_and_the_rest_at_the_target():
    prices, (s,) = found(frame(), "reprise")
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert (done["ouverture"], done["fermeture"], done["issue"]) == (18, 23, "objectif")
    assert done["sortie"] == pytest.approx(2 / 3 * (99.21 + 2 * RISK) + 1 / 3 * 102.98)
    plain = kz.play(*prices, s, s["sommet"], False, 60)        # sans palier : tout à l'objectif
    assert plain["sortie"] == pytest.approx(102.98)


def test_stop_raised_to_entry_only_from_the_next_candle_then_closes_the_trade_flat():
    back = list(BARS)
    back[19] = (100.5, 100.6, 99.0, 99.1)     # +1 risque atteint à la bougie 18, retour sous l'entrée à la 19
    prices, (s,) = found(frame(back), "reprise")
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert (done["fermeture"], done["issue"]) == (19, "entrée") and done["sortie"] == pytest.approx(99.21)
    after = list(BARS)
    after[20] = (100.8, 100.9, 99.0, 99.1)    # deux tiers vendus à la bougie 19, le reste sort à l'entrée à la 20
    prices, (s,) = found(frame(after), "reprise")
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert (done["fermeture"], done["issue"]) == (20, "partiel puis entrée")
    assert (done["sortie"] - done["entree"]) / RISK == pytest.approx(2 / 3 * 2)


def test_full_stop_wins_inside_a_candle_and_time_closes_at_the_bid():
    down = list(BARS)
    down[18] = (99.2, 100.6, 98.4, 98.6)      # +1 risque et stop dans la même bougie : le stop passe d'abord
    prices, (s,) = found(frame(down), "reprise")
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert (done["fermeture"], done["issue"]) == (18, "stop") and done["sortie"] == pytest.approx(98.48)
    flat = list(BARS[:19]) + [(99.4, 99.6, 99.3, 99.5)] * 80
    flat[18] = (99.2, 99.6, 99.1, 99.4)
    prices, (s,) = found(frame(flat), "reprise")
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert (done["fermeture"], done["issue"]) == (18 + 60, "durée") and done["sortie"] == pytest.approx(99.5 - SPREAD / 2)


def test_order_under_the_low_is_filled_at_its_price_and_stopped_in_the_same_candle_when_the_fall_goes_on():
    prices, setups = found(frame(), "sous")
    s = next(s for s in setups if s["fill"] == 16)
    assert s["entree"] == pytest.approx(99.0 * (1 - kz.UNDER))
    assert s["stop"] == pytest.approx(s["entree"] * (1 - kz.STOP_PCT))
    done = kz.play(*prices, s, s["sommet"], True, 60)          # le plus bas de la bougie (98,5) est sous le stop
    assert (done["fermeture"], done["issue"]) == (16, "stop")
    assert done["entree"] == pytest.approx(s["entree"]) and done["sortie"] == pytest.approx(s["stop"])
    shallow = list(BARS)
    shallow[16] = (99.4, 99.5, 98.7, 98.8)                     # servi, stop épargné : la suite monte à l'objectif
    prices, setups = found(frame(shallow), "sous")
    s = next(s for s in setups if s["fill"] == 16)
    done = kz.play(*prices, s, s["sommet"], True, 60)
    assert done["issue"] == "objectif" and done["fermeture"] == 23


def test_window_keeps_entries_inside_the_three_slots_and_selling_mirrors_buying():
    inside = kz.trades_of(frame(), 1, "GOLD", "COMMODITIES", "1 min")              # 4 h 57 à Paris
    outside = kz.trades_of(frame(start="2026-12-10 06:40"), 1)                      # 7 h 57 à Paris
    video = kz.VIDEO_RULES[0]
    buys = lambda trades, idea: trades[(trades["idee"] == idea) & (trades["sens"] == "achat")]
    assert len(buys(inside, video)) == 1 and (outside["idee"] == video).sum() == 0
    assert len(buys(outside, "reprise, toute heure, sommet, paliers")) == 1
    buy = buys(inside, video).iloc[0]
    sell = kz.trades_of(frame(flip=200.0), 1)
    sell = sell[(sell["idee"] == video) & (sell["sens"] == "vente")].iloc[0]
    assert (buy["sens"], sell["sens"]) == ("achat", "vente")
    assert sell["r"] == pytest.approx(buy["r"]) and sell["stop"] == pytest.approx(200.0 - buy["stop"])
    assert buy["vise_r"] == pytest.approx((102.98 - 99.21) / RISK)


def test_entry_candle_must_open_inside_the_slot():
    edge = kz.trades_of(frame(start="2026-12-10 04:42"), 1)     # reprise décidée à 5 h 59, achat à 6 h 00 pile
    assert ((edge["idee"] == kz.VIDEO_RULES[0]) & (edge["sens"] == "achat")).sum() == 0


def test_two_orders_filled_in_one_candle_take_the_higher_one_which_is_touched_first():
    two = [(101.0, 101.4, 100.9, 101.3), (101.3, 101.8, 101.2, 101.7), (101.7, 102.4, 101.6, 102.3), (102.3, 103.0, 102.2, 102.5),
           (102.5, 102.6, 101.4, 101.5), (101.5, 101.6, 100.4, 100.5), (100.5, 100.6, 99.4, 99.5), (99.5, 99.7, 99.0, 99.6),
           (99.6, 100.4, 99.5, 100.3), (100.3, 100.9, 100.2, 100.8), (100.8, 101.0, 100.3, 100.4), (100.4, 100.5, 99.9, 100.0),
           (100.0, 100.2, 99.6, 100.1), (100.1, 100.6, 100.0, 100.5), (100.5, 100.8, 100.3, 100.6), (100.6, 100.7, 100.1, 100.2),
           (100.2, 100.3, 98.8, 98.9)] + [(98.9, 99.0, 98.85, 98.9)] * 8     # creux de 99,0 puis de 99,6, percés ensemble à la bougie 16
    trades = kz.trades_of(frame(two), 1)
    first = trades[(trades["idee"] == "sous le creux, toute heure, sommet, paliers") & (trades["sens"] == "achat")].iloc[0]
    assert first["entree"] == pytest.approx(99.6 * (1 - kz.UNDER))     # pas l'ordre du bas (98,85), servi après
    assert first["issue"] == "stop" and first["r"] == pytest.approx(-1)


def test_limit_order_candle_closing_above_the_steps_sells_at_the_steps_not_at_the_next_open():
    bars = [(100.0, 100.1, 99.9, 100.0)] * 3 + [(100.0, 101.4, 99.4, 101.3), (101.5, 101.6, 101.4, 101.5)]
    prices, _ = found(frame(bars), "sous")
    order = {"fill": 3, "entree": 99.5, "stop": 99.2, "at_open": False}     # +2 risques à 100,1, objectif à 101,0
    done = kz.play(*prices, order, 101.0, True, 60)
    assert (done["fermeture"], done["issue"]) == (3, "objectif")
    assert done["sortie"] == pytest.approx(2 / 3 * 100.1 + 1 / 3 * 101.0)

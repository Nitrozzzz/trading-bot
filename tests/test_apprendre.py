"""Le retour sur les trades (fast/apprendre.py) : parcours, leçons, et le jugement jour par jour sans regarder la suite."""

from datetime import timedelta

import numpy as np
import pandas as pd
import pytest

from fast import apprendre, explore
from tests.test_fast import EXPLORE_START, explore_config, explore_desk, market_row


def journal(days=40, per_day=30, seed=1, edge=0.3):
    """Une idée qui voit juste l'après-midi seulement (+edge % brut) et son miroir, sur un marché à 0,1 % d'écart."""
    rng, rows = np.random.default_rng(seed), []
    for day in range(days):
        for i in range(per_day):
            hour = 9 if i % 2 else 15
            opened = pd.Timestamp("2026-06-01", tz="UTC") + pd.Timedelta(days=day, hours=hour, minutes=15 * (i // 2 % 4))
            gross = rng.normal(edge if hour == 15 else 0.0, 0.5)
            for idea, way in (("elan", 1), ("retour", -1)):
                rows.append({"ouverture_utc": opened, "fermeture_utc": str(opened + pd.Timedelta(minutes=30))[:19], "marche": f"M{i % 5}", "classe": "INDICES",
                             "idee": idea, "sens": "achat" if way > 0 else "vente", "force": 5.0, "mouvement_pct": 1.0, "ecart_pct": 0.1,
                             "brut_pct": way * gross, "resultat_pct": way * gross - 0.1, "reel": 0, "note": "", "habituel_pct": 0.2, "jour_pct": 1.0})
    return pd.DataFrame(rows)


def test_lessons_find_the_context_that_wins_and_find_nothing_in_noise():
    cfg = explore_config()
    rules = {r["regle"]: r for r in apprendre.compare(apprendre.walk(journal(), cfg), cfg)}
    assert rules["tout"]["net_pct"] == pytest.approx(-0.1, abs=0.001)          # l'idée et son miroir : il ne reste que l'écart
    assert rules["lecons"]["net_pct"] > 0.1 and rules["lecons"]["t"] > 3 and 0 < rules["lecons"]["trades"] < rules["tout"]["trades"] / 2
    noise = {r["regle"]: r for r in apprendre.compare(apprendre.walk(journal(edge=0.0), cfg), cfg)}
    assert noise["lecons"]["trades"] < 0.05 * noise["tout"]["trades"]


def test_a_day_is_forecast_without_its_own_trades_nor_the_next_ones():
    cfg, trades = explore_config(), journal(days=12)
    whole = apprendre.walk(trades, cfg)
    twisted = trades.assign(brut_pct=trades["brut_pct"].where(trades["ouverture_utc"] < "2026-06-08", 99.0))
    same = apprendre.walk(twisted, cfg)
    until = whole["ouverture_utc"] < "2026-06-09"      # le 8 juin est prévu avec les jours d'avant : son propre résultat n'y change rien
    pd.testing.assert_series_equal(whole.loc[until, "prevu_pct"], same.loc[until, "prevu_pct"])
    assert whole["ouverture_utc"].min() >= pd.Timestamp("2026-06-02", tz="UTC")


def test_lessons_survive_the_disk_and_note_a_forecast_on_new_trades(tmp_path):
    cfg = explore_config()
    apprendre.fit(journal(), cfg).save(tmp_path / apprendre.LESSONS)
    model = apprendre.Lessons.load(tmp_path / apprendre.LESSONS)
    assert apprendre.Lessons.load(tmp_path / "rien.json") is None
    trade = lambda idea, hour, way: {"idee": idea, "marche": "M1", "classe": "INDICES", "direction": way, "ouverture": f"2026-07-20T{hour}:00:00+00:00",
                                     "force": 5.0, "mouvement_pct": 1.0, "ecart_pct": 0.1, "habituel_pct": 0.2, "jour_pct": 1.0}
    fresh = [trade("elan", 15, 1), trade("retour", 15, -1), trade("inconnue", 15, 1)]
    apprendre.forecast(model, fresh, cfg)
    assert fresh[0]["prevu_pct"] > 0.1 and fresh[1]["prevu_pct"] < -0.1 and abs(fresh[2]["prevu_pct"]) < 0.05


def test_a_trade_keeps_its_best_and_worst_moment(tmp_path):
    cfg = explore_config(ideas=[{"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}])
    tape, book, notes = explore.Tape([5]), {}, []
    for i in range(45):
        tape.add(explore.quote(market_row("US100", 100.0 * (1 + 0.0001 * (i % 2)))), EXPLORE_START + timedelta(minutes=i))
    now, trades = EXPLORE_START + timedelta(minutes=45), []
    lessons = lambda fresh: [notes.append(t["idee"]) or t.update(prevu_pct=0.5) for t in fresh]
    for minute, price in ((0, 101.0), (10, 103.0), (20, 100.0), (31, 101.0)):
        explore.cycle(cfg, tape, book, [market_row("US100", price)], now + timedelta(minutes=minute), trades, lessons=lessons)
    row = trades[0]
    assert notes[0] == "elan-5" and row["prevu_pct"] == 0.5
    assert (row["mieux_pct"], row["mieux_min"]) == (pytest.approx(1.98, abs=0.01), 10) and row["pire_pct"] == pytest.approx(-0.99, abs=0.01)
    paths = apprendre.paths(explore.pd.DataFrame(trades))
    assert paths[0]["perdants"] == 1.0 and paths[0]["rendu"] == 1.0 and paths[0]["jamais"] == 0.0       # gagnant en route, perdant à la fin


def test_real_orders_go_first_to_the_trades_the_lessons_rate_best(tmp_path):
    ex, cfg, broker, desk = explore_desk(tmp_path, orders_per_cycle=1)
    quotes = {name: ex.quote(market_row(name, 100.0, 0.02)) for name in ("US100", "DE40")}
    broker.price.update(US100=100.0, DE40=100.0)
    signal = {"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.01, "hold": 30}
    fresh = [ex.open_trade(signal, quotes[name], EXPLORE_START) | {"prevu_pct": value} for name, value in (("US100", -0.1), ("DE40", 0.2))]
    assert ex.send_orders(cfg, desk, {}, fresh, quotes, EXPLORE_START) == 1
    assert [t["marche"] for t in fresh if t["reel"]] == ["DE40"]


def test_paper_trades_left_open_by_a_long_stop_are_dropped_not_judged(tmp_path):
    ex, cfg, broker, _ = explore_desk(tmp_path)
    old = ex.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.01, "hold": 30}, ex.quote(market_row("US100", 100.0)), EXPLORE_START - timedelta(days=5))
    recent = old | {"marche": "DE40", "sortie_prevue": (EXPLORE_START + timedelta(minutes=20)).isoformat()}
    ex.save_book(tmp_path, {1: old, 2: recent})
    ex.run_session(broker, cfg | {"orders": False}, tmp_path, until=EXPLORE_START, clock=lambda: EXPLORE_START, sleep=lambda _: None)
    assert [t["marche"] for t in ex.load_book(tmp_path).values()] == ["DE40"] and not len(ex.load_trades(tmp_path))

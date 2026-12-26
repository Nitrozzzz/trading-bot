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


def test_an_idea_without_a_winner_does_not_print_nan():
    lost = journal(days=1, per_day=2).assign(mieux_pct=0.2, pire_pct=-0.2, brut_pct=-0.05, resultat_pct=-0.15)
    text = "\n".join(apprendre.report_lines(lost, explore_config()))
    assert "| elan | 2 | 100 % |" in text and "nan %" not in text


def test_lessons_find_the_context_that_wins_and_find_nothing_in_noise():
    cfg = explore_config()
    rules = {r["regle"]: r for r in apprendre.compare(apprendre.walk(journal(), cfg), cfg)}
    assert rules["tout"]["net_pct"] == pytest.approx(-0.1, abs=0.001)          # l'idée et son miroir : il ne reste que l'écart
    assert rules["lecons"]["net_pct"] > 0.1 and rules["lecons"]["t"] > 3 and 0 < rules["lecons"]["trades"] < rules["tout"]["trades"] / 2
    noise = {r["regle"]: r for r in apprendre.compare(apprendre.walk(journal(edge=0.0), cfg), cfg)}
    assert noise["lecons"]["trades"] < 0.05 * noise["tout"]["trades"]


def test_learning_in_slices_changes_nothing(monkeypatch):
    cfg, trades = explore_config(), journal(days=3)
    whole = apprendre.fit(trades, cfg).weights
    monkeypatch.setattr(apprendre, "BATCH", 7)      # 180 trades appris par tranches de 7
    np.testing.assert_allclose(apprendre.fit(trades, cfg).weights, whole)


def test_a_day_is_forecast_without_its_own_trades_nor_the_next_ones():
    cfg, trades = explore_config(), journal(days=12)
    whole = apprendre.walk(trades, cfg)
    twisted = trades.assign(**{name: trades[name].where(trades["ouverture_utc"] < "2026-06-08", 99.0) for name in ("brut_pct", "resultat_pct")})
    same = apprendre.walk(twisted, cfg)
    until = whole["ouverture_utc"] < "2026-06-09"      # le 8 juin est prévu avec les jours d'avant : son propre résultat n'y change rien
    seen = ["prevu_pct", "t_case"]                      # le gain prévu, et le t de la case qui fait couper ou garder
    pd.testing.assert_frame_equal(whole.loc[until, seen], same.loc[until, seen])
    assert whole["ouverture_utc"].min() >= pd.Timestamp("2026-06-02", tz="UTC") and whole.loc[until, "t_case"].notna().any()


def test_each_choice_keeps_its_own_trades_and_the_slices_go_from_worst_to_best_forecast():
    day, net = pd.Timestamp("2026-06-01", tz="Europe/Paris"), np.array([-0.4, 0.3, -0.2, 0.2, -0.3, 0.5, -0.1, 0.4])
    walked = pd.DataFrame({"jour": [day + pd.Timedelta(days=i // 2) for i in range(8)], "ecart_pct": 0.1, "prevu_pct": [0.0, 0.3, 0.05, 0.2, 0.0, 0.4, 0.1, 0.5],
                           "t_case": [-3.0, np.nan, 0.0, 2.5, -2.0, 3.0, np.nan, 1.0], "resultat_pct": net, "brut_pct": net + 0.1})
    rows = {r["regle"]: r for r in apprendre.compare(walked, explore_config())}
    assert [rows[name]["trades"] for name in apprendre.POLICIES] == [8, 6, 2, 4]       # tout, sans les t de -2 ou moins, les t de 2 ou plus, prévu au-dessus de l'écart
    assert (rows["tout"]["debut"], rows["tout"]["fin"], rows["couper"]["net_pct"]) == (pytest.approx(-0.025), pytest.approx(0.125), pytest.approx(1.1 / 6))
    assert [r["net"] for r in apprendre.calibration(walked, 2)] == [pytest.approx(-0.25), pytest.approx(0.35)]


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


def test_first_trades_that_did_not_move_do_not_blind_the_forecast():
    cfg, trades = explore_config(), journal(days=4)
    later = trades["ouverture_utc"] >= "2026-06-02"
    walked = apprendre.walk(trades.assign(brut_pct=trades["brut_pct"].where(later, 0.0)), cfg)      # premier jour : cours figés, brut nul
    assert len(walked) == later.sum() and np.isfinite(walked["prevu_pct"]).all()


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


def test_the_path_table_counts_the_spread_and_what_winners_keep():
    trades = pd.DataFrame({"idee": "a", "ecart_pct": 0.1, "mieux_pct": [1.0, 0.05, 0.5], "pire_pct": [-0.5, -1.0, -0.3],
                           "brut_pct": [0.6, -0.8, -0.1], "resultat_pct": [0.5, -0.9, -0.2]})
    row = apprendre.paths(trades)[0]
    # le deuxième n'a jamais couvert son écart (0,05 % au mieux pour 0,1 % payé) ; le gagnant garde 0,6 de son meilleur moment de 1,0
    assert (row["jamais"], row["rendu"], row["garde"]) == (pytest.approx(1 / 3), pytest.approx(1 / 3), pytest.approx(0.6))
    assert (row["mieux_pct"], row["pire_pct"], row["rapport"]) == (pytest.approx(1.55 / 3), pytest.approx(0.6), pytest.approx(1.55 / 1.8))


def test_real_orders_go_first_to_the_trades_the_lessons_rate_best(tmp_path):
    ex, cfg, broker, desk = explore_desk(tmp_path, orders_per_cycle=1)
    quotes = {name: ex.quote(market_row(name, 100.0, spread)) for name, spread in (("US100", 0.02), ("DE40", 0.02), ("FR40", 0.3))}
    broker.price.update(US100=100.0, DE40=100.0, FR40=100.0)
    signal = {"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.01, "hold": 30}
    # FR40 : le plus gros gain prévu, mais mangé par son écart de 0,3 %
    fresh = [ex.open_trade(signal, quotes[name], EXPLORE_START) | {"prevu_pct": value} for name, value in (("US100", -0.1), ("DE40", 0.2), ("FR40", 0.25))]
    assert ex.send_orders(cfg, desk, {}, fresh, quotes, EXPLORE_START) == 1
    assert [t["marche"] for t in fresh if t["reel"]] == ["DE40"]


def test_a_quarter_hour_is_one_try_and_each_market_has_its_own_scale():
    cfg, trades = explore_config(), journal(days=3).assign(marche="M0")
    once, twice = apprendre.fit(trades, cfg), apprendre.fit(pd.concat([trades, trades]), cfg)
    np.testing.assert_allclose(twice.weights, once.weights)       # les mêmes trades en double, dans les mêmes quarts d'heure : pas un essai de plus
    model = apprendre.fit(pd.concat([trades, trades.assign(marche="AGITE", brut_pct=trades["brut_pct"] * 10)]), cfg)
    calm, wild, unknown = model.scale(["M0", "AGITE", "JAMAIS-VU"])
    assert calm < unknown < wild


def test_paper_trades_left_open_by_a_long_stop_are_dropped_not_judged(tmp_path):
    ex, cfg, broker, _ = explore_desk(tmp_path)
    old = ex.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.01, "hold": 30}, ex.quote(market_row("US100", 100.0)), EXPLORE_START - timedelta(days=5))
    recent = old | {"marche": "DE40", "sortie_prevue": (EXPLORE_START + timedelta(minutes=20)).isoformat()}
    real = old | {"marche": "GOLD", "reel": True, "deal": "d1"}     # une position réelle aussi vieille n'est jamais oubliée : le compte la porte encore
    ex.save_book(tmp_path, {1: old, 2: recent, 3: real})
    ex.run_session(broker, cfg | {"orders": False}, tmp_path, until=EXPLORE_START, clock=lambda: EXPLORE_START, sleep=lambda _: None)
    assert [t["marche"] for t in ex.load_book(tmp_path).values()] == ["DE40", "GOLD"] and not len(ex.load_trades(tmp_path))


def test_a_new_journal_starts_from_the_lessons_of_history_instead_of_zero():
    cfg, trades = explore_config(), journal()
    history = apprendre.fit(trades, cfg)
    assert apprendre.fit(trades.iloc[:0], cfg, prior=history) is history and apprendre.fit(trades.iloc[:0], cfg) is None
    fresh = journal(days=1, per_day=4, seed=2).assign(marche="NEUF")     # quelques trades d'un marché que l'historique ne connaît pas
    seeded, cells = apprendre.fit(fresh, cfg, prior=history), apprendre.features(apprendre.usable(trades), cfg)
    blank = apprendre.fit(fresh, cfg)
    markets = apprendre.usable(trades)["marche"]
    told, kept, alone = (model.expect(cells, markets) for model in (history, seeded, blank))
    assert np.corrcoef(told, kept)[0, 1] > 0.99 and np.abs(kept).mean() > 3 * np.abs(alone).mean()   # huit trades ne font pas oublier l'historique, ni n'apprennent seuls
    # Mais le journal l'emporte quand il contredit l'amorce assez longtemps : le même historique, gains inversés.
    turned = apprendre.fit(trades.assign(brut_pct=-trades["brut_pct"]), cfg, prior=history)
    assert np.corrcoef(told, turned.expect(cells, markets))[0, 1] < -0.5
    assert seeded.squares["M0"][1] == pytest.approx(min(history.squares["M0"][1], apprendre.RIDGE)) and "NEUF" in seeded.squares


def test_cold_starts_compare_a_seeded_journal_with_a_blank_one_on_the_same_days():
    cfg = explore_config()
    table = apprendre.cold_starts(journal(), cfg, every=10, span=5, warm=10)
    assert set(table["bras"]) == {"zéro", "amorce"} and table["depart"].nunique() == 3 and (table.groupby(["depart", "regle"])["offerts"].nunique() == 1).all()
    rule = table[table["regle"] == "lecons"].groupby("bras")[["trades", "somme_pct"]].sum()
    # L'idée gagne l'après-midi : le journal amorcé le sait dès le premier matin, le journal neuf met des jours à le voir.
    assert rule.loc["amorce", "trades"] > 2 * rule.loc["zéro", "trades"] and rule.loc["amorce", "somme_pct"] > rule.loc["zéro", "somme_pct"] > -1
    text = "\n".join(apprendre.cold_lines(table))
    assert "| lecons | amorce | 3 |" in text and "nan" not in text.split("\n\n")[0]
    assert apprendre.cold_lines(apprendre.cold_starts(journal(days=5), cfg)) == ["Amorce : pas assez de jours pour un seul départ."]

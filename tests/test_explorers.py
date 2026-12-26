"""Explorateurs par angle (fast/explore.py) : filtres d'idée, meneur et suiveurs, horloge, niveaux, idées sur le papier, revue."""

from datetime import datetime, timedelta

import pandas as pd
import pytest
import yaml

from fast import explore, killzone as kz, replay
from tests.test_fast import EXPLORE_START, explore_config, explore_desk, market_row
from tests.conftest import Clock
from tests.test_fvg import BARS, SPREAD, frame

MOVE = {"name": "elan-5", "kind": "move", "window": 5, "z": 4.0, "side": "follow", "hold": 30}


def quiet(tape, names, minutes=45, **row):
    """Des marchés qui oscillent de 0,01 % pendant 45 minutes : de quoi connaître leur mouvement habituel."""
    for i in range(minutes):
        for name in names:
            tape.add(explore.quote(market_row(name, 100.0 * (1 + 0.0001 * (i % 2)), **row)), EXPLORE_START + timedelta(minutes=i))
    return EXPLORE_START + timedelta(minutes=minutes)


def test_an_idea_can_be_limited_to_classes_markets_spread_and_hours():
    q = explore.quote(market_row("NVDA", 100.0, 0.2, kind="SHARES"))
    assert explore.fits({}, q) and explore.fits({"classes": ["SHARES"], "markets": ["NVDA"], "max_spread_pct": 0.2}, q)
    assert not explore.fits({"classes": ["INDICES"]}, q) and not explore.fits({"markets": ["TSLA"]}, q)
    assert not explore.fits({"max_spread_pct": 0.1}, q)
    day, night = {"when": [14, 18]}, {"when": [22, 8]}          # la nuit passe minuit
    assert explore.fits(day, q, 14.0) and explore.fits(day, q, 17.98) and not explore.fits(day, q, 18.0) and not explore.fits(day, q, 9.5)
    assert explore.fits(night, q, 23.0) and explore.fits(night, q, 3.0) and not explore.fits(night, q, 8.0) and not explore.fits(night, q, 12.0)
    assert explore.paris_hour(EXPLORE_START + timedelta(minutes=45)) == 10.75
    assert explore.windows({"ideas": [MOVE, {"kind": "lead", "window": 15}, {"kind": "rank"}, {"kind": "move", "window": 5}]}) == [5, 15]

    # Dans une lecture : la même idée, limitée à l'après-midi, ne part pas à 10 h 45 ; limitée au matin, elle part.
    for when, entries in (([14, 18], 0), ([8, 14], 1)):
        cfg = explore_config(ideas=[MOVE | {"when": when}])
        tape = explore.Tape([5])
        now = quiet(tape, ["US100"])
        assert explore.cycle(cfg, tape, {}, [market_row("US100", 100.5)], now, [])["entrees"] == entries


def test_a_leader_move_takes_the_followers_that_have_not_moved_yet(tmp_path):
    lead = {"name": "meneur", "kind": "lead", "leader": "US500", "followers": ["CALM", "MOVED", "SHUT", "WIDE", "NEW"], "window": 5, "z": 3.0,
            "hold": 15, "angle": "liens", "max_spread_pct": 0.1, "orders": False}
    cfg = explore_config(ideas=[lead | {"side": "follow"}, lead | {"name": "contre-meneur", "side": "fade"}], per_cycle=1)
    tape, book = explore.Tape([5]), {}
    now = quiet(tape, ["US500", "CALM", "MOVED", "SHUT", "OTHER"])
    for i in range(45):
        tape.add(explore.quote(market_row("WIDE", 100.0 * (1 + 0.0001 * (i % 2)), 0.3)), EXPLORE_START + timedelta(minutes=i))
    # Le meneur perd 0,5 % d'un coup. CALM n'a pas bougé, MOVED a déjà suivi, SHUT est fermé, WIDE coûte trop cher,
    # NEW n'a pas encore d'habitude connue, OTHER n'est pas dans la liste.
    rows = [market_row("US500", 99.5), market_row("CALM", 100.0), market_row("MOVED", 99.7), market_row("SHUT", 100.0, status="CLOSED"),
            market_row("WIDE", 100.0, 0.3), market_row("NEW", 100.0), market_row("OTHER", 100.0)]
    counts = explore.cycle(cfg, tape, book, rows, now, tmp_path)
    assert {(idea, epic): trade["direction"] for (idea, epic), trade in book.items()} == {("meneur", "CALM"): -1, ("contre-meneur", "CALM"): 1}
    assert counts["entrees"] == 2
    trade = book[("meneur", "CALM")]
    assert trade["explorateur"] == "liens" and trade["papier"] and trade["mouvement_pct"] == pytest.approx(-0.5, abs=0.01)
    assert 0 < trade["habituel_pct"] < 0.05          # le mouvement habituel du meneur sur la fenêtre, en %
    # Sans mouvement inhabituel du meneur, rien ne part ; et le meneur lui-même n'est jamais son propre suiveur.
    assert not explore.leads(cfg["ideas"], {}, {"US500": {"moves": {5: (0.0001, 1.0)}}})
    own = [lead | {"side": "follow", "followers": None, "follower_classes": ["INDICES"]}]
    seens = {name: {"moves": {5: (-0.005, -30.0 if name == "US500" else 0.1)}} for name in ("US500", "CALM")}
    quotes = {name: explore.quote(market_row(name, 100.0)) for name in ("US500", "CALM")}
    assert [s["epic"] for s in explore.leads(own, quotes, seens)] == ["CALM"]


def test_an_idea_can_take_more_signals_a_minute_than_the_others(tmp_path):
    lead = {"name": "meneur", "kind": "lead", "leader": "US500", "followers": ["A", "B", "C"], "window": 5, "z": 3.0, "side": "follow", "hold": 15}
    for own, entries in ((None, 1), (20, 3)):
        cfg = explore_config(ideas=[lead | ({"per_cycle": own} if own else {})], per_cycle=1)
        tape = explore.Tape([5])
        now = quiet(tape, ["US500", "A", "B", "C"])
        rows = [market_row("US500", 100.5)] + [market_row(name, 100.0) for name in "ABC"]
        assert explore.cycle(cfg, tape, {}, rows, now, tmp_path / str(entries))["entrees"] == entries


def test_a_clock_idea_fires_once_a_day_at_its_hour(tmp_path):
    clock = {"name": "achat-15h30", "kind": "clock", "at": "15:30", "markets": ["US500", "US100", "SHUT"], "hold": 2, "angle": "horloge"}
    cfg = explore_config(ideas=[clock | {"side": "follow"}, clock | {"name": "vente-15h30", "side": "fade"}])
    rows = [market_row("US500", 100.0), market_row("US100", 200.0), market_row("SHUT", 50.0, status="CLOSED"), market_row("DE40", 300.0)]
    tape, book = explore.Tape([5]), {}
    at = lambda hour, minute, days=0: EXPLORE_START.replace(hour=hour, minute=minute) + timedelta(days=days)
    assert explore.cycle(cfg, tape, book, rows, at(15, 29), tmp_path)["entrees"] == 0
    assert explore.cycle(cfg, tape, book, rows, at(15, 30), tmp_path)["entrees"] == 4
    assert {(idea, epic): trade["direction"] for (idea, epic), trade in book.items()} == {
        ("achat-15h30", "US500"): 1, ("achat-15h30", "US100"): 1, ("vente-15h30", "US500"): -1, ("vente-15h30", "US100"): -1}
    assert book[("achat-15h30", "US500")]["explorateur"] == "horloge"
    counts = explore.cycle(cfg, tape, book, rows, at(15, 33), tmp_path)      # les trades sortent, l'idée ne repart pas le même jour
    assert counts["sorties"] == 4 and counts["entrees"] == 0 and not book
    assert explore.cycle(cfg, tape, book, rows, at(15, 40), tmp_path)["entrees"] == 0
    assert explore.cycle(cfg, tape, book, rows, at(15, 31, days=1), tmp_path)["entrees"] == 4   # le lendemain, à une minute près
    # Tout fermé à l'heure dite : l'idée attend l'ouverture pendant cinq minutes, pas plus.
    shut = [market_row("US500", 100.0, status="CLOSED"), market_row("US100", 200.0, status="CLOSED")]
    late, idle = explore.Tape([5]), {}
    assert explore.cycle(cfg, late, idle, shut, at(15, 30), tmp_path / "ferme")["entrees"] == 0
    assert explore.cycle(cfg, late, idle, rows, at(15, 34), tmp_path / "ferme")["entrees"] == 4
    assert explore.cycle(cfg, explore.Tape([5]), {}, rows, at(15, 35), tmp_path / "tard")["entrees"] == 0


def test_the_crowd_explorer_sides_with_or_against_the_other_clients_and_every_trade_notes_their_side(tmp_path):
    """Explorateur Foule : à l'heure dite, les marchés où au moins 70 % des clients du courtier sont du même côté, « avec »
    de leur côté et « contre » en face. La part des clients du côté d'un trade est notée avec chaque trade, quelle que soit l'idée."""
    crowd = {"name": "foule-avec", "kind": "clock", "at": "15:30", "share": 70, "hold": 2, "angle": "foule", "orders": False}
    cfg = explore_config(ideas=[crowd | {"side": "follow"}, crowd | {"name": "foule-contre", "side": "fade"},
                                {"name": "achat-15h30", "kind": "clock", "at": "15:30", "markets": ["FR40"], "hold": 2, "side": "follow"}])
    rows = [market_row("GOLD", 100.0, kind="COMMODITIES"), market_row("EURUSD", 1.1, kind="CURRENCIES"), market_row("FR40", 300.0), market_row("SHUT", 50.0, status="CLOSED")]
    tape, book = explore.Tape([5]), {}
    at = lambda hour, minute, days=0: EXPLORE_START.replace(hour=hour, minute=minute) + timedelta(days=days)
    assert explore.cycle(cfg, tape, book, rows, at(15, 30), tmp_path)["entrees"] == 1 and "foule_pct" not in book[("achat-15h30", "FR40")]   # foule pas lue : rien
    tape.crowd = {"GOLD": 77.0, "EURUSD": 25.0, "FR40": 65.0, "SHUT": 90.0, "ABSENT": 99.0}   # % d'acheteurs
    assert explore.cycle(cfg, tape, book, rows, at(15, 31), tmp_path)["entrees"] == 4
    assert {key: (t["direction"], t["foule_pct"], t["force"]) for key, t in book.items() if key[0].startswith("foule")} == {
        ("foule-avec", "GOLD"): (1, 77.0, 77.0), ("foule-contre", "GOLD"): (-1, 23.0, 77.0),          # 77 % d'acheteurs : avec = achat
        ("foule-avec", "EURUSD"): (-1, 75.0, 75.0), ("foule-contre", "EURUSD"): (1, 25.0, 75.0)}      # 75 % de vendeurs : avec = vente
    assert book[("foule-avec", "GOLD")]["explorateur"] == "foule" and book[("foule-avec", "GOLD")]["papier"]
    counts = explore.cycle(cfg, tape, book, rows, at(15, 34), tmp_path)
    assert counts["sorties"] == 5 and counts["entrees"] == 0                                         # une fois par jour
    journal = explore.contexts(explore.load_trades(tmp_path), cfg).set_index(["idee", "marche"])
    assert journal.loc[("foule-avec", "GOLD"), ["foule_pct", "foule"]].tolist() == [77.0, "avec la foule"]
    assert journal.loc[("foule-contre", "EURUSD"), "foule"] == "contre la foule" and pd.isna(journal.loc[("achat-15h30", "FR40"), "foule"])
    assert explore.cycle(cfg, tape, book, rows, at(15, 30, days=1), tmp_path)["entrees"] == 5         # le lendemain, FR40 (65 % d'acheteurs) note sa foule
    assert book[("achat-15h30", "FR40")]["foule_pct"] == 65.0
    # Les leçons : une question à laquelle aucun trade ne répond (la foule dans le rejeu sur l'historique) ne crée pas de case.
    from fast import apprendre
    trades = explore.load_trades(tmp_path)
    assert any("|foule|" in cell for cells in apprendre.features(trades, cfg) for cell in cells)
    assert not any("|foule|" in cell for cells in apprendre.features(trades.assign(foule_pct=float("nan")), cfg) for cell in cells)
    listed = explore.load_config()["ideas"]
    assert {i["name"] for i in listed if i.get("share")} == {"foule-9h05-avec", "foule-9h05-contre", "foule-15h35-avec", "foule-15h35-contre"}
    assert all(i["orders"] is False and i["angle"] == "foule" for i in listed if i.get("share"))
    with pytest.raises(ValueError, match="sans liste de marchés ni part de la foule"):
        bad = tmp_path / "bad.yaml"
        bad.write_text(yaml.safe_dump({"ideas": [{"name": "x", "kind": "clock", "at": "09:00", "side": "follow", "hold": 5}]}), encoding="utf-8")
        explore.load_config(bad)


def test_the_session_reads_the_crowd_every_quarter_hour_outside_the_rule_bots_minutes(tmp_path, capsys, monkeypatch):
    from tests.test_fast import ExploreBroker

    class Crowded(ExploreBroker):
        asked, fail = [], False

        def crowd(self):
            self.asked.append(current().minute)
            if self.fail:
                raise ConnectionError("coupure")
            return {"US100": 80.0}

    current, seen, cycle = Clock(EXPLORE_START), [], explore.cycle   # 10 h 00 : minute du bot à règles, la foule attend 10 h 02
    monkeypatch.setattr(explore, "cycle", lambda cfg, tape, *args, **kwargs: seen.append(dict(tape.crowd)) or cycle(cfg, tape, *args, **kwargs))
    explore.run_session(Crowded(), explore_config(ideas=[MOVE]), tmp_path, EXPLORE_START + timedelta(minutes=20), clock=current, sleep=current.sleep)
    assert Crowded.asked == [2, 17] and seen[1] == {} and seen[2] == {"US100": 80.0}
    # Chaque lecture est gardée avec le cours de la même minute : IG n'en donne pas l'historique.
    kept, = tmp_path.glob("foule-*.csv")
    head, first, second = [line.split(",") for line in kept.read_text(encoding="utf-8").splitlines()]
    assert head == ["heure_utc", "marche", "acheteurs_pct", "achat", "vente"] and first[1:3] == second[1:3] == ["US100", "80.0"]
    assert first[0].endswith(":02") and second[0].endswith(":17") and 0 < float(first[3]) < float(first[4])
    Crowded.fail = True                                              # lecture ratée : plus de foule, plutôt qu'une part périmée
    explore.run_session(Crowded(), explore_config(ideas=[MOVE]), tmp_path, current() + timedelta(minutes=5), clock=current, sleep=current.sleep)
    assert seen[-1] == {} and "foule illisible : ConnectionError" in capsys.readouterr().out
    assert len(kept.read_text(encoding="utf-8").splitlines()) == 3      # lecture ratée : rien de noté


def test_a_paper_idea_never_sends_a_real_order_and_the_journal_keeps_the_context(tmp_path):
    for paper in (False, True):
        state = tmp_path / str(paper)
        idea = MOVE | {"angle": "patience"} | ({"orders": False} if paper else {})
        xp, cfg, broker, desk = explore_desk(state, ideas=[idea])
        tape, book = explore.Tape([5]), {}
        now = quiet(tape, ["US100"], spread_pct=0.02)
        broker.price["US100"] = 100.5
        row = market_row("US100", 100.5, 0.02, change=0.7) | {"tickSize": 0.1}
        counts = xp.cycle(cfg, tape, book, [row], now, state, desk=desk)
        assert counts["entrees"] == 1 and counts["ordres"] == (0 if paper else 1) and len(broker.orders) == (0 if paper else 1)
        assert bool(book[("elan-5", "US100")].get("papier")) is paper
        xp.cycle(cfg, tape, book, [row], now + timedelta(minutes=30), state, desk=desk)
        journal = xp.load_trades(state)
        assert list(journal.columns) == xp.TRADE_FIELDS and len(journal) == 1
        noted = journal.iloc[0]
        assert noted["explorateur"] == "patience" and noted["jour_pct"] == 0.7 and 0 < noted["habituel_pct"] < 0.05
        assert noted["reel"] == (0 if paper else 1)


def test_review_ranks_the_explorers_and_shows_the_signal_before_costs_and_the_time_of_day():
    cfg = explore_config(ideas=[MOVE, MOVE | {"name": "retour-5", "side": "fade"},
                                MOVE | {"name": "patience-60", "window": 60, "z": 6.0, "hold": 240, "angle": "patience"}])
    rows = []
    for k in range(42):   # 42 quarts d'heure à partir de 9 h (heure de Paris) pour elan-5, à partir de 19 h pour patience-60
        morning = pd.Timestamp("2026-12-10 08:00", tz="UTC") + pd.Timedelta(minutes=15 * k)
        wobble = 0.02 * (k % 3 - 1)
        # elan-5 voit juste (brut +0,05 %) mais l'écart de 0,08 % mange le gain ; son miroir perd des deux côtés.
        rows.append({"ouverture_utc": morning, "marche": "NVDA", "classe": "SHARES", "idee": "elan-5", "resultat_pct": -0.03 + wobble,
                     "brut_pct": 0.05 + wobble, "ecart_pct": 0.08, "reel": 0})
        rows.append({"ouverture_utc": morning, "marche": "NVDA", "classe": "SHARES", "idee": "retour-5", "resultat_pct": -0.13 - wobble,
                     "brut_pct": -0.05 - wobble, "ecart_pct": 0.08, "reel": 0})
        evening = pd.Timestamp("2026-12-10 18:00", tz="UTC") + pd.Timedelta(minutes=15 * k)
        rows.append({"ouverture_utc": evening, "marche": "GOLD", "classe": "COMMODITIES", "idee": "patience-60", "resultat_pct": 0.04 + wobble,
                     "brut_pct": 0.06 + wobble, "ecart_pct": 0.02, "reel": 0})
    for j in range(3):    # trois trades d'une idée retirée depuis des réglages : comptés avec l'explorateur d'origine
        rows.append({"ouverture_utc": pd.Timestamp("2026-12-10 12:00", tz="UTC") + pd.Timedelta(hours=j), "marche": "DE40", "classe": "INDICES",
                     "idee": "ancienne", "resultat_pct": 0.0, "brut_pct": 0.01, "ecart_pct": 0.01, "reel": 0})
    trades = pd.DataFrame(rows)
    result = explore.review(trades, cfg)
    angles = {r["explorateur"]: r for r in result["angles"]}
    assert [r["explorateur"] for r in result["angles"]] == ["patience", "reaction"]      # le mieux placé d'abord
    assert angles["reaction"]["trades"] == 87 and angles["reaction"]["idees"] == 3 and angles["patience"]["trades"] == 42
    assert (angles["patience"]["jugees"], angles["patience"]["a_confirmer"], angles["patience"]["a_couper"]) == (1, 1, 0)
    assert (angles["reaction"]["jugees"], angles["reaction"]["a_confirmer"], angles["reaction"]["a_couper"]) == (2, 0, 2)
    assert angles["patience"]["meilleure"]["idee"] == "patience-60" and angles["reaction"]["meilleure"]["idee"] == "elan-5"
    assert angles["patience"]["mouvement_pct"] == pytest.approx(0.06) and angles["patience"]["ecart_pct"] == pytest.approx(0.02)
    # Avant frais : elan-5 sur les actions et patience-60 sur les matières premières ; le miroir perdant n'y est pas.
    assert [(r["idee"], r["classe"]) for r in result["gross"]] == [("patience-60", "COMMODITIES"), ("elan-5", "SHARES")]
    seen = {r["idee"]: r for r in result["gross"]}
    assert seen["elan-5"]["brut_pct"] == pytest.approx(0.05) and seen["elan-5"]["net_pct"] == pytest.approx(-0.03) and result["gross_judged"] == 3
    moments = {(r["idee"], r["moment"]): r for r in result["moments"]}
    assert [moments[("elan-5", name)]["trades"] for name in ("matin", "après-midi", "soir")] == [20, 16, 6]
    assert {moment for idea, moment in moments if idea == "patience-60"} == {"soir", "nuit"}   # de 19 h à 5 h, heure de Paris
    assert [explore.session_of(hour) for hour in (0, 7, 8, 13, 14, 17, 18, 21, 22, 23)] == [
        "nuit", "nuit", "matin", "matin", "après-midi", "après-midi", "soir", "soir", "nuit", "nuit"]
    text = explore.to_markdown(result, trades, cfg)
    assert "## Par explorateur" in text and "| Patience | 1 | 42 | 0,060 % | 0,020 % | 1 | 1 | 0 | patience-60, matières premières : +0,040 %, t" in text and "| Réaction | 3 | 87 |" in text
    assert "## Avant frais : où une idée voit juste" in text and "| elan-5, actions | 42 | 42 | +0,050 % |" in text
    assert "Sur 3 cases jugées, environ 0,1 passent ce seuil par hasard" in text
    assert "## Par moment de la journée" in text and "| Idée | Nuit | Matin | Après-midi | Soir |" in text
    # Un seul explorateur dans le journal : pas de tableau par explorateur.
    alone = trades[trades["idee"] == "elan-5"]
    assert "## Par explorateur" not in explore.to_markdown(explore.review(alone, cfg), alone, cfg)


def test_review_says_how_trades_lose_and_in_which_context_an_idea_wins(tmp_path):
    cfg = explore_config(ideas=[MOVE, MOVE | {"name": "retour-5", "side": "fade"}])
    rows = []
    for k in range(42):   # 42 quarts d'heure sur un marché cher (0,8 % d'écart), à partir de 9 h à Paris
        opened = pd.Timestamp("2026-12-14 08:00", tz="UTC") + pd.Timedelta(minutes=15 * k)
        wobble = 0.05 * (k % 3 - 1)
        base = {"ouverture_utc": opened, "marche": "PETITE", "classe": "SHARES", "ecart_pct": 0.8, "reel": 0, "force": 9.0,
                "habituel_pct": 0.5, "mouvement_pct": 4.5}
        # Après une hausse un jour de hausse, le cours revient : le retour (vente, contre le jour) gagne 1,2 % avant frais,
        # l'élan (achat, dans le sens du jour) part dans le mauvais sens.
        rows.append(base | {"idee": "retour-5", "sens": "vente", "jour_pct": 3.0, "brut_pct": 1.2 + wobble, "resultat_pct": 0.4 + wobble})
        rows.append(base | {"idee": "elan-5", "sens": "achat", "jour_pct": 3.0, "brut_pct": -1.2 - wobble, "resultat_pct": -2.0 - wobble})
        # Un jour de baisse, la même hausse revient moins : le retour (vente, dans le sens du jour) voit juste, de 0,3 %,
        # mais l'écart de 0,8 % mange le gain.
        rows.append(base | {"idee": "retour-5", "sens": "vente", "jour_pct": -3.0, "brut_pct": 0.3 + wobble, "resultat_pct": -0.5 + wobble})
    # Un marché presque sans frais, dix trades dans la même heure : trop peu pour un verdict, et aucun mouvement noté.
    for j in range(10):
        rows.append({"ouverture_utc": pd.Timestamp("2026-12-14 13:00", tz="UTC") + pd.Timedelta(minutes=j), "marche": "US100", "classe": "INDICES",
                     "idee": "elan-5", "sens": "achat", "ecart_pct": 0.01, "brut_pct": 0.03, "resultat_pct": 0.02, "reel": 0})
    trades = pd.DataFrame(rows)
    found = explore.review(trades, cfg)["lessons"]
    # Comment les trades perdent : 84 perdants sur le marché cher, dont 42 avaient vu juste (le retour un jour de baisse).
    assert [(r["ecart"], r["trades"], r["perdants"], r["bon_sens"]) for r in found["why"]] == [("0,05 % au plus", 10, 0, 0), ("0,5 à 1 %", 126, 84, 42)]
    assert found["why"][1]["ecart_pct"] == pytest.approx(0.8) and found["why"][1]["mouvement_pct"] == pytest.approx(1.2, abs=0.06)
    cells = {(r["cout"], r["idee"], r["question"], r["contexte"]): r for r in found["cells"]}
    won = cells[("cher", "retour-5", "jour", "contre le jour")]
    assert won["trades"] == 42 and won["verdict"] == "à confirmer" and won["net_pct"] == pytest.approx(0.4)
    assert cells[("cher", "retour-5", "jour", "dans le sens du jour")]["verdict"] == "à couper"
    assert cells[("cher", "elan-5", "jour", "dans le sens du jour")]["verdict"] == "à couper"
    assert [cells[("cher", "retour-5", "moment", name)]["trades"] for name in ("matin", "après-midi", "soir")] == [40, 32, 12]   # de 9 h à 19 h 30
    assert cells[("cher", "retour-5", "ampleur", "5 à 20 écarts")]["trades"] == 84 and cells[("cher", "retour-5", "force", "6 à 12 fois l'habituel")]["trades"] == 84
    assert cells[("courant", "elan-5", "ecart", "0,05 % au plus")]["verdict"] == "trop tôt"
    assert {key[2] for key in cells if key[0] == "courant"} == {"ecart", "moment"}   # sans mouvement noté, pas de case pour ces questions
    text = explore.to_markdown(explore.review(trades, cfg), trades, cfg)
    assert "## Erreurs : ce que les trades perdants ont en commun" in text and "| 0,5 à 1 % | 126 | 84 (67 %) | 42 | 42 (50 % des perdants) | " in text
    assert "| retour-5, marchés chers | sens du jour : contre le jour | 42 | 42 | +0,400 % | +1,200 % | 0,800 % |" in text and "pas dans le rejeu |" in text
    assert "dans le sens du jour | 42" not in text    # seules les cases qui gagnent sont des pistes
    # Ce que le rejeu sur l'historique dit de la même case : le premier fichier qui l'a l'emporte.
    key = dict(zip(explore.LESSON_KEY, ("cher", "retour-5", "jour", "contre le jour")))
    past = {"trades": 900, "net_pct": 0.21, "t": 3.4, "verdict": "à confirmer", "net_debut_pct": 0.3, "net_fin_pct": 0.1}
    pd.DataFrame([key | past]).to_csv(tmp_path / "courants.csv", index=False)
    pd.DataFrame([key | past | {"net_fin_pct": -0.1}, key | past | {"idee": "elan-5"}]).to_csv(tmp_path / "chers.csv", index=False)
    history = explore.history_lessons((tmp_path / "absent.csv", tmp_path / "courants.csv", tmp_path / "chers.csv"))
    assert len(history) == 2 and history[tuple(key.values())]["net_fin_pct"] == 0.1
    held = explore.to_markdown(explore.review(trades, cfg, history=history), trades, cfg)
    assert "| tient : +0,210 % sur 900 trades (t +3,4), +0,300 % puis +0,100 % |" in held
    fell = explore.history_lessons((tmp_path / "chers.csv",))
    assert "| ne tient pas : +0,210 % sur 900 trades" in explore.to_markdown(explore.review(trades, cfg, history=fell), trades, cfg)
    assert explore.lesson_lines({"why": [], "cells": [], "history": {}}, cfg["review"]) == []


def test_config_refuses_an_idea_it_cannot_run(tmp_path):
    base = yaml.safe_load(explore.CONFIG.read_text(encoding="utf-8"))
    lead = {"name": "meneur", "kind": "lead", "leader": "US500", "followers": ["US100"], "window": 5, "z": 3.0, "side": "follow", "hold": 15}
    clock = {"name": "achat", "kind": "clock", "at": "15:30", "markets": ["US500"], "side": "follow", "hold": 60}
    path = tmp_path / "explore.yaml"

    def load(*ideas):
        path.write_text(yaml.safe_dump(base | {"ideas": list(ideas)}, allow_unicode=True), encoding="utf-8")
        return explore.load_config(path)

    cfg = load(lead, clock, MOVE)
    assert [idea["angle"] for idea in cfg["ideas"]] == ["reaction"] * 3      # sans explorateur déclaré : Réaction
    assert load(lead | {"followers": None, "follower_classes": ["SHARES"]})
    for broken in (lead | {"leader": None}, lead | {"followers": []}, clock | {"markets": []}, clock | {"at": "25:00"},
                   MOVE | {"angle": "inconnu"}, MOVE | {"when": [8]}, MOVE | {"when": [8, 30]}, MOVE | {"kind": "autre"},
                   LEVEL | {"entry": "autre"}, LEVEL | {"markets": []}):
        with pytest.raises(ValueError):
            load(broken)


def test_the_new_explorers_stay_on_paper_and_keep_their_mirror():
    cfg = explore.load_config()
    assert {idea["angle"] for idea in cfg["ideas"]} <= set(explore.ANGLES)
    fresh = [idea for idea in cfg["ideas"] if idea["angle"] != "reaction"]
    # Les idées des nouveaux explorateurs restent notées sans ordre réel tant que la revue n'a rien confirmé.
    assert all(idea.get("orders") is False for idea in fresh)
    # Les idées en place gardent leurs ordres réels, toujours sous 0,5 % d'écart.
    assert all(idea.get("orders") is not False for idea in cfg["ideas"] if idea["angle"] == "reaction")
    assert cfg["orders_max_spread_pct"] == 0.5
    assert max(explore.windows(cfg)) <= 240          # mémoire des cours : quatre heures par marché au plus


def test_recent_prices_pass_from_one_relay_to_the_next(tmp_path):
    cfg = explore_config(ideas=[MOVE | {"name": "elan-60", "window": 60, "hold": 120},
                                {"name": "cassure", "kind": "breakout", "quiet": 120, "side": "follow", "hold": 60},
                                {"name": "ecart-suivi", "kind": "gap", "min_pct": 3.0, "side": "follow", "hold": 60}], warmup=5)
    first = explore.Tape(explore.windows(cfg), cfg["warmup"], cfg["memory"])
    rows = lambda mid, shut="CLOSED", change=0.0: [market_row("US100", mid, high=100.02, low=99.9),
                                                    market_row("NVDA", 50.0, kind="SHARES", status=shut, change=change)]
    for i in range(130):   # plus de deux heures de calme avant le relais : un record du jour vieux de plus de deux heures
        explore.cycle(cfg, first, {}, rows(100.0 * (1 + 0.00002 * ((i * 7) % 11 - 5))), EXPLORE_START + timedelta(minutes=i), [])
    relay = EXPLORE_START + timedelta(minutes=130)
    first.keep_recent(tmp_path, relay)

    # Le passage suivant part deux minutes après. Sans les cours gardés il ne voit rien : pas de mouvement sur une heure,
    # pas de record ancien, pas de réouverture. Avec eux, les trois idées partent à la première lecture.
    after = rows(100.6, shut="TRADEABLE", change=4.0)
    blind, book = explore.Tape(explore.windows(cfg), cfg["warmup"], cfg["memory"]), {}
    blind.usual = first.usual
    assert explore.cycle(cfg, blind, book, after, relay + timedelta(minutes=2), [])["entrees"] == 0
    resumed, book = explore.Tape(explore.windows(cfg), cfg["warmup"], cfg["memory"]), {}
    resumed.usual = first.usual
    assert resumed.resume_recent(tmp_path, relay + timedelta(minutes=2)) == 1       # un seul marché était ouvert
    assert explore.cycle(cfg, resumed, book, after, relay + timedelta(minutes=2), [])["entrees"] == 3
    assert set(book) == {("elan-60", "US100"), ("cassure", "US100"), ("ecart-suivi", "NVDA")}
    assert resumed.last["US100"]["mid"] == pytest.approx(100.6)

    # Trop vieux, absent ou illisible : rien n'est repris et le passage repart de zéro.
    late = explore.Tape([60])
    assert late.resume_recent(tmp_path, relay + timedelta(minutes=explore.TAPE_MAX_AGE_MINUTES + 1)) == 0 and not late.series
    assert late.resume_recent(tmp_path / "absent", relay) == 0
    (tmp_path / "recent.json.gz").write_bytes(b"pas un fichier")
    assert late.resume_recent(tmp_path, relay) == 0 and not late.series and not late.was_open


def test_a_past_price_is_found_across_the_clock_change():
    tape, start = explore.Tape([60]), datetime(2026, 10, 25, 0, 0, tzinfo=explore.UTC)   # à 1 h UTC, Paris passe de 3 h à 2 h
    for minute in range(91):
        price = 100.0 + 0.01 * minute
        seen = tape.add(explore.quote(market_row("BTCUSD", price)), (start + timedelta(minutes=minute)).astimezone(explore.PARIS))
    assert seen["moves"][60][0] == pytest.approx(100.9 / 100.3 - 1, rel=1e-6)


def test_day_records_start_again_when_the_day_changes():
    tape = explore.Tape([5])
    evening = EXPLORE_START.replace(hour=23, minute=0)
    q = lambda mid, high, low: explore.quote(market_row("BTCUSD", mid, kind="CRYPTOCURRENCIES", high=high, low=low))
    assert tape.add(q(100.0, 105.0, 95.0), evening)["broke"] is None
    assert tape.add(q(104.0, 105.0, 95.0), evening + timedelta(minutes=30))["broke"] is None          # sous le record du jour
    # Après minuit, le plus haut du jour repart de celui que donne le courtier : 101 n'est pas encore franchi, puis il l'est.
    assert tape.add(q(100.5, 101.0, 100.0), evening + timedelta(minutes=70))["broke"] is None
    assert tape.extremes["BTCUSD"]["hi"] == 101.0
    broke = tape.add(q(101.5, 101.0, 100.0), evening + timedelta(minutes=200))["broke"]
    assert broke[0] == 1 and broke[1] == pytest.approx(130)


def test_session_keeps_and_resumes_recent_prices_only_when_given_a_folder(tmp_path, capsys):
    from tests.test_fast import ExploreBroker

    def run(start, minutes, tape_dir):
        current = Clock(start)
        explore.run_session(ExploreBroker(), explore_config(ideas=[MOVE]), tmp_path / "etat", start + timedelta(minutes=minutes),
                            clock=current, sleep=current.sleep, tape_dir=tape_dir)
        return capsys.readouterr().out

    assert "cours récents repris pour 0 marchés" in run(EXPLORE_START, 10, None) and not (tmp_path / "cours").exists()
    assert "cours récents repris pour 0 marchés" in run(EXPLORE_START + timedelta(minutes=12), 10, tmp_path / "cours")
    assert (tmp_path / "cours" / "recent.json.gz").exists()
    assert "cours récents repris pour 1 marchés" in run(EXPLORE_START + timedelta(minutes=24), 10, tmp_path / "cours")


# --- Explorateur Niveaux : la méthode de la vidéo Kasper Trading (règle de fast/killzone.py) en direct ---

LEVEL = {"name": "creux-reprise", "kind": "level", "entry": "reprise", "side": "fade", "hold": 1440, "angle": "niveaux",
         "orders": False, "markets": ["GOLD"]}
REPRISE = [LEVEL, LEVEL | {"name": "creux-reprise-suivi", "side": "follow"}]
ORDER = [LEVEL | {"name": "creux-ordre", "entry": "sous"}, LEVEL | {"name": "creux-ordre-suivi", "entry": "sous", "side": "follow"}]
RISK = 99.21 - 98.48     # reprise : achat 99,21 (prix vendeur), stop un écart sous le plus bas du passage (98,5)


@pytest.fixture
def minute_levels(monkeypatch):
    """Niveaux lus sur des bougies d'une minute, avec les réglages réduits des tests de fast/killzone.py."""
    monkeypatch.setattr(explore, "LEVEL_STEP", 1)
    for name, value in {"PIVOT_MIN": 3, "LOOKBACK_MIN": 240, "SWEEP_MIN": 5}.items():
        monkeypatch.setattr(kz, name, value)


def gold(mid, status="TRADEABLE"):
    return [{"epic": "GOLD", "instrumentType": "COMMODITIES", "bid": mid - SPREAD / 2, "offer": mid + SPREAD / 2,
             "marketStatus": status, "percentageChange": 0.0}]


def known(bars, ideas=REPRISE, start="2026-12-10 03:40", flip=None):
    """Une mémoire des cours qui connaît déjà ces bougies (4 h 40 à Paris), comme après leur reprise chez le courtier.
    Rend aussi l'heure de la bougie suivante et de quoi jouer une lecture : play(cours milieu, minutes après)."""
    tape, history, book, rows = explore.Tape([5]), frame(bars, start, flip), {}, []
    tape.bars["GOLD"] = {int(stamp.timestamp() // 60): row for stamp, row in
                         zip(history.index, history[["open", "high", "low", "close", "spread"]].to_numpy().tolist())}
    now, cfg = history.index[-1].to_pydatetime() + timedelta(minutes=1), explore_config(ideas=ideas)
    play = lambda mid, minutes=0.0, status="TRADEABLE": explore.cycle(cfg, tape, book, gold(mid, status), now + timedelta(minutes=minutes), rows)
    return play, book, rows, cfg


def test_a_level_idea_buys_the_swept_low_then_steps_out_and_its_mirror_sells_it(minute_levels):
    # Creux de 99,0 percé à 98,5, première clôture repassée au-dessus à la bougie 17 : l'achat part à la lecture suivante.
    play, book, rows, cfg = known(BARS[:18])
    assert play(99.2)["entrees"] == 2 and play(99.2, 0.3)["entrees"] == 0
    buy, sell = book[("creux-reprise", "GOLD")], book[("creux-reprise-suivi", "GOLD")]
    assert (buy["direction"], buy["entree"], buy["stop"], buy["objectif"]) == (1, pytest.approx(99.21), pytest.approx(98.48), pytest.approx(102.98))
    assert buy["papier"] and buy["explorateur"] == "niveaux" and buy["force"] == pytest.approx(3.77 / RISK, abs=0.01)
    assert buy["mouvement_pct"] == pytest.approx(RISK / 99.21 * 100, abs=1e-4)     # la distance au stop, en %
    # Le contraire vend au même instant, de l'autre côté de l'écart, stop et objectif aux mêmes distances.
    assert (sell["direction"], sell["entree"], sell["stop"], sell["objectif"]) == (-1, pytest.approx(99.19), pytest.approx(99.19 + RISK), pytest.approx(99.19 - 3.77))

    play(100.0, 1)     # +1 fois le risque : le stop de l'achat passe au prix d'entrée ; la vente touche son stop
    assert buy["stop"] == buy["entree"] and "vendu" not in buy
    assert (rows[-1]["idee"], rows[-1]["note"], rows[-1]["sortie"]) == ("creux-reprise-suivi", "stop", pytest.approx(99.19 + RISK))
    assert rows[-1]["resultat_pct"] == pytest.approx(-RISK / 99.19 * 100, abs=1e-3)
    play(100.8, 2)     # +2 fois le risque : les deux tiers sont vendus à 99,21 + 2 risques
    assert buy["vendu"] == [kz.PARTIAL, pytest.approx(99.21 + 2 * RISK)] and len(rows) == 1
    play(99.0, 3)      # retour sous l'entrée : le dernier tiers sort au prix d'entrée
    done = rows[-1]
    assert (done["idee"], done["note"], done["sens"]) == ("creux-reprise", "partiel puis entrée", "achat") and not book
    assert done["sortie"] == pytest.approx(2 / 3 * (99.21 + 2 * RISK) + 1 / 3 * 99.21)
    assert done["resultat_pct"] / done["mouvement_pct"] == pytest.approx(2 / 3 * 2, abs=1e-3)     # le gain en nombre de risques
    assert done["brut_pct"] == pytest.approx(done["resultat_pct"] + SPREAD / 99.2 * 100, abs=1e-3) and done["reel"] == 0

    # La revue dit comment ces trades finissent.
    trades = pd.DataFrame(rows).reindex(columns=explore.TRADE_FIELDS)
    trades["ouverture_utc"] = pd.to_datetime(trades["ouverture_utc"], utc=True)
    result = explore.review(trades, cfg)
    ends = {r["idee"]: r for r in result["levels"]}
    assert ends["creux-reprise"]["partiel puis entrée"] == 1.0 and ends["creux-reprise"]["r"] == pytest.approx(4 / 3, abs=1e-3)
    assert ends["creux-reprise-suivi"]["stop"] == 1.0 and ends["creux-reprise-suivi"]["r"] == pytest.approx(-1.0, abs=1e-3)
    assert "## Niveaux : comment les trades finissent" in explore.to_markdown(result, trades, cfg)


def test_a_level_trade_reaches_its_target_and_a_sale_above_a_high_is_the_mirror(minute_levels):
    play, book, rows, _ = known(BARS[:18])
    play(99.2), play(100.8, 1), play(103.1, 2)     # deux tiers vendus à +2 risques, le reste à l'objectif
    done = next(r for r in rows if r["idee"] == "creux-reprise")
    assert done["note"] == "objectif" and done["sortie"] == pytest.approx(2 / 3 * (99.21 + 2 * RISK) + 1 / 3 * 102.98)
    # Les mêmes cours retournés : un sommet de 101,0 dépassé puis repris, la méthode vend.
    play, book, rows, _ = known(BARS[:18], flip=200.0)
    assert play(100.8)["entrees"] == 2
    sell, buy = book[("creux-reprise", "GOLD")], book[("creux-reprise-suivi", "GOLD")]
    assert (sell["direction"], sell["entree"], sell["stop"], sell["objectif"]) == (-1, pytest.approx(100.79), pytest.approx(101.52), pytest.approx(97.02))
    assert (buy["direction"], buy["entree"], buy["stop"], buy["objectif"]) == (1, pytest.approx(100.81), pytest.approx(100.81 - RISK), pytest.approx(100.81 + 3.77))


def test_an_order_under_the_low_is_filled_at_its_price_once_per_candle_and_only_inside_a_window(minute_levels):
    limit = 99.0 * (1 - kz.UNDER)                  # ordre 0,15 % sous le creux de 99,0, stop 0,30 % plus bas
    play, book, rows, _ = known(BARS[:16], ORDER)
    assert play(98.86)["entrees"] == 0             # prix vendeur encore au-dessus de l'ordre
    assert play(98.84, 0.2)["entrees"] == 2
    buy = book[("creux-ordre", "GOLD")]
    assert (buy["entree"], buy["stop"], buy["objectif"]) == (pytest.approx(limit), pytest.approx(limit * (1 - kz.STOP_PCT)), pytest.approx(102.98))
    assert book[("creux-ordre-suivi", "GOLD")]["entree"] == pytest.approx(limit - SPREAD)
    play(98.5, 0.4)                                # la chute continue : stop plein pour l'achat, +1 risque pour la vente
    assert (rows[-1]["idee"], rows[-1]["note"], rows[-1]["sortie"]) == ("creux-ordre", "stop", pytest.approx(limit * (1 - kz.STOP_PCT)))
    # Le cours revient sur l'ordre dans la même bougie : la vente sort à son prix d'entrée, et aucune des deux idées ne rentre.
    assert play(98.84, 0.6)["entrees"] == 0 and not book
    assert (rows[-1]["idee"], rows[-1]["note"], rows[-1]["resultat_pct"]) == ("creux-ordre-suivi", "entrée", 0.0)
    # Hors des fenêtres de la vidéo (7 h 56 à Paris), rien ne part.
    play, book, _, _ = known(BARS[:16], ORDER, start="2026-12-10 06:40")
    assert play(98.84)["entrees"] == 0 and not book
    # C'est l'heure de l'achat qui compte : décidé à 5 h 59, l'achat de 6 h 00 ne part pas ; décidé à 9 h 59, celui de 10 h 00 part.
    assert known(BARS[:18], start="2026-12-10 04:42")[0](99.2)["entrees"] == 0
    assert known(BARS[:18], start="2026-12-10 08:42")[0](99.2)["entrees"] == 2


def test_of_two_orders_reached_in_the_same_candle_only_the_higher_one_touched_first_is_taken(minute_levels):
    # Creux de 99,0 puis de 99,6 (les bougies de tests/test_killzone.py) : le cours tombe d'un coup sous les deux ordres.
    two = [(101.0, 101.4, 100.9, 101.3), (101.3, 101.8, 101.2, 101.7), (101.7, 102.4, 101.6, 102.3), (102.3, 103.0, 102.2, 102.5),
           (102.5, 102.6, 101.4, 101.5), (101.5, 101.6, 100.4, 100.5), (100.5, 100.6, 99.4, 99.5), (99.5, 99.7, 99.0, 99.6),
           (99.6, 100.4, 99.5, 100.3), (100.3, 100.9, 100.2, 100.8), (100.8, 101.0, 100.3, 100.4), (100.4, 100.5, 99.9, 100.0),
           (100.0, 100.2, 99.6, 100.1), (100.1, 100.6, 100.0, 100.5), (100.5, 100.8, 100.3, 100.6), (100.6, 100.7, 100.1, 100.2)]
    play, book, rows, _ = known(two, ORDER)
    assert play(98.84)["entrees"] == 2
    assert book[("creux-ordre", "GOLD")]["entree"] == pytest.approx(99.6 * (1 - kz.UNDER))     # pas l'ordre du bas (98,85)
    play(98.84, 0.3)                                                                            # déjà sous son stop : perte pleine
    assert (rows[0]["idee"], rows[0]["note"]) == ("creux-ordre", "stop")
    assert play(98.84, 0.6)["entrees"] == 0                                                     # l'ordre du bas n'est pas pris dans cette bougie


def test_a_level_trade_leaves_at_the_last_price_seen_when_its_market_stays_closed(minute_levels):
    play, book, rows, _ = known(BARS[:18])
    play(99.2), play(99.6, 1)
    play(99.6, 2, "CLOSED"), play(99.6, 121, "CLOSED")       # une heure de pause ne ferme rien
    assert len(book) == 2 and not rows
    play(99.6, 122, "CLOSED")                                 # deux heures : sortie au dernier cours vu, comme avant un week-end
    assert not book and {r["note"] for r in rows} == {"marché fermé : dernier cours vu"}
    assert next(r for r in rows if r["sens"] == "achat")["sortie"] == pytest.approx(99.59)


def test_level_ideas_are_described_and_start_from_the_broker_candles():
    cfg = explore.load_config()
    chosen = [idea for idea in cfg["ideas"] if idea["kind"] == "level"]
    assert {idea["name"] for idea in chosen} == {"creux-reprise", "creux-reprise-suivi", "creux-ordre", "creux-ordre-suivi"}
    assert all(idea["markets"] == ["GOLD"] and idea["orders"] is False and idea["hold"] == kz.HOLD_MIN for idea in chosen)
    assert not [idea for idea in replay.config()["ideas"] if idea["kind"] == "level"]     # leur rejeu : fast/killzone.py

    class Broker:
        def candles(self, epic, resolution, start, end):     # dix bougies de 5 minutes
            index = pd.date_range(end.floor("10min") - pd.Timedelta(minutes=50), periods=10, freq="5min")
            return pd.DataFrame({"open": 100.0, "high": [101.0, 102.0] * 5, "low": [99.0, 98.0] * 5, "close": 100.5, "volume": 0.0, "spread": 0.02}, index=index)

    tape = explore.Tape([5])
    explore.load_candles(Broker(), cfg, tape, EXPLORE_START)
    bars = tape.bars["GOLD"]
    assert len(bars) == 5 and all(bar == [100.0, 102.0, 98.0, 100.5, 0.02] for bar in bars.values())
    assert [b - a for a, b in zip(list(bars), list(bars)[1:])] == [10] * 4
    tape.candle(explore.quote(gold(103.0)[0]), EXPLORE_START)                    # la lecture suivante ouvre une nouvelle bougie
    assert len(tape.bars["GOLD"]) == 6 and tape.bars["GOLD"][explore.bar_start(EXPLORE_START)] == pytest.approx([103.0, 103.0, 103.0, 103.0, SPREAD])
    blind = explore.Tape([5])
    explore.load_candles(object(), cfg, blind, EXPLORE_START)                    # courtier illisible : le passage repart sans bougies
    assert not blind.bars


def test_level_candles_pass_from_one_relay_to_the_next_without_reading_the_broker_again(tmp_path):
    """Chez IG l'historique est compté : les bougies reprises du relais précédent ne sont pas redemandées."""
    cfg = explore.load_config()
    first = explore.Tape([5])
    first.candle(explore.quote(gold(103.0)[0]), EXPLORE_START)
    first.keep_recent(tmp_path, EXPLORE_START)
    resumed = explore.Tape([5])
    resumed.resume_recent(tmp_path, EXPLORE_START + timedelta(minutes=2))
    assert resumed.bars == first.bars and list(resumed.bars["GOLD"]) == [explore.bar_start(EXPLORE_START)]

    class Broker:
        def candles(self, *args):
            raise AssertionError("bougies déjà reprises : aucune lecture de l'historique")

    explore.load_candles(Broker(), cfg, resumed, EXPLORE_START + timedelta(minutes=2))


def test_the_explorer_reads_ig_and_orders_on_the_shared_account_within_small_limits():
    from fast import demo, ig

    cfg = explore.load_config()
    assert explore.client_from_env is ig.client_from_env and explore.STATE_DIR.name == "explore-ig"
    # Un seul compte démo CFD, celui des bots à règles : partage déclaré, leurs marchés réservés, tailles et pertes bornées.
    assert not cfg["account"] and (cfg["shared_account"] or not cfg["orders"])   # couper les ordres (orders: false) reste permis
    assert explore.reserved(object(), {**cfg, "shared_account": True}) == demo.engine_epics() | {"US500"} and explore.reserved(object(), {**cfg, "shared_account": False}) is None
    assert "WEEKEND" in cfg["paper_classes"] and cfg["reserve_eur"] >= 3000 and cfg["orders_per_cycle"] == 1 and cfg["max_notional_eur"] <= 1500
    assert not cfg["orders_until"] or datetime.fromisoformat(str(cfg["orders_until"]))     # une date lisible, ou rien
    assert {kind for _, kind in ig.MARKETS.values()} <= set(cfg["classes"]) & set(explore.CLASS_NAMES)
    listed = {name for idea in cfg["ideas"] for name in [idea.get("leader"), *(idea.get("markets") or [])] if name}
    assert {"US500", "BTCUSD", "DE40", "GOLD", "EURUSD", "FR40", "EU50", "UK100", "US100", "US30", "RTY"} <= listed & set(ig.MARKETS)


def broker_order(tmp_path, monkeypatch, answer):
    """Un ordre passe chez le courtier, mais sa réponse est `answer` (une erreur est levée). Rend la raison du refus, le trade et le courtier."""
    _, cfg, broker, desk = explore_desk(tmp_path)
    broker.price["GOLD"], cuts, send, read = 100.0, [], broker.open_position, broker.positions

    def lost(*args, **kwargs):
        send(*args, **kwargs)
        if isinstance(answer, Exception):
            cuts.append(answer)      # le réseau est encore coupé à la lecture d'après
            raise answer
        return answer

    monkeypatch.setattr(broker, "open_position", lost)
    monkeypatch.setattr(broker, "positions", lambda: read() if not cuts else (_ for _ in ()).throw(cuts.pop()))
    monkeypatch.setattr(explore.time, "sleep", lambda seconds: None)
    q = explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES"))
    trade = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30}, q, EXPLORE_START)
    return explore.place(broker, cfg, trade, q, EXPLORE_START, {}), trade, broker


@pytest.mark.parametrize("answer", [{"dealStatus": "INCONNU"}, ConnectionError("coupure")])
def test_an_order_whose_answer_is_late_or_lost_is_found_on_the_account(tmp_path, monkeypatch, answer):
    refusal, trade, broker = broker_order(tmp_path, monkeypatch, answer)
    assert refusal == "" and trade["reel"] and trade["deal"] in broker.held


def test_a_close_without_a_price_or_with_a_lost_answer_is_not_taken_for_a_touched_stop():
    trade = {"marche": "GOLD", "deal": "d1", "stop_reel": 97.0}

    class Desk:
        def __init__(self, held, confirm=None):
            self.held, self.confirm = held, confirm

        def positions(self):
            return [{"position": {"dealId": deal}} for deal in self.held]

        def close_position(self, deal):
            if isinstance(self.confirm, BaseException):
                raise self.confirm
            return self.confirm

    assert explore.settle(Desk(["d1"], {"dealStatus": "ACCEPTED", "level": None}), dict(trade)) == {"note": "position fermée, prix servi inconnu"}
    lost = dict(trade)
    assert explore.settle(Desk(["d1"], ConnectionError("coupure")), lost) is None
    assert "level" not in explore.settle(Desk([]), lost)                     # fermeture demandée, réponse perdue
    refused = dict(trade)
    assert explore.settle(Desk(["d1"], {"dealStatus": "REJECTED", "rejectReason": "MARKET_OFFLINE"}), refused) is None
    assert explore.settle(Desk([]), refused)["level"] == 97.0                # refus net du courtier : la position était encore là, c'est le stop
    killed, saved = dict(trade), {}
    with pytest.raises(KeyboardInterrupt):                                   # passage tué pendant la fermeture : il ne reste que le carnet enregistré avant elle
        explore.settle(Desk(["d1"], KeyboardInterrupt()), killed, lambda: saved.update(killed))
    assert "level" not in explore.settle(Desk([]), saved)
    # jamais demandée, même après une lecture du compte ratée (cycle pose alors fermeture_apres) : le stop
    assert explore.settle(Desk([]), {**trade, "fermeture_apres": "2026-12-10T10:30:00+01:00"})["level"] == 97.0


def test_the_book_on_disk_says_a_close_was_asked_before_the_broker_gets_it(tmp_path):
    start = EXPLORE_START
    trade = {"marche": "ON", "classe": "SHARES", "idee": "elan-5", "direction": 1, "force": 4.0, "mouvement_pct": 1.0, "ecart_pct": 0.2,
             "entree": 100.1, "milieu": 100.0, "ouverture": start.isoformat(), "sortie_prevue": (start + timedelta(minutes=5)).isoformat(),
             "reel": True, "deal": "d1", "taille": 2.0, "prix_reel": 100.0, "fx": 1.0, "stop_reel": 97.0}

    class Killed(BaseException):
        pass

    class Account:
        held = ["d1"]

        def positions(self):
            return [{"position": {"dealId": deal}, "market": {"epic": "ON"}} for deal in self.held]

        def close_position(self, deal):
            self.held.remove(deal)       # le courtier ferme, puis le processus est tué net : aucun `finally` ne tourne
            raise Killed

    explore.save_book(tmp_path, {("elan-5", "ON"): trade})
    desk = {"client": Account(), "tally": {"jour": None, "ordres": 0, "resultat_eur": 0.0}, "scores": {}, "closing_only": True}
    row = {"epic": "ON", "instrumentType": "SHARES", "bid": 100.9, "offer": 101.1, "marketStatus": "TRADEABLE"}
    with pytest.raises(Killed):
        explore.cycle(explore.load_config(), explore.Tape([5]), explore.load_book(tmp_path), [row], start + timedelta(minutes=6), tmp_path, desk=desk)
    book = explore.load_book(tmp_path)                                       # le passage suivant repart du disque
    explore.cycle(explore.load_config(), explore.Tape([5]), book, [row], start + timedelta(minutes=7), tmp_path, desk=desk)
    journal = explore.load_trades(tmp_path)
    assert not book and list(journal["note"]) == ["position disparue : stop touché ou fermée à la main"]
    assert journal["resultat_eur"].isna().all() and desk["tally"]["resultat_eur"] == 0.0   # pas de perte au stop inventée


def test_market_rules_are_read_once_per_relay_and_again_after_a_refused_order(tmp_path):
    """Le compte n'a que 30 lectures par minute, partagées : les règles d'un marché ne sont relues qu'après un ordre refusé."""
    _, cfg, broker, _ = explore_desk(tmp_path)
    broker.price["GOLD"], known = 100.0, {}
    q = explore.quote(market_row("GOLD", 100.0, kind="COMMODITIES"))
    trade = lambda: explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30}, q, EXPLORE_START)
    assert explore.place(broker, cfg, trade(), q, EXPLORE_START, known) == "" and explore.place(broker, cfg, trade(), q, EXPLORE_START, known) == ""
    assert broker.reads == ["GOLD"]
    broker.open_position = lambda *args, **kwargs: {"dealStatus": "REJECTED", "rejectReason": "ATTACHED_ORDER_LEVEL_ERROR"}
    assert "ATTACHED_ORDER_LEVEL_ERROR" in explore.place(broker, cfg, trade(), q, EXPLORE_START, known) and "GOLD" not in known
    # Le week-end arrive avant la sortie : pas d'ordre réel, sauf sur les cryptos, ouvertes sept jours sur sept.
    friday = datetime(2026, 12, 11, 21, 50, tzinfo=explore.PARIS)
    late = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30}, q, friday)
    assert explore.place(broker, cfg, late, q, friday, known) == "le marché ferme pour le week-end avant la sortie"
    assert explore.place(broker, cfg, late | {"classe": "CRYPTOCURRENCIES"}, q, friday, known) != "le marché ferme pour le week-end avant la sortie"
    # Stop garanti minimal donné en points (IG) : ramené en % du cours, avec 10 % de marge.
    broker.market = lambda epic: {"instrument": {"currency": "USD", "currencies": [{"code": "USD", "baseExchangeRate": 1.25}], "controlledRiskAllowed": True},
                                  "snapshot": {"scalingFactor": 10}, "dealingRules": {"minDealSize": {"value": 0.01}, "minControlledRiskStopDistance": {"unit": "POINTS", "value": 50}}}
    sent = []
    broker.open_position = lambda epic, way, size, stop_distance=None, guaranteed_stop=False: sent.append(stop_distance) or {"dealStatus": "REJECTED"}
    explore.place(broker, cfg, trade(), q, EXPLORE_START, {})
    assert sent == [pytest.approx(5.5)]   # 50 points = 5 de prix = 5 % du cours, plus que les 3 % voulus : 5,5 %


def test_the_book_is_saved_when_the_broker_refuses_the_account_mid_run(tmp_path):
    from fast.capital import AccessRefused

    now, broker = quiet(explore.Tape([5]), ["US100"]), iter(range(99))
    rows = lambda i: [market_row("US100", 100.0 * (1 + 0.0001 * (i % 2)) if i < 45 else 100.5)]

    class Refusing:
        def all_markets(self):
            i = next(broker)
            if i == 46:
                raise AccessRefused("compte fermé")
            return rows(i)

    current = [EXPLORE_START]
    cfg = explore_config(ideas=[MOVE])
    save, kept = explore.save_book, []
    explore.save_book = lambda state_dir, book: (kept.append(dict(book)), save(state_dir, book))
    try:
        with pytest.raises(AccessRefused):
            explore.run_session(Refusing(), cfg, tmp_path, now + timedelta(hours=1), clock=lambda: current[0],
                                sleep=lambda seconds: current.__setitem__(0, current[0] + timedelta(seconds=seconds)))
    finally:
        explore.save_book = save
    assert len(kept) == 47 and list(explore.load_book(tmp_path)) == [("elan-5", "US100")]   # une fois par lecture, celle du refus comprise


def test_the_night_of_the_clock_change_keeps_real_durations(tmp_path):
    night = datetime(2027, 10, 30, 22, 10, tzinfo=explore.PARIS)        # à 3 h, il est de nouveau 2 h
    trade = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 60},
                               explore.quote(market_row("US100", 100.0)), datetime(2027, 10, 31, 2, 30, tzinfo=explore.PARIS))
    held = datetime.fromisoformat(trade["sortie_prevue"]) - datetime.fromisoformat(trade["ouverture"])
    assert held == timedelta(hours=1)
    current, naps = [night], []

    class Calm:
        def all_markets(self):
            return [market_row("US100", 100.0)]

    def sleep(seconds):
        naps.append(seconds)
        current[0] = (current[0].astimezone(explore.UTC) + timedelta(seconds=seconds)).astimezone(explore.PARIS)

    explore.run_session(Calm(), explore_config(ideas=[MOVE]), tmp_path, clock=lambda: current[0], sleep=sleep)
    assert max(naps) <= 60 and current[0].astimezone(explore.UTC) - night.astimezone(explore.UTC) <= timedelta(minutes=explore.MAX_RUN_MINUTES)


def test_a_loss_settled_after_midnight_counts_for_the_new_day(tmp_path):
    _, cfg, broker, desk = explore_desk(tmp_path, ideas=[MOVE])
    broker.price["US100"], opened = 90.0, datetime(2026, 12, 10, 23, 40, tzinfo=explore.PARIS)
    q = explore.quote(market_row("US100", 100.0))
    trade = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.004, "hold": 30}, q, opened)
    broker.held["d9"] = {"direction": "BUY", "size": 1.0, "level": 100.0, "epic": "US100"}
    trade.update(reel=True, deal="d9", taille=1.0, prix_reel=100.0, fx=1.0, stop_reel=80.0)
    desk["tally"].update(jour="2026-12-10", ordres=5, resultat_eur=3.0)
    explore.cycle(cfg, explore.Tape([5]), {("elan-5", "US100"): trade}, [market_row("US100", 90.0)], opened + timedelta(minutes=31), tmp_path, desk=desk, say=lambda *_: None)
    assert desk["tally"]["jour"] == "2026-12-11" and desk["tally"]["resultat_eur"] == pytest.approx(-10.0, abs=0.1)


def test_the_group_cap_puts_every_following_idea_in_the_same_book():
    from fast import exits
    from tests.test_fast import exit_trade

    cfg = explore.load_config()
    follow = [idea["name"] for idea in cfg["ideas"] if idea["side"] == "follow"]
    book = pd.DataFrame([exit_trade(idea=name) for name in follow])
    assert len(follow) > 6 and [r["carnet"] for r in exits.group_caps(book, cfg, caps=(None,))] == ["idées de suivi"]


def test_the_replay_knows_the_night_records_and_keeps_the_last_day():
    from fast import lab

    def market(days, price):
        rows = [(day + pd.Timedelta(minutes=i), price(k, i), 0.02) for k, day in enumerate(days) for i in range(24 * 60)]
        return {"US100": lab.market(pd.DataFrame(rows, columns=["ts", "close", "spread"]).set_index("ts"), "INDICES")}

    cfg = explore_config(ideas=[{"name": "cassure", "kind": "breakout", "quiet": 120, "side": "follow", "hold": 60}])
    # Record de la nuit à 101 (3 h UTC). À 14 h UTC le cours passe de 100 à 100,5 : record depuis l'ouverture du rejeu, pas du jour.
    night = lambda k, i: 101.0 if i == 180 else (100.5 if i >= 14 * 60 else 100.0) * (1 + 0.0001 * (i % 2))
    assert replay.run(market(pd.date_range("2026-12-08", periods=2, tz="UTC"), night), cfg, progress=lambda *_: None).empty
    day = lambda k, i: (100.5 if i >= 14 * 60 else 100.0) * (1 + 0.0001 * (i % 2))
    assert len(replay.run(market(pd.date_range("2026-12-08", periods=2, tz="UTC"), day), cfg, progress=lambda *_: None)) == 2

    # Heure d'hiver le 25 octobre 2026 : le dernier jour, fini à 22 h à Paris, est rejoué comme les autres.
    seen = replay.run(market(pd.date_range("2026-10-22", periods=6, tz="UTC"), day), cfg, progress=lambda *_: None)
    assert pd.to_datetime(seen["ouverture_utc"]).dt.date.astype(str).tolist() == ["2026-10-22", "2026-10-23", "2026-10-26", "2026-10-27"]


# --- Leçons (fast/apprendre.py) : de la revue au passage suivant, puis au choix des ordres ---

def test_the_review_writes_the_lessons_and_the_next_session_notes_their_forecast(tmp_path):
    from tests.test_apprendre import journal
    from tests.test_fast import ExploreBroker

    cfg, trades = explore_config(ideas=[MOVE]), journal(days=3)
    trades.assign(ouverture_utc=trades["ouverture_utc"].astype(str), idee=trades["idee"] + "-5").to_csv(tmp_path / "trades-2026-06-01.csv", index=False)
    explore.write_review(cfg, tmp_path, tmp_path / "revue.md", promotion={}, replay={}, history={})
    assert "## Adaptation : ce qu'apprendre des trades passés aurait donné" in (tmp_path / "revue.md").read_text(encoding="utf-8")
    current = Clock(EXPLORE_START)
    explore.run_session(ExploreBroker(), cfg, tmp_path, EXPLORE_START + timedelta(minutes=50), clock=current, sleep=current.sleep)
    assert isinstance(explore.load_book(tmp_path)[("elan-5", "US100")]["prevu_pct"], float)      # appris par la revue, noté à l'entrée


def test_the_forecast_is_noted_before_the_orders_are_chosen(tmp_path):
    scores = {"elan-5|INDICES": {"groupes": 9, "t": 3.0}}      # sans gain prévu, ce bilan ferait passer US100 d'abord
    _, cfg, broker, desk = explore_desk(tmp_path, scores, ideas=[MOVE], orders_per_cycle=1)
    tape, book = explore.Tape([5]), {}
    quiet(tape, ["US100"], spread_pct=0.02)
    now = quiet(tape, ["GOLD"], spread_pct=0.02, kind="COMMODITIES")
    broker.price.update(US100=100.5, GOLD=100.5)
    rows = [market_row("US100", 100.5, 0.02), market_row("GOLD", 100.5, 0.02, kind="COMMODITIES")]
    lessons = lambda fresh: [t.update(prevu_pct=0.2 if t["marche"] == "GOLD" else -0.1) for t in fresh]
    assert explore.cycle(cfg, tape, book, rows, now, tmp_path, desk=desk, lessons=lessons)["ordres"] == 1
    assert [t["marche"] for t in book.values() if t["reel"]] == ["GOLD"]


def test_a_sale_has_its_best_moment_when_the_price_falls_and_a_trade_due_during_the_relay_is_kept(tmp_path):
    sale = {"direction": -1, "milieu": 100.0, "ouverture": EXPLORE_START.isoformat(), "mieux_pct": 0.0, "pire_pct": 0.0, "mieux_min": 0}
    for minute, mid in ((5, 101.0), (12, 98.0)):
        explore.follow(sale, {"mid": mid}, EXPLORE_START + timedelta(minutes=minute))
    assert (sale["mieux_pct"], sale["mieux_min"], sale["pire_pct"]) == (2.0, 12, -1.0)
    # Un trade papier dû depuis dix minutes, le temps d'un relais : il n'est pas abandonné, le passage suivant le sort.
    late = explore.open_trade({"idea": "elan-5", "direction": 1, "strength": 5.0, "move": 0.01, "hold": 30}, explore.quote(market_row("US100", 100.0)), EXPLORE_START - timedelta(minutes=40))
    explore.save_book(tmp_path, {1: late})
    explore.run_session(None, explore_config(ideas=[MOVE], orders=False), tmp_path, until=EXPLORE_START, clock=lambda: EXPLORE_START, sleep=lambda _: None)
    assert list(explore.load_book(tmp_path)) == [("elan-5", "US100")]

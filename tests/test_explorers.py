"""Explorateurs par angle (fast/explore.py) : filtres d'idée, meneur et suiveurs, horloge, idées sur le papier, revue."""

from datetime import timedelta

import pandas as pd
import pytest
import yaml

from fast import explore
from tests.test_fast import EXPLORE_START, explore_config, explore_desk, market_row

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
                   MOVE | {"angle": "inconnu"}, MOVE | {"when": [8]}, MOVE | {"when": [8, 30]}, MOVE | {"kind": "autre"}):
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
        current = [start]

        def sleep(seconds):
            current[0] += timedelta(seconds=seconds)

        explore.run_session(ExploreBroker(), explore_config(ideas=[MOVE]), tmp_path / "etat", start + timedelta(minutes=minutes),
                            clock=lambda: current[0], sleep=sleep, tape_dir=tape_dir)
        return capsys.readouterr().out

    assert "cours récents repris pour 0 marchés" in run(EXPLORE_START, 10, None) and not (tmp_path / "cours").exists()
    assert "cours récents repris pour 0 marchés" in run(EXPLORE_START + timedelta(minutes=12), 10, tmp_path / "cours")
    assert (tmp_path / "cours" / "recent.json.gz").exists()
    assert "cours récents repris pour 1 marchés" in run(EXPLORE_START + timedelta(minutes=24), 10, tmp_path / "cours")

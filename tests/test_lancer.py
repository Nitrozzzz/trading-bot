"""Ce qui tourne sans Claude : lancement du matin, fermeture du soir, bilan."""
import json
from datetime import date, datetime

import pytest

from fast import bilan, demo, engine, lancer
from tests.test_fast import DE40, FakeBroker

MONDAY = datetime(2027, 1, 4, 8, 1, tzinfo=engine.PARIS)
CONFIG = {"pause": "", "jours_sans_seance": [date(2027, 1, 1)], "markets": [{"epic": "DE40"}]}


def evening_file(root, left=()):
    root.mkdir(parents=True, exist_ok=True)
    (root / "soirs.json").write_text(json.dumps({"2027-01-01": {"restantes": ["US100"]}, "2027-01-03": {"restantes": list(left)}}))


def test_the_session_starts_once_on_a_weekday_morning_and_never_over_a_leftover(tmp_path):
    done = [{"id": 1, "status": "completed"}]
    evening_file(tmp_path)
    say = lambda now=MONDAY, runs=done, config=CONFIG: lancer.obstacle(now, runs, config, tmp_path)
    assert say() == "" and say(MONDAY.replace(hour=9, minute=10)) == ""
    assert say(MONDAY.replace(day=3)) == "week-end" and say(MONDAY.replace(day=1)) == "jour sans séance"
    assert "fenêtre" in say(MONDAY.replace(hour=13)) and "fenêtre" in say(MONDAY.replace(hour=3))
    assert "déjà" in say(runs=[{"id": 2, "status": "queued"}, *done])
    assert say(config={**CONFIG, "pause": "essai"}) == "en pause : essai"
    evening_file(tmp_path, left=["GOLD"])
    assert say().endswith("GOLD")
    evening_file(tmp_path)
    demo.save_state(tmp_path / "DE40", {**demo.load_state(tmp_path / "DE40"), "deals": {"d1": {}}})
    assert say().endswith("DE40")


def test_the_launch_window_fits_the_engine_and_the_explorer_relay():
    """Le relais de 8 h tombe dans la fenêtre, et une séance lancée là n'est pas « trop tôt » pour engine.py."""
    import yaml

    relays = yaml.safe_load((engine.demo.ROOT / "explore.yaml").read_text(encoding="utf-8"))["relays"]
    assert [r for r in relays if lancer.WINDOW[0] <= r <= lancer.WINDOW[1]] == ["08:00"]
    first = min(moment for market in engine.load_markets() for moment in engine.decision_times(MONDAY, market)).astimezone(engine.PARIS)
    hour, minute = map(int, lancer.WINDOW[0].split(":"))
    assert (first - MONDAY.replace(hour=hour, minute=minute)).total_seconds() / 60 <= engine.EARLY_MINUTES


def test_github_is_called_again_after_a_failure(monkeypatch):
    calls = []

    class Answer:
        __enter__ = lambda self: self
        __exit__ = lambda self, *args: None
        read = lambda self: b""

    def urlopen(request, timeout):
        calls.append((request.get_method(), request.full_url, request.data))
        if len(calls) < 3:
            raise lancer.urllib.error.URLError("coupure")
        return Answer()

    monkeypatch.setenv("GITHUB_REPOSITORY", "a/b")
    monkeypatch.setenv("GH_TOKEN", "x")
    monkeypatch.setattr(lancer.urllib.request, "urlopen", urlopen)
    assert lancer.github("dispatches", {"ref": "main"}, sleep=lambda s: None) == {}
    assert len(calls) == 3 and calls[0][0] == "POST" and calls[0][1].endswith("/repos/a/b/actions/workflows/engine.yml/dispatches")
    with pytest.raises(lancer.urllib.error.URLError):
        calls.clear()
        lancer.github("runs", tries=2, sleep=lambda s: None)


def test_the_evening_closes_a_leftover_and_writes_the_balance(tmp_path):
    now = MONDAY.replace(hour=22)
    broker = FakeBroker(price=100.0)
    watched = {"DE40", "US500"}
    assert engine.evening(broker, [DE40], tmp_path, now, watched) == 0
    broker.held = {"d1": {"direction": "BUY", "size": 1.0, "level": 90.0, "epic": "DE40"}, "autre": {"direction": "BUY", "size": 1.0, "level": 1.0, "epic": "EURJPY"}}
    demo.save_state(tmp_path / "DE40", {**demo.load_state(tmp_path / "DE40"), "deals": {"d1": {"direction": "BUY", "size": 1.0, "level": 90.0}}})
    assert engine.evening(broker, [DE40], tmp_path, now, watched) == 0 and set(broker.held) == {"autre"}   # celle de l'explorateur n'est pas touchée
    night = json.loads((tmp_path / "soirs.json").read_text())["2027-01-04"]
    assert night == {"realise_eur": {"DE40": 10.0}, "fermees_apres_coup": ["DE40"], "restantes": [], "compte_illisible": ""}
    broker.held["main"] = {"direction": "BUY", "size": 1.0, "level": 1.0, "epic": "DE40"}                    # pas dans l'état du bot : rien n'est forcé
    assert engine.evening(broker, [DE40], tmp_path, now, watched) == 1 and "main" in broker.held
    assert json.loads((tmp_path / "soirs.json").read_text())["2027-01-04"]["restantes"] == ["DE40"]
    broker.positions = lambda: 1 / 0
    assert engine.evening(broker, [DE40], tmp_path, now, watched) == 1


NAMES = {"DE40": "Allemagne 40", "GOLD": "Or"}


def night(de40, gold, **more):
    return {"realise_eur": {"DE40": de40, "GOLD": gold}, "fermees_apres_coup": [], "restantes": [], "compte_illisible": "", **more}


def test_the_report_counts_the_day_the_week_and_the_total():
    evenings = {"2026-12-31": night(0.0, -5.0), "2027-01-07": night(10.0, -5.0), "2027-01-08": night(10.0, 2.5)}
    text, odd = bilan.report(date(2027, 1, 8), evenings, NAMES, {"jour": "2027-01-08", "ordres": 3, "resultat_eur": -1.234})
    assert odd == [] and text == ("Bot complet : +7,50 € virtuels aujourd'hui (Or +7,50 €). Depuis le départ chez IG : +12,50 €. Sur la semaine : +17,50 €."
                                  " Tout est fermé ce soir.\n\nExplorateur : 3 ordres, -1,23 €.")
    evenings["2027-01-11"] = night(10.0, 2.5, restantes=["GOLD"], fermees_apres_coup=["GOLD"])
    text, odd = bilan.report(date(2027, 1, 11), evenings, NAMES, {"jour": "2027-01-10", "ordres": 3, "resultat_eur": 1})
    assert len(odd) == 2 and "aucun trade" in text and "fermé" not in text and "Explorateur" not in text


def test_the_report_flags_what_the_journals_say(tmp_path):
    (tmp_path / "GOLD").mkdir()
    head = ",".join(demo.JOURNAL_FIELDS)
    lines = ["2027-01-05 15:00:05,,GOLD,1,,,1.0,achat,1,3500,,", "2027-01-05 21:00:05,,GOLD,1,,,0.0,fermeture,1,3510,10.0,",
             "2027-01-06 15:00:50,,GOLD,1,,,1.0,ouverture refusée,1,,,MARGE"]
    (tmp_path / "GOLD" / "journal.csv").write_text("\n".join([head, *lines]))
    trades, odd = bilan.read_journals(tmp_path, NAMES, date(2027, 1, 5))
    assert trades == ["Or : achat 16:00 à 3500, fermé 22:00 à 3510, 10.0 (devise du marché)"] and len(odd) == 1 and "premier ordre" in odd[0]
    trades, odd = bilan.read_journals(tmp_path, NAMES, date(2027, 1, 6))
    assert trades == [] and "MARGE" in odd[0] and "lentes" in odd[1]


def test_the_report_reads_the_runs_of_the_day():
    day = date(2027, 1, 5)
    at = "2027-01-05T07:01:00Z"
    job = lambda name, conclusion, id: {"name": name, "conclusion": conclusion, "id": id, "completed_at": at}
    answers = {
        "workflows/engine.yml/runs?per_page=15": {"workflow_runs": [{"id": 9, "status": "completed", "created_at": "2027-01-05T21:12:00Z"}, {"id": 8, "status": "completed", "created_at": at}]},
        "runs/9/jobs": {"jobs": [job("matin", "success", 91), job("apres-midi", "skipped", 92)]},
        "runs/8/jobs": {"jobs": [job("matin", "success", 81), job("apres-midi", "success", 82), job("soir", "failure", 83), job("secours", "success", 84), job("cloture", "success", 85)]},
        "workflows/explore.yml/runs?per_page=10": {"workflow_runs": [{"id": 7, "status": "in_progress"}]},
        "runs/7/jobs": {"jobs": [job("relais-1", "failure", 71), job("relais-2", None, 72)]}}
    logs = {81: "tout va bien", 82: "x\n14:00 protection illisible (CapitalError)", 83: "", 84: "", 85: ""}
    get = lambda path: logs[int(path.split("/")[1])] if path.endswith("logs") else json.dumps(answers[path])
    done, odd = bilan.read_runs(day, get)
    assert done and len(odd) == 4 and "apres-midi" in odd[0] and "soir : failure" in odd[1] and "secours" in odd[2] and "relais-1" in odd[3]
    answers["workflows/engine.yml/runs?per_page=15"]["workflow_runs"][1]["status"] = "in_progress"
    assert bilan.read_runs(day, get) == (False, [])
    assert "aucune séance" in bilan.read_runs(date(2027, 1, 6), get)[1][0]

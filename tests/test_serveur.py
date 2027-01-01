import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_every_package_has_a_ceiling_below_its_next_major_version():
    """Le bot installe ses paquets à chaque passage : sans plafond, une version majeure arrive chez lui sans avoir vu un test."""
    lines = [line for name in ("requirements.txt", "requirements-dev.txt") for line in (ROOT / name).read_text().splitlines() if not line.startswith("-r")]
    assert len(lines) == 6 and all(re.fullmatch(r"[a-z]+>=[\d.]+,<\d+", line) for line in lines)


def test_workflows_that_can_move_to_our_machine_do_not_call_gh():
    texts = {path.name: path.read_text(encoding="utf-8") for path in (ROOT / ".github" / "workflows").glob("*.yml")}
    assert all(yaml.safe_load(text)["jobs"] for text in texts.values())
    assert all(yaml.safe_load(text).get("permissions") for text in texts.values())   # sinon le jeton a les droits par défaut du dépôt
    movable = {name: text for name, text in texts.items() if "BOTS_RUNNER" in text}
    assert {"bot.yml", "engine.yml", "explore.yml", "news.yml"} <= set(movable)
    assert not [name for name, text in movable.items() if re.search(r"\bgh (workflow|api|run|pr|issue|release)\b", text)]   # gh n'y est pas installé


def relay_until(job: dict, hour: str, tools: Path) -> str | None:
    """Le --until qu'un job passerait au programme en démarrant à cette heure : le vrai shell de l'étape, avec une fausse horloge."""
    for tool, line in (("python", 'echo "$@"'), ("date", 'echo "$HEURE"')):
        (tools / tool).write_text(f"#!/bin/sh\n{line}\n")
        (tools / tool).chmod(0o755)
    script = next(step["run"] for step in job["steps"] if "--until" in step.get("run", ""))
    env = dict(os.environ, PATH=f"{tools}:{os.environ['PATH']}", HEURE=hour, MODE="session", **job.get("env", {}))
    words = subprocess.run(["bash", "-e", "-c", script], env=env, capture_output=True, text=True, check=True).stdout.split()
    return words[words.index("--until") + 1] if "--until" in words else None


@pytest.mark.parametrize("name, early, relays", [("engine.yml", "09:06", 3), ("news.yml", "09:36", 2)])
def test_a_relay_started_early_stops_at_the_next_handover(name, early, relays, tmp_path):
    """Un job parti tôt à la place d'un job qui a échoué : son relais tient dans la durée d'un job, et un job de secours finit la journée."""
    jobs = yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))["jobs"]
    for job in list(jobs.values())[1:relays]:
        until = relay_until(job, early, tmp_path)
        assert until is not None
        minutes = lambda text: int(text[:2]) * 60 + int(text[3:])
        assert minutes(until) - minutes(early) <= job["timeout-minutes"]
    assert len(jobs) == relays + 1 + ("cloture" in jobs) and "failure()" in list(jobs.values())[relays]["if"]


def test_the_evening_job_runs_after_every_session_in_its_own_mode():
    jobs = yaml.safe_load((ROOT / ".github" / "workflows" / "engine.yml").read_text(encoding="utf-8"))["jobs"]
    last = jobs["cloture"]
    assert set(last["needs"]) == {"soir", "secours"} and last["env"] == {"MODE_DU_JOB": "soir"} and "!cancelled()" in last["if"]
    step = next(step for step in last["steps"] if "--until" in step.get("run", ""))
    assert step["env"]["MODE"].startswith("${{ env.MODE_DU_JOB || inputs.mode")


def test_a_cancelled_job_reaches_the_bot_itself():
    """L'annulation d'un job ne prévient que le processus de l'étape. Lancé sans exec, le bot n'était pas prévenu : il tournait
    encore pendant l'enregistrement de son état, puis était tué sans rien enregistrer (essai du 26 décembre 2026)."""
    for name in ("engine.yml", "explore.yml", "news.yml"):
        lines = [line for line in (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8").splitlines()
                 if re.search(r"python -u -m fast\.(engine|explore|news)\b", line)]
        assert lines and all("exec python" in line for line in lines), name


@pytest.mark.parametrize("name, label, hour, until", [
    ("engine.yml", "matin", "09:00", "13:00"), ("engine.yml", "apres-midi", "13:01", "18:00"), ("engine.yml", "soir", "18:01", None),
    ("news.yml", "matin", "09:00", "12:45"), ("news.yml", "apres-midi", "12:46", None)])
def test_on_a_day_without_failure_each_job_keeps_its_handover(name, label, hour, until, tmp_path):
    """Jour sans échec : chaque job garde son relais, et le dernier n'en a pas, il va jusqu'à la clôture."""
    jobs = yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))["jobs"]
    assert relay_until(jobs[label], hour, tmp_path) == until


def test_the_rule_bot_decides_at_each_handover_hour():
    """Un job ne s'arrête à l'heure du relais que s'il y traite une décision : sans elle il finirait avant l'heure, et le job
    suivant, qui lit le relais à l'horloge, viserait le même relais et s'arrêterait aussitôt."""
    import pandas as pd

    from fast import engine

    steps = yaml.safe_load((ROOT / ".github" / "workflows" / "engine.yml").read_text(encoding="utf-8"))["jobs"]["matin"]["steps"]
    handovers = set(re.findall(r"UNTIL=(\d\d:\d\d)", next(step["run"] for step in steps if "--until" in step.get("run", ""))))
    for day in ("2027-01-13", "2027-07-14"):
        now = pd.Timestamp(day + " 08:00", tz=engine.PARIS).to_pydatetime()
        times = {pd.Timestamp(moment).tz_convert(engine.PARIS).strftime("%H:%M")
                 for market in engine.load_markets() for moment in engine.decision_times(now, market)}
        assert len(handovers) == 2 and handovers <= times


def test_a_run_is_saved_in_the_repo_and_a_conflict_fails_loudly(tmp_path):
    def git(*args, cwd=tmp_path):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout

    def save(folder, text, *paths, **env):
        (folder / "journal.csv").write_text(text)
        return subprocess.run(["bash", str(ROOT / ".github" / "enregistrer.sh"), "Journal", *paths], cwd=folder,
                              env=dict(os.environ, PAUSE="0", **env), capture_output=True, text=True).returncode

    git("init", "-q", "--bare", "-b", "main", "depot.git")
    first, second = tmp_path / "un", tmp_path / "deux"
    git("clone", "-q", "depot.git", "un")
    (first / "rapport.md").write_text("ancien")
    git("add", ".", cwd=first)
    git("commit", "-q", "-m", "départ", cwd=first)
    git("push", "-q", "origin", "HEAD", cwd=first)
    git("clone", "-q", "depot.git", "deux")

    (first / "rapport.md").write_text("réécrit, pas enregistré")
    assert save(first, "a\n", "journal.csv", "absent.csv") == 0
    assert git("show", "main:journal.csv", cwd=tmp_path / "depot.git") == "a\n" and "ancien" in git("show", "main:rapport.md", cwd=tmp_path / "depot.git")
    assert save(second, "b\n", "journal.csv") != 0          # même fichier, autre contenu : l'échec se voit
    assert git("log", "--format=%s", "@{u}..HEAD", cwd=second).startswith("Journal du ") and "b" in (second / "journal.csv").read_text()
    assert save(second, "b\n", "journal.csv", CONFLIT="-X theirs") == 0      # l'explorateur : son bilan l'emporte sur celui d'une revue à la main
    assert git("show", "main:journal.csv", cwd=tmp_path / "depot.git") == "b\n"


def test_a_rerun_saves_its_downloads_under_a_cache_key_of_its_own():
    """Un cache ne se remplace pas : sous la clé du premier essai, la relance d'un passage ne garderait rien de ce qu'elle télécharge."""
    steps = [step for path in (ROOT / ".github" / "workflows").glob("*.yml")
             for job in yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"].values() for step in job["steps"]]
    keys = [step["with"]["key"] for step in steps if step.get("uses", "").startswith("actions/cache/save")]
    assert keys and all("github.run_attempt" in key for key in keys)


@pytest.mark.skipif(shutil.which("bash") is None or os.name != "posix", reason="script bash")
def test_installer_dry_run_registers_each_runner_with_the_bots_label(tmp_path):
    env = dict(os.environ, BOTS_DRY_RUN="1", RUNNER_VERSION="9.9.9", BOTS_HOME=str(tmp_path / "bots"))
    script = str(ROOT / "serveur" / "installer.sh")

    done = subprocess.run(["bash", script, "JETON", "2"], env=env, capture_output=True, text=True)

    assert done.returncode == 0, done.stderr
    registrations = [line for line in done.stdout.splitlines() if "config.sh --unattended" in line]
    assert len(registrations) == 2
    assert all("--labels bots" in line and "--token JETON" in line for line in registrations)
    assert done.stdout.count("venv --quiet") == 2          # un Python par runner
    assert not (tmp_path / "bots").exists()                # à blanc : rien n'est créé

    missing = subprocess.run(["bash", script], env=env, capture_output=True, text=True)
    assert missing.returncode == 1 and "il manque le jeton" in missing.stderr


def test_installer_finishes_a_runner_registered_without_its_service(tmp_path):
    for name, files in (("runner-1", [".runner"]), ("runner-2", [".runner", ".service"])):
        (tmp_path / name).mkdir()
        for file in files:
            (tmp_path / name / file).touch()
    env = dict(os.environ, BOTS_DRY_RUN="1", RUNNER_VERSION="9.9.9", BOTS_HOME=str(tmp_path))
    done = subprocess.run(["bash", str(ROOT / "serveur" / "installer.sh"), "JETON", "3"], env=env, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    first, second, third = re.split(r"runner 2 déjà branché|== Runner 3 sur 3", done.stdout)
    # Le premier est déjà enregistré (GitHub refuserait de le refaire) : le reste d'un service posé à moitié est retiré, puis le service est posé.
    assert "config.sh" not in first and first.index("svc.sh uninstall") < first.index("svc.sh install") < first.index("svc.sh start")
    assert "svc.sh" not in second                                                # le deuxième tourne : on n'y touche pas
    assert "config.sh --unattended" in third and "svc.sh uninstall" not in third   # le troisième est neuf

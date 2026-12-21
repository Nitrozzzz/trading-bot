import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_workflows_that_can_move_to_our_machine_do_not_call_gh():
    texts = {path.name: path.read_text(encoding="utf-8") for path in (ROOT / ".github" / "workflows").glob("*.yml")}
    assert all(yaml.safe_load(text)["jobs"] for text in texts.values())
    movable = {name: text for name, text in texts.items() if "BOTS_RUNNER" in text}
    assert {"bot.yml", "engine.yml", "explore.yml", "news.yml"} <= set(movable)
    assert not [name for name, text in movable.items() if re.search(r"\bgh (workflow|api|run|pr|issue|release)\b", text)]   # gh n'y est pas installé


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

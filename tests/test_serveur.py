import importlib.util
import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_basculer():
    spec = importlib.util.spec_from_file_location("basculer", ROOT / "serveur" / "basculer.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def jobs_of(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"]


def test_switch_moves_the_bot_workflows_to_our_machine_and_back(tmp_path):
    basculer = load_basculer()
    workflows = tmp_path / "workflows"
    shutil.copytree(ROOT / ".github" / "workflows", workflows)
    untouched = {p.name: p.read_text(encoding="utf-8") for p in workflows.glob("*.yml") if p.stem not in basculer.WORKFLOWS}
    assert "tests.yml" in untouched

    changed = basculer.switch(workflows, "serveur")

    assert sorted(changed) == sorted(f"{name}.yml" for name in basculer.WORKFLOWS)
    for name in basculer.WORKFLOWS:
        jobs = jobs_of(workflows / f"{name}.yml")
        assert jobs, name
        for job in jobs.values():
            assert job["runs-on"] == "bots", name
            setups = [step for step in job["steps"] if "setup-python" in step.get("uses", "")]
            assert setups, name
            # Python est déjà sur notre machine : l'étape ne joue que sur celles de GitHub.
            assert all("github-hosted" in step["if"] for step in setups), name
    # La commande gh n'existe pas sur notre machine : la relance de l'explorateur passe par l'API.
    explore = (workflows / "explore.yml").read_text(encoding="utf-8")
    assert "gh workflow run" not in explore
    assert "actions/workflows/explore.yml/dispatches" in explore
    # Les tests et les études ne bougent pas.
    assert {name: (workflows / name).read_text(encoding="utf-8") for name in untouched} == untouched

    assert basculer.switch(workflows, "serveur") == []   # relancer ne change plus rien

    basculer.switch(workflows, "github")
    for name in basculer.WORKFLOWS:
        assert all(job["runs-on"] == "ubuntu-latest" for job in jobs_of(workflows / f"{name}.yml").values()), name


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

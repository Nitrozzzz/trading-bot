"""Fait tourner les workflows des bots sur la machine branchée par serveur/installer.sh, ou les remet sur GitHub.

    python serveur/basculer.py serveur    # les jobs des bots demandent l'étiquette « bots »
    python serveur/basculer.py github     # retour sur les machines de GitHub (ubuntu-latest)

Le script ne fait que réécrire .github/workflows : relire le diff, committer, pousser. Un passage déjà lancé garde
la machine sur laquelle il est parti ; le changement vaut pour les passages lancés ensuite.

Trois réécritures, toutes sans effet tant qu'un job tourne sur une machine de GitHub :
- le runs-on des workflows des bots (WORKFLOWS) ; les tests et les études restent sur GitHub ;
- l'étape setup-python ne joue plus que sur une machine de GitHub : sur la nôtre, installer.sh a déjà mis Python
  en tête du PATH, et « pip install -r requirements.txt » s'en sert ;
- la relance de l'explorateur passe par curl : la commande gh n'existe que sur les machines de GitHub.
"""

import re
import sys
from pathlib import Path

WORKFLOWS = ("explore", "engine", "demo", "news", "audit", "etat", "check", "demonstration", "bot")
TARGETS = {"serveur": "bots", "github": "ubuntu-latest"}
ONLY_GITHUB = "if: ${{ runner.environment == 'github-hosted' }}   # ailleurs, Python est déjà là (serveur/installer.sh)"
GH_RELAUNCH = 'gh workflow run explore.yml --repo "$GITHUB_REPOSITORY" --ref main -f mode=session'
CURL_RELAUNCH = (
    'curl -fsS -X POST -H "Authorization: Bearer $GH_TOKEN" -H "Accept: application/vnd.github+json" '
    '"$GITHUB_API_URL/repos/$GITHUB_REPOSITORY/actions/workflows/explore.yml/dispatches" '
    """-d '{"ref":"main","inputs":{"mode":"session"}}'"""
)


def rewrite(text: str, label: str) -> str:
    text = re.sub(r"^([ \t]*runs-on:[ \t]*)(?:ubuntu-latest|bots)[ \t]*$", rf"\g<1>{label}", text, flags=re.M)
    lines, out = text.split("\n"), []
    for i, line in enumerate(lines):
        out.append(line)
        step = re.match(r"^([ \t]*)- uses: actions/setup-python@\S+[ \t]*$", line)
        if step and "runner.environment" not in "".join(lines[i + 1 : i + 2]):
            out.append(f"{step.group(1)}  {ONLY_GITHUB}")
    return "\n".join(out).replace(GH_RELAUNCH, CURL_RELAUNCH)


def switch(workflows: Path, target: str) -> list[str]:
    """Réécrit les workflows des bots pour la cible ; rend les noms des fichiers modifiés."""
    label = TARGETS[target]
    changed = []
    for name in WORKFLOWS:
        path = workflows / f"{name}.yml"
        before = path.read_text(encoding="utf-8")
        after = rewrite(before, label)
        if re.search(r"\bgh (?:workflow|api|run|pr|issue|release)\b", after):
            raise SystemExit(f"{path.name} appelle encore la commande gh, absente de notre machine : à remplacer par curl")
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed.append(path.name)
    return changed


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in TARGETS:
        print("Usage : python serveur/basculer.py serveur|github", file=sys.stderr)
        return 2
    changed = switch(Path(__file__).resolve().parents[1] / ".github" / "workflows", argv[1])
    print(f"Cible : {argv[1]} (runs-on: {TARGETS[argv[1]]}). Fichiers modifiés : {', '.join(changed) or 'aucun'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

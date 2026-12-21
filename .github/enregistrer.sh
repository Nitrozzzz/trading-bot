#!/usr/bin/env bash
# Enregistre dans le dépôt ce qu'un passage a produit : enregistrer.sh "Message" chemin...
# Le message reçoit la date du jour, un chemin absent est sauté. Un autre passage peut pousser en même temps : cinq
# essais. Tout ce qui n'est pas poussé à la fin, conflit compris, fait échouer l'étape au lieu de se perdre en silence.
set -e
message=$1; shift
git config user.name "trading-bot"
git config user.email "trading-bot@users.noreply.github.com"
for path in "$@"; do if [ -e "$path" ]; then git add "$path"; fi; done
git diff --cached --quiet || git commit -m "$message du $(date -u +%F)"
for attempt in 1 2 3 4 5; do
  if git pull --rebase --autostash ${CONFLIT:-} && git push; then break; fi
  git rebase --abort 2> /dev/null || true
  sleep $((attempt * ${PAUSE:-7}))
done
test "$(git rev-list --count '@{u}..HEAD')" = 0   # pas un test de texte vide : sans branche suivie, git échoue et l'étape aussi

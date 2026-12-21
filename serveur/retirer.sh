#!/usr/bin/env bash
# Débranche cette machine : arrête les runners posés par serveur/installer.sh et efface leurs dossiers.
#
# À faire une fois que les bots tournent ailleurs (nouvelle machine branchée, ou workflows remis sur les
# machines de GitHub en retirant la variable BOTS_RUNNER). Le script refuse de continuer si un job tourne ici : arrêter
# un runner en pleine séance couperait un bot avec des positions ouvertes.
#
# Usage, sur un serveur Linux :  sudo bash retirer.sh [JETON]
# Usage, sur un Mac :            bash retirer.sh [JETON]
#
#   JETON   jeton de retrait donné par GitHub : dépôt > Settings > Actions > Runners > un runner > Remove
#           (c'est la valeur après --token). Sans jeton, les runners restent affichés « Offline » sur cette
#           page : les retirer là, un par un, avec « Remove » puis « Force remove ».
#
# BOTS_FORCE=1 passe outre le contrôle des jobs en cours. BOTS_DRY_RUN=1 affiche les commandes sans rien faire.
set -euo pipefail

TOKEN="${1:-}"
DRY="${BOTS_DRY_RUN:-}"

say() { printf '\n== %s\n' "$*"; }
die() { printf '\nErreur : %s\n' "$*" >&2; exit 1; }
run() { if [ -n "$DRY" ]; then printf '   + %s\n' "$*"; else "$@"; fi; }

case "$(uname -s)" in
  Linux)
    OS=linux
    [ -n "$DRY" ] || [ "$(id -u)" -eq 0 ] || die "sur un serveur Linux, lance le script avec sudo"
    OWNER="${BOTS_USER:-bots}"
    BASE="${BOTS_HOME:-/home/$OWNER}"
    ;;
  Darwin)
    OS=osx
    [ "$(id -u)" -ne 0 ] || die "sur un Mac, lance le script sans sudo, dans ta session"
    OWNER="$(id -un)"
    BASE="${BOTS_HOME:-$HOME/bots}"
    ;;
  *) die "système non prévu : $(uname -s)" ;;
esac
as_owner() { if [ "$OS" = linux ]; then run sudo -u "$OWNER" -H "$@"; else run "$@"; fi; }

found=0
for dir in "$BASE"/runner-[0-9]*; do
  [ -f "$dir/config.sh" ] || continue
  found=$((found + 1))
  if [ -z "${BOTS_FORCE:-}" ] && pgrep -f "$dir/bin/Runner.Worker" >/dev/null 2>&1; then
    die "un job tourne dans $dir : attends sa fin ou bascule d'abord les bots ailleurs (BOTS_FORCE=1 pour passer outre)"
  fi
done
[ "$found" -gt 0 ] || die "aucun runner trouvé sous $BASE"

removed=0
for dir in "$BASE"/runner-[0-9]*; do
  [ -f "$dir/config.sh" ] || continue
  say "Retrait de $dir"
  (
    [ -n "$DRY" ] || cd "$dir"
    run ./svc.sh stop || true
    run ./svc.sh uninstall || true
    if [ -n "$TOKEN" ]; then
      as_owner ./config.sh remove --token "$TOKEN" || echo "   retrait refusé par GitHub : à retirer à la main sur la page des runners"
    fi
  )
  run rm -rf "$dir"
  removed=$((removed + 1))
done

say "Terminé : $removed runner(s) retiré(s) de cette machine"
[ -n "$TOKEN" ] || echo "   Sans jeton, ils restent affichés « Offline » sur GitHub (Settings > Actions > Runners) : les retirer là."

#!/usr/bin/env bash
# Branche cette machine à GitHub comme machine d'exécution des bots (« runner » auto-hébergé).
#
# Les bots restent lancés par les workflows du dépôt, comme avant : seule la machine change. Les jobs qui
# demandent l'étiquette « bots » tournent ici au lieu des machines de GitHub. La même commande marche sur un
# serveur Linux (Ubuntu ou Debian, processeur Intel/AMD ou Arm) et sur un Mac (Mac Mini) : pour changer de
# machine, on lance ce script sur la nouvelle, puis serveur/retirer.sh sur l'ancienne. Rien d'autre à modifier.
# La marche complète est dans serveur/LISEZ-MOI.md.
#
# Usage, sur un serveur Linux (avec sudo) :
#   sudo bash installer.sh JETON [NOMBRE]
# Usage, sur un Mac (sans sudo, dans la session qui restera ouverte) :
#   bash installer.sh JETON [NOMBRE]
#
#   JETON   jeton d'enregistrement donné par GitHub : dépôt > Settings > Actions > Runners >
#           New self-hosted runner (c'est la valeur après --token). Il est valable une heure.
#   NOMBRE  nombre de jobs qui peuvent tourner en même temps (6 par défaut : explorateur, bot complet,
#           posts, plus trois pour les contrôles). Un runner n'exécute qu'un job à la fois.
#
# Ce que le script pose : les runners (un dossier chacun), et pour chacun son Python (3.12, le même que sur
# les machines de GitHub) dans un environnement à lui, placé en tête du PATH des jobs. Les workflows n'ont
# donc pas à installer Python sur cette machine.
#
# Relancer le script ne casse rien : un runner déjà branché est laissé tel quel.
# BOTS_DRY_RUN=1 affiche les commandes sans rien faire.
set -euo pipefail

TOKEN="${1:-}"
COUNT="${2:-6}"
REPO_URL="${BOTS_REPO_URL:-https://github.com/Nitrozzzz/trading-bot}"
LABEL="${BOTS_LABEL:-bots}"
PYTHON="${BOTS_PYTHON:-3.12}"
DRY="${BOTS_DRY_RUN:-}"

say() { printf '\n== %s\n' "$*"; }
die() { printf '\nErreur : %s\n' "$*" >&2; exit 1; }
run() { if [ -n "$DRY" ]; then printf '   + %s\n' "$*"; else "$@"; fi; }

[ -n "$TOKEN" ] || die "il manque le jeton. Usage : installer.sh JETON [NOMBRE]"
case "$COUNT" in ''|*[!0-9]*) die "NOMBRE doit être un entier (reçu : $COUNT)";; esac
[ "$COUNT" -ge 1 ] && [ "$COUNT" -le 12 ] || die "NOMBRE doit être entre 1 et 12"

case "$(uname -s)" in
  Linux) OS=linux; UV_OS=unknown-linux-gnu; SYSTEM_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin ;;
  Darwin) OS=osx; UV_OS=apple-darwin; SYSTEM_PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin ;;
  *) die "système non prévu : $(uname -s)" ;;
esac
case "$(uname -m)" in
  x86_64|amd64) ARCH=x64; UV_ARCH=x86_64 ;;
  aarch64|arm64) ARCH=arm64; UV_ARCH=aarch64 ;;
  *) die "processeur non prévu : $(uname -m)" ;;
esac

if [ "$OS" = linux ]; then
  [ -n "$DRY" ] || [ "$(id -u)" -eq 0 ] || die "sur un serveur Linux, lance le script avec sudo"
  OWNER="${BOTS_USER:-bots}"
  BASE="${BOTS_HOME:-/home/$OWNER}"
else
  [ "$(id -u)" -ne 0 ] || die "sur un Mac, lance le script sans sudo, dans ta session"
  OWNER="$(id -un)"
  BASE="${BOTS_HOME:-$HOME/bots}"
  command -v git >/dev/null 2>&1 || die "git manque sur ce Mac : lance d'abord « xcode-select --install », puis relance ce script"
fi
as_owner() { if [ "$OS" = linux ]; then run sudo -u "$OWNER" -H "$@"; else run "$@"; fi; }

# Télécharge dans un fichier provisoire : un téléchargement coupé ne laisse pas une archive tronquée.
fetch() {
  [ -s "$1" ] && return 0
  run curl -fsSL -o "$1.part" "$2"
  run mv "$1.part" "$1"
  run chmod a+r "$1"
}
# Dernière version publiée d'un projet GitHub, lue sur la redirection de sa page « latest ».
latest() {
  curl -fsSLI -o /dev/null -w '%{url_effective}' "https://github.com/$1/releases/latest" | sed -n 's#.*/tag/v\{0,1\}##p'
}

if [ "$OS" = linux ]; then
  say "Paquets du système, pare-feu, utilisateur « $OWNER »"
  export DEBIAN_FRONTEND=noninteractive
  run apt-get update -qq
  run apt-get install -y -qq curl tar git ca-certificates tzdata ufw fail2ban
  # Rien n'écoute sur cette machine à part SSH : le runner appelle GitHub, GitHub ne l'appelle pas.
  run ufw allow OpenSSH || run ufw allow 22/tcp
  run ufw --force enable
  id "$OWNER" >/dev/null 2>&1 || run useradd --create-home --home-dir "$BASE" --shell /bin/bash "$OWNER"
fi
as_owner mkdir -p "$BASE/bin"
[ -n "$DRY" ] || cd "$BASE"   # un dossier que l'utilisateur des bots peut lire, quel que soit l'endroit d'où on lance

VERSION="${RUNNER_VERSION:-}"
[ -n "$VERSION" ] || VERSION="$(latest actions/runner || true)"
[ -n "$VERSION" ] || die "version du runner introuvable (pas de réponse de GitHub). Relance, ou donne RUNNER_VERSION=2.xxx.x"
PACKAGE="actions-runner-$OS-$ARCH-$VERSION.tar.gz"
ARCHIVE="${TMPDIR:-/tmp}/$PACKAGE"
say "Runner GitHub Actions $VERSION ($OS, $ARCH)"
fetch "$ARCHIVE" "https://github.com/actions/runner/releases/download/v$VERSION/$PACKAGE"

UV="$BASE/bin/uv"   # uv installe Python sans rien demander au système : même version sur Linux et sur Mac
if [ ! -x "$UV" ]; then
  say "Python $PYTHON (par uv)"
  UV_ARCHIVE="${TMPDIR:-/tmp}/uv-$UV_ARCH-$UV_OS.tar.gz"
  fetch "$UV_ARCHIVE" "https://github.com/astral-sh/uv/releases/latest/download/uv-$UV_ARCH-$UV_OS.tar.gz"
  as_owner tar -xzf "$UV_ARCHIVE" -C "$BASE/bin" --strip-components=1
fi

HOST="$(hostname -s 2>/dev/null || hostname)"
added=0
for i in $(seq 1 "$COUNT"); do
  dir="$BASE/runner-$i"
  if [ -f "$dir/.service" ]; then   # posé par svc.sh install : avant lui le runner est enregistré chez GitHub, mais rien ne le fait tourner
    echo "   runner $i déjà branché : laissé tel quel"
    continue
  fi
  say "Runner $i sur $COUNT"
  as_owner mkdir -p "$dir"
  as_owner tar -xzf "$ARCHIVE" -C "$dir"
  if [ "$OS" = linux ] && [ "$added" -eq 0 ]; then
    run "$dir/bin/installdependencies.sh"
  fi
  as_owner "$UV" venv --quiet --clear --managed-python --python "$PYTHON" --seed "$dir/venv"
  (
    [ -n "$DRY" ] || cd "$dir"
    if [ -f "$dir/.runner" ]; then
      # Essai d'avant arrêté après l'enregistrement : GitHub refuserait de l'enregistrer encore, et svc.sh install refuse
      # un service posé à moitié (« error: exists »). On retire ce reste, puis on reprend au service.
      run ./svc.sh uninstall 2> /dev/null || true
    else
      as_owner ./config.sh --unattended --url "$REPO_URL" --token "$TOKEN" --name "$HOST-$i" --labels "$LABEL" --work _work --replace
    fi
    # Le PATH des jobs : le Python de ce runner d'abord. Le service le lit dans ce fichier à son démarrage.
    if [ -n "$DRY" ]; then
      echo "   + écrire $dir/.path"
    else
      printf '%s\n' "$dir/venv/bin:$BASE/bin:$SYSTEM_PATH" | as_owner tee .path >/dev/null
    fi
    if [ "$OS" = linux ]; then
      run ./svc.sh install "$OWNER"   # service systemd : redémarre tout seul avec la machine
    else
      run ./svc.sh install            # agent de lancement : démarre à l'ouverture de la session
    fi
    run ./svc.sh start
  )
  added=$((added + 1))
done

say "Terminé : $added runner(s) ajouté(s), $COUNT attendus sur cette machine, étiquette « $LABEL »"
echo "   Sur GitHub (Settings > Actions > Runners), ils doivent apparaître « Idle » en moins d'une minute."
if [ "$OS" = osx ]; then
  echo "   Sur un Mac : laisse la session ouverte (ouverture de session automatique) et empêche la mise en veille"
  echo "   (Réglages Système > Énergie), sinon les bots s'arrêtent avec elle."
fi

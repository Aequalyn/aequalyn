#!/usr/bin/env bash
# 20261201-1.sh -- install yay-bin on existing Aequalyn installs.
#
# yay-bin is the AUR client the Store's AUR route depends on. New installs get
# it from the ISO's offline repository during setup; existing ones did not, so
# bring it in here from the cached package that ships with Aequalyn. Once it is
# present, AUR packages can be installed and updated through yay without a
# separate bootstrap step.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

info() { printf '\033[0;34m[20261201-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261201-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261201-1]\033[0m %s\n' "$*"; }

if command -v yay >/dev/null 2>&1; then
    ok "yay is already installed"
    exit 0
fi

if ! command -v pacman >/dev/null 2>&1; then
    warn "no pacman; install yay-bin manually"
    exit 0
fi

pkg=""
for cand in /var/cache/aequalyn-aur /var/cache/offline-repo \
            /var/lib/aequalyn/src/aequalyn-pkgs/aur-cache; do
    [[ -d "$cand" ]] || continue
    f=$(compgen -G "$cand/yay-bin-"*.pkg.tar.zst 2>/dev/null | sort -V | tail -n1 || true)
    if [[ -n "${f:-}" && -f "$f" ]]; then
        pkg="$f"
        break
    fi
done

if [[ -z "$pkg" ]]; then
    warn "yay-bin package not found in any cache; it will be retried on the next update"
    exit 3
fi

info "installing yay-bin from $pkg"
if pacman -U --noconfirm --needed "$pkg"; then
    ok "yay-bin installed"
    exit 0
fi

warn "could not install yay-bin; it will be retried on the next update"
exit 3
#!/usr/bin/env bash
# 20261128-4.sh -- make niri actually usable on existing installs.
#
# 20261128-3 added the second SDDM entry and aequalyn-update's install.sh
# pass puts both shell variants, the niri config, portal config and helper
# binaries into the user's home. A machine installed before niri was bundled
# still lacks the compositor itself, xwayland-satellite and the GTK portal.
# This migration installs those packages; it is idempotent and leaves the
# autologin default and all user settings untouched.
#
# Exit 3 means "not ready" (offline / no repo): aequalyn-update will retry on
# the next run instead of failing the whole update.
#
# Usage:  sudo bash 20261128-4.sh

set -uo pipefail
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

command -v pacman >/dev/null 2>&1 || {
    printf '\033[0;33m[20261128-4]\033[0m %s\n' "no pacman; niri packages must be installed manually: pacman -S niri xwayland-satellite xdg-desktop-portal-gtk" >&2
    exit 3
}

missing=()
for pkg in niri xwayland-satellite xdg-desktop-portal-gtk; do
    pacman -Qq "$pkg" >/dev/null 2>&1 || missing+=("$pkg")
done

if [[ ${#missing[@]} -eq 0 ]]; then
    printf '\033[0;32m[20261128-4]\033[0m %s\n' "niri, xwayland-satellite and the GTK portal are already installed"
    exit 0
fi

printf '\033[0;34m[20261128-4]\033[0m %s\n' "installing niri runtime packages: ${missing[*]}"
if pacman -S --needed --noconfirm "${missing[@]}"; then
    printf '\033[0;32m[20261128-4]\033[0m %s\n' "niri runtime packages installed"
    exit 0
fi

printf '\033[0;33m[20261128-4]\033[0m %s\n' \
    "could not install ${missing[*]} (offline or no repo); retrying on the next update" >&2
exit 3

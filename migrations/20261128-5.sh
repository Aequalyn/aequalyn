#!/usr/bin/env bash
# 20261128-5.sh -- idle and night light on niri.
#
# The niri session drives idle (lock, display off, suspend) with swayidle and
# Night Light with wlsunset; neither was installed, so on niri the screen
# never turned off and Night Light did nothing. Installs both where niri is
# installed; idempotent, and leaves Hyprland-only systems alone.
#
# Exit 3 means "not ready" (offline / no repo): aequalyn-update will retry on
# the next run instead of failing the whole update.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
command -v pacman >/dev/null 2>&1 || {
    printf '\033[0;33m[20261128-5]\033[0m %s\n' "no pacman; install swayidle and wlsunset manually for niri" >&2
    exit 3
}
pacman -Qq niri >/dev/null 2>&1 || {
    printf '\033[0;32m[20261128-5]\033[0m %s\n' "niri is not installed; nothing to do"
    exit 0
}

missing=()
for pkg in swayidle wlsunset; do
    pacman -Qq "$pkg" >/dev/null 2>&1 || missing+=("$pkg")
done
if [[ ${#missing[@]} -eq 0 ]]; then
    printf '\033[0;32m[20261128-5]\033[0m %s\n' "swayidle and wlsunset are already installed"
    exit 0
fi

printf '\033[0;34m[20261128-5]\033[0m %s\n' "installing niri idle and night light packages: ${missing[*]}"
if pacman -S --needed --noconfirm "${missing[@]}"; then
    printf '\033[0;32m[20261128-5]\033[0m %s\n' "niri idle and night light packages installed"
    exit 0
fi
printf '\033[0;33m[20261128-5]\033[0m %s\n' \
    "could not install ${missing[*]} (offline or no repo); retrying on the next update" >&2
exit 3

#!/usr/bin/env bash
# 20261128-3.sh -- migration for existing installs: both runner session entries.
#
# Installs the Hyprland and niri SDDM session entries side by side. Autologin is
# left alone: existing machines keep Session=aequalyn (Hyprland) and only gain
# the choice of Aequalyn (niri) in the greeter's session combo. The shared
# user.json view is generated on first session start by aequalyn-theme-resolve.
#
# Usage:  sudo bash 20261128-3.sh

set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
target=/usr/share/wayland-sessions
mkdir -p "$target"

for pair in \
    "$root/variants/hyprland/assets/wayland-sessions/aequalyn.desktop:aequalyn.desktop" \
    "$root/variants/niri/assets/wayland-sessions/aequalyn-niri.desktop:aequalyn-niri.desktop"; do
    src=${pair%%:*}
    name=${pair##*:}
    if [[ -f $src ]]; then
        install -Dm644 "$src" "$target/$name"
    else
        printf '\033[0;33m[%s]\033[0m %s\n' "20261128-3" "$name not shipped; skipped" >&2
    fi
done

printf '\033[0;32m[%s]\033[0m %s\n' "20261128-3" "both Aequalyn session entries installed"

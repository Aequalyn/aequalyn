#!/usr/bin/env bash
# 20261130-3.sh -- labwc session entry for existing installs.
#
# Makes the greeter offer "Aequalyn (labwc)" on machines that were installed
# before the labwc variant shipped, and puts the desktop file where SDDM reads
# it (and in /etc/wayland-sessions for setups that look there). The labwc
# shell itself lands in the user's home through install.sh on the next update.
#
# Usage:  sudo bash 20261130-3.sh

set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
src="$root/variants/labwc/assets/wayland-sessions/aequalyn-labwc.desktop"

if [[ ! -f "$src" ]]; then
    printf '\033[0;33m[%s]\033[0m %s\n' "20261130-3" "aequalyn-labwc.desktop not shipped; skipped" >&2
    exit 0
fi

for target in /usr/share/wayland-sessions /etc/wayland-sessions; do
    mkdir -p "$target"
    install -Dm644 "$src" "$target/aequalyn-labwc.desktop"
done

printf '\033[0;32m[%s]\033[0m %s\n' "20261130-3" "Aequalyn (labwc) session entry installed"
exit 0
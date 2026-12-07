#!/usr/bin/env bash
# 20261207-2.sh -- migration for existing installs: only Aequalyn's sessions in the greeter.
#
# SDDM lists every session file in /usr/local/share/wayland-sessions and
# /usr/share/wayland-sessions, so the login screen offered Hyprland, Niri and labwc beside
# Aequalyn, Aequalyn (niri), Aequalyn (labwc) and Aequalyn Gaming. SDDM reads the first
# directory first, so a Hidden=true copy of each bare compositor entry shadows it. The
# compositor packages' own files are left untouched, and the compositors stay usable from
# a TTY.
#
# Usage:  sudo bash 20261207-2.sh        (run by aequalyn-update, or by hand)
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
info() { printf '\033[0;34m[20261207-2]\033[0m %s\n' "$*"; }

for entry in "$root"/assets/wayland-sessions/hidden/*.desktop; do
    [[ -f $entry ]] || continue
    install -Dm644 "$entry" "/usr/local/share/wayland-sessions/$(basename "$entry")"
    info "the greeter no longer lists $(basename "$entry" .desktop)"
done
printf '\033[0;32m[20261207-2]\033[0m %s\n' "migration 20261207-2 complete"

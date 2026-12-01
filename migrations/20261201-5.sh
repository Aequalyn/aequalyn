#!/usr/bin/env bash
# 20261201-5.sh -- migration for existing installs: wtype, for the on-screen keyboard.
#
# The gaming session's on-screen keyboard (aequalyn-pad) types text with wtype, which sends
# each character as itself, whatever the keyboard layout. New installs have it; this brings
# it to existing ones. Without a network now, the next update tries again.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

command -v pacman >/dev/null 2>&1 || exit 0
if ! pacman -Qq wtype >/dev/null 2>&1; then
    if pacman -S --needed --noconfirm wtype; then
        printf '\033[0;34m[20261201-5]\033[0m %s\n' "installed wtype"
    else
        printf '\033[1;33m[20261201-5]\033[0m %s\n' "could not install wtype now; the next update tries again"
        exit 3
    fi
fi
printf '\033[0;32m[20261201-5]\033[0m %s\n' "migration 20261201-5 complete"

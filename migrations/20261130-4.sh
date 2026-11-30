#!/usr/bin/env bash
# 20261130-4.sh -- install wtype for existing labwc installs.
#
# wtype is used by clipscape (paste into the focused window) and by
# aequalyn-universal (held-modifier shortcuts). It was missing from the labwc
# package set, so those features silently did nothing. Workspace switching no
# longer needs it (the shell now uses ext-workspace-v1), so a failure here is a
# warning rather than a hard stop.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

if ! command -v pacman >/dev/null 2>&1; then
    printf '\033[0;33m[20261130-4]\033[0m %s\n' "no pacman; install wtype manually" >&2
    exit 0
fi

if pacman -Qq wtype >/dev/null 2>&1; then
    printf '\033[0;32m[20261130-4]\033[0m %s\n' "wtype already installed"
    exit 0
fi

printf '\033[0;34m[20261130-4]\033[0m %s\n' "installing wtype"
if pacman -S --needed --noconfirm wtype; then
    printf '\033[0;32m[20261130-4]\033[0m %s\n' "wtype installed"
else
    printf '\033[0;33m[20261130-4]\033[0m %s\n' \
        "could not install wtype (offline or no repo); clipboard/universal shortcuts stay disabled" >&2
fi

exit 0

#!/usr/bin/env bash
# 20261203-1.sh -- migration for existing installs: Screens (Super + O) on labwc.
#
# On labwc the monitor manager reads, sets and keeps the screens through wlr-randr. The
# labwc variant always listed it, but installs whose package lists predate that do not
# have it: there Super + O showed no resolutions and could change nothing. This installs
# wlr-randr where labwc is installed, and changes nothing else.
#
# Usage:  sudo bash 20261203-1.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

info() { printf '\033[0;34m[20261203-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261203-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261203-1]\033[0m %s\n' "$*" >&2; }

if ! command -v pacman >/dev/null 2>&1; then
    warn "no pacman here: cannot install wlr-randr"
    exit 0
fi
if ! pacman -Q labwc >/dev/null 2>&1; then
    ok "no labwc here: nothing to do"
    exit 0
fi
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

info "checking wlr-randr (labwc's Screens set the outputs through it)"
if pacman -Q wlr-randr >/dev/null 2>&1; then
    ok "wlr-randr is installed"
elif pacman -S --needed --noconfirm wlr-randr; then
    ok "wlr-randr installed"
else
    warn "wlr-randr could not be installed (offline?); trying again on the next update"
    exit 3
fi

ok "migration 20261203-1 complete"

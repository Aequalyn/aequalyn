#!/usr/bin/env bash
# 20270101-1.sh -- migration for existing installs: phones and cameras over USB.
#
# A phone or a camera is read through gvfs-mtp and gvfs-gphoto2, which were never in the
# package lists, so neither showed up when it was plugged in. This installs them where they
# are missing, and changes nothing else. New installs get them from desktop.packages.
#
# Usage:  sudo bash 20270101-1.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

info() { printf '\033[0;34m[20270101-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20270101-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20270101-1]\033[0m %s\n' "$*" >&2; }

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

if ! command -v pacman >/dev/null 2>&1; then
    warn "no pacman here: install gvfs-mtp and gvfs-gphoto2 by hand for phones and cameras"
    exit 0
fi

missing=()
for p in gvfs-mtp gvfs-gphoto2; do pacman -Q "$p" >/dev/null 2>&1 || missing+=("$p"); done
if (( ${#missing[@]} == 0 )); then
    ok "phones and cameras are supported already"
elif info "installing ${missing[*]}" && pacman -S --needed --noconfirm "${missing[@]}"; then
    ok "${missing[*]} installed"
else
    warn "${missing[*]} could not be installed (offline?); trying again on the next update"
    exit 3
fi

ok "migration 20270101-1 complete"

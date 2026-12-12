#!/usr/bin/env bash
# 20261212-2.sh -- migration for existing installs: ntfs-3g.
#
# Windows NTFS partitions (a dual boot's data partition above all) mount
# through ntfs-3g, but it was never in the package lists, so the file
# manager and udisks2 had no driver for them. This installs it where it is
# missing, and changes nothing else. New installs get it from base.packages
# in aequalyn-pkgs, which the ISO bakes into its offline repo.
#
# Usage:  sudo bash 20261212-2.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

info() { printf '\033[0;34m[20261212-2]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261212-2]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261212-2]\033[0m %s\n' "$*" >&2; }

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

if ! command -v pacman >/dev/null 2>&1; then
    warn "no pacman here: cannot install ntfs-3g (install it manually: pacman -S ntfs-3g)"
    exit 0
fi

info "checking ntfs-3g (Windows NTFS partitions mount through it)"
if pacman -Q ntfs-3g >/dev/null 2>&1; then
    ok "ntfs-3g is installed"
elif pacman -S --needed --noconfirm ntfs-3g; then
    ok "ntfs-3g installed"
else
    warn "ntfs-3g could not be installed (offline?); trying again on the next update"
    exit 3
fi

ok "migration 20261212-2 complete"

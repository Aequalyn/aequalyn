#!/usr/bin/env bash
# 20270101-2.sh -- migration for existing installs: updates that take themselves back.
#
# aequalyn-safe keeps the last Aequalyn that worked and puts it back when an update doesn't. Its
# service does that before the login screen, for an update the desktop never came up on. Every
# update puts the service in place again (aequalyn-safe save); this does it the first time.

set -euo pipefail

root=${AEQUALYN_ROOT:-/usr/share/aequalyn}
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
[[ -f "$root/bin/aequalyn-safe" ]] || exit 3
python3 "$root/bin/aequalyn-safe" setup
printf '\033[0;32m[20270101-2]\033[0m %s\n' "migration 20270101-2 complete"

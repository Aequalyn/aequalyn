#!/usr/bin/env bash
# 20261226-1.sh -- migration for existing installs: no password for the login screen's colours.
#
# The login screens take the theme's colours by themselves; the rules that let a theme change
# run without the password did not name that step yet. Rules that were taken away stay away.

set -euo pipefail

root=${AEQUALYN_ROOT:-/usr/share/aequalyn}
[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
[[ -f "$root/bin/aequalyn-gate-rules" ]] || exit 3
if [[ -f "${AEQUALYN_GATE_RULES:-/etc/sudoers.d/aequalyn-gate}" ]]; then
    bash "$root/bin/aequalyn-gate-rules"
fi
printf '\033[0;32m[20261226-1]\033[0m %s\n' "migration 20261226-1 complete"

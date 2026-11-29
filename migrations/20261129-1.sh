#!/usr/bin/env bash
# 20261129-1.sh -- migration for existing installs: kill user processes on logout.
#
# Without KillUserProcesses=yes, systemd leaves GUI apps (and even whole
# compositor sessions) running after a logout or a switch between niri and
# Hyprland, so they linger in the background holding the old compositor's
# sockets and resources. Enabling it makes logind terminate them when the user
# has no session left, which is what a desktop switch needs.
#
# Usage:  sudo bash 20261129-1.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

conf=/etc/systemd/logind.conf
touch "$conf"

if grep -qE '^[#[:space:]]*KillUserProcesses=' "$conf"; then
    sed -i -E 's/^[#[:space:]]*KillUserProcesses=.*/KillUserProcesses=yes/' "$conf"
else
    printf '\nKillUserProcesses=yes\n' >> "$conf"
fi

# Apply without a reboot when logind can be reloaded; otherwise it takes effect
# at the next boot.
if command -v systemctl >/dev/null 2>&1; then
    systemctl reload systemd-logind 2>/dev/null || systemctl restart systemd-logind 2>/dev/null || true
fi

printf '\033[0;32m[20261129-1]\033[0m %s\n' "KillUserProcesses=yes set in $conf"

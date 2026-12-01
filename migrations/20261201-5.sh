#!/usr/bin/env bash
# 20261201-5.sh -- migration for existing installs: wtype, for the on-screen keyboard.
#
# The gaming session's on-screen keyboard (aequalyn-pad) types text with wtype, which sends
# each character as itself, whatever the keyboard layout. New installs have it; this brings
# it to existing ones. Without a network now, it is added at the next start with internet.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
command -v pacman >/dev/null 2>&1 || exit 0

# what cannot be added now is added at the next start with internet: the service the installer
# sets up when it leaves apps for later, made here on installs that never needed it
retry_later() {
    local unit=/etc/systemd/system/aequalyn-packages.service
    [[ -f $unit ]] || cat > "$unit" <<'UNIT'
[Unit]
Description=Aequalyn: packages waiting to be added
After=network-online.target graphical.target
Wants=network-online.target
ConditionPathExists=/etc/aequalyn/packages.pending
[Service]
Type=oneshot
Nice=15
IOSchedulingClass=idle
ExecStart=/usr/bin/bash /usr/share/aequalyn/bin/aequalyn-add-packages
Restart=on-failure
RestartSec=180
[Install]
WantedBy=graphical.target
UNIT
    systemctl daemon-reload 2>/dev/null || true
    systemctl enable aequalyn-packages.service >/dev/null 2>&1 || true
}

if ! pacman -Qq wtype >/dev/null 2>&1; then
    # through aequalyn-add-packages, like every package Aequalyn adds (see 20261201-4.sh)
    mkdir -p /etc/aequalyn
    printf 'wtype\n' >> /etc/aequalyn/packages.pending
    retry_later
    if bash "$root/bin/aequalyn-add-packages"; then
        printf '\033[0;34m[20261201-5]\033[0m %s\n' "installed wtype"
    else
        printf '\033[1;33m[20261201-5]\033[0m %s\n' "could not install wtype now; it is added at the next start with internet, or the next update"
        exit 3
    fi
fi
printf '\033[0;32m[20261201-5]\033[0m %s\n' "migration 20261201-5 complete"

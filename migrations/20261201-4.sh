#!/usr/bin/env bash
# 20261201-4.sh -- migration for existing installs: the gaming session.
#
# "Aequalyn Gaming" is a session of its own in the greeter: a console for the controller
# where every game runs in gamescope, two at once. New installs get its entry, the udev
# rule that lets aequalyn-pad type the controller's buttons as keys, and its two packages
# (gamescope, python-evdev); this brings the same to existing installs. A package that
# cannot be installed now (no network) is added at the next start with internet.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

info() { printf '\033[0;34m[20261201-4]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261201-4]\033[0m %s\n' "$*"; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)

entry=$root/assets/wayland-sessions/aequalyn-gaming.desktop
if [[ -f $entry ]]; then
    install -Dm644 "$entry" /usr/share/wayland-sessions/aequalyn-gaming.desktop
    info "the greeter offers Aequalyn Gaming"
fi

rule=$root/assets/udev/71-aequalyn-pad.rules
if [[ -f $rule ]]; then
    install -Dm644 "$rule" /etc/udev/rules.d/71-aequalyn-pad.rules
    udevadm control --reload 2>/dev/null || true
    udevadm trigger --subsystem-match=misc --sysname-match=uinput 2>/dev/null || true
    info "the controller can drive the console"
fi

# The packages go through aequalyn-add-packages: it fetches the package databases, brings the
# system up to date with them (an Arch system is never upgraded halfway), waits for another
# pacman, and what it cannot add now is added at the next start with internet
# (aequalyn-packages.service). The next update tries again as well.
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

if command -v pacman >/dev/null 2>&1; then
    missing=()
    for p in gamescope python-evdev; do pacman -Qq "$p" >/dev/null 2>&1 || missing+=("$p"); done
    if ((${#missing[@]})); then
        mkdir -p /etc/aequalyn
        printf '%s\n' "${missing[@]}" >> /etc/aequalyn/packages.pending
        retry_later
        if bash "$root/bin/aequalyn-add-packages"; then
            info "installed ${missing[*]}"
        else
            warn "could not install ${missing[*]} now; they are added at the next start with internet, or the next update"
            exit 3
        fi
    fi
fi
printf '\033[0;32m[20261201-4]\033[0m %s\n' "migration 20261201-4 complete"

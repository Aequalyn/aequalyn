#!/usr/bin/env bash
# 20261201-4.sh -- migration for existing installs: the gaming session.
#
# "Aequalyn Gaming" is a session of its own in the greeter: a console for the controller
# where every game runs in gamescope, two at once. New installs get its entry, the udev
# rule that lets aequalyn-pad type the controller's buttons as keys, and its two packages
# (gamescope, python-evdev); this brings the same to existing installs. A package that
# cannot be installed now (no network) is left for the next update.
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

if command -v pacman >/dev/null 2>&1; then
    missing=()
    for p in gamescope python-evdev; do pacman -Qq "$p" >/dev/null 2>&1 || missing+=("$p"); done
    if ((${#missing[@]})); then
        if pacman -S --needed --noconfirm "${missing[@]}"; then
            info "installed ${missing[*]}"
        else
            warn "could not install ${missing[*]} now; the next update tries again"
            exit 3
        fi
    fi
fi
printf '\033[0;32m[20261201-4]\033[0m %s\n' "migration 20261201-4 complete"

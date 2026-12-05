#!/usr/bin/env bash
# 20261205-1.sh -- migration for existing installs: VirtualBox guest support.
#
# Inside Oracle VirtualBox there is no GPU, so Hyprland renders with software GL
# only when it is told to, and the guest utilities provide clipboard, shared
# folders and display resizing. This installs virtualbox-guest-utils, enables
# vboxservice.service and adds
#
#     hl.env("LIBGL_ALWAYS_SOFTWARE", "1")
#
# to every user's ~/.config/hypr/hyprland.lua. On real hardware it does nothing.
#
# Usage:  sudo bash 20261205-1.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_HOMES=/tmp/homes/u bash 20261205-1.sh  (tests)

set -euo pipefail

info() { printf '\033[0;34m[20261205-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261205-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261205-1]\033[0m %s\n' "$*" >&2; }

# systemd-detect-virt says "oracle" in VirtualBox; the DMI strings are the
# fallback where it is missing or blind.
in_virtualbox() {
    if command -v systemd-detect-virt >/dev/null 2>&1; then
        [[ "$(systemd-detect-virt --vm 2>/dev/null)" == oracle ]] && return 0
    fi
    grep -qi virtualbox /sys/class/dmi/id/product_name /sys/class/dmi/id/sys_vendor 2>/dev/null
}

if ! in_virtualbox; then
    ok "not a VirtualBox guest: nothing to do"
    exit 0
fi

LINE='hl.env("LIBGL_ALWAYS_SOFTWARE", "1")'

if [[ -z "${AEQUALYN_MIGRATION_HOMES:-}" ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
    homes=(/home/*)
else
    read -r -a homes <<< "$AEQUALYN_MIGRATION_HOMES"
fi

# The guest utilities and their service need root; the config edit does not.
if [[ $EUID -eq 0 ]]; then
    if ! command -v pacman >/dev/null 2>&1; then
        warn "no pacman here: cannot install virtualbox-guest-utils"
        exit 3
    fi
    if ! pacman -Q virtualbox-guest-utils >/dev/null 2>&1; then
        # the live ISO carries the no-X variant; on the desktop the full one replaces it
        if pacman -Q virtualbox-guest-utils-nox >/dev/null 2>&1; then
            info "replacing virtualbox-guest-utils-nox with virtualbox-guest-utils"
            pacman -R --noconfirm virtualbox-guest-utils-nox || exit 3
        fi
        info "installing virtualbox-guest-utils"
        # 3: not ready (offline?); the next update tries again
        pacman -S --needed --noconfirm virtualbox-guest-utils || exit 3
    fi
    if systemctl is-enabled --quiet vboxservice.service 2>/dev/null \
        && systemctl is-active --quiet vboxservice.service 2>/dev/null; then
        ok "vboxservice.service is enabled and running"
    else
        info "enabling vboxservice.service"
        systemctl enable --now vboxservice.service || exit 3
    fi
fi

for home in "${homes[@]}"; do
    f=$home/.config/hypr/hyprland.lua
    [[ -f $f && ! -L $f ]] || continue
    if grep -qF "$LINE" "$f"; then
        ok "$f: software GL already set"
        continue
    fi
    printf '\n-- VirtualBox guest: no GPU, render with software GL\n%s\n' "$LINE" >> "$f"
    info "$f: software GL enabled"
done

ok "migration 20261205-1 complete"

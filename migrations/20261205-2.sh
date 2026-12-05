#!/usr/bin/env bash
# 20261205-2.sh -- migration for existing installs: VMware guest support.
#
# Under VMware the guest utilities provide clipboard, shared folders, display
# resizing and the vmblock fuse mount. This installs open-vm-tools (with the
# gtkmm3 and libxtst plugins for drag and drop / resolution) and enables
# vmtoolsd.service and vmware-vmblock-fuse.service. On other machines it does
# nothing.
#
# Usage:  sudo bash 20261205-2.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

info() { printf '\033[0;34m[20261205-2]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261205-2]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261205-2]\033[0m %s\n' "$*" >&2; }

# systemd-detect-virt says "vmware" under Workstation, Player and ESXi; the DMI
# strings are the fallback where it is missing or blind.
in_vmware() {
    if command -v systemd-detect-virt >/dev/null 2>&1; then
        [[ "$(systemd-detect-virt --vm 2>/dev/null)" == vmware ]] && return 0
    fi
    grep -qi vmware /sys/class/dmi/id/product_name /sys/class/dmi/id/sys_vendor 2>/dev/null
}

if ! in_vmware; then
    ok "not a VMware guest: nothing to do"
    exit 0
fi

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
if ! command -v pacman >/dev/null 2>&1; then
    warn "no pacman here: cannot install open-vm-tools"
    exit 3
fi

info "installing open-vm-tools (with gtkmm3 and libxtst)"
# 3: not ready (offline?); the next update tries again
pacman -S --needed --noconfirm open-vm-tools gtkmm3 libxtst || exit 3

info "enabling vmtoolsd.service and vmware-vmblock-fuse.service"
systemctl enable --now vmtoolsd.service vmware-vmblock-fuse.service || exit 3

ok "migration 20261205-2 complete"

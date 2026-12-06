#!/usr/bin/env bash
# 20261206-2.sh -- migration for existing installs: the Horizon boot splash.
#
# The boot splash is now Horizon: the aequalyn name over a black screen, the horizon's waves
# along the foot lit up from the left as the boot goes on, and the disk password asked in the
# login screens' own field. Its script and its pictures replace the old ones in
# /usr/share/plymouth/themes/aequalyn (the old pictures are taken away), keeping this machine's
# own BOOT_SECONDS (set by aequalyn-plymouth-calibrate) and START_BAR_ON_SPLASH, and the
# initramfs, which carries the splash, is made again. A machine without the Aequalyn splash is
# left alone.
#
# It defers (exit 3, tried again on the next update) while the new splash is not in the tree
# yet, or when the initramfs could not be made again.
#
# Usage:  sudo bash 20261206-2.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_PLYMOUTH_THEME=/tmp/t AEQUALYN_NO_INITRAMFS=1 bash 20261206-2.sh   (tests)

set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

AQ_ROOT=${AEQUALYN_ROOT:-$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)}
src=$AQ_ROOT/plymouth/aequalyn
dst=${AEQUALYN_PLYMOUTH_THEME:-/usr/share/plymouth/themes/aequalyn}
pending=${AEQUALYN_PENDING:-/var/lib/aequalyn/plymouth-initramfs-pending}

info() { printf '\033[0;34m[20261206-2]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261206-2]\033[0m %s\n' "$*"; }

if [[ ! -f $dst/aequalyn.script ]]; then
    ok "this system does not use the Aequalyn boot splash; nothing to do"
    exit 0
fi
if [[ ! -f $src/aequalyn.script ]] || ! grep -q 'Horizon' "$src/aequalyn.script"; then
    info "the Horizon splash is not in the tree yet; trying again on the next update"
    exit 3
fi

boot_line=$(grep -m1 '^BOOT_SECONDS = ' "$dst/aequalyn.script" || true)
bar_line=$(grep -m1 '^START_BAR_ON_SPLASH = ' "$dst/aequalyn.script" || true)

# the new theme, beside the old one, then put in its place: never half of each
new=$dst.new
rm -rf "$new"
mkdir -p "$new"
cp -a "$src/." "$new/"
[[ -n $boot_line ]] && sed -i "s|^BOOT_SECONDS = .*|$boot_line|" "$new/aequalyn.script"
[[ -n $bar_line ]] && sed -i "s|^START_BAR_ON_SPLASH = .*|$bar_line|" "$new/aequalyn.script"
chmod -R a+rX "$new"

if diff -rq "$new" "$dst" >/dev/null 2>&1 && [[ ! -f $pending ]]; then
    rm -rf "$new"
    ok "the boot splash is already Horizon"
    exit 0
fi
if ! diff -rq "$new" "$dst" >/dev/null 2>&1; then
    info "installing the Horizon boot splash (keeping ${boot_line:-the default BOOT_SECONDS})"
    rm -rf "$dst.old"
    mv "$dst" "$dst.old"
    mv "$new" "$dst"
    rm -rf "$dst.old"
else
    rm -rf "$new"
fi
mkdir -p "$(dirname "$pending")"
touch "$pending"

if [[ -n ${AEQUALYN_NO_INITRAMFS:-} ]]; then
    ok "the splash is in place (the initramfs is left to the caller)"
    exit 0
fi
info "making the initramfs again, which carries the boot splash"
if ! mkinitcpio -P >/dev/null 2>&1; then
    info "mkinitcpio failed; the shutdown splash is already Horizon, the boot one follows on the next update"
    exit 3
fi
rm -f "$pending"
ok "the boot splash is Horizon: the name, the horizon lit by the boot, the disk password in the login screens' field"

#!/usr/bin/env bash
# 20261212-1.sh -- migration for existing installs: dual boot on the newest Limine.
#
# An install from the old ISO wrote the Windows entry as
#
#     /Windows Boot Manager
#         protocol: chainload
#         path: boot():/EFI/Microsoft/Boot/bootmgfw.efi
#
# pointing at a copy of Microsoft's boot manager on Aequalyn's own ESP. The
# newest Limine (12.x) has no chainload protocol any more: the entry must be
#
#     /Windows Boot Manager
#         protocol: efi
#         path: uuid(<PARTUUID of the Windows ESP>):/EFI/Microsoft/Boot/bootmgfw.efi
#
# The PARTUUID differs on every machine, so it is read here from the disk
# (the vfat partition that really holds bootmgfw.efi -- never this ESP's
# copied Microsoft tree when the real one is found, which is skipped by its
# AEQUALYN label, as in the installer).
#
# The old ISO also never updates the Limine on the ESP: the package in the
# offline repository is copied at install time and stays. So this updates the
# Limine stack to the latest with `yay -S` (limine, limine-mkinitcpio-hook,
# limine-snapper-sync -- the entry tool is provided by the mkinitcpio hook),
# run as the desktop user, as yay refuses root; this migration itself runs as
# root under aequalyn-update. It then puts the newest BOOTX64.EFI on the ESP
# (EFI/limine and the fallback EFI/BOOT), and sends the current Plymouth
# splash (whole theme, this machine's BOOT_SECONDS kept, the initramfs made
# again) and the current SDDM login screens (the desktop theme's colours kept
# beside each), so an old-ISO install ends up current in one update.
#
# The Windows entry is written first (protocol efi boots on the old Limine
# too, so the machine is never left with a new binary and a chainload menu),
# and again at the end, in case the package or initramfs hooks regenerated
# limine.conf in between. A system with no Windows at all is left alone,
# apart from its themes and Limine. Where no Windows ESP can be found but the
# entry says chainload, only the protocol is changed to efi.
#
# It defers (exit 3, tried again on the next update) when yay or the
# initramfs could not finish; everything it applies is idempotent, so the
# retry changes nothing twice.
#
# Usage:  sudo bash 20261212-1.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_SKIP_ROOT_CHECK=1 AEQUALYN_LIMINE_CONF=/tmp/esp/limine.conf \
#           AEQUALYN_NO_INITRAMFS=1 AEQUALYN_SKIP_YAY=1 bash 20261212-1.sh   (tests)

set -uo pipefail

[[ $EUID -eq 0 || -n ${AEQUALYN_SKIP_ROOT_CHECK:-} ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
info() { printf '\033[0;34m[20261212-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261212-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261212-1]\033[0m %s\n' "$*"; }
defer=0

conf=${AEQUALYN_LIMINE_CONF:-/boot/limine.conf}
boot_dir=${AEQUALYN_BOOT_DIR:-$(dirname "$conf")}

# The PARTUUID of the partition that really holds bootmgfw.efi, by the same
# search the installer uses: every vfat partition except this ESP (recognised
# by its AEQUALYN label, whose Microsoft tree is only a copy), then this ESP
# itself for a shared-ESP dual boot. AEQUALYN_WIN_PARTUUID, when set (tests),
# is the answer instead and the disks are not searched.
detect_win_partuuid() {
    if [[ -n ${AEQUALYN_WIN_PARTUUID:-} ]]; then
        printf '%s' "$AEQUALYN_WIN_PARTUUID"
        return 0
    fi
    local boot_dev p mp uuid=""
    boot_dev=$(findmnt -n -o SOURCE "$boot_dir" 2>/dev/null || true)
    # AEQUALYN_WIN_PARTUUID set but empty (tests): no other ESP, by the caller's word.
    if [[ ! -v AEQUALYN_WIN_PARTUUID ]]; then
        for p in $(blkid -t TYPE=vfat -o device 2>/dev/null || true); do
            [[ "$p" == "$boot_dev" ]] && continue
            [[ $(blkid -s LABEL -o value "$p" 2>/dev/null || true) == AEQUALYN* ]] && continue
            mp=$(mktemp -d 2>/dev/null) || continue
            if mount -o ro "$p" "$mp" 2>/dev/null; then
                [[ -f "$mp/EFI/Microsoft/Boot/bootmgfw.efi" ]] \
                    && uuid=$(blkid -s PARTUUID -o value "$p" 2>/dev/null || true)
                umount "$mp" >/dev/null 2>&1 || true
            fi
            rmdir "$mp" 2>/dev/null || true
            [[ -n $uuid ]] && break
        done
    fi
    if [[ -z $uuid && -f "$boot_dir/EFI/Microsoft/Boot/bootmgfw.efi" ]]; then
        uuid=${AEQUALYN_BOOT_PARTUUID:-$(blkid -s PARTUUID -o value "$boot_dev" 2>/dev/null || true)}
    fi
    printf '%s' "$uuid"
}

# The Windows Boot Manager entry, on protocol efi and this machine's own
# Windows ESP. The rest of limine.conf is kept as it is, a backup of the menu
# as it was is left beside it, and a menu already like this is untouched.
fix_windows_entry() {
    [[ -f $conf ]] || { info "no Limine menu at $conf yet; nothing to fix for Windows"; return 0; }
    local uuid tmp
    uuid=$(detect_win_partuuid)
    tmp=$(mktemp "$(dirname "$conf")/.limine.conf.XXXXXX" 2>/dev/null) || {
        warn "could not write beside $conf; the Windows entry is retried on the next update"
        defer=1
        return 0
    }
    if [[ -n $uuid ]]; then
        # the old block out, blank lines held back so the separator before it
        # is not printed twice (which would grow the menu by a line per run)
        awk '/^\/Windows Boot Manager[[:space:]]*$/ { skip = 1; pending = 0; next }
             skip && /^[^[:space:]]/ && NF { skip = 0 }
             skip { next }
             /^[[:space:]]*$/ { pending++; next }
             { while (pending) { print ""; pending-- } print }
             END { while (pending) { print ""; pending-- } }' "$conf" > "$tmp"
        printf '\n/Windows Boot Manager\n    protocol: efi\n    path: uuid(%s):/EFI/Microsoft/Boot/bootmgfw.efi\n' "$uuid" >> "$tmp"
    elif grep -A3 '^/Windows Boot Manager' "$conf" 2>/dev/null | grep -q 'protocol:[[:space:]]*chainload'; then
        sed 's|^\([[:space:]]*protocol:\)[[:space:]]*chainload|\1 efi|' "$conf" > "$tmp"
    else
        rm -f "$tmp"
        info "no Windows boot manager found on this machine; its menu is left alone"
        return 0
    fi
    if diff -q "$tmp" "$conf" >/dev/null 2>&1; then
        rm -f "$tmp"
        ok "Windows Boot Manager already uses protocol: efi"
        return 0
    fi
    cp -a "$conf" "$conf.bak-aequalyn-$(date +%Y%m%d-%H%M%S)"
    chmod --reference="$conf" "$tmp" 2>/dev/null || chmod 644 "$tmp"
    mv -f "$tmp" "$conf"
    if [[ -n $uuid ]]; then
        ok "Windows Boot Manager: protocol: efi, path: uuid($uuid):/EFI/Microsoft/Boot/bootmgfw.efi"
    else
        ok "Windows Boot Manager: protocol chainload -> efi (no Windows ESP was found to point at)"
    fi
}

# The current boot splash, whole, keeping this machine's own timing
# (BOOT_SECONDS, START_BAR_ON_SPLASH), and the initramfs made again (leading
# to a Limine menu regeneration, which the last fix_windows_entry covers).
install_plymouth() {
    local src=$root/plymouth/aequalyn
    local dst=${AEQUALYN_PLYMOUTH_THEME:-/usr/share/plymouth/themes/aequalyn}
    local pending=${AEQUALYN_PENDING:-/var/lib/aequalyn/plymouth-initramfs-pending}
    [[ -f $dst/aequalyn.script ]] || { info "this system does not use the Aequalyn boot splash; leaving it alone"; return 0; }
    [[ -f $src/aequalyn.script ]] || { warn "the new splash is not in the tree yet; it is retried on the next update"; defer=1; return 0; }
    local boot_line bar_line new
    boot_line=$(grep -m1 '^BOOT_SECONDS = ' "$dst/aequalyn.script" || true)
    bar_line=$(grep -m1 '^START_BAR_ON_SPLASH = ' "$dst/aequalyn.script" || true)
    new=$dst.new
    rm -rf "$new"
    mkdir -p "$new"
    cp -a "$src/." "$new/"
    [[ -n $boot_line ]] && sed -i "s|^BOOT_SECONDS = .*|$boot_line|" "$new/aequalyn.script"
    [[ -n $bar_line ]] && sed -i "s|^START_BAR_ON_SPLASH = .*|$bar_line|" "$new/aequalyn.script"
    chmod -R a+rX "$new"
    if diff -rq "$new" "$dst" >/dev/null 2>&1 && [[ ! -f $pending ]]; then
        rm -rf "$new"
        ok "the boot splash is already up to date"
        return 0
    fi
    if ! diff -rq "$new" "$dst" >/dev/null 2>&1; then
        info "installing the current boot splash (keeping ${boot_line:-the default BOOT_SECONDS})"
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
        ok "the boot splash is in place (the initramfs is left to the caller)"
        return 0
    fi
    info "making the initramfs again, which carries the boot splash"
    if mkinitcpio -P >/dev/null 2>&1; then
        rm -f "$pending"
        ok "the boot splash is up to date"
    else
        warn "mkinitcpio failed; the initramfs is made again on the next update"
        defer=1
    fi
}

# The current login screens, the same way aequalyn-update applies them: the
# desktop theme's colours (theme.conf.user beside a screen) stay with it, and
# the login screen that is set stays set.
install_sddm() {
    local themes=${AEQUALYN_SDDM_THEMES:-/usr/share/sddm/themes}
    local fonts=${AEQUALYN_FONTS_DIR:-/usr/share/fonts/aequalyn}
    [[ -d "$root/assets/sddm" ]] || return 0
    mkdir -p "$themes" "$fonts"
    local n=0 t name
    for t in "$root/assets/sddm"/*/; do
        [[ -f "$t/Main.qml" ]] || continue
        name=$(basename "$t")
        rm -rf "$themes/$name.new"
        cp -r "$t" "$themes/$name.new"
        [[ -f "$themes/$name/theme.conf.user" ]] && cp -p "$themes/$name/theme.conf.user" "$themes/$name.new/"
        rm -rf "${themes:?}/$name"
        mv "$themes/$name.new" "$themes/$name"
        chmod -R a+rX "$themes/$name"
        n=$((n + 1))
    done
    [[ -f "$root/assets/sddm/aequalyn/Aequalyn-Regular.ttf" ]] && cp -f "$root/assets/sddm/aequalyn/Aequalyn-Regular.ttf" "$fonts/"
    command -v fc-cache >/dev/null 2>&1 && fc-cache "$fonts" >/dev/null 2>&1 || true
    ok "$n Aequalyn login screens installed"
}

# Limine to the latest version, with yay: the extra package and its two AUR
# companions (the entry tool comes with limine-mkinitcpio-hook). As the
# desktop user -- yay refuses to run as root, and this migration runs as
# root; the user is the one who invoked the update, else the first account
# with a home of its own.
update_limine() {
    if [[ -n ${AEQUALYN_SKIP_YAY:-} ]]; then
        info "skipping the Limine update (AEQUALYN_SKIP_YAY)"
        return 0
    fi
    local pkgs=${AEQUALYN_LIMINE_PACKAGES:-"limine limine-mkinitcpio-hook limine-snapper-sync"}
    local yay_bin=${AEQUALYN_YAY_BIN:-yay}
    if ! command -v "$yay_bin" >/dev/null 2>&1; then
        warn "yay is not installed, so Limine cannot be brought to the latest here (yay-bin comes with migration 20261201-1); retried on the next update"
        defer=1
        return 0
    fi
    info "updating Limine to the latest: yay -S $pkgs"
    # $pkgs is split on purpose: it is the package list, never user input.
    if [[ $EUID -eq 0 ]]; then
        local user=${AEQUALYN_YAY_USER:-${SUDO_USER:-}}
        if [[ -z $user || $user == root ]]; then
            user=$(getent passwd | awk -F: '$3 >= 1000 && $3 < 65534 { print $1; exit }')
        fi
        if [[ -z $user || $user == root ]]; then
            warn "no desktop user to run yay as; the Limine update is retried on the next update"
            defer=1
            return 0
        fi
        local home
        home=$(getent passwd "$user" | cut -d: -f6)
        if ! runuser -u "$user" -- env HOME="$home" PATH="$home/.local/bin:/usr/local/bin:/usr/bin:/bin" "$yay_bin" -S --needed --noconfirm $pkgs; then
            warn "yay could not update Limine; it is retried on the next update"
            defer=1
            return 0
        fi
    else
        if ! "$yay_bin" -S --needed --noconfirm $pkgs; then
            warn "yay could not update Limine; it is retried on the next update"
            defer=1
            return 0
        fi
    fi
    ok "Limine is up to date"
}

# The newest Limine binary on the ESP, named and fallback -- what the
# firmware boots even without an NVRAM entry. Only on a Limine ESP.
deploy_efi() {
    local src=${AEQUALYN_LIMINE_EFI:-/usr/share/limine/BOOTX64.EFI}
    [[ -f $src ]] || { info "no Limine EFI binary at $src; the ESP copy is left as it is"; return 0; }
    if [[ ! -f $conf && ! -d "$boot_dir/EFI/limine" ]]; then
        info "this ESP is not Limine's; nothing deployed"
        return 0
    fi
    mkdir -p "$boot_dir/EFI/limine" "$boot_dir/EFI/BOOT"
    cp -f "$src" "$boot_dir/EFI/limine/BOOTX64.EFI"
    cp -f "$src" "$boot_dir/EFI/BOOT/BOOTX64.EFI"
    ok "the newest Limine EFI binary is on the ESP (EFI/limine and the fallback EFI/BOOT)"
}

fix_windows_entry
install_plymouth
install_sddm
update_limine
deploy_efi
fix_windows_entry

if [[ $defer -ne 0 ]]; then
    warn "part of this migration is retried on the next update (everything applied so far stays)"
    exit 3
fi
ok "migration 20261212-1 complete: dual boot on the newest Limine, the current splash and login screens"
exit 0

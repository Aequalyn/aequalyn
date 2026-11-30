#!/usr/bin/env bash
# 20261130-2.sh -- labwc desktop: compositor, libinput and input group.
#
# The labwc variant (Aequalyn on labwc) needs the labwc compositor, libinput
# (touchpad gestures) and read access to /dev/input for the Aequalyn gesture
# helper (aequalyn-gestures). labwc is new to the install set, so existing
# installs have neither labwc nor libinput, and the user is not in the input
# group. Installs the packages where missing and adds every desktop user to the
# input group, so 3-finger swipe workspace switching works out of the box.
#
# Exit 3 means "not ready" (offline / no repo): aequalyn-update retries.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
command -v pacman >/dev/null 2>&1 || {
    printf '\033[0;33m[20261130-2]\033[0m %s\n' "no pacman; install labwc and libinput manually" >&2
    exit 3
}

if [[ -z "${AEQUALYN_MIGRATION_HOMES:-}" ]]; then
    homes=(/home/* /root)
else
    homes=("$AEQUALYN_MIGRATION_HOMES"/*)
fi

# --- packages --------------------------------------------------------------
missing=()
for pkg in labwc libinput libinput-tools; do
    pacman -Qq "$pkg" >/dev/null 2>&1 || missing+=("$pkg")
done
if [[ ${#missing[@]} -gt 0 ]]; then
    printf '\033[0;34m[20261130-2]\033[0m %s\n' "installing labwc runtime packages: ${missing[*]}"
    if ! pacman -S --needed --noconfirm "${missing[@]}"; then
        printf '\033[0;33m[20261130-2]\033[0m %s\n' \
            "could not install ${missing[*]} (offline or no repo); retrying on the next update" >&2
        exit 3
    fi
fi

# --- input group -----------------------------------------------------------
# aequalyn-gestures reads /dev/input/event* directly (libinput); without input
# group membership the client cannot open the touchpad and 3-finger swipe is
# silently disabled. Add every desktop user; idempotent.
for home in "${homes[@]}"; do
    [[ -d "$home" ]] || continue
    user=$(stat -c '%U' "$home" 2>/dev/null || true)
    [[ -n "$user" && "$user" != "root" ]] || continue
    if id -nG "$user" 2>/dev/null | tr ' ' '\n' | grep -qx input; then
        continue
    fi
    if usermod -aG input "$user"; then
        printf '\033[0;32m[20261130-2]\033[0m %s\n' "added $user to the input group (re-login to take effect)"
    fi
done

printf '\033[0;32m[20261130-2]\033[0m %s\n' "labwc migration complete"
exit 0

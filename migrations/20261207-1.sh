#!/usr/bin/env bash
# 20261207-1.sh -- migration for existing installs: Super + Alt + H, the welcome guide.
#
# The shipped keybinds.lua binds Super + Alt + H to the getting-started guide (qs ipc call
# welcome toggle), but updates leave a user's hypr folder alone, so a machine installed before
# it never got the key. This adds the line to ~/.config/hypr/keybinds.lua, after the manual's
# key, and changes nothing else. A Super + Alt + H the user already bound to something of their
# own is left as it is.
#
# Usage:  sudo bash 20261207-1.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_HOMES=/tmp/homes bash 20261207-1.sh  (tests)

set -euo pipefail

if [[ -z ${AEQUALYN_MIGRATION_HOMES:-} ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
    homes=(/home/* /root)
else
    read -r -a homes <<< "$AEQUALYN_MIGRATION_HOMES"
fi

# As root, each home is edited by its owner (this script again, for that home alone): a
# symlink planted in a home can then only lead to what its owner may write anyway.
if [[ $EUID -eq 0 && -z ${AEQUALYN_MIGRATION_AS_USER:-} ]]; then
    for home in "${homes[@]}"; do
        [[ -d $home ]] || continue
        owner=$(stat -c %U "$home" 2>/dev/null) || continue
        runuser -u "$owner" -- env AEQUALYN_MIGRATION_AS_USER=1 AEQUALYN_MIGRATION_HOMES="$home" bash "$(readlink -f "$0")" \
            || printf '\033[0;33m[%s]\033[0m %s\n' "20261207-1" "$home: could not be updated; it is left as it was" >&2
    done
    printf '\033[0;32m[%s]\033[0m %s\n' "20261207-1" "migration 20261207-1 complete"
    exit 0
fi

info() { printf '\033[0;34m[20261207-1]\033[0m %s\n' "$*"; }

LINE='hl.bind(M .. " + ALT + H",        hl.dsp.exec_cmd("qs ipc call welcome toggle"))      -- Welcome: getting started'

for home in "${homes[@]}"; do
    f=$home/.config/hypr/keybinds.lua
    [[ -f $f ]] || continue
    grep -q 'qs ipc call welcome' "$f" && continue
    grep -qE '"[[:space:]]*\+[[:space:]]*ALT[[:space:]]*\+[[:space:]]*H"' "$f" && continue
    tmp=$(mktemp "$f.XXXXXX")
    if grep -q 'qs ipc call manual' "$f"; then
        # after the manual's key
        n=$(grep -n 'qs ipc call manual' "$f" | tail -1 | cut -d: -f1)
        awk -v line="$LINE" -v n="$n" '{ print } NR == n { print line }' "$f" > "$tmp"
    else
        { cat "$f"; printf '%s\n' "$LINE"; } > "$tmp"
    fi
    chmod --reference="$f" "$tmp"
    mv -f "$tmp" "$f"
    info "$f: Super + Alt + H opens the welcome guide"
done
[[ -n ${AEQUALYN_MIGRATION_AS_USER:-} ]] || printf '\033[0;32m[20261207-1]\033[0m %s\n' "migration 20261207-1 complete"

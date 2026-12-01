#!/usr/bin/env bash
# 20261201-3.sh -- migration for existing installs: aequalyn-restore-defaults.
#
# Installs the new aequalyn-restore-defaults command (which reverts theme, bar,
# fonts and visual style to the Aequalyn ISO defaults without touching pinned
# apps, layouts, plugins, Hyprland or power settings) into /usr/local/bin on
# systems that were installed before it shipped. New installs and updated trees
# already carry it through bin/; this only fills the gap for older ones.
#
# Usage:  sudo bash 20261201-3.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

SRC=${AEQUALYN_ROOT:-/usr/share/aequalyn}/bin/aequalyn-restore-defaults
DST=/usr/local/bin/aequalyn-restore-defaults

if [[ ! -f "$SRC" ]]; then
    echo "aequalyn-restore-defaults source not present yet; will retry next update" >&2
    exit 3
fi

install -m 0755 "$SRC" "$DST"
# Keep a copy under the user bin dirs too, in case PATH prefers them.
for home in /home/* /root; do
    [[ -d "$home" ]] || continue
    [[ -d "$home/.local/bin" ]] || continue
    install -m 0755 "$SRC" "$home/.local/bin/aequalyn-restore-defaults" 2>/dev/null || true
    owner=$(stat -c %U "$home" 2>/dev/null) || true
    [[ -n "${owner:-}" ]] && chown "$owner" "$home/.local/bin/aequalyn-restore-defaults" 2>/dev/null || true
done

printf '\033[0;32m[20261201-3]\033[0m %s\n' "aequalyn-restore-defaults installed"
exit 0
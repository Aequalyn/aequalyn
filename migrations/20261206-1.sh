#!/usr/bin/env bash
# 20261206-1.sh -- migration for existing installs: the new Aequalyn login screens.
#
# Aequalyn Main and the nine other Aequalyn login screens ship in assets/sddm. aequalyn-update
# now copies them on every run, but the run that brings that change still runs the update it
# started with (bash reads the whole script first), so they would only arrive with the next
# update. This copies them now, the same way, and changes nothing else: the login screen that
# is set stays set.
set -uo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

root=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
themes=${AEQUALYN_SDDM_THEMES:-/usr/share/sddm/themes}
fonts=${AEQUALYN_FONTS_DIR:-/usr/share/fonts/aequalyn}
[[ -d "$root/assets/sddm" ]] || exit 0

mkdir -p "$themes" "$fonts"
n=0
for t in "$root/assets/sddm"/*/; do
    [[ -f "$t/Main.qml" ]] || continue
    name=$(basename "$t")
    rm -rf "$themes/$name.new"
    cp -r "$t" "$themes/$name.new"
    # the desktop theme's colours (aequalyn-sddm palette) stay with it
    [[ -f "$themes/$name/theme.conf.user" ]] && cp -p "$themes/$name/theme.conf.user" "$themes/$name.new/"
    rm -rf "${themes:?}/$name"
    mv "$themes/$name.new" "$themes/$name"
    chmod -R a+rX "$themes/$name"
    n=$((n + 1))
done
[[ -f "$root/assets/sddm/aequalyn/Aequalyn-Regular.ttf" ]] && cp -f "$root/assets/sddm/aequalyn/Aequalyn-Regular.ttf" "$fonts/"
command -v fc-cache >/dev/null 2>&1 && fc-cache "$fonts" >/dev/null 2>&1 || true
printf '\033[0;32m[20261206-1]\033[0m %s\n' "$n Aequalyn login screens installed; pick one in Control Center, Look, Login screen"

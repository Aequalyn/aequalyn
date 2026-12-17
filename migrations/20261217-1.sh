#!/usr/bin/env bash
# 20261217-1.sh -- migration for existing installs: only Aequalyn's own login screens.
#
# The pack of login screens made by others (some 900 MB, on every install) is no longer part
# of Aequalyn. This takes it away: exactly the folders the pack had, by name, its fonts and
# its clone. The ten Aequalyn screens, SDDM's own, one that came with a look from the Store and
# any you put there yourself stay. If one of the pack is your login screen now, that one stays
# too, with the fonts: choose another whenever you like, under Look > Login screen.
#
# Usage:  sudo bash 20261217-1.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_ROOT=/tmp/root bash 20261217-1.sh  (tests)

set -euo pipefail

info() { printf '\033[0;34m[20261217-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261217-1]\033[0m %s\n' "$*"; }

ROOT="${AEQUALYN_MIGRATION_ROOT:-}"
if [[ -z "$ROOT" ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
fi
THEMES="$ROOT/usr/share/sddm/themes"

PACK="
abstractdark echo glyph hypr pixie qylock-Genshin qylock-R1999_1 qylock-R1999_2
qylock-clockwork-neo-orbital qylock-clockwork-orbital qylock-clockwork-tape
qylock-dog-samurai qylock-enfield qylock-field qylock-forest qylock-girl-coffee
qylock-girl-pillow qylock-last-of-us qylock-man-bicycle qylock-material-you
qylock-material-you-dark qylock-minecraft qylock-nier-automata qylock-ninesols
qylock-ninja_gaiden qylock-nothing qylock-osu qylock-osumania qylock-pixel-coffee
qylock-pixel-cyberpunk qylock-pixel-dusk-city qylock-pixel-emerald qylock-pixel-hollowknight
qylock-pixel-munchlax qylock-pixel-night-city qylock-pixel-rainyroom qylock-pixel-sakura
qylock-pixel-skyscrapers qylock-pixel-waterfall qylock-skyrim qylock-star-rail qylock-sword
qylock-terraria qylock-windows_7 qylock-winter qylock-women-umbrella qylock-wuwa slice
zenmatrix
"

# every theme any of SDDM's files names: more than one may, and the last one read wins
in_use=$(cat "$ROOT"/usr/lib/sddm/sddm.conf.d/*.conf "$ROOT"/etc/sddm.conf "$ROOT"/etc/sddm.conf.d/*.conf 2>/dev/null \
    | sed -n 's/^[[:space:]]*Current[[:space:]]*=[[:space:]]*//p' | sed 's/[[:space:]]*$//' || true)

kept="" gone=0
for name in $PACK; do
    [[ -d "$THEMES/$name" && ! -L "$THEMES/$name" ]] || continue
    if grep -qxF -- "$name" <<< "$in_use"; then
        kept="$name"
        continue
    fi
    rm -rf -- "${THEMES:?}/$name"
    gone=$((gone + 1))
done

rm -rf -- "$ROOT/usr/share/aequalyn/lockscreens"
rm -f -- "$ROOT/usr/share/aequalyn/lockscreens.enabled"
if [[ -n "$kept" ]]; then
    info "$kept is your login screen, so it stays"
elif [[ -d "$ROOT/usr/share/fonts/qylock" ]]; then
    rm -rf -- "$ROOT/usr/share/fonts/qylock"
    [[ -n "$ROOT" ]] || fc-cache -f >/dev/null 2>&1 || true
fi

ok "migration 20261217-1 complete ($gone login screens by others removed; the Aequalyn ones stay)"

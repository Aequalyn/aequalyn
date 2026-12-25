#!/usr/bin/env bash
# Rebuild the live window borders of labwc from source (see the top of the .c file), for one
# wlroots series. Run after changing the .c file; the one of labwc's series now is kept in
# variants/labwc/lib.
#
# build-aequalyn-labwc-border.sh [<series, like 0.20>] [<out.so>]
# Requires the headers of wlroots, wayland-server and pixman (pkg-config), and cc.
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
series=${1:-0.20}
out=${2:-$here/../lib/aequalyn-labwc-border-$series.so}
command -v cc >/dev/null || { echo "missing cc" >&2; exit 1; }
pkg-config --exists "wlroots-$series" wayland-server pixman-1 || {
    echo "missing the headers of wlroots-$series, wayland-server or pixman" >&2
    exit 1
}
mkdir -p "$(dirname -- "$out")"
tmp=$(mktemp "$out.XXXXXX")
trap 'rm -f "$tmp"' EXIT
# nothing is linked: labwc has all of it loaded already
# shellcheck disable=SC2046  # the flags are words
cc -O2 -Wall -Wextra -shared -fPIC -fvisibility=hidden -s -o "$tmp" "$here/aequalyn-labwc-border.c" \
    $(pkg-config --cflags "wlroots-$series" wayland-server pixman-1) -lm
chmod 755 "$tmp"
mv -f "$tmp" "$out"
echo "built $out"

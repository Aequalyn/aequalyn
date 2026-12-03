#!/usr/bin/env bash
# Rebuild aequalyn-pointer from source: where the pointer is, for the shell's
# cursor effects on niri and labwc (see the comment at the top of the .c file).
# Run after changing the .c file; the binary is kept in variants/labwc/bin.
#
# Requires: wayland-scanner, wayland-protocols, libwayland-client, libinput,
# libudev (pkg-config wayland-client libinput libudev), cc.
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
out=${1:-$here/../bin/aequalyn-pointer}
wp=/usr/share/wayland-protocols
xmls=(
    "$wp/staging/ext-image-capture-source/ext-image-capture-source-v1.xml"
    "$wp/staging/ext-image-copy-capture/ext-image-copy-capture-v1.xml"
    "$wp/staging/ext-foreign-toplevel-list/ext-foreign-toplevel-list-v1.xml"
    "$wp/unstable/xdg-output/xdg-output-unstable-v1.xml"
    "$here/protocols/wlr-screencopy-unstable-v1.xml"
)

command -v cc >/dev/null || { echo "missing cc" >&2; exit 1; }
command -v wayland-scanner >/dev/null || { echo "missing wayland-scanner" >&2; exit 1; }
pkg-config --exists wayland-client libinput libudev || {
    echo "missing wayland-client/libinput/libudev development files" >&2
    exit 1
}

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
srcs=()
for x in "${xmls[@]}"; do
    [[ -f $x ]] || { echo "missing $x (install wayland-protocols)" >&2; exit 1; }
    n=$(basename "$x" .xml)
    wayland-scanner client-header "$x" "$tmp/$n-client.h"
    wayland-scanner private-code "$x" "$tmp/$n-protocol.c"
    srcs+=("$tmp/$n-protocol.c")
done

mkdir -p "$(dirname -- "$out")"
cc -O2 -Wall -Wextra -I"$tmp" -o "$out" "$here/aequalyn-pointer.c" "${srcs[@]}" \
    $(pkg-config --cflags --libs wayland-client libinput libudev) -lm
echo "built $out"

#!/usr/bin/env bash
# Rebuild aequalyn-labwc-workspaces from source.  The helper talks to labwc
# through the standard ext-workspace-v1 protocol, so no labwc-specific IPC is
# needed.  Run after changing the .c file.
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
out=${1:-$HOME/.local/bin/aequalyn-labwc-workspaces}
xml=/usr/share/wayland-protocols/staging/ext-workspace/ext-workspace-v1.xml

[[ -f $xml ]] || { echo "missing $xml (install wayland-protocols)" >&2; exit 1; }
command -v wayland-scanner >/dev/null || { echo "missing wayland-scanner" >&2; exit 1; }

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
wayland-scanner client-header "$xml" "$tmp/ext-workspace-client.h"
wayland-scanner private-code "$xml" "$tmp/ext-workspace-protocol.c"
mkdir -p "$(dirname -- "$out")"
cc -O2 -Wall -Wextra -I"$tmp" -o "$out" \
    "$here/aequalyn-labwc-workspaces.c" "$tmp/ext-workspace-protocol.c" \
    $(pkg-config --cflags --libs wayland-client)
echo "built $out"

#!/usr/bin/env bash
# Rebuild aequalyn-gestures from source.  It reads touchpad events through
# libinput (the same mechanism libinput-gestures uses) because labwc 0.20 does
# not bind swipe gestures in rc.xml and Wayland pointer-gestures are only sent
# to the client owning the focused surface.
#
# Requires: libinput, libudev headers (pkg-config libinput libudev), cc.
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
out=${1:-$HOME/.local/bin/aequalyn-gestures}

command -v cc >/dev/null || { echo "missing cc" >&2; exit 1; }
pkg-config --exists libinput libudev || {
    echo "missing libinput/libudev development files" >&2
    exit 1
}

mkdir -p "$(dirname -- "$out")"
cc -O2 -Wall -Wextra -o "$out" "$here/aequalyn-gestures.c" \
    $(pkg-config --cflags --libs libinput libudev)
echo "built $out"

#!/usr/bin/env bash
# 20261130-1.sh -- hide niri's hotkey overlay on existing installs.

set -uo pipefail

if [[ -z "${AEQUALYN_MIGRATION_HOMES:-}" ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
    homes=(/home/* /root)
else
    homes=("$AEQUALYN_MIGRATION_HOMES"/*)
fi

info() { printf '\033[0;34m[20261130-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261130-1]\033[0m %s\n' "$*"; }

fix_home() {
    local home=$1 user cfgdir aequalyn_kdl config_kdl
    [[ -d "$home" ]] || return 0
    user=$(stat -c '%U' "$home" 2>/dev/null || true)
    [[ -n "$user" && "$user" != "root" ]] || return 0
    cfgdir="$home/.config/niri"
    [[ -d "$cfgdir" ]] || return 0

    aequalyn_kdl="$cfgdir/aequalyn.kdl"
    if [[ -f "$aequalyn_kdl" ]] && ! grep -q 'skip-at-startup' "$aequalyn_kdl"; then
        python3 - "$aequalyn_kdl" <<'PY'
import sys
p = sys.argv[1]
s = open(p).read()
block = "\n// Hide niri's \"Important Hotkeys\" pop-up at startup.\nhotkey-overlay {\n    skip-at-startup\n}\n"
if "prefer-no-csd" in s:
    s = s.replace("prefer-no-csd\n", "prefer-no-csd\n" + block, 1)
else:
    s = s.rstrip() + "\n" + block
open(p, "w").write(s)
PY
        info "$user: enabled skip-at-startup in aequalyn.kdl"
    fi

    config_kdl="$cfgdir/config.kdl"
    if [[ -f "$config_kdl" ]]; then
        python3 - "$config_kdl" <<'PY'
import re, sys
p = sys.argv[1]
s = open(p).read()
changed = False
uncommented = any(line.strip() == "skip-at-startup" for line in s.splitlines())
if "hotkey-overlay" in s and not uncommented and "// skip-at-startup" in s:
    s = s.replace("// skip-at-startup", "skip-at-startup", 1)
    changed = True
lines = s.splitlines(keepends=True)
out = []
for line in lines:
    if re.match(r'^\s*Mod\+Shift\+Slash\s', line) and not line.lstrip().startswith("//"):
        out.append(line.replace(line.lstrip(), "// " + line.lstrip(), 1))
        changed = True
    else:
        out.append(line)
s = "".join(out)
if changed:
    open(p, "w").write(s)
PY
    fi
}

for home in "${homes[@]}"; do
    fix_home "$home" || true
done

ok "migration 20261130-1 complete"

#!/usr/bin/env bash
# 20261201-2.sh -- migration for existing installs: the screensaver.
#
# The shell now has a screensaver (plugins/screensaver): after a while without input a
# looping ae or aequalyn scene fills the screens, set up under Control Center -> Look ->
# Screensaver. New installs list it in ~/.config/aequalyn/settings.json "plugins"; this
# adds it to the lists of existing installs, right before "lock", and changes nothing else.
# A list without "lock" gets it at the end; a file without a list is left alone (the
# shell then loads every plugin it knows).
#
# Usage:  sudo bash 20261201-2.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_HOMES=/tmp/homes/u bash 20261201-2.sh  (tests)

set -euo pipefail

if [[ -z ${AEQUALYN_MIGRATION_HOMES:-} ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
    homes=(/home/* /root)
else
    read -r -a homes <<< "$AEQUALYN_MIGRATION_HOMES"
fi

# As root, each home is edited by its owner (this script again, for that home alone).
if [[ $EUID -eq 0 && -z ${AEQUALYN_MIGRATION_AS_USER:-} ]]; then
    for home in "${homes[@]}"; do
        [[ -d $home ]] || continue
        owner=$(stat -c %U "$home" 2>/dev/null) || continue
        runuser -u "$owner" -- env AEQUALYN_MIGRATION_AS_USER=1 AEQUALYN_MIGRATION_HOMES="$home" bash "$(readlink -f "$0")" \
            || printf '\033[0;33m[%s]\033[0m %s\n' "20261201-2" "$home: could not be updated; it is left as it was" >&2
    done
    printf '\033[0;32m[%s]\033[0m %s\n' "20261201-2" "migration 20261201-2 complete"
    exit 0
fi

info() { printf '\033[0;34m[20261201-2]\033[0m %s\n' "$*"; }

for home in "${homes[@]}"; do
    f=$home/.config/aequalyn/settings.json
    [[ -f $f && ! -L $f ]] || continue
    if out=$(python3 - "$f" <<'PY'
import json, os, sys, tempfile
f = sys.argv[1]
try:
    data = json.load(open(f))
except Exception:
    sys.exit(2)
plugins = data.get("plugins") if isinstance(data, dict) else None
if not isinstance(plugins, list) or "screensaver" in plugins:
    sys.exit(1)
plugins.insert(plugins.index("lock") if "lock" in plugins else len(plugins), "screensaver")
st = os.stat(f)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(f), prefix=".settings.")
with os.fdopen(fd, "w") as o:
    json.dump(data, o, indent=2)
    o.write("\n")
os.chmod(tmp, st.st_mode & 0o7777)
os.replace(tmp, f)
PY
    ); then
        info "$f: the screensaver is on (Control Center -> Look -> Screensaver)"
    fi
done
[[ -n ${AEQUALYN_MIGRATION_AS_USER:-} ]] || printf '\033[0;32m[20261201-2]\033[0m %s\n' "migration 20261201-2 complete"

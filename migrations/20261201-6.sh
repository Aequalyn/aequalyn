#!/usr/bin/env bash
# 20261201-6.sh -- migration for existing installs: the Store and the screensaver back on.
#
# The Store (with its new live install panel) and the screensaver could not load on 1 December:
# their folders had no qmldir, so Quickshell did not find the components beside them. A plugin
# that keeps failing is turned off in ~/.config/aequalyn/settings.json, so both were taken out
# of "plugins". The shell now ships the qmldir files; this puts the two back in the list (the
# screensaver right before "lock", the Store at the end) and changes nothing else.
#
# Usage:  sudo bash 20261201-6.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_HOMES=/tmp/homes/u bash 20261201-6.sh  (tests)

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
            || printf '\033[0;33m[%s]\033[0m %s\n' "20261201-6" "$home: could not be updated; it is left as it was" >&2
    done
    printf '\033[0;32m[%s]\033[0m %s\n' "20261201-6" "migration 20261201-6 complete"
    exit 0
fi

info() { printf '\033[0;34m[20261201-6]\033[0m %s\n' "$*"; }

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
if not isinstance(plugins, list):
    sys.exit(1)
added = []
if "screensaver" not in plugins:
    plugins.insert(plugins.index("lock") if "lock" in plugins else len(plugins), "screensaver"); added.append("screensaver")
if "store" not in plugins:
    plugins.append("store"); added.append("store")
if not added:
    sys.exit(1)
st = os.stat(f)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(f), prefix=".settings.")
with os.fdopen(fd, "w") as o:
    json.dump(data, o, indent=2)
    o.write("\n")
os.chmod(tmp, st.st_mode & 0o7777)
os.replace(tmp, f)
print(" and ".join(added))
PY
    ); then
        info "$f: $out on again"
    fi
done
[[ -n ${AEQUALYN_MIGRATION_AS_USER:-} ]] || printf '\033[0;32m[20261201-6]\033[0m %s\n' "migration 20261201-6 complete"

#!/usr/bin/env bash
# 20261220-1.sh -- let every user's web apps follow the default browser.
#
# The installer used to write the browser it installed into
# ~/.config/aequalyn/webapps.json ("browser": "chromium", or firefox), so web
# apps kept opening there even after the user changed the default browser in
# Settings -> Default apps: they lost that browser's sessions and cookies, and
# their dock entries named the wrong window class. The installer now seeds
# "auto" (the browser chosen at install time is already the system default),
# and this migration resets an existing pin to it and resyncs the web app
# desktop entries. A per-app "browser" (one web app kept in another browser)
# is left alone.
#
# Usage:  sudo bash 20261220-1.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

info() { printf '\033[0;34m[20261220-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261220-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261220-1]\033[0m %s\n' "$*"; }

changed=0

for home in /home/* /root; do
    [[ -d "$home" ]] || continue
    cfg="$home/.config/aequalyn/webapps.json"
    [[ -f "$cfg" ]] || continue   # no web apps: nothing pinned

    if python3 - "$cfg" <<'PY'
import json, sys
path = sys.argv[1]
cfg = json.load(open(path, encoding="utf-8"))
if str(cfg.get("browser") or "auto").lower() == "auto":
    sys.exit(0)                      # already follows the default
cfg["browser"] = "auto"
with open(path, "w", encoding="utf-8") as f:
    json.dump(cfg, f, indent=2, ensure_ascii=False)
    f.write("\n")
sys.exit(10)                         # changed
PY
    then
        ok "$cfg already follows the default browser"
    else
        rc=$?
        if [[ $rc -ne 10 ]]; then
            warn "$cfg: could not be read or written (left as it was)"
            continue
        fi
        changed=$((changed + 1))
        uid=$(stat -c '%u' "$cfg")
        user=$(getent passwd "$uid" | cut -d: -f1)
        tool="$home/.local/bin/aequalyn-webapp"
        info "$cfg: browser set to auto"
        # the dock entries name the --app window class, which depends on the
        # browser: rewrite them now rather than at the next login
        if [[ -n "$user" && -x "$tool" ]]; then
            if runuser -u "$user" -- env HOME="$home" "$tool" sync >/dev/null 2>&1; then
                ok "web app entries resynced for $user"
            else
                warn "$user: entries not resynced now; the next web app change does it"
            fi
        fi
    fi
done

if [[ $changed -eq 0 ]]; then
    ok "nothing pinned: every web app follows the default browser"
else
    ok "$changed user(s) now follow the default browser"
fi

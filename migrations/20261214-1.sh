#!/usr/bin/env bash
# 20261214-1.sh -- migration for existing installs: ~/.local/bin wins on PATH.
#
# /etc/profile.d/aequalyn-path.sh (written by the installer) used to prepend
# /usr/share/aequalyn/bin AFTER ~/.local/bin, leaving the packaged copy
# first in PATH. When ~/.local/bin held the newer copy (install.sh /
# aequalyn-update refresh it on every update), the stale system copy
# shadowed it -- e.g. aequalyn-apply-palette from the previous release ran
# without its aequalyn-app-themes hook, so Vesktop/Zed/VS Code never
# recoloured. aequalyn-session-start already puts ~/.local/bin first for
# the session it launches; this makes login shells agree. New installs get
# the fixed file from aequalyn-installer/lib/apply.sh.
#
# Usage:  sudo bash 20261214-1.sh        (run by aequalyn-update, or by hand)

set -euo pipefail

info() { printf '\033[0;34m[20261214-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261214-1]\033[0m %s\n' "$*"; }

[[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }

TARGET="${AEQUALYN_MIGRATION_PROFILE_D:-/etc/profile.d/aequalyn-path.sh}"

info "writing $TARGET (~/.local/bin first, then /usr/share/aequalyn/bin)"
mkdir -p "$(dirname "$TARGET")"
tmp=$(mktemp "$(dirname "$TARGET")/.aequalyn-path.XXXXXX")
cat > "$tmp" <<'EOF'
case "$PATH" in
  "$HOME/.local/bin:/usr/share/aequalyn/bin:"*) ;;
  *) export PATH="$HOME/.local/bin:/usr/share/aequalyn/bin:$PATH" ;;
esac
EOF
chmod 644 "$tmp"
mv -f "$tmp" "$TARGET"

ok "migration 20261214-1 complete (takes effect in new login shells)"

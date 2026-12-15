#!/usr/bin/env bash
# 20261215-1.sh -- migration for existing installs: no NetworkManager-wait-online.
#
# NetworkManager-wait-online holds network-online.target until NetworkManager
# reports full connectivity, up to its timeout on a desktop booting with no
# network yet -- pure boot delay. This disables and masks it (mask, so the
# vendor symlink in network-online.target.wants cannot return with a package
# update; undo with: sudo systemctl unmask NetworkManager-wait-online.service).
#
# That is only safe because the first-boot units that do package work no
# longer lean on network-online meaning "online": aequalyn-first-boot,
# aequalyn-builtin-themes and aequalyn-pacman-online gain an ExecStartPre
# connectivity wait (ping loop, the same probe their scripts already use)
# and Restart=on-failure, and builtin-themes now removes its pending marker
# only after a successful fetch. Units that are no longer present (retired)
# are left alone. aequalyn-packages needed nothing: aequalyn-add-packages
# already probes, exits nonzero offline, and its unit already restarts.
# New installs get all of this from aequalyn-installer/lib/apply.sh.
#
# Usage:  sudo bash 20261215-1.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_MIGRATION_SYSTEMD_DIR=/tmp/systemd bash 20261215-1.sh  (tests)

set -euo pipefail

info() { printf '\033[0;34m[20261215-1]\033[0m %s\n' "$*"; }
ok()   { printf '\033[0;32m[20261215-1]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[20261215-1]\033[0m %s\n' "$*" >&2; }

# tests point this at a fake systemd dir and stub systemctl on PATH; the root
# requirement only applies to the real /etc/systemd/system
SYSTEMD_DIR="${AEQUALYN_MIGRATION_SYSTEMD_DIR:-/etc/systemd/system}"
if [[ -z "${AEQUALYN_MIGRATION_SYSTEMD_DIR:-}" ]]; then
    [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
fi

command -v systemctl >/dev/null 2>&1 || { warn "no systemctl here; trying again later"; exit 3; }

info "disabling and masking NetworkManager-wait-online.service"
systemctl disable --now NetworkManager-wait-online.service >/dev/null 2>&1 || true
systemctl mask NetworkManager-wait-online.service >/dev/null 2>&1 || true

WAITLOOP='/usr/bin/bash -c '\''for _ in $(seq 1 60); do ping -c1 -W2 archlinux.org >/dev/null 2>&1 && exit 0; sleep 5; done; ping -c1 -W2 archlinux.org >/dev/null 2>&1'\'''

write_unit() { # write_unit <file> (unit text on stdin)
    local file="$1" tmp
    tmp=$(mktemp "$(dirname "$file")/.$(basename "$file").XXXXXX")
    cat > "$tmp"
    chmod 644 "$tmp"
    mv -f "$tmp" "$file"
}

changed=0
if [[ -f "$SYSTEMD_DIR/aequalyn-first-boot.service" ]]; then
    info "rewriting aequalyn-first-boot.service (connectivity wait + restart)"
    write_unit "$SYSTEMD_DIR/aequalyn-first-boot.service" <<EOF
[Unit]
Description=Aequalyn first-boot setup
After=network-online.target graphical.target
Wants=network-online.target
ConditionPathExists=/etc/aequalyn/install.toml
[Service]
Type=oneshot
ExecStartPre=$WAITLOOP
ExecStart=/usr/local/bin/aequalyn-first-boot
Restart=on-failure
RestartSec=180
[Install]
WantedBy=multi-user.target
EOF
    changed=1
fi

if [[ -f "$SYSTEMD_DIR/aequalyn-builtin-themes.service" ]]; then
    info "rewriting aequalyn-builtin-themes.service (connectivity wait; marker only on success)"
    write_unit "$SYSTEMD_DIR/aequalyn-builtin-themes.service" <<EOF
[Unit]
Description=Aequalyn built-in themes
After=network-online.target graphical.target
Wants=network-online.target
ConditionPathExists=/etc/aequalyn/builtin-themes.pending
[Service]
Type=oneshot
Nice=15
IOSchedulingClass=idle
ExecStartPre=$WAITLOOP
ExecStart=/usr/bin/bash -c '/usr/bin/bash /usr/share/aequalyn/bin/aequalyn-builtin-themes --fetch && rm -f /etc/aequalyn/builtin-themes.pending'
Restart=on-failure
RestartSec=120
[Install]
WantedBy=graphical.target
EOF
    changed=1
fi

if [[ -f "$SYSTEMD_DIR/aequalyn-pacman-online.service" ]]; then
    info "rewriting aequalyn-pacman-online.service (connectivity wait + restart)"
    write_unit "$SYSTEMD_DIR/aequalyn-pacman-online.service" <<EOF
[Unit]
Description=Aequalyn offline-install pacman keyring and database sync
After=network-online.target
Wants=network-online.target
ConditionPathExists=/etc/aequalyn/offline-install
[Service]
Type=oneshot
ExecStartPre=$WAITLOOP
ExecStart=/usr/local/bin/aequalyn-pacman-online
Restart=on-failure
RestartSec=180
[Install]
WantedBy=multi-user.target
EOF
    changed=1
fi

if (( changed )); then
    systemctl daemon-reload >/dev/null 2>&1 || warn "daemon-reload failed; run: systemctl daemon-reload"
fi

ok "migration 20261215-1 complete (boot no longer waits on NetworkManager-wait-online)"

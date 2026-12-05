#!/usr/bin/env bash
# 20261205-3.sh -- migration for existing installs: a complete Aequalyn tree.
#
# An Aequalyn installed over an existing Arch/CachyOS can lose parts of
# /usr/share/aequalyn (a package manager replacing it, a cleanup, a half removed
# package). aequalyn-update clones the tree back when it is gone; this checks
# that what is there is complete, restores it from GitHub if not, and re-applies
# the desktop with install.sh. Nothing happens on a healthy install.
#
# Usage:  sudo bash 20261205-3.sh        (run by aequalyn-update, or by hand)
#         AEQUALYN_ROOT=/tmp/root AEQUALYN_MIGRATION_HOMES=/tmp/home bash 20261205-3.sh  (tests)

set -euo pipefail

# Everything in main(): restoring the tree rewrites the file this script runs
# from, and bash must have read the whole script before that happens.
main() {
    local ROOT=${AEQUALYN_ROOT:-/usr/share/aequalyn}
    local AEQUALYN_GIT=${AEQUALYN_GIT:-https://github.com/Aequalyn}
    local GIT_URL="$AEQUALYN_GIT/aequalyn.git"
    local missing=() f tmp home owner homes

    info() { printf '\033[0;34m[20261205-3]\033[0m %s\n' "$*"; }
    ok()   { printf '\033[0;32m[20261205-3]\033[0m %s\n' "$*"; }
    warn() { printf '\033[1;33m[20261205-3]\033[0m %s\n' "$*" >&2; }

    if [[ -z "${AEQUALYN_MIGRATION_HOMES:-}" ]]; then
        [[ $EUID -eq 0 ]] || { echo "run as root (sudo $0)" >&2; exit 1; }
    fi

    # What install.sh and the updater need to run.
    for f in install.sh bin/aequalyn-update config shell .git; do
        [[ -e "$ROOT/$f" ]] || missing+=("$f")
    done
    if (( ${#missing[@]} == 0 )); then
        ok "the Aequalyn tree in $ROOT is complete"
        exit 0
    fi

    info "incomplete Aequalyn tree in $ROOT: ${missing[*]}"
    command -v git >/dev/null 2>&1 || { warn "git is missing; repaired on the next update"; exit 3; }

    # Fetch from GitHub first: the tree is only touched once the download works.
    tmp=$(mktemp -d)
    trap "rm -rf '$tmp'" EXIT
    info "getting the newest Aequalyn"
    git clone -q --depth 1 --branch main "$GIT_URL" "$tmp/aequalyn" \
        || { warn "could not clone $GIT_URL; trying again on the next update"; exit 3; }

    mkdir -p "$ROOT"
    if [[ ! -d "$ROOT/.git" ]]; then
        # No clone (or no .git): make it one. The checkout below leaves untracked
        # things (the shell clone, themes, the lockscreens marker) alone.
        git -C "$ROOT" init -q
        git -C "$ROOT" remote add origin "$GIT_URL" 2>/dev/null || true
    fi
    # Fetch by URL, like aequalyn-update: a stale origin cannot send the tree
    # somewhere else.
    git -C "$ROOT" fetch -q --depth 1 "$GIT_URL" main \
        && git -C "$ROOT" checkout -q -f -B main FETCH_HEAD \
        && git -C "$ROOT" reset -q --hard FETCH_HEAD \
        || { warn "could not put the Aequalyn tree in $ROOT"; exit 3; }

    # install.sh finds the shell in the tree; aequalyn-update would clone it later.
    if [[ ! -d "$ROOT/shell" ]]; then
        info "getting the newest shell"
        git clone -q --depth 1 --branch main "$AEQUALYN_GIT/aequalyn-shell.git" "$ROOT/shell" \
            || { warn "could not clone the shell; trying again on the next update"; exit 3; }
    fi
    chmod -R a+rX "$ROOT"
    ok "Aequalyn tree restored in $ROOT"

    # Re-apply the desktop to every home (install.sh keeps what the user changed;
    # a home without Aequalyn config gets the shipped defaults). --owner hands each
    # home back to its user, the way the installer runs it as root.
    if [[ -z "${AEQUALYN_MIGRATION_HOMES:-}" ]]; then
        homes=(/home/*)
    else
        read -r -a homes <<< "$AEQUALYN_MIGRATION_HOMES"
    fi
    for home in "${homes[@]}"; do
        [[ -d "$home" ]] || continue
        owner=$(stat -c %u:%g "$home") || continue
        if HOME="$home" bash "$ROOT/install.sh" --target "$home" --owner "$owner"; then
            info "$home: desktop re-applied"
        else
            warn "$home: install.sh failed; aequalyn-update re-applies it"
        fi
    done

    ok "migration 20261205-3 complete"
}

main "$@"

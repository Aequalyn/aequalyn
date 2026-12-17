#!/usr/bin/env python3
"""python3 tests/test_migration_ntfs3g.py -- migration 20261212-2: ntfs-3g on existing installs,
run against a stand-in pacman"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261212-2.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


ok(subprocess.run(["bash", "-n", str(MIG)]).returncode == 0, "the migration parses")

# Root only where sudo needs no password: asking for one with nobody there to type it counts
# as a failed login, and ten of those lock the account out of sudo.
if os.geteuid() != 0 and subprocess.run(["sudo", "-n", "true"], capture_output=True).returncode != 0:
    print("migration ntfs-3g: skipped, it needs root (run it with sudo)" + (f"; {fails} failed" if fails else ""))
    sys.exit(1 if fails else 0)

STUB = """#!/bin/bash
echo "$@" >> "$PACMAN_STATE.log"
case "$1" in
    -Q) [[ -f $PACMAN_STATE ]] ;;
    -S) [[ -f $PACMAN_STATE.fail ]] && exit 1; touch "$PACMAN_STATE" ;;
esac
"""


def run(tmp, fail=False):
    state = pathlib.Path(tmp) / "state"
    bindir = pathlib.Path(tmp) / "bin"
    bindir.mkdir(exist_ok=True)
    stub = bindir / "pacman"
    stub.write_text(STUB)
    stub.chmod(0o755)
    pathlib.Path(str(state) + ".log").unlink(missing_ok=True)
    if fail:
        state.with_name("state.fail").touch()
    env_path = f"{bindir}:/usr/bin:/bin"
    if os.geteuid() == 0:
        cmd = ["env", f"PATH={env_path}", f"PACMAN_STATE={state}", "bash", str(MIG)]
    else:
        cmd = ["sudo", "-n", "env", f"PATH={env_path}", f"PACMAN_STATE={state}", "bash", str(MIG)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    log = pathlib.Path(str(state) + ".log")
    return r, log.read_text() if log.exists() else ""


with tempfile.TemporaryDirectory() as tmp:
    r, log = run(tmp)
    ok(r.returncode == 0 and "-S --needed --noconfirm ntfs-3g" in log,
       "a missing ntfs-3g is installed: " + r.stdout[-200:] + r.stderr[-200:] + log)
    r, log = run(tmp)
    ok(r.returncode == 0 and "ntfs-3g is installed" in r.stdout and log.count("-S ") == 0,
       "already installed: nothing happens the second time")

with tempfile.TemporaryDirectory() as tmp:
    r, log = run(tmp, fail=True)
    ok(r.returncode == 3, f"an offline failure defers to the next update (exit {r.returncode})")

print("migration ntfs-3g:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

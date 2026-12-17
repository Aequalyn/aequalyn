#!/usr/bin/env python3
"""python3 tests/test_migration_path.py -- migration 20261214-1: ~/.local/bin
first in /etc/profile.d/aequalyn-path.sh, so a stale packaged copy in
/usr/share/aequalyn/bin cannot shadow the user's current helpers."""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261214-1.sh"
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
    print("migration path: skipped, it needs root (run it with sudo)" + (f"; {fails} failed" if fails else ""))
    sys.exit(1 if fails else 0)

EXPECTED = '''case "$PATH" in
  "$HOME/.local/bin:/usr/share/aequalyn/bin:"*) ;;
  *) export PATH="$HOME/.local/bin:/usr/share/aequalyn/bin:$PATH" ;;
esac
'''


def run(target):
    env = dict(os.environ, AEQUALYN_MIGRATION_PROFILE_D=str(target))
    if os.geteuid() == 0:
        cmd = ["bash", str(MIG)]
    else:
        cmd = ["sudo", "-n", "env", f"AEQUALYN_MIGRATION_PROFILE_D={target}", "bash", str(MIG)]
    return subprocess.run(cmd, capture_output=True, text=True, env=env)


def sourced_path(target, path, home="/home/u"):
    script = f'export HOME={home}; export PATH="{path}"; . "{target}"; printf %s "$PATH"'
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True)
    ok(r.returncode == 0, "profile.d snippet sources: " + r.stderr.strip())
    return r.stdout


td = tempfile.mkdtemp(prefix="aequalyn-migration-path-")
try:
    target = pathlib.Path(td) / "profile.d/aequalyn-path.sh"
    for _ in range(2):  # idempotent
        r = run(target)
        ok(r.returncode == 0, "migration runs: " + (r.stderr or "").strip())
    ok(target.read_text() == EXPECTED, "profile.d content is the fixed version")
    ok(oct(target.stat().st_mode)[-3:] == "644", "profile.d is 0644")

    # The old installer order (share first) is corrected...
    got = sourced_path(target, "/usr/share/aequalyn/bin:/home/u/.local/bin:/usr/bin")
    ok(got.startswith("/home/u/.local/bin:/usr/share/aequalyn/bin:"),
       "share-first PATH is corrected: " + got)
    # ...a bare PATH gains both, local first...
    got = sourced_path(target, "/usr/bin")
    ok(got == "/home/u/.local/bin:/usr/share/aequalyn/bin:/usr/bin", "bare PATH: " + got)
    # ...and an already-correct PATH is left alone (no unbounded growth).
    case = "/home/u/.local/bin:/usr/share/aequalyn/bin:/usr/bin"
    ok(sourced_path(target, case) == case, "already-correct PATH unchanged")
    ok(sourced_path(target, sourced_path(target, case)) == case, "sourcing twice is stable")
finally:
    # The migration ran as root, so its file is root-owned in our temp dir.
    subprocess.run(["sudo", "-n", "rm", "-rf", td], capture_output=True)
    if os.geteuid() == 0:
        subprocess.run(["rm", "-rf", td], capture_output=True)

print(f"migration path: {fails} failures")
sys.exit(1 if fails else 0)

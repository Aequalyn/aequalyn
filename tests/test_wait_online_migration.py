#!/usr/bin/env python3
"""python3 tests/test_wait_online_migration.py -- migration 20261215-1:
NetworkManager-wait-online is disabled+masked (boot no longer stalls on it),
while the first-boot units that do package work gain their own connectivity
wait (ExecStartPre ping loop) and Restart=on-failure, and builtin-themes
only clears its pending marker after a successful fetch. Retired/absent
units are not recreated. Runs against a fake systemd dir + stub systemctl.
"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIGRATION = ROOT / "migrations/20261215-1.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


OLD_UNITS = {
    "aequalyn-first-boot.service":
        "[Unit]\nDescription=Aequalyn first-boot setup\n[Service]\nType=oneshot\n"
        "ExecStart=/usr/local/bin/aequalyn-first-boot\n",
    "aequalyn-builtin-themes.service":
        "[Unit]\nDescription=Aequalyn built-in themes\n[Service]\nType=oneshot\n"
        "ExecStart=/usr/bin/bash /usr/share/aequalyn/bin/aequalyn-builtin-themes --fetch\n"
        "ExecStartPost=/usr/bin/rm -f /etc/aequalyn/builtin-themes.pending\n"
        "Restart=on-failure\nRestartSec=120\n",
    "aequalyn-pacman-online.service":
        "[Unit]\nDescription=Aequalyn offline-install pacman keyring\n[Service]\n"
        "Type=oneshot\nExecStart=/usr/local/bin/aequalyn-pacman-online\n",
}

with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    systemd = td / "systemd"
    systemd.mkdir()
    for name, text in OLD_UNITS.items():
        (systemd / name).write_text(text)
    stub = td / "bin"
    stub.mkdir()
    log = td / "systemctl.log"
    fake = stub / "systemctl"
    fake.write_text('#!/bin/sh\necho "$@" >> "%s"\nexit 0\n' % log)
    fake.chmod(0o755)
    env = dict(os.environ, AEQUALYN_MIGRATION_SYSTEMD_DIR=str(systemd),
               PATH="%s:%s" % (stub, os.environ["PATH"]))

    r = subprocess.run(["bash", str(MIGRATION)], env=env, capture_output=True, text=True)
    ok(r.returncode == 0, "migration exits 0: " + r.stderr[-300:])
    calls = log.read_text()
    ok("disable --now NetworkManager-wait-online.service" in calls, "wait-online disabled")
    ok("mask NetworkManager-wait-online.service" in calls, "wait-online masked")
    ok("daemon-reload" in calls, "daemon-reloaded after unit rewrites")

    for name in OLD_UNITS:
        text = (systemd / name).read_text()
        ok("ExecStartPre=" in text and "seq 1 60" in text and "archlinux.org" in text,
           name + ": connectivity wait added")
        ok("Restart=on-failure" in text, name + ": restarts on failure")

    builtin = (systemd / "aequalyn-builtin-themes.service").read_text()
    ok("ExecStartPost" not in builtin, "builtin-themes: no ExecStartPost marker removal")
    ok("--fetch && rm -f /etc/aequalyn/builtin-themes.pending" in builtin,
       "builtin-themes: marker removed only after a successful fetch")

    first = (systemd / "aequalyn-first-boot.service").read_text()
    ok("ConditionPathExists=/etc/aequalyn/install.toml" in first
       and "WantedBy=multi-user.target" in first, "first-boot unit keeps its contract")

    # rerun is a no-op content-wise (idempotent)
    before = {n: (systemd / n).read_text() for n in OLD_UNITS}
    r = subprocess.run(["bash", str(MIGRATION)], env=env, capture_output=True, text=True)
    ok(r.returncode == 0
       and all((systemd / n).read_text() == t for n, t in before.items()),
       "migration is idempotent")

    # absent units are not recreated; wait-online still handled
    (systemd / "aequalyn-pacman-online.service").unlink()
    r = subprocess.run(["bash", str(MIGRATION)], env=env, capture_output=True, text=True)
    ok(r.returncode == 0 and not (systemd / "aequalyn-pacman-online.service").exists(),
       "retired units stay retired")

print("wait-online-migration:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

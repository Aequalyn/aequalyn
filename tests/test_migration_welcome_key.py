#!/usr/bin/env python3
"""python3 tests/test_migration_welcome_key.py -- the welcome guide's key on existing installs"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261207-1.sh"
MANUAL = 'hl.bind(M .. " + F1",             hl.dsp.exec_cmd("qs ipc call manual toggle"))       -- Manual\n'
WELCOME = 'hl.bind(M .. " + ALT + H",        hl.dsp.exec_cmd("qs ipc call welcome toggle"))      -- Welcome: getting started\n'
OWN = 'hl.bind(M .. " + ALT + H", hl.dsp.exec_cmd("htop"))\n'

fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(keys):
    with tempfile.TemporaryDirectory() as tmp:
        home = pathlib.Path(tmp) / "u"
        hypr = home / ".config/hypr"
        hypr.mkdir(parents=True)
        (hypr / "keybinds.lua").write_text(keys)
        for _ in range(2):
            r = subprocess.run(["bash", str(MIG)], capture_output=True, text=True,
                               env=dict(os.environ, AEQUALYN_MIGRATION_HOMES=str(home)))
            ok(r.returncode == 0, "it runs: " + r.stderr)
        return (hypr / "keybinds.lua").read_text()


ok(run("a\n" + MANUAL + "b\n") == "a\n" + MANUAL + WELCOME + "b\n", "the key goes after the manual's, once")
ok(run("a\n") == "a\n" + WELCOME, "without the manual's key it is added at the end")
ok(run(MANUAL + WELCOME) == MANUAL + WELCOME, "a file that has it is kept")
ok(run(MANUAL + OWN) == MANUAL + OWN, "a taken key is kept")
ok(WELCOME in (ROOT / "config/hypr/keybinds.lua").read_text(), "what ships has the same line")
print(f"migration welcome key: {fails} failures")
sys.exit(1 if fails else 0)

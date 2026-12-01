#!/usr/bin/env python3
"""python3 tests/test_migration_restore_plugins.py -- the Store and the screensaver back on after 1 December"""
import json, os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261201-6.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(text):
    with tempfile.TemporaryDirectory() as tmp:
        home = pathlib.Path(tmp) / "u"
        (home / ".config/aequalyn").mkdir(parents=True)
        f = home / ".config/aequalyn/settings.json"
        f.write_text(text)
        for _ in range(2):
            r = subprocess.run(["bash", str(MIG)], capture_output=True, text=True,
                               env=dict(os.environ, AEQUALYN_MIGRATION_HOMES=str(home), AEQUALYN_MIGRATION_AS_USER="1"))
            ok(r.returncode == 0, "it runs: " + r.stderr)
        return f.read_text()


out = json.loads(run(json.dumps({"theme": "x", "plugins": ["bar", "lock", "fm"]})))
ok(out["plugins"] == ["bar", "screensaver", "lock", "fm", "store"], "both are back, once: %s" % out["plugins"])
ok(out["theme"] == "x", "the rest is kept")
same = json.dumps({"plugins": ["store", "screensaver"]})
ok(run(same) == same, "a list that has them is left as it is")
ok(run('{"theme": "x"}') == '{"theme": "x"}', "a file without a list is left alone")
ok(run("{ not json") == "{ not json", "a broken file is left alone")
print("migration restore plugins:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

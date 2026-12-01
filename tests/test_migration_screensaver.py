#!/usr/bin/env python3
"""python3 tests/test_migration_screensaver.py -- the screensaver joins the plugins of existing installs"""
import json, os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261201-2.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(text):
    with tempfile.TemporaryDirectory() as tmp:
        home = pathlib.Path(tmp) / "u"
        cfg = home / ".config/aequalyn"
        cfg.mkdir(parents=True)
        f = cfg / "settings.json"
        if text is not None:
            f.write_text(text)
        for _ in range(2):
            r = subprocess.run(["bash", str(MIG)], capture_output=True, text=True,
                               env=dict(os.environ, AEQUALYN_MIGRATION_HOMES=str(home), AEQUALYN_MIGRATION_AS_USER="1"))
            ok(r.returncode == 0, "it runs: " + r.stderr)
        return f.read_text() if f.exists() else None


out = json.loads(run(json.dumps({"theme": "x", "plugins": ["bar", "lock", "fm"]})))
ok(out["plugins"] == ["bar", "screensaver", "lock", "fm"], "it goes right before the lock, once")
ok(out["theme"] == "x", "the rest is kept")
out = json.loads(run(json.dumps({"plugins": ["bar"]})))
ok(out["plugins"] == ["bar", "screensaver"], "without a lock it goes at the end")
same = json.dumps({"plugins": ["screensaver", "bar"]})
ok(run(same) == same, "a list that has it is left as it is")
ok(run('{"theme": "x"}') == '{"theme": "x"}', "a file without a list is left alone")
ok(run("{ not json") == "{ not json", "a broken file is left alone")
ok(run(None) is None, "a home without settings gets none")
shipped = json.loads((ROOT / "config/aequalyn/settings.json").read_text())["plugins"]
ok(shipped.index("screensaver") == shipped.index("lock") - 1, "new installs have it too")
print("migration screensaver:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

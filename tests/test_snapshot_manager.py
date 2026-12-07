#!/usr/bin/env python3
"""python3 tests/test_snapshot_manager.py -- the Backup snapshot helper and its restore driver"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
HELPER = ROOT / "bin/aequalyn-snapshot-manager"
DRIVER = ROOT / "bin/aequalyn-snapshot-restore-run"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(args, env):
    return subprocess.run([str(HELPER)] + args, capture_output=True, text=True, env=env)


with tempfile.TemporaryDirectory() as tmpdir:
    tmp = pathlib.Path(tmpdir)
    fake = tmp / "bin"
    fake.mkdir()
    stage = tmp / "state"
    capture = tmp / "captured"

    # a stand-in watchdog: keeps what it was asked and the request staged for it,
    # and answers with the envelope the real one uses (the root half's output in "out")
    wd = fake / "aequalyn-watchdog"
    wd.write_text("""#!/usr/bin/env bash
printf '%s\\n' "$*" > @@CAPTURE@@.args
cp "$XDG_STATE_HOME/aequalyn/gate/snapshots.json" @@CAPTURE@@.stage 2>/dev/null || true
if [[ ${FAKE_GATE_FAIL:-0} == 1 ]]; then
    printf '%s\\n' '{"ok":false,"code":1,"out":"","err":"the gate said no","error":"the gate said no"}'
    exit 1
fi
out='{"ok":true,"from":"root"}'
[[ "$*" == *snapshot-delete* ]] && out='{"ok":true,"deleted":[24],"snapshots":[{"id":15,"bootEntry":true}],"bootEntries":[15],"bootedSnapshot":null,"numberLimit":10}'
jq -cn --arg o "$out" '{ok:true,code:0,out:$o,err:""}'
""".replace("@@CAPTURE@@", str(capture)))
    wd.chmod(0o755)
    env = dict(os.environ, PATH=f"{fake}:{os.environ['PATH']}", XDG_STATE_HOME=str(stage))

    r = run(["status"], env)
    d = json.loads(r.stdout)
    ok(r.returncode == 0 and d["ok"] is True and "inSnapshot" in d, "status answers as JSON")
    ok((d["inSnapshot"] and isinstance(d["snapshotID"], int)) or d["snapshotID"] is None,
       "status names the booted snapshot, or null")

    r = run(["create", "-d", "a test"], env)
    ok(r.returncode == 0, "create goes through the stand-in gate")
    ok(json.loads(r.stdout).get("from") == "root", "the watchdog envelope is unwrapped for the UI")
    ok(capture.with_suffix(".args").read_text().strip() == "exec-root --as settings snapshot-create",
       "create asks for snapshot-create")
    ok(json.loads(capture.with_suffix(".stage").read_text()) == {"action": "create", "description": "a test"},
       "create stages its description")
    ok(not (stage / "aequalyn/gate/snapshots.json").exists(), "the staged request is removed afterwards")

    r = run(["delete", "24", "23"], env)
    ok(r.returncode == 0, "delete goes through the gate")
    ok(json.loads(capture.with_suffix(".stage").read_text()) == {"action": "delete", "ids": [24, 23]},
       "delete stages both ids")
    ok(capture.with_suffix(".args").read_text().strip() == "exec-root --as settings snapshot-delete",
       "delete asks for snapshot-delete")
    d = json.loads(r.stdout)
    ok(d.get("deleted") == [24] and d.get("snapshots") == [{"id": 15, "bootEntry": True}],
       "delete returns the fresh list with its answer (no second gate call)")

    for bad in (["delete", "abc"], ["delete", "0"], ["delete", "-3"]):
        r = run(bad, env)
        ok(r.returncode == 2, f"{bad}: refused")
        ok(json.loads(r.stdout)["ok"] is False, f"{bad}: says why in JSON")
    r = run(["delete"], env)
    ok(r.returncode == 2, "delete with no id prints the usage")
    r = run(["create", "-d", "x" * 201], env)
    ok(r.returncode == 2 and json.loads(r.stdout)["ok"] is False, "an over-long description is refused")

    r = run(["list"], dict(env, FAKE_GATE_FAIL="1"))
    ok(r.returncode != 0 and json.loads(r.stdout)["ok"] is False, "a gate refusal becomes a JSON error")

    # the restore driver answers the console prompts (a stand-in restore tool)
    tool = fake / "limine-snapper-restore"
    tool.write_text(r"""#!/usr/bin/env bash
printf 'Restore snapshot 24 (method: replace)?\n [r] restore | [l] list | [c] cancel\n'
read -r a; echo "first=$a"
printf 'Description for backup subvolume 25: '
read -r d; echo "desc=$d"
printf 'Cleanup 3 unused files? [y/N]: '
read -r c; echo "cleanup=$c"
printf 'Restore complete. Reboot now? [Y/n]: '
read -r f; echo "reboot=$f"
""")
    tool.chmod(0o755)
    r = subprocess.run([str(DRIVER)], capture_output=True, text=True,
                       env=dict(os.environ, PATH=f"{fake}:{os.environ['PATH']}"))
    ok(r.returncode == 0, "the restore driver finishes")
    for want in ("first=r", "desc=backup before restore from the Control Center", "cleanup=n", "reboot=n"):
        ok(want in r.stdout, f"the restore driver answers: {want}")

if fails:
    print(f"snapshot manager: {fails} failed")
    sys.exit(1)
print("snapshot manager: all checks passed")

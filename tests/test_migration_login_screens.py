#!/usr/bin/env python3
"""python3 tests/test_migration_login_screens.py -- migration 20261217-1: the pack of login screens
by others goes; Aequalyn's, SDDM's, your own and the one in use stay"""
import os, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261217-1.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


text = MIG.read_text()
pack = re.search(r'^PACK="\n(.*?)\n"', text, re.M | re.S).group(1).split()
ours = [d.name for d in (ROOT / "assets/sddm").iterdir() if d.is_dir()]
stay = ours + ["elarun", "maldives", "maya", "aequalyn-look-mine", "my-own"]
ok(len(pack) > 40 and not any(p.startswith("aequalyn") for p in pack), "the pack's names, none of Aequalyn's")
ok(not set(pack) & set(stay), "nothing that stays is in the list")


def run(current, conf="etc/sddm.conf.d/aequalyn-theme.conf"):
    tmp = tempfile.TemporaryDirectory()
    r = pathlib.Path(tmp.name)
    themes = r / "usr/share/sddm/themes"
    for n in pack + stay:
        (themes / n).mkdir(parents=True)
        (themes / n / "Main.qml").write_text("x")
    (r / "usr/share/fonts/qylock").mkdir(parents=True)
    (r / "usr/share/aequalyn/lockscreens/pixie").mkdir(parents=True)
    (r / "usr/share/aequalyn/lockscreens.enabled").write_text("1\n")
    (r / conf).parent.mkdir(parents=True, exist_ok=True)
    (r / conf).write_text(f"[Theme]\nCurrent={current}\n")
    for _ in range(2):      # a second run changes nothing
        p = subprocess.run(["bash", str(MIG)], capture_output=True, text=True, env=dict(os.environ, AEQUALYN_MIGRATION_ROOT=str(r)))
        ok(p.returncode == 0, f"{current}: it runs: {p.stderr}")
        left = {d.name for d in themes.iterdir()}
        ok(not (r / "usr/share/aequalyn/lockscreens").exists() and not (r / "usr/share/aequalyn/lockscreens.enabled").exists(), "the pack's clone is gone")
        fonts = (r / "usr/share/fonts/qylock").exists()
        yield left, fonts


for left, fonts in run("aequalyn-mosaic"):
    ok(left == set(stay), f"only the pack goes: {left ^ set(stay)}")
    ok(not fonts, "its fonts too")
for conf in ("etc/sddm.conf.d/aequalyn-theme.conf", "etc/sddm.conf"):
    for left, fonts in run("pixie", conf):
        ok(left == set(stay) | {"pixie"} and fonts, f"the login screen in use stays, with the fonts ({conf})")
with tempfile.TemporaryDirectory() as tmp:
    ok(subprocess.run(["bash", str(MIG)], capture_output=True, env=dict(os.environ, AEQUALYN_MIGRATION_ROOT=tmp)).returncode == 0, "a system without SDDM")
for f in ("bin/aequalyn-update", "bin/aequalyn-sddm", "bin/aequalyn-gate-rules"):
    ok("lockscreens" not in (ROOT / f).read_text() and "gate-install" not in (ROOT / f).read_text(), f"{f} knows no pack any more")
print("migration login screens:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""python3 tests/test_plymouth_horizon.py -- the Horizon boot splash (plymouth/aequalyn)"""
import os, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEME = ROOT / "plymouth/aequalyn"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


script = (THEME / "aequalyn.script").read_text()
# the lines other tools rewrite with sed must keep their exact form
ok(re.search(r"^BOOT_SECONDS = [0-9.]+;$", script, re.M), "BOOT_SECONDS, as aequalyn-plymouth-calibrate rewrites it")
ok(re.search(r"^START_BAR_ON_SPLASH = 0;$", script, re.M), "START_BAR_ON_SPLASH = 0, as the installer and the ISO rewrite it")
# every picture it loads is there, and nothing else is shipped
used = set(re.findall(r'Image\("([^"]+)"\)', script))
shipped = {p.name for p in THEME.glob("*.png")}
ok(used == shipped, f"the pictures it loads are the ones shipped: {sorted(used ^ shipped)}")
ok(sum((THEME / p).stat().st_size for p in shipped) < 400_000, "the pictures stay small: the initramfs carries them")
# what it does
for cb in ("SetDisplayNormalFunction", "SetDisplayPasswordFunction", "SetQuitFunction", "SetRefreshFunction",
           "SetDisplayMessageFunction", "SetHideMessageFunction"):
    ok(f"Plymouth.{cb}(" in script, f"it answers {cb}")
ok('mode == "shutdown" || mode == "reboot"' in script and "if (logo_only == 0)" in script, "at shutdown and restart: the name, the waves still")
ok("relayout();" in script and "Window.GetWidth() != screen_w" in script, "it lays itself out again when the screen changes size")
ok("global.typed = bullets" in script and "if (i < global.typed) dots[i].SetOpacity(op)" in script,
   "a retry shows only the dots typed for it")
ok(".GetImage()" not in script, "no Sprite.GetImage (not in every Plymouth)")
plym = (THEME / "aequalyn.plymouth").read_text()
ok("ModuleName=script" in plym and "ScriptFile=/usr/share/plymouth/themes/aequalyn/aequalyn.script" in plym, "the theme file names the script")

# the migration: the whole theme, this machine's own timing kept, the old pictures gone
mig = ROOT / "migrations/20261206-2.sh"
with tempfile.TemporaryDirectory() as tmp:
    t = pathlib.Path(tmp) / "theme"
    t.mkdir()
    (t / "aequalyn.script").write_text("old\nBOOT_SECONDS = 7.3;\nSTART_BAR_ON_SPLASH = 1;\n")
    (t / "spinner.png").write_text("old")
    env = dict(os.environ, AEQUALYN_PLYMOUTH_THEME=str(t), AEQUALYN_PENDING=tmp + "/pending", AEQUALYN_NO_INITRAMFS="1")
    r = subprocess.run(["bash", str(mig)], capture_output=True, text=True, env=env)
    new = (t / "aequalyn.script").read_text()
    ok(r.returncode == 0 and "Horizon" in new, "the migration installs Horizon: " + r.stderr[-200:])
    ok("BOOT_SECONDS = 7.3;" in new and "START_BAR_ON_SPLASH = 1;" in new, "keeping this machine's timing and the ISO's setting")
    ok(not (t / "spinner.png").exists() and {p.name for p in t.glob("*.png")} == shipped, "the old pictures are gone, the new ones there")
    ok(not pathlib.Path(str(t) + ".new").exists() and not pathlib.Path(str(t) + ".old").exists(), "nothing left half done")
    (pathlib.Path(tmp) / "pending").unlink()
    r = subprocess.run(["bash", str(mig)], capture_output=True, text=True, env=env)
    ok(r.returncode == 0 and "already Horizon" in r.stdout, "a second run changes nothing")
    none = pathlib.Path(tmp) / "none"
    r = subprocess.run(["bash", str(mig)], capture_output=True, text=True, env=dict(env, AEQUALYN_PLYMOUTH_THEME=str(none)))
    ok(r.returncode == 0 and not none.exists(), "a machine without the Aequalyn splash is left alone")
old = (ROOT / "migrations/20261119-1.sh").read_text()
ok("grep -q 'Horizon'" in old, "the older splash migration leaves Horizon to this one (it would copy the script alone)")
print("plymouth horizon:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

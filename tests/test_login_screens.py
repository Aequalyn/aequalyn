#!/usr/bin/env python3
"""python3 tests/test_login_screens.py -- the login screens that ship with Aequalyn (assets/sddm)"""
import configparser, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SDDM = ROOT / "assets/sddm"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


main = (SDDM / "aequalyn/Main.qml").read_text()
# what Main.qml knows: its layouts, backgrounds and animations
layouts = set(re.findall(r"^\s+(\w+):\s+\{ clock:", main, re.M))
scenes = {"rings", "waves", "aurora", "orbit", "beams", "grid", "stars"}
moves = {"rings", "waves", "mark", "letters", "halo"}
ok(len(layouts) == 10, f"ten layouts: {sorted(layouts)}")
for s in scenes - {"rings", "waves"}:
    ok(f'root.has("{s}")' in main, f"the {s} background exists")
for m in moves - {"rings", "waves"}:
    ok(f'moves("{m}")' in main, f"the {m} animation exists")
ok(not re.search(r"property \w+ [A-Z]\w*\s*:", main), "no property starts with a capital letter (QML refuses it)")
ok(not re.search(r"^\s*drawn: root\.moves|^\s*property real intro: root\.moves", main, re.M),
   "the draw-in and the letters are started once, not bound (a binding puts them back at the start)")
ok("import SddmComponents" not in main, "plain QtQuick only: the same on every system")

themes = sorted(d for d in SDDM.iterdir() if d.is_dir())
ok(len(themes) == 10, f"ten login screens: {[d.name for d in themes]}")
logos, layouts_used = {}, set()
for d in themes:
    meta = configparser.RawConfigParser(); meta.optionxform = str
    meta.read(d / "metadata.desktop")
    m = meta["SddmGreeterTheme"]
    ok(m.get("Theme-Id") == d.name and m.get("MainScript") == "Main.qml", f"{d.name}: its id and script")
    ok(m.get("Name", "").startswith("Aequalyn"), f"{d.name}: named Aequalyn ...")
    for f in ("Main.qml", "Aequalyn-Regular.ttf", "theme.conf", "screenshot.png"):
        ok((d / f).is_file(), f"{d.name}: has {f}")
    ok((d / "Main.qml").read_text() == main, f"{d.name}: the same Main.qml as the main screen")
    conf = configparser.RawConfigParser(); conf.read(d / "theme.conf")
    g = conf["General"]
    logos[d.name] = g.get("logo")
    ok(g.get("logo") in ("ae", "aequalyn"), f"{d.name}: one logo, ae or aequalyn")
    lay = g.get("layout") or {"horizon": "stack", "equinox": "split", "basalt": "corner", "tide": "shore", "dawn": "column"}[g.get("style")]
    ok(lay in layouts, f"{d.name}: a known layout ({lay})")
    layouts_used.add(lay)
    for s in filter(None, (g.get("scene") or "").split(",")):
        ok(s in scenes, f"{d.name}: a known background ({s})")
    for a in filter(None, (g.get("animate") or "").split(",")):
        ok(a in moves, f"{d.name}: a known animation ({a})")
    for key in ("background", "text", "accent"):
        ok(re.fullmatch(r"#[0-9a-fA-F]{6}", g.get(key, "")), f"{d.name}: its {key} colour")
ok(len(layouts_used) == 10, "each screen has a layout of its own")
ok(set(logos.values()) == {"ae", "aequalyn"}, "some show ae, others aequalyn")
meta = configparser.RawConfigParser(); meta.optionxform = str; meta.read(SDDM / "aequalyn/metadata.desktop")
ok(meta["SddmGreeterTheme"]["Name"] == "Aequalyn Main", "the main one is Aequalyn Main")
for new in ("aurora", "orbit", "lumen", "mosaic", "nocturne"):
    g = configparser.RawConfigParser(); g.read(SDDM / f"aequalyn-{new}/theme.conf")
    ok(g["General"].get("scene") and g["General"].get("animate"), f"{new}: its background and its logo both move")
upd = (ROOT / "bin/aequalyn-update").read_text()
ok('for t in "$AQ_ROOT/assets/sddm"/*/' in upd and "applying the login screens" in upd,
   "every update refreshes them")
# the update that brings them still runs the update it started with: a migration puts them in place at once
import os, subprocess, tempfile
mig = ROOT / "migrations/20261206-1.sh"
def migrate(tmp):
    return subprocess.run(["bash", str(mig)], capture_output=True, text=True,
                          env=dict(os.environ, AEQUALYN_SDDM_THEMES=tmp + "/themes", AEQUALYN_FONTS_DIR=tmp + "/fonts"))
with tempfile.TemporaryDirectory() as tmp:
    t = pathlib.Path(tmp) / "themes"
    (t / "aequalyn").mkdir(parents=True); (t / "aequalyn/Main.qml").write_text("old"); (t / "other").mkdir()
    r = migrate(tmp)
    got = sorted(p.name for p in t.iterdir())
    ok(r.returncode == 0 and got == sorted([d.name for d in themes] + ["other"]), f"the migration installs all ten, the rest stays: {got}")
    ok((t / "aequalyn/Main.qml").read_text() == main, "and the old Aequalyn screen is replaced")
    # the desktop theme's colours, beside a screen, survive the next refresh
    (t / "aequalyn-tide/theme.conf.user").write_text("[General]\naccent=#ff0000\n")
    migrate(tmp)
    ok((t / "aequalyn-tide/theme.conf.user").read_text() == "[General]\naccent=#ff0000\n", "a refresh keeps the theme's colours beside each screen")
ok('cp -p "/usr/share/sddm/themes/$name/theme.conf.user"' in upd, "so does every update")
# the theme's colours: a gated root half that trusts nothing it is handed
sd = (ROOT / "bin/aequalyn-sddm").read_text()
ok("/usr/local/bin/aequalyn-sddm gate-palette\n" in open(ROOT / "bin/aequalyn-gate-rules").read(), "a theme change gives them its colours without the password")
ok("gate-palette)" in sd and "^#[0-9a-fA-F]{6}$" in sd, "the root half takes only #rrggbb colours")
ok("aequalyn-dawn" not in sd, "every Aequalyn login screen follows the theme, Dawn too")
ok('"palette on (as it is)"' in sd and '"palette off (as it is)"' in sd, "a sync with nothing to change asks nothing")
ok("true1" not in sd and "2>        qs" not in sd, "the preview's lines are whole again")
print("login screens:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

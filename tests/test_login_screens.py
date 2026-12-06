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
ok('for t in "$AQ_ROOT/assets/sddm"/*/' in upd and upd.index("applying the login screens") > upd.index("applying lock screens"),
   "every update refreshes them, after the optional pack")
print("login screens:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

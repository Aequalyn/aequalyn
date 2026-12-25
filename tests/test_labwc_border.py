#!/usr/bin/env python3
"""python3 tests/test_labwc_border.py -- Border width reaches labwc: the theme files that
aequalyn-labwc-theme and aequalyn-labwc-apply write, with and without labwc's own template."""
import json, os, pathlib, re, subprocess, sys, tempfile

BIN = pathlib.Path(__file__).resolve().parent.parent / "variants/labwc/bin"
PALETTE = {"bgBase": "#101010", "bgBorder": "#202020", "textPrimary": "#eeeeee", "accentPrimary": "#3366ff"}
TEMPLATE = "# labwc's own\nborder.width: 1\nwindow.active.border.color: #e1dedb\nmenu.border.width: 1\nosd.border.width: 1\n"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def widths(settings, template, tool):
    """Every border.width line of the files that tool writes, and the text of the first"""
    home = pathlib.Path(tempfile.mkdtemp(prefix="aq-lb-"))
    conf = home / ".config"
    (conf / "aequalyn").mkdir(parents=True)
    (home / "bin").mkdir()
    (home / "bin/labwc").write_text("#!/bin/sh\n")
    (home / "bin/labwc").chmod(0o755)
    if settings is not None:
        (conf / "aequalyn/settings.json").write_text(settings if isinstance(settings, str) else json.dumps(settings))
    doc = home / "template"
    if template:
        doc.write_text(TEMPLATE)
    env = {**os.environ, "HOME": str(home), "XDG_CONFIG_HOME": str(conf), "XDG_STATE_HOME": str(home / "state"),
           "AEQUALYN_LABWC_THEMERC": str(doc), "PATH": f"{home}/bin:{os.environ['PATH']}"}
    args = [json.dumps(PALETTE)] if tool == "aequalyn-labwc-theme" else []
    r = subprocess.run([sys.executable, str(BIN / tool), *args], capture_output=True, text=True, env=env, timeout=30)
    ok(r.returncode == 0, f"{tool} ran: {r.stderr[-300:]}")
    files = [home / ".themes/Aequalyn/openbox-3/themerc"] + ([conf / "labwc/themerc-override"] if args else [])
    texts = [f.read_text() for f in files]
    return [re.findall(r"^border\.width: *(.*)$", t, re.M) for t in texts], texts[0]


CASES = [
    ({"labwc": {"borderSize": 5}}, "5", "the setting"),
    ({"labwc": {"borderSize": 0}}, "0", "no border"),
    ({"labwc": {"borderSize": 99}}, "20", "too wide"),
    ({"labwc": {"borderSize": "x"}}, "2", "not a number"),
    ({"labwc": {"borderSize": 2, "windowDecoration": {"border.width": 7, "window.button.width": 30}}}, "7", "an older file's own width"),
    ({"labwc": {"gaps": 8}}, "2", "nothing chosen"),
    ({"niri": {"borderSize": 4}, "hyprland": {"borderSize": 9}}, "4", "before labwc has settings: niri's"),
    ({"hyprland": {"borderSize": 9}}, "9", "or Hyprland's"),
    (None, "2", "no settings at all"),
    ("{broken", "2", "a broken file"),
]
for tool in ("aequalyn-labwc-theme", "aequalyn-labwc-apply"):
    for template in (True, False):
        for settings, want, what in CASES:
            got, text = widths(settings, template, tool)
            ok(all(g == [want] for g in got), f"{tool}, template {template}, {what}: {got}, not {want}")
            if template:
                ok("menu.border.width: 1" in text and "osd.border.width: 1" in text, "the menus keep theirs")
_, text = widths(CASES[4][0], True, "aequalyn-labwc-theme")
ok("window.button.width: 30" in text, "the rest of the decoration is kept")

print("test_labwc_border:", f"FAILED {fails}" if fails else "ok")
sys.exit(bool(fails))

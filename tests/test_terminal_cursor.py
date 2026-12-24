#!/usr/bin/env python3
"""python3 tests/test_terminal_cursor.py -- aequalyn-terminal-cursor in a home of its own: what
each terminal is given, that the user's files come back as they were, and that nothing is
written while it is off."""
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "bin" / "aequalyn-terminal-cursor"
checks = fails = 0


def ok(cond, what):
    global checks, fails
    checks += 1
    if not cond:
        fails += 1
        print("FAIL", what)


USERS = {
    "kitty/kitty.conf": "include aequalyn-colors.conf\nfont_size 11\nshell_integration no-title\ncustom_shaders crt\n",
    "ghostty/config": "font-size = 12\nshell-integration-features = sudo,cursor",       # no last newline
    "foot/foot.ini": "# mine\nfont=Mono:size=11\n\n[scrollback]\nlines=500\n",
    "alacritty/alacritty.toml": '[general]\nimport = ["~/a.toml"]\n\n[font]\nsize = 11\n',
    "rio/config.toml": '[cursor]\nshape = "underline"\n\n[fonts]\nsize = 14\n',
    "wezterm/wezterm.lua": 'local wezterm = require "wezterm"\nlocal config = {}\nreturn config\n',
}
COLOURS = "background #1a1b26\ncursor #7aa2f7\ncolor1 #f7768e\ncolor2 #9ece6a\ncolor3 #e0af68\ncolor6 #7dcfff\n"

with tempfile.TemporaryDirectory(prefix="aequalyn-tc-") as tmp:
    home = Path(tmp)
    conf, fake = home / ".config", home / "fake"
    fake.mkdir()
    for name in ("kitty", "ghostty", "foot", "alacritty", "rio", "wezterm", "slangc"):
        (fake / name).write_text("#!/bin/sh\necho kitty 0.51.1\n")
        (fake / name).chmod(0o755)
    env = {"HOME": tmp, "PATH": f"{fake}:/usr/bin:/bin"}

    def tool(*a):
        r = subprocess.run([sys.executable, str(TOOL), *a], env=env, capture_output=True, text=True)
        ok(r.returncode == 0 and not r.stderr, f"{a} ends well: {r.returncode} {r.stderr[-400:]}")
        return r.stdout

    def kitty(f, end):
        return "".join(t for k, t in f.items() if k.startswith("kitty/shaders/aequalyn-cursor-") and k.endswith(end))

    def settings(**kw):
        (conf / "aequalyn").mkdir(parents=True, exist_ok=True)
        (conf / "aequalyn" / "settings.json").write_text(json.dumps({"terminalCursor": kw}))
        tool("apply")

    def files():
        return {str(p.relative_to(conf)): p.read_text() for p in conf.rglob("*") if p.is_file() and "settings.json" not in p.name}

    def lay(texts):
        for f, t in texts.items():
            (conf / f).parent.mkdir(parents=True, exist_ok=True)
            (conf / f).write_text(t)

    lay(USERS | {"kitty/aequalyn-colors.conf": COLOURS})
    before = files()
    settings()
    ok(files() == before, "off: nothing is written")
    ok([(t["id"], t["does"], t["missing"]) for t in json.loads(tool("list"))][:3]
       == [("kitty", "all", ""), ("ghostty", "all", ""), ("rio", "trail", "")], "the list says what each can do")

    settings(on=True)
    f = files()
    ok(all(f[k] != before[k] for k in USERS), "on: every terminal has it")
    ok("custom_shaders crt aequalyn-cursor-" in f["kitty/aequalyn-cursor.conf"], "the user's own kitty shader stays, ours after it")
    ok("cursor #" not in f["kitty/aequalyn-cursor.conf"], "the theme's colour: the cursor keeps the theme's")
    ok("vec3(0.4784, 0.6353, 0.9686)" in kitty(f, ".slang") and "vec3(0.4784, 0.6353, 0.9686)" in f["ghostty/aequalyn-cursor.glsl"],
       "both shaders have the theme's accent")
    ok(f["foot/foot.ini"].index("include=") < f["foot/foot.ini"].index("[scrollback]"), "foot's include stands before its first section")
    tool("apply")
    ok(files() == f, "a second run changes nothing")

    # another theme
    (conf / "kitty/aequalyn-colors.conf").write_text(COLOURS.replace("#7aa2f7", "#ff0000"))
    tool("apply")
    ok("vec3(1.0000, 0.0000, 0.0000)" in files()["ghostty/aequalyn-cursor.glsl"], "it follows the theme")
    (conf / "kitty/aequalyn-colors.conf").write_text(COLOURS)

    settings(on=True, shape="beam", blink="off", colorMode="gradient", customColor="#00ff00", customColor2="#0000ff",
             halo="pulse", haloShow="always")
    was, f = f, files()
    new = {k for k in f if "kitty/shaders" in k}
    ok(len(new) == 2 and not new & set(was), "a changed shader has another name, and the old one is gone")
    ok("cursor_shape beam" in f["kitty/aequalyn-cursor.conf"] and "shell_integration no-title no-cursor" in f["kitty/aequalyn-cursor.conf"],
       "kitty: the shape, with the user's shell integration kept")
    ok("cursor #00ff00\ncursor_text_color #101010" in f["kitty/aequalyn-cursor.conf"], "an own colour is the cursor's too")
    ok("animation_stop never" in kitty(f, ".pipeline"), "a halo that stays")
    ok("cursor-style = bar" in f["ghostty/aequalyn-cursor"] and "shell-integration-features = sudo,no-cursor" in f["ghostty/aequalyn-cursor"], "Ghostty's shape")
    ok("shell_integration no-title no-cursor" in was["kitty/aequalyn-cursor.conf"] and "cursor_shape beam" in was["kitty/aequalyn-cursor.conf"],
       "kitty gives the prompt's beam itself, so an open window follows a change of shape")
    ok("no-cursor" in was["ghostty/aequalyn-cursor"] and "cursor-style = bar" in was["ghostty/aequalyn-cursor"], "and so does Ghostty")
    ok("style=beam\nblink=no\n[colors-dark]\ncursor=101010 00ff00" in f["foot/aequalyn-cursor.ini"], "foot's shape, blinking and colour")
    a = tomllib.loads(f["alacritty/aequalyn-cursor.toml"])
    ok(a["cursor"]["style"] == {"shape": "Beam", "blinking": "Never"} and a["colors"]["cursor"]["cursor"] == "#00ff00", "Alacritty's")
    ok(tomllib.loads(f["alacritty/alacritty.toml"])["general"]["import"] == ["~/a.toml", str(conf / "alacritty/aequalyn-cursor.toml")],
       "Alacritty imports it after the user's")
    r = tomllib.loads(f["rio/config.toml"])
    ok(r["cursor"] == {"shape": "beam", "blinking": False} and r["effects"]["trail-cursor"] is True and r["fonts"]["size"] == 14, f"Rio's {r}")
    ok('default_cursor_style = "SteadyBar"' in f["wezterm/aequalyn-cursor.lua"] and f["wezterm/wezterm.lua"].rstrip().endswith("return config"), "WezTerm's")

    # one left out goes back, the others stay
    settings(on=True, without=["rio", "kitty"])
    f = files()
    ok(f["rio/config.toml"] == before["rio/config.toml"] and f["kitty/kitty.conf"] == before["kitty/kitty.conf"]
       and "kitty/aequalyn-cursor.conf" not in f and "aequalyn cursor" in f["foot/foot.ini"], "a terminal can be left out")

    # the user goes on editing
    settings(on=True, shape="block")
    (conf / "foot/foot.ini").write_text(files()["foot/foot.ini"] + "multiplier=3\n")
    t = files()["rio/config.toml"].replace('shape = "block"', 'shape = "beam"')
    (conf / "rio/config.toml").write_text(t)
    tool("cleanup")
    f = files()
    want = dict(before) | {"foot/foot.ini": before["foot/foot.ini"] + "multiplier=3\n",
                           "rio/config.toml": before["rio/config.toml"].replace("underline", "beam"),
                           "ghostty/config": before["ghostty/config"] + "\n"}
    for k in sorted(set(f) | set(want)):
        ok(f.get(k) == want.get(k), f"cleanup: {k} is the user's again: {f.get(k)!r}")

    # no config yet: made, and gone again
    for k in USERS:
        (conf / k).unlink()
    settings(on=True, shape="beam")
    made = files()
    ok(all(k in made for k in USERS if "wezterm" not in k) and "wezterm/wezterm.lua" not in made, "without a config one is made (not for WezTerm)")
    settings()
    ok(files() == {"kitty/aequalyn-colors.conf": COLOURS}, f"and goes away with it: {sorted(files())}")

    # the mouse cursor's
    worn = {"trail": "sparks", "halo": "ring", "trailLife": 80, "trailSize": 12, "haloSize": 60, "colorMode": "border",
            "accent": "#112233", "palette": ["#112233"], "border": ["#ffffff", "#000000", "nonsense"], "customColor": 5}
    (home / ".local/state/aequalyn-plume").mkdir(parents=True)
    (home / ".local/state/aequalyn-plume/worn.json").write_text(json.dumps(worn))
    settings(on=True, follow="cursor", trail="none")
    g = files()["ghostty/aequalyn-cursor.glsl"]
    ok(all(x in g for x in ("#define TRAIL 4\n", "#define HALO 2\n", "#define TRAIL_LIFE 0.800", "#define TRAIL_SIZE 0.600", "#define HALO_SIZE 3.000",
                            "#define INK_LAST 1\n", "#define INK0 vec3(1.0000, 1.0000, 1.0000)")), "the same as the mouse cursor")

    # an old kitty, or no compiler: no shader, no error
    for name, said in (("kitty", "version"), ("slangc", "slangc")):
        keep = (fake / name).read_text()
        (fake / name).write_text("#!/bin/sh\necho kitty 0.42.0\n") if name == "kitty" else (fake / name).unlink()
        tool("apply")
        ok("custom_shaders" not in files()["kitty/aequalyn-cursor.conf"] and json.loads(tool("list"))[0]["missing"] == said, f"kitty without {said}")
        (fake / name).write_text(keep)
        (fake / name).chmod(0o755)

    # what is not a setting is not one
    for bad in ({"on": "yes"}, [], "x", None, {"on": 1}):
        settings_file = conf / "aequalyn/settings.json"
        settings_file.write_text(json.dumps({"terminalCursor": bad}))
        tool("apply")
        ok("ghostty/aequalyn-cursor" not in files(), f"off for {bad!r}")
    settings(on=True, trail="'; evil", customColor="#zzz", colorMode="custom", trailLife="9", haloSize=1e9)
    g = files()["ghostty/aequalyn-cursor.glsl"]
    ok("evil" not in g and "#define TRAIL 1\n" in g and "#define HALO_SIZE 12.000" in g and "#define INK0 vec3(0.4784" in g, "odd values are left out")
    (conf / "alacritty/alacritty.toml").write_text("not = [toml")
    r = subprocess.run([sys.executable, str(TOOL), "apply"], env=env, capture_output=True, text=True)
    ok((conf / "alacritty/alacritty.toml").read_text() == "not = [toml" and "Alacritty left as it is" in r.stderr, "a file that cannot be read is left alone")

print(f"terminal cursor: {checks} checks, {fails} failures")
sys.exit(1 if fails else 0)

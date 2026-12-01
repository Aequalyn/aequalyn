#!/usr/bin/env python3
"""aequalyn-fastfetch and its logo catalogue: the default changes nothing, a choice reaches
Fastfetch's config without touching the rest of it, and survives an update's new config."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "bin/aequalyn-fastfetch"
SHIPPED = ROOT / "config/fastfetch"
failures = 0


def check(ok, what):
    global failures
    print(("ok   " if ok else "FAIL ") + what)
    failures += 0 if ok else 1


def run(home, *args):
    return subprocess.run([sys.executable, str(CLI), *args], env={**os.environ, "HOME": str(home)},
                          capture_output=True, text=True)


cat = json.loads((SHIPPED / "logos/catalog.json").read_text())["logos"]
ids = [i["id"] for i in cat]
check(len(ids) == len(set(ids)), "every logo has its own id")
check(all((SHIPPED / ("logos/" + i["file"] if not i["file"].startswith("../") else i["file"][3:])).is_file() for i in cat),
      "every logo's file is shipped")
check({i["group"] for i in cat} == {"ae", "aequalyn", "arch"}, "the logos are ae, aequalyn and Arch Linux ones")
check(all(i["kind"] in ("text", "builtin") for i in cat), "every logo is text: no pictures")
check(sum(i["group"] == "arch" and i["kind"] == "text" for i in cat) == 3, "three Arch Linux logos of Aequalyn's own")
check(all(i["source"].startswith("arch") for i in cat if i["kind"] == "builtin"), "Fastfetch's own logos are Arch Linux's only")
check("ae" in ids, "the original logo is in the catalogue")

with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    shutil.copytree(SHIPPED, home / ".config/fastfetch")
    cfg = home / ".config/fastfetch/config.jsonc"
    before = cfg.read_text()

    r = run(home, "apply")
    check(r.returncode == 0 and cfg.read_text() == before, "the default choice leaves the shipped config exactly as it is")

    r = run(home, "set", "mark-braille", "--color", "green")
    c = json.loads(cfg.read_text())
    check(r.returncode == 0 and c["logo"]["source"] == "~/.config/fastfetch/logos/mark-braille.txt"
          and c["logo"]["color"] == {"1": "green"}, "a text logo is written with its colour")
    shipped = json.loads(before)
    check(c["modules"] == shipped["modules"] and list(c)[:2] == ["$schema", "logo"], "the rest of the config stays as it is")

    r = run(home, "set", "builtin-arch")
    c = json.loads(cfg.read_text())
    check(r.returncode == 0 and c["logo"]["type"] == "builtin" and c["logo"]["source"] == "arch", "Arch Linux's own logo")

    r = run(home, "set", "wordmark-half")
    c = json.loads(cfg.read_text())
    check(c["logo"]["type"] == "file" and c["logo"]["position"] == "top", "a wide logo goes above the details")

    run(home, "set", "mark-braille")
    for where in ("right", "top", "left"):
        run(home, "position", where)
        lg = json.loads(cfg.read_text())["logo"]
        check(lg.get("position", "left") == where, f"the logo can go {where} of the details")
    run(home, "position", "auto")
    run(home, "set", "wordmark-half")
    check(json.loads(cfg.read_text())["logo"].get("position") == "top", "automatic puts a wide logo above the details")
    check(run(home, "position", "bottom").returncode == 0 and json.loads(cfg.read_text())["logo"].get("position") == "top",
          "below the details: Fastfetch's config shows it above, run moves it below")
    run(home, "position", "right")
    shutil.copy(SHIPPED / "config.jsonc", cfg)
    run(home, "apply")
    check(json.loads(cfg.read_text())["logo"].get("position") == "right", "the layout comes back after an update")
    run(home, "position", "auto")
    # colours that follow the theme, and gradients
    kc = home / ".config/kitty/aequalyn-colors.conf"
    kc.parent.mkdir(parents=True, exist_ok=True)
    kc.write_text("background #101010\ncursor #4fc1b0\ncolor2 #99c14f\ncolor6 #6fb7d8\n")
    run(home, "set", "mark-half")
    run(home, "color", "theme")
    check(json.loads(cfg.read_text())["logo"]["color"] == {"1": "38;2;79;193;176"}, "the theme colour is the theme's exact accent")
    r = run(home, "gradient", "theme", "--direction", "horizontal")
    lg = json.loads(cfg.read_text())["logo"]
    painted = home / ".config/aequalyn/fastfetch/logo.txt"
    check(r.returncode == 0 and lg["source"] == "~/.config/aequalyn/fastfetch/logo.txt" and len(lg["color"]) == 9,
          "a gradient paints a copy of the logo in nine steps")
    check(lg["color"]["1"] == "38;2;79;193;176" and lg["color"]["9"] == "38;2;153;193;79", "the theme gradient runs over the theme's colours")
    txt = painted.read_text()
    check("$1" in txt and "$9" in txt, "the painted logo carries the colour marks")
    check(painted.read_text().replace("$", "").replace("1", "") != "", "the painted logo keeps its drawing")
    kc.write_text("background #101010\ncursor #ff0000\ncolor2 #0000ff\ncolor6 #00ff00\n")  # the theme changes
    run(home, "apply")
    check(json.loads(cfg.read_text())["logo"]["color"]["1"] == "38;2;255;0;0", "a new theme paints the logo again")
    r = run(home, "gradient", "custom", "#112233", "#aabbcc", "--direction", "diagonal")
    lg = json.loads(cfg.read_text())["logo"]
    check(r.returncode == 0 and lg["color"]["1"] == "38;2;17;34;51" and lg["color"]["9"] == "38;2;170;187;204", "a gradient of your own colours")
    check(run(home, "gradient", "custom", "#112233").returncode != 0, "a custom gradient needs two colours at least")
    check(run(home, "gradient", "rainbow").returncode != 0, "an unknown gradient is refused")
    run(home, "gradient", "sunset")
    run(home, "set", "builtin-arch")
    check("color" not in json.loads(cfg.read_text())["logo"], "Arch Linux's logo keeps its own colours")
    run(home, "set", "mark-half")
    run(home, "color", "green")
    lg = json.loads(cfg.read_text())["logo"]
    check(lg["color"] == {"1": "green"} and lg["source"].endswith("mark-half.txt"), "choosing one colour turns the gradient off")
    # glued and centred, never stretched
    run(home, "color", "blue"); run(home, "position", "left")
    info = len(json.loads(cfg.read_text())["modules"])
    for lid in ("small-braille", "mark-braille", "builtin-arch", "arch-half"):
        run(home, "set", lid)
        lg = json.loads(cfg.read_text())["logo"]
        item = next(i for i in cat if i["id"] == lid)
        rows = len((SHIPPED / "logos" / item["file"]).read_text().rstrip("\n").split("\n"))
        check(lg["padding"]["top"] == max(0, -(-(info - rows) // 2)) and lg["padding"]["right"] == 1,
              f"{lid} is centred against the details, one column from them")
    run(home, "position", "auto")
    # the logo on the right: glued to the details by `run`, through a shell function while it is there
    bashrc = home / ".bashrc"
    bashrc.write_text("alias ll='ls -l'\n")
    fake = home / "bin"; fake.mkdir(exist_ok=True)
    (fake / "fastfetch").write_text("#!/bin/sh\n"
        "case \"$*\" in *'--logo none'*) printf 'OS: Aequalyn\\nKernel: a fairly long line of forty chars\\n';; "
        "*) echo \"ARGS $*\" > \"$HOME/ff-args\";; esac\n")
    (fake / "fastfetch").chmod(0o755)
    run(home, "set", "mark-braille"); run(home, "position", "right")
    shell_fn = home / ".config/aequalyn/fastfetch/shell.sh"
    check(shell_fn.is_file() and "aequalyn-fastfetch run" in shell_fn.read_text(), "with the logo on the right, fastfetch goes through run")
    check(bashrc.read_text().startswith("alias ll='ls -l'") and bashrc.read_text().count("# Aequalyn: Fastfetch") == 1,
          "~/.bashrc keeps what it had and gains one line that loads it")
    run(home, "apply")
    check(bashrc.read_text().count("# Aequalyn: Fastfetch") == 1, "the line is added only once")
    env = {**os.environ, "HOME": str(home), "PATH": f"{fake}:{os.environ['PATH']}", "COLUMNS": "120", "LINES": "40"}
    subprocess.run([sys.executable, str(CLI), "run"], env=env)
    args = (home / "ff-args").read_text().split()
    logo_w = max(len(l) for l in (SHIPPED / "logos/mark-braille.txt").read_text().split("\n"))
    info_w = len("Kernel: a fairly long line of forty chars")
    check(args[1:3] == ["--logo-padding-right", str(120 - info_w - 1 - logo_w)], "run puts the logo one column after the details")
    env["COLUMNS"] = "60"
    subprocess.run([sys.executable, str(CLI), "run"], env=env)
    check((home / "ff-args").read_text().split()[1:3] == ["--logo-position", "top"], "with no room beside them, the logo goes above")
    run(home, "position", "left")
    check(not shell_fn.exists() and bashrc.read_text().count("# Aequalyn: Fastfetch") == 1, "moving the logo back removes the function")
    env["COLUMNS"] = "120"
    subprocess.run([sys.executable, str(CLI), "run"], env=env)
    check((home / "ff-args").read_text().split() == ["ARGS"], "on the left, run is plain fastfetch")
    run(home, "position", "bottom")
    check(shell_fn.exists(), "with the logo below, fastfetch goes through run too")
    out = subprocess.run([sys.executable, str(CLI), "run"], env=env, capture_output=True, text=True).stdout
    args = (home / "ff-args").read_text().split()
    check(out.startswith("OS: Aequalyn") and args[1:3] == ["--structure", "break"] and "top" in args,
          "below: the details come first, then the logo alone")
    run(home, "position", "auto")
    # a logo that left the gallery becomes the one that took its place
    for old_id, new_id in (("picture-wordmark", "wordmark-half"), ("picture-mark-tile", "mark-half"), ("bold-shade", "mark-half"), ("wordmark-ascii", "wordmark-half"), ("lockup-shade", "lockup-half"), ("gone", "ae")):
        st = json.loads((home / ".config/aequalyn/fastfetch.json").read_text())
        st["logo"] = old_id
        (home / ".config/aequalyn/fastfetch.json").write_text(json.dumps(st))
        run(home, "apply")
        check(json.loads((home / ".config/aequalyn/fastfetch.json").read_text())["logo"] == new_id, f"{old_id} becomes {new_id}")
    check(run(home, "set", "nope").returncode != 0, "an unknown logo is refused")
    check(run(home, "color", "pink").returncode != 0, "an unknown colour is refused")

    run(home, "set", "lockup-half", "--color", "cyan")
    shutil.copy(SHIPPED / "config.jsonc", cfg)  # an update brings the shipped config back
    run(home, "apply")
    c = json.loads(cfg.read_text())
    check(c["logo"]["source"].endswith("lockup-half.txt") and c["logo"]["color"] == {"1": "cyan"},
          "the choice comes back after an update replaces the config")

    data = json.loads(run(home, "list", "--json").stdout)
    check(len(data["logos"]) == len(cat) and sum(l["current"] for l in data["logos"]) == 1, "the list marks the one in use")
    check(all(l.get("preview") for l in data["logos"] if l["kind"] != "picture"), "every text logo comes with a preview")

    cfg.write_text("// a comment someone added\n" + before.replace('"modules"', '/* inline */ "modules"', 1))
    check(run(home, "set", "ae").returncode == 0, "a config with comments is still read")

print(f"fastfetch checks: {failures} failures")
sys.exit(1 if failures else 0)

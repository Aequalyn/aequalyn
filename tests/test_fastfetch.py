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
check({i["group"] for i in cat} == {"aequalyn", "picture", "builtin"}, "Aequalyn text logos, pictures and Fastfetch's own")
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

    r = run(home, "set", "picture-wordmark")
    c = json.loads(cfg.read_text())
    check(c["logo"]["type"] == "kitty" and c["logo"]["position"] == "top", "a picture is shown by kitty, above the details")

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

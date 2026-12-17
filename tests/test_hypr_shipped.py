#!/usr/bin/env python3
"""python3 tests/test_hypr_shipped.py [--write] -- config/hypr-shipped.txt names every version of
the Hyprland files people may edit that Aequalyn ever shipped, so an update can tell a file nobody
changed from one somebody did. The systems have only the newest commit, so it cannot be looked up
there. After changing one of these files: --write adds the new version to the list."""
import os, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIST = ROOT / "config/hypr-shipped.txt"
FILES = ("environment.lua", "input.lua", "keybinds.lua")
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return r.stdout.split() if r.returncode == 0 else []


listed = [tuple(l.split()) for l in LIST.read_text().splitlines() if l and l[0] != "#"] if LIST.exists() else []
known = set(listed)
wanted = []
for f in FILES:
    path = f"config/hypr/{f}"
    for commit in reversed(git("log", "--format=%H", "--", path)):
        wanted += [(h, f) for h in git("rev-parse", "--verify", "-q", f"{commit}:{path}")]
    wanted += [(h, f) for h in git("hash-object", str(ROOT / path))]
new = [w for w in dict.fromkeys(wanted) if w not in known]
if "--write" in sys.argv:
    head = "# Every version of these files Aequalyn shipped (git's hash of it), for install.sh.\n# Written by: python3 tests/test_hypr_shipped.py --write\n"
    LIST.write_text(head + "".join(f"{h} {f}\n" for h, f in sorted(listed + new, key=lambda x: FILES.index(x[1]))))
    print(f"added {len(new)}")
    sys.exit(0)
ok(not new, f"not in config/hypr-shipped.txt (run this with --write): {new}")

# the block of install.sh itself, on a tree without any history
text = (ROOT / "install.sh").read_text()
block = re.search(r"^once_shipped\(\).*?^fi\n", text, re.M | re.S)
ok(block, "install.sh has the block")
if block and listed:
    with tempfile.TemporaryDirectory() as tmp:
        root, home = pathlib.Path(tmp) / "root", pathlib.Path(tmp) / "home/.config/hypr"
        shutil.copytree(ROOT / "config/hypr", root / "config/hypr")
        shutil.copy(LIST, root / "config")
        home.mkdir(parents=True)
        (home / "hyprland.lua").write_text("-- mine\n")
        # what is shipped now stands in for an old version; the tree then gets a newer one
        for f in FILES:
            shutil.copy(root / "config/hypr" / f, home / f)
            with open(root / "config/hypr" / f, "a") as out:
                out.write("-- newer\n")
        with open(home / "input.lua", "a") as out:
            out.write("-- mine\n")
        r = subprocess.run(["bash", "-euo", "pipefail", "-c", "info() { echo \"$*\"; }\n" + block.group(0)], capture_output=True, text=True,
                           env=dict(os.environ, ROOT=str(root), TARGET=str(home.parent.parent), SKIP_HYPR="1"))
        ok(r.returncode == 0, "the block runs: " + r.stderr)
        for f in ("environment.lua", "keybinds.lua"):
            ok((home / f).read_text().endswith("-- newer\n"), f"{f}, never edited, is brought up to date")
        ok((home / "input.lua").read_text().endswith("-- mine\n"), "an edited file stays")
        ok((home / "hyprland.lua").read_text() == "-- mine\n", "hyprland.lua stays")

print("hypr shipped:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

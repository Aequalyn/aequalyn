#!/usr/bin/env python3
"""python3 tests/test_themes_remove.py -- aequalyn-themes remove deletes a user theme, and nothing outside."""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


with tempfile.TemporaryDirectory() as tmp:
    home = pathlib.Path(tmp) / "home"
    themes = home / ".config/aequalyn/themes"
    (themes / "mine").mkdir(parents=True)
    (home / "victim").mkdir()
    (home / "victim/keep").write_text("keep")
    (themes / "link").symlink_to(home / "victim")
    env = dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(home / ".config"), PATH="/usr/bin:/bin")

    def remove(theme_id):
        return subprocess.run(["bash", str(ROOT / "bin/aequalyn-themes"), "remove", theme_id],
                              env=env, capture_output=True, text=True, timeout=30)

    for bad in ("../../victim", "..", ".", "mine/../../victim", "", "/etc", "link"):
        r = remove(bad)
        ok(r.returncode != 0, f"remove {bad!r} is refused: {r.stdout}{r.stderr}")
    ok((home / "victim/keep").is_file(), "nothing outside the themes folder is deleted")
    ok(remove("mine").returncode == 0 and not (themes / "mine").exists(), "a user theme is removed")

print(f"themes remove: {fails} failures")
sys.exit(1 if fails else 0)

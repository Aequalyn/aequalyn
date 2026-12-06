#!/usr/bin/env python3
"""python3 tests/test_launch.py -- aequalyn-launch and the web apps: a web app starts from the dock.

The dock, the launcher and the programs menu start every app through aequalyn-launch, which gives a
Chromium or Electron app its options on a screen scaled below 1. aequalyn-webapp mentions chromium,
and once took those options in front of its own subcommand ("unknown command: --ozone-platform=x11"),
so no web app opened from the dock. Its browser goes through aequalyn-launch instead.
"""
import importlib.util, pathlib, sys
from importlib.machinery import SourceFileLoader

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


loader = SourceFileLoader("launch", str(ROOT / "bin/aequalyn-launch"))
spec = importlib.util.spec_from_loader("launch", loader)
launch = importlib.util.module_from_spec(spec)
loader.exec_module(launch)

for cmd in ("aequalyn-webapp", "/usr/share/aequalyn/bin/aequalyn-webapp", "aequalyn-game"):
    ok(launch.is_chromium(cmd) is False, f"{cmd} is Aequalyn's own command, never given Chromium's options")
ok(launch.is_chromium("discord") is True, "a known Electron app still is one")

webapp = (ROOT / "bin/aequalyn-webapp").read_text()
ok('HOME / ".local/bin/aequalyn-launch"' in webapp and 'cmd = [str(launcher), "--", *cmd]' in webapp,
   "aequalyn-webapp starts its browser through aequalyn-launch")

loader = SourceFileLoader("webapp", str(ROOT / "bin/aequalyn-webapp"))
spec = importlib.util.spec_from_loader("webapp", loader)
wa = importlib.util.module_from_spec(spec)
loader.exec_module(wa)
app = {"name": "Reddit", "slug": "reddit", "url": "https://www.reddit.com/"}
cmd = wa.launch_command(app, "chromium")
ok(f"--user-data-dir={wa.chromium_profile(app, 'chromium')}" in cmd,
   "a Chromium web app runs in its own profile, so the browser's windows never share its process or class")
ok("--class=aequalyn-webapp-reddit" in cmd, "and wears its own class under X11")
ok(wa.chromium_app_class({"url": "https://github.com/settings/profile"}, "chromium")
   == "chrome-github.com__settings_profile-Default", "Chromium's Wayland app id carries the URL's path")
import tempfile
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    src = tmp / "main/Default"
    (src / "IndexedDB/https_www.reddit.com_0.indexeddb.leveldb").mkdir(parents=True)
    (src / "IndexedDB/https_other.com_0.indexeddb.leveldb").mkdir(parents=True)
    (src / "Local Storage/leveldb").mkdir(parents=True)
    (src / "Local Storage/leveldb/LOCK").write_text("")
    import sqlite3
    with sqlite3.connect(str(src / "Cookies")) as c:
        c.execute("create table cookies (host_key text)"); c.execute("insert into cookies values ('.reddit.com')")
    wa.CHROMIUM_PROFILE_BASE = tmp / "apps"
    wa.CHROMIUM_USER_DATA["chromium"] = tmp / "main"
    wa.seed_chromium_profile(app, "chromium")
    dst = wa.chromium_profile(app, "chromium") / "Default"
    with sqlite3.connect(str(dst / "Cookies")) as c:
        ok(c.execute("select host_key from cookies").fetchall() == [(".reddit.com",)], "its first launch takes the browser's cookies")
    ok((dst / "IndexedDB/https_www.reddit.com_0.indexeddb.leveldb").is_dir()
       and not (dst / "IndexedDB/https_other.com_0.indexeddb.leveldb").exists(), "and only its own site's IndexedDB")
    ok((dst / "Local Storage/leveldb").is_dir() and not (dst / "Local Storage/leveldb/LOCK").exists(),
       "and the local storage, without the browser's lock")
    (dst / "Cookies").unlink()
    wa.seed_chromium_profile(app, "chromium")
    ok(not (dst / "Cookies").exists(), "but only once: a profile it already has is left alone")

print("launch:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

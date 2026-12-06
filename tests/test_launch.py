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
ok(not any(x.startswith(("--class", "--name")) for x in cmd),
   "a Chromium web app passes no --class, which the browser's own windows would wear")

print("launch:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

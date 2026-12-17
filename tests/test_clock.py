#!/usr/bin/env python3
"""python3 tests/test_clock.py -- aequalyn-clock's checks, without touching the clock."""
import importlib.util, json, pathlib, subprocess, sys
from importlib.machinery import SourceFileLoader

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent.parent
loader = SourceFileLoader("clock", str(ROOT / "bin/aequalyn-clock"))
clock = importlib.util.module_from_spec(importlib.util.spec_from_loader("clock", loader))
loader.exec_module(clock)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


ok(clock.clean({"zone": "Europe/Bucharest"}) == {"zone": "Europe/Bucharest"}, "a zone of the list")
ok(clock.clean({"zone": "UTC+2"}) == {"zone": "Etc/GMT-2"} and clock.offset("Etc/GMT-2") == 120, "UTC+2 is two hours ahead")
ok(clock.clean({"zone": "-5"}) == {"zone": "Etc/GMT+5"} and clock.offset("Etc/GMT+5") == -300, "and -5 five behind")
ok(clock.clean({"zone": "utc"}) == {"zone": "UTC"} and clock.clean({"zone": "UTC+0"}) == {"zone": "UTC"}, "plain UTC")
for bad in ("../../etc/passwd", "Europe/Nowhere", "UTC+99", "", "Europe/Paris; id", "-h", "/etc/localtime"):
    ok(isinstance(clock.clean({"zone": bad}), str), f"refused: {bad!r}")
ok(clock.clean({"auto": True}) == {"auto": True} and isinstance(clock.clean({"auto": "yes"}), str), "on or off only")
ok(clock.clean({"time": "2026-12-31 18:30"}) == {"time": "2026-12-31 18:30"}, "a date and time")
for bad in ("2026-13-01 10:00", "now", "1999-01-01 00:00", "2026-12-31 18:30; id"):
    ok(isinstance(clock.clean({"time": bad}), str), f"refused: {bad!r}")
ok(isinstance(clock.clean({"zone": "UTC", "auto": True}), str) and isinstance(clock.clean([]), str), "one choice at a time")
names = {z["zone"]: z["offset"] for z in clock.zones()}
ok(len(names) > 400 and "Europe/Amsterdam" in names and names["Asia/Kolkata"] == 330 and not any(n.startswith(("posix", "right", "Etc")) for n in names), "the list of zones")
r = subprocess.run([sys.executable, str(ROOT / "bin/aequalyn-clock"), "gate-apply"], capture_output=True, text=True)
ok(r.returncode == 1 and "root" in json.loads(r.stdout)["error"], "the root half refuses anyone else")
plugins = ROOT.parent / "aequalyn-shell/variants"
for v in ("hyprland", "niri", "labwc"):
    f = plugins / v / "Plugins.js"
    if f.exists():
        ok('"/usr/local/bin/aequalyn-clock", "gate-apply"' in f.read_text(), f"{v}: the gate knows the command")
print("clock:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""python3 tests/test_firmware.py -- aequalyn-firmware: what is offered, what stops an install, and how one ends.

fwupd itself is not needed: fwupdmgr, gdbus and systemd-inhibit are small scripts in a temp dir
that answer as the real ones do."""
import importlib.machinery, importlib.util, json, os, pathlib, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "bin/aequalyn-firmware"
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("firmware", str(TOOL))
F = importlib.util.module_from_spec(importlib.util.spec_from_loader("firmware", loader))
loader.exec_module(F)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


# ---- what is offered -------------------------------------------------------------------------
GOOD = ["trusted-payload", "trusted-metadata", "is-upgrade"]
def rel(flags=GOOD, **k): return {"Version": "2.0", "Flags": list(flags), **k}
ok(F.offered({"Releases": [rel()]}), "a trusted upgrade is offered")
for bad in ("is-community", "is-alternate-branch", "blocked-version", "blocked-approval"):
    ok(not F.offered({"Releases": [rel(GOOD + [bad])]}), f"{bad} is not offered")
for gone in GOOD:
    ok(not F.offered({"Releases": [rel([g for g in GOOD if g != gone])]}), f"without {gone} it is not offered")
ok(not F.offered({"Releases": [rel(["is-downgrade"]), rel()]}), "only the one fwupd would install counts")
ok(not F.offered({}) and not F.offered({"Releases": []}), "nothing to offer")

ID = "a" * 40
def dev(**k): return {"DeviceId": ID, "Name": "Webcam", "Version": "1.0", "Flags": ["updatable", "supported"], **k}
d = F.device(dev(Flags=["updatable", "needs-reboot", "affects-fde"]),
             {ID: {"Releases": [rel(InstallDuration=61, Urgency="critical", Description="<p>A &amp; B</p><ul><li>c\n d</li></ul>")]}})
ok(d["update"] == {"version": "2.0", "text": "A & B\n• c d", "urgent": True, "minutes": 2, "after": "restart",
                   "keys": True, "usable": False}, f"an update in words: {d['update']}")
ok(d["blocked"] == "" and d["restart"] == "", "nothing in its way")
d = F.device(dev(Flags=["updatable-hidden"], Problems=["require-ac-power"]), {ID: {"Releases": [rel()]}})
ok(d["blocked"] == "Plug in the charger first", "fwupd's own reason")
ok(F.device(dev(Flags=["updatable-hidden"], Problems=["new-one"]), {ID: {"Releases": [rel()]}})["blocked"], "an unknown reason stops it too")
d = F.device(dev(UpdateState=4), {ID: {"Releases": [rel()]}})
ok(d["restart"] == "restart" and not d["update"], "one that waits for a restart is not offered again")
ok(F.device(dev(UpdateState=1, Flags=["updatable", "needs-shutdown"]), {})["restart"] == "off", "one that waits for turning off")
ok(F.device(dev(UpdateState=3, UpdateError="broke"), {})["failed"] == "broke", "what failed last time")

# ---- signals ---------------------------------------------------------------------------------
d = {"percent": 5, "asks": ""}
ok(F.heard("/: org.freedesktop.DBus.Properties.PropertiesChanged ('org.freedesktop.fwupd', {'Percentage': <uint32 40>}, @as [])", d)
   and d["percent"] == 40, "the percent")
ok(not F.heard("/: x.PropertiesChanged ('x', {'Percentage': <uint32 7>}, @as [])", d) and d["percent"] == 40, "it never goes back")
ok(not F.heard("/: x.PropertiesChanged ('x', {'Percentage': <uint32 101>}, @as [])", d), "101 means not known")
F.heard("/: org.freedesktop.fwupd.DeviceRequest ({'UpdateMessage': <\"Don't stop, press \\\"A\\\"\">, 'RequestKind': <uint32 2>},)", d)
ok(d["asks"] == "Don't stop, press \"A\"", f"what the device asks for: {d['asks']}")

# ---- power -----------------------------------------------------------------------------------
def supplies(**s):
    F.POWER = pathlib.Path(tempfile.mkdtemp(prefix="aq-fw-"))
    for name, files in s.items():
        (F.POWER / name).mkdir()
        for k, v in files.items():
            (F.POWER / name / k).write_text(v + "\n")
BAT = {"type": "Battery", "capacity": "60", "status": "Discharging"}
supplies(); ok(F.power_problem() == "", "a computer without a battery")
supplies(AC={"type": "Mains", "online": "0"}, BAT0=BAT); ok("charger" in F.power_problem(), "on battery")
supplies(AC={"type": "Mains", "online": "1"}, BAT0=BAT); ok(F.power_problem() == "", "plugged in")
supplies(AC={"type": "Mains", "online": "1"}, BAT0={**BAT, "capacity": "19"}); ok("too low" in F.power_problem(), "plugged in and nearly empty")
supplies(AC={"type": "Mains", "online": "0"}, C1={"type": "USB", "online": "1"}, BAT0=BAT); ok(F.power_problem() == "", "a USB-C charger")
supplies(BAT0=BAT); ok("charger" in F.power_problem(), "no charger to see, and it drains")
supplies(BAT0={**BAT, "status": "Charging"}); ok(F.power_problem() == "", "no charger to see, and it charges")
supplies(mouse={**BAT, "scope": "Device", "capacity": "3"}); ok(F.power_problem() == "", "a mouse's battery is not the computer's")

# ---- the whole way ---------------------------------------------------------------------------
T = pathlib.Path(tempfile.mkdtemp(prefix="aq-fw-"))
(T / "bin").mkdir(); (T / "run").mkdir(); (T / "power").mkdir()
def script(name, text):
    p = T / "bin" / name
    p.write_text(text); p.chmod(0o755)
script("fwupdmgr", f"""#!{sys.executable}
import json, os, pathlib, sys, time
T = pathlib.Path({str(T)!r}); a = sys.argv[1:]; mode = (T / "mode").read_text()
open(T / "calls", "a").write(" ".join(a) + "\\n")
def say(d, code=0): print(json.dumps(d)); sys.exit(code)
def err(code, text): say({{"Error": {{"Domain": "FwupdError", "Code": code, "Message": text}}}}, 1)
done = (T / "done").exists()
dev = {{"DeviceId": "{ID}", "Name": "Webcam", "Version": "2.0" if done and mode != "restart" else "1.0", "Flags": ["updatable", "supported"]}}
if done: dev["UpdateState"] = 4 if mode == "restart" else 2
if a[0] == "get-remotes": say({{"Remotes": [{{"Id": "lvfs", "Kind": "download", "Enabled": mode != "nolist"}}]}})
if a[0] == "refresh":
    if mode == "offline": err(21, "Could not resolve host")
    sys.exit(2)
if a[0] == "get-devices": say({{"Devices": [dev, {{"DeviceId": "{'b' * 40}", "Name": "Disk", "Flags": ["internal"]}}]}})
if a[0] == "get-updates":
    say({{"Devices": [] if done else [{{**dev, "Releases": [{{"Version": "2.0", "Flags": {GOOD!r}}}]}}]}})
if a[0] == "update":
    time.sleep(0.6)
    if mode == "denied": err(4, "Failed to obtain auth")
    if mode == "hands": err(16, "Hold its button while you plug it in")
    if mode == "nothing": sys.exit(0)
    (T / "done").touch(); sys.exit(0)
""")
script("gdbus", "#!/bin/sh\necho \"/: x.PropertiesChanged ('x', {'Percentage': <uint32 30>}, @as [])\"\nexec sleep 20\n")
script("systemd-inhibit", f"#!/bin/sh\necho \"$@\" >> {T}/kept\n[ -e {T}/refuse ] && exit 1\n"
       "while :; do case \"$1\" in --*) shift;; *) break;; esac; done\nexec \"$@\"\n")
env = {**os.environ, "PATH": f"{T}/bin:{os.environ['PATH']}", "XDG_RUNTIME_DIR": str(T / "run"), "AEQUALYN_POWER": str(T / "power")}


def tool(*a):
    r = subprocess.run([sys.executable, str(TOOL), *a], capture_output=True, text=True, env=env, timeout=40)
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {"broken": r.stdout + r.stderr}


def go(mode):
    """An install in this mode: what it answered, whether it was seen running, and how it ended"""
    (T / "mode").write_text(mode); (T / "done").unlink(missing_ok=True)
    began, ran = tool("install", ID, "2.0"), False
    for _ in range(80):
        s = tool("state")
        ran = ran or (s["running"] and s["last"]["percent"] == 30)
        if not s["running"]:
            break
        time.sleep(0.05)
    return began, ran, s["last"]


(T / "mode").write_text("fine")
s = tool("state")
ok(s == {"ok": True, "installed": True, "running": False, "power": "", "last": None}, f"nothing yet: {s}")
ok(not (T / "calls").exists(), "the state alone asks fwupd nothing")
c = tool("check")
ok(c["ok"] and [x["name"] for x in c["devices"]] == ["Webcam"] and c["devices"][0]["update"]["version"] == "2.0" and not c["warning"], f"check: {c}")
(T / "mode").write_text("offline"); c = tool("check")
ok(c["ok"] and c["warning"] == "The internet can't be reached" and c["devices"], "without the internet the old list still counts")
(T / "mode").write_text("nolist"); ok("LVFS" in tool("check")["warning"], "the list is turned off")

began, ran, last = go("fine")
ok(began == {"ok": True} and ran and last["done"] and not last["error"] and last["percent"] == 100 and not last["restart"], f"it went well: {began} {ran} {last}")
kept = (T / "kept").read_text()
ok("--what=shutdown:sleep:handle-lid-switch" in kept and "--mode=block" in kept, "the computer is kept awake")
calls = [c for c in (T / "calls").read_text().splitlines() if c.startswith("update")]
ok(len(calls) == 1 and ID in calls[0] and "--no-unreported-check" in calls[0], f"one install, no report: {calls}")
ok(not any(w in (T / "calls").read_text() for w in ("--force", "--allow", "--no-safety")), "nothing is forced")
ok("not offered" in tool("install", ID, "2.0")["error"], "not twice")
ok(go("restart")[2]["restart"] == "restart", "it waits for a restart")
ok(go("denied")[2]["error"] == "It was not allowed", "not allowed")
ok(go("hands")[2]["error"] == "Hold its button while you plug it in", "what the device needs, in its maker's words")
ok(go("nothing")[2]["error"], "one that changed nothing is not called done")

(T / "mode").write_text("fine"); (T / "done").unlink(missing_ok=True); (T / "calls").unlink()
ok("not offered" in tool("install", ID, "3.0")["error"], "another version than offered")
ok("not a device" in tool("install", "--force", "2.0")["error"], "a flag is not a device")
(T / "power/BAT0").mkdir()
for k, v in BAT.items(): (T / "power/BAT0" / k).write_text(v)
ok("charger" in tool("install", ID, "2.0")["error"], "not on battery")
(T / "power/BAT0/status").write_text("Charging")
(T / "refuse").touch()
ok("awake" in tool("install", ID, "2.0")["error"], "not when it may fall asleep")
(T / "refuse").unlink()
ok("update " + ID not in (T / "calls").read_text(), "none of these reached fwupd's install")

ok(tool("install", ID, "2.0") == {"ok": True}, "it begins")
ok("Another" in tool("install", ID, "2.0")["error"] and "Another" in tool("check")["error"], "one at a time")
subprocess.run(["pkill", "-KILL", "-f", f"_write {ID} 2.0"])
time.sleep(0.2); s = tool("state")
ok(not s["running"] and s["last"]["done"] and "not known" in s["last"]["error"], f"cut off: {s}")
script("fwupdmgr", ""); (T / "bin/fwupdmgr").unlink()
if not any((pathlib.Path(p) / "fwupdmgr").exists() for p in os.environ["PATH"].split(":")):
    ok(tool("state")["installed"] is False and "not installed" in tool("check")["error"], "without fwupd")

print("test_firmware:", "FAILED" if fails else "ok", fails or "")
sys.exit(bool(fails))

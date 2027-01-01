#!/usr/bin/env python3
"""aequalyn-windows, -today and -lost-check, with stand-in folders and a stand-in niri."""
import json, os, pathlib, subprocess, sys, tempfile, time
from importlib.machinery import SourceFileLoader

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = count = 0


def ok(cond, what):
    global fails, count
    count += 1
    if not cond:
        fails += 1
        print("FAIL", what)


td = tempfile.TemporaryDirectory()
T = pathlib.Path(td.name)
os.environ.update(HOME=str(T), XDG_CONFIG_HOME=str(T / "c"), XDG_STATE_HOME=str(T / "s"), XDG_DATA_HOME=str(T / "d"), XDG_DATA_DIRS=str(T / "none"),
                  AEQUALYN_COMPOSITOR="niri")
apps = T / "d/applications"
apps.mkdir(parents=True); (T / "c/aequalyn").mkdir(parents=True); (T / "s/aequalyn").mkdir(parents=True)
for app, name, more in (("firefox", "Firefox", ""), ("kitty", "kitty", ""), ("org.gnome.Evince", "Evince", ""), ("top", "top", "Terminal=true\n")):
    (apps / (app + ".desktop")).write_text("[Desktop Entry]\nType=Application\nName=%s\nExec=%s %%U\n%s" % (name, app, more))
sys.dont_write_bytecode = True
W = SourceFileLoader("windows", str(ROOT / "bin/aequalyn-windows")).load_module()
S = W.startup


class Fake:
    def __init__(self, wins, spaces):
        self.w, self.s = wins, spaces

    def ask(self, what):
        return {"Workspaces": self.s, "Windows": [{"id": w["id"], "workspace_id": w["ws"]} for w in self.w]}[what]

    def screens(self):
        return [{"name": "eDP-1", "model": "Panel", "x": 0, "y": 0}]

    def windows(self):
        return self.w

    slot = staticmethod(S.Niri.slot)


win = lambda i, cls, ws, pid=0: {"id": i, "class": cls, "pid": pid, "title": "t", "ws": ws}
spaces = [{"id": 71, "output": "eDP-1", "idx": 1, "name": "1"}, {"id": 72, "output": "eDP-1", "idx": 2, "name": "3 eDP-1"}]
got = W.gather("niri", Fake([win(1, "firefox", 71, 50), win(2, "Firefox", 71, 50), win(3, "kitty", 72, 51), win(4, "kitty", 72, 52), win(5, "org.quickshell", 71),
                             win(6, "unknown-thing", 71), win(7, "steam_app_1", 71), win(8, "", 71)], spaces))
ok([(e["app"], e["workspace"], e["screen"], e["model"]) for e in got] == [("firefox", 1, "eDP-1", "Panel"), ("kitty", 3, "eDP-1", "Panel"), ("kitty", 3, "eDP-1", "Panel")],
   "installed apps once a process, on their own workspace: %s" % got)

# --- hyprland: the number a workspace has on its own screen, not its id
real = S.run_json
S.run_json = lambda cmd: {"workspaces": [{"id": 1, "monitor": "A"}, {"id": 2, "monitor": "A"}, {"id": 11, "monitor": "B"}, {"id": 12, "monitor": "B"}, {"id": -98, "monitor": "A"}],
                          "clients": [{"address": "x", "workspace": {"id": 12}}, {"address": "y", "workspace": {"id": 1}}, {"address": "z", "workspace": {"id": -98}}]}[cmd[1]]
ok(W.places("hyprland", None) == {"x": ("B", 2), "y": ("A", 1)}, "hyprland's places: %s" % W.places("hyprland", None))
S.run_json = real

# --- what start-up makes of it
f = T / "s/aequalyn/windows.json"
doc = T / "a b.pdf"; doc.write_text("x")
f.write_text(json.dumps([{"app": "firefox", "workspace": 44, "screen": "eDP-1"}, {"app": "../x"}, {"app": ".hid"}, 7, {"app": "org.gnome.Evince", "workspace": 2, "file": str(doc)},
                         {"app": "kitty", "file": "/gone"}]))
ok(S.remembered() == [], "nothing while it is turned off")
(T / "c/aequalyn/settings.json").write_text(json.dumps({"plugins": ["bar", "windowMemory"]}))
r = S.remembered()
ok([(e["app"], e["workspace"], e["file"]) for e in r] == [("firefox", 10, ""), ("org.gnome.Evince", 2, str(doc)), ("kitty", 1, "")], "only what is safe to open: %s" % r)
f.write_text("{broken"); ok(S.remembered() == [], "a broken file is no list")
tool = [sys.executable, str(ROOT / "bin/aequalyn-windows")]
subprocess.run([*tool, "forget"], check=True); ok(json.loads(f.read_text()) == [], "forgotten")

# --- today
down = T / "Downloads"; shots = T / "Pictures/Screenshots"
down.mkdir(); shots.mkdir(parents=True)
(down / "new.zip").write_text("x"); (down / "half.part").write_text("x"); (shots / "Aequalyn-1.png").write_text("x")
now = int(time.time())
(T / "s/aequalyn-clipscape").mkdir(parents=True)
(T / "s/aequalyn-clipscape/history.json").write_text(json.dumps({"clips": [
    {"kind": "text", "text": "hello\n there", "at": now * 1000}, {"kind": "text", "text": "hunter2", "secret": True, "at": now * 1000},
    {"kind": "text", "text": "old", "at": (now - 5 * 86400) * 1000}, {"kind": "image", "path": "/gone.png", "at": now * 1000}]}))
iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
(T / "d/recently-used.xbel").write_text('<?xml version="1.0"?><xbel version="1.0"><bookmark href="file://%s" visited="%s" modified="%s"/><bookmark href="file:///gone" visited="%s"/></xbel>'
                                        % (str(doc).replace(" ", "%20"), iso, iso, iso))
out = json.loads(subprocess.run([sys.executable, str(ROOT / "bin/aequalyn-today")], capture_output=True, text=True).stdout)
ok(sorted((e["kind"], e["title"]) for e in out) == [("copied", "hello there"), ("download", "new.zip"), ("opened", "a b.pdf"), ("picture", "Aequalyn-1.png")], "today: %s" % out)
ok(all("hunter2" not in json.dumps(e) for e in out), "a password is never shown")
week = json.loads(subprocess.run([sys.executable, str(ROOT / "bin/aequalyn-today"), "7"], capture_output=True, text=True).stdout)
ok(any(e["title"] == "old" for e in week), "seven days reach further")

# --- lost
L = SourceFileLoader("lost", str(ROOT / "bin/aequalyn-lost-check")).load_module()
import getpass
etc = T / "etc/sddm.conf.d"; etc.mkdir(parents=True)
ok(L.autologin(str(T)) is False, "no autologin")
(etc / "a.conf").write_text("[Autologin]\nUser=%s\nSession=x\n" % getpass.getuser()); ok(L.autologin(str(T)) is True, "autologin")
(etc / "b.conf").write_text("[Autologin]\nUser=\n"); ok(L.autologin(str(T)) is False, "a later file turns it off")
print("windows: %d checks, %d failed" % (count, fails))
sys.exit(bool(fails))

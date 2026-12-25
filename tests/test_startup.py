#!/usr/bin/env python3
"""python3 tests/test_startup.py -- aequalyn-startup: the user's apps open at login, each on its
workspace and screen; on the main screen's same workspace when their own is not plugged in.

The compositors are played by small stand-ins that answer as Hyprland and niri do."""
import importlib.util, json, os, pathlib, sys, tempfile
import xml.etree.ElementTree as ET
from importlib.machinery import SourceFileLoader

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
loader = SourceFileLoader("startup", str(ROOT / "bin/aequalyn-startup"))
st = importlib.util.module_from_spec(importlib.util.spec_from_loader("startup", loader))
loader.exec_module(st)
fails = checks = 0


def same(got, want, what):
    global fails, checks
    checks += 1
    if got != want:
        fails += 1
        print("FAIL %s\n  got  %r\n  want %r" % (what, got, want))


# ---- the settings and the screens
cfg = {"lists": {"hyprland": [{"app": "firefox", "workspace": 2, "screen": "HDMI-A-1", "model": "DELL"},
                              {"app": "kitty", "workspace": "x"}, {"app": "off", "on": False},
                              {"app": "/bin/evil"}, {"app": "../x"}, "junk"],
                 "labwc": [{"app": "foot", "workspace": 40}]}, "same": {"niri": "hyprland"}}
same([e["app"] for e in st.entries(cfg, "niri")], ["firefox", "kitty"], "niri opens Hyprland's list, without what is off or no app's name")
same([(e["app"], e["workspace"]) for e in st.entries(cfg, "labwc")], [("foot", 10)], "labwc its own")
same(st.list_of({"same": {"niri": "labwc", "labwc": "niri"}}, "niri") in st.SESSIONS, True, "a ring does not hang")
same(st.entries({}, "niri") + st.entries({"lists": []}, "niri"), [], "no settings, no apps")
lap = {"name": "eDP-1", "model": "P", "x": 1920, "y": 0}
ext = {"name": "HDMI-A-1", "model": "DELL", "x": 0, "y": 0}
where = lambda c, screens: [(e["app"], e["workspace"], e["on"]) for e in st.place(c, st.entries(c, "hyprland"), screens)]
same(where(cfg, [lap, ext]), [("firefox", 2, "HDMI-A-1"), ("kitty", 1, "eDP-1")], "plugged in: its own screen")
same(where(cfg, [lap]), [("firefox", 2, "eDP-1"), ("kitty", 1, "eDP-1")], "not plugged in: the same workspace on the main one")
same(where(dict(cfg, main={"screen": "HDMI-A-1", "model": "DELL"}), [lap, ext])[1], ("kitty", 1, "HDMI-A-1"), "the main screen can be chosen")
same(where(cfg, [lap, dict(ext, name="DP-3")])[0], ("firefox", 2, "DP-3"), "a screen on another connector is known by its model")
same(st.main_screen({}, [dict(ext, name="DP-2", x=1920), dict(ext, name="DP-1")])["name"], "DP-1", "no laptop screen: the one at the top left")

# ---- the apps
with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp, "applications", "kde"); d.mkdir(parents=True)
    os.environ["XDG_DATA_HOME"] = tmp
    (d.parent / "org.app.Thing.desktop").write_text("[Desktop Entry]\nName=Thing\nExec=env A=1 /usr/bin/thing --x \"a b\" %U\nStartupWMClass=ThingWin\n[Desktop Action n]\nExec=no\n")
    (d / "top.desktop").write_text("[Desktop Entry]\nName=Top\nExec=htop\nTerminal=true\n")
    (d.parent / "gone.desktop").write_text("[Desktop Entry]\nHidden=true\nExec=x\n")
    app = st.read_app("org.app.Thing")
    same((app["cmd"], app["classes"]), (["env", "A=1", "/usr/bin/thing", "--x", "a b"], ["ThingWin", "org.app.Thing", "Thing"]), "a desktop entry")
    same(st.read_app("kde-top")["classes"], st.TERMINALS, "a terminal program's window is the terminal's")
    same([st.read_app("gone"), st.read_app("missing")], [None, None], "one that is hidden or not there")
same(st.classes("firefox", "", ["flatpak", "run", "org.x"]), ["firefox"], "flatpak is not the window's name")


# ---- what else starts at login
with tempfile.TemporaryDirectory() as tmp:
    r = pathlib.Path(tmp); home = r / "conf"; sysd = r / "usr/systemd"; etc = r / "etc"
    def put(p, text):
        p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
    def link(p, to):
        p.parent.mkdir(parents=True, exist_ok=True); p.symlink_to(to)
    unit = lambda d, cmd, t="default.target": "[Unit]\nDescription=%s\n[Service]\nEnvironment=A=1\nExecStart=%s\n[Install]\nWantedBy=%s\n" % (d, cmd, t)
    os.environ["XDG_DATA_HOME"] = str(r / "data")
    data = r / "data/applications"
    put(data / "docker-desktop.desktop", "[Desktop Entry]\nName=Docker Desktop\nIcon=docker-desktop\nExec=/opt/docker-desktop/bin/docker-desktop\n")
    put(data / "discord.desktop", "[Desktop Entry]\nName=Discord\nExec=/usr/bin/discord\n")
    put(data / "syncthing-ui.desktop", "[Desktop Entry]\nName=Syncthing\nExec=/usr/bin/syncthing serve\n")
    put(sysd / "docker-desktop.service", unit("Docker Desktop", "/opt/docker-desktop/bin/com.docker.backend", "graphical-session.target"))
    put(sysd / "syncthing.service", unit("Sync", "/usr/bin/syncthing serve"))
    put(sysd / "pipewire.service", unit("Sound", "/usr/bin/pipewire"))
    put(sysd / "vendor.service", unit("Helper", "/usr/lib/helper"))
    put(home / "systemd/user/backup.service", unit("My backup", "/home/me/backup.sh"))
    wants = home / "systemd/user"
    link(wants / "graphical-session.target.wants/docker-desktop.service", sysd / "docker-desktop.service")
    link(wants / "default.target.wants/backup.service", wants / "backup.service")
    link(wants / "default.target.wants/pipewire.service", sysd / "pipewire.service")
    link(sysd / "default.target.wants/syncthing.service", "../syncthing.service")
    link(sysd / "default.target.wants/vendor.service", "../vendor.service")
    link(sysd / "default.target.wants/away.service", "../away.service")
    put(etc / "autostart/tray.desktop", "[Desktop Entry]\nName=Tray\nExec=tray --quiet\nNotShowIn=KDE;\n")
    put(etc / "autostart/at-spi-dbus-bus.desktop", "[Desktop Entry]\nName=A11y\nExec=/usr/lib/at-spi\n")
    put(etc / "autostart/part.desktop", "[Desktop Entry]\nName=Part\nNoDisplay=true\nExec=part\n")
    put(etc / "autostart/kde.desktop", "[Desktop Entry]\nName=K\nOnlyShowIn=KDE;\nExec=k\n")
    mine = "[Desktop Entry]\nName=Discord\nExec=/usr/bin/discord --start-minimized\n# kept\n[Other]\nHidden=x\n"
    put(home / "autostart/discord.desktop", mine)
    put(home / "hypr/aequalyn/user.lua", '-- hl.exec_cmd("no")\nhl.exec_cmd("discord --x")\nhl.bind("SUPER", function() hl.exec_cmd("steam") end)\nhl.exec_cmd("aequalyn-idle")\n')
    calls, up = [], {"default.target", "graphical-session.target"}
    class Done:
        returncode, stderr = 0, ""
        def __init__(self, out=""): self.stdout = out
    def systemctl(*a):
        if a[0] == "is-active":
            return Done("".join(("active" if u in up else "inactive") + "\n" for u in a[1:]))
        calls.append(a)
        for g in wants.glob("*.wants/" + a[-1]) if a[0] == "disable" else []:
            g.unlink()
        if a[0] == "mask": link(wants / a[1], "/dev/null")
        if a[0] == "unmask": (wants / a[1]).unlink()
        if a[0] == "enable": link(wants / "graphical-session.target.wants" / a[1], sysd / a[1])
        return Done()
    kept = (st.CONF, st.STATE, st.unit_dirs, st.autostart_dirs, st.systemctl, st.app_dirs)
    st.CONF, st.STATE, st.systemctl = str(home), str(r / "state/others.json"), systemctl
    st.unit_dirs = lambda: [str(wants), str(sysd)]
    st.autostart_dirs = lambda: [str(home / "autostart"), str(etc / "autostart")]
    st.app_dirs = lambda: [str(data)]
    seen = lambda s="hyprland": {e["key"]: e for e in st.others(s)}
    o = seen()
    dock = o["service:docker-desktop.service"]
    same((dock["name"], dock["app"], dock["icon"], dock["on"], dock["here"], dock["fixed"]), ("Docker Desktop", "docker-desktop", "docker-desktop", True, True, False), "Docker Desktop's service")
    same(sorted(k for k in o if k.startswith("service:")), ["service:backup.service", "service:docker-desktop.service", "service:syncthing.service"],
         "apps, and what the user turned on; not the system's parts")
    same(o["service:backup.service"]["name"], "My backup", "a service without an app has its own name")
    same(sorted(k for k in o if k.startswith("autostart:")), ["autostart:discord.desktop", "autostart:kde.desktop", "autostart:tray.desktop"], "entries, without the system's parts")
    same(o["autostart:tray.desktop"]["here"], False, "this session opens no entries")
    same([st.home_of(x) for x in ("/opt/a/bin/b", "/usr/lib/electron37/electron", "/usr/lib/systemd/x", "/usr/bin/a")], ["/opt/a", "", "", ""], "a shared folder is nobody's")
    same(st.program("env A=1 /usr/bin/python3.13 x.py") + st.program("/usr/bin/electron37 /usr/lib/x/app.asar"), "", "what only starts another program")
    up.add("xdg-desktop-autostart.target")
    o = seen()
    same([o["autostart:" + n + ".desktop"]["here"] for n in ("tray", "kde", "discord")], [True, False, True], "this one does, but not those of another desktop")
    lines = [e for k, e in o.items() if k.startswith("config:")]
    same([(e["name"], e["from"], e["fixed"]) for e in lines], [("Discord", "~/.config/hypr/aequalyn/user.lua", True)], "the user's own line is shown, and only that")
    same(st.own_lines("niri", 'spawn-at-startup "firefox" "-P" "x"\n// spawn-at-startup "no"\nspawn-sh-at-startup "aequalyn-session-start"'), ["firefox -P x"], "niri's")
    same(st.own_lines("labwc", "# foot &\nfoot >/dev/null 2>&1 &\nwait\n"), ["foot"], "labwc's")
    for key, how in (("service:docker-desktop.service", "disable"), ("service:syncthing.service", "mask")):
        same(st.set_other("hyprland", key, False), "", key + " off")
        same((calls[-1][0], seen()[key]["on"]), (how, False), key + ": off, and still there to turn on")
        same(st.set_other("hyprland", key, True), "", key + " on")
        same((calls[-1][0], seen()[key]["on"]), ({"disable": "enable", "mask": "unmask"}[how], True), key + ": on again")
    same(json.loads(pathlib.Path(st.STATE).read_text()), {}, "nothing is left to remember")
    st.set_other("hyprland", "autostart:discord.desktop", False)
    same(seen()["autostart:discord.desktop"]["on"], False, "the user's own entry is off")
    st.set_other("hyprland", "autostart:discord.desktop", True)
    same((home / "autostart/discord.desktop").read_text(), mine, "and comes back exactly as it was")
    st.set_other("hyprland", "autostart:tray.desktop", False)
    same((seen()["autostart:tray.desktop"]["on"], seen()["autostart:tray.desktop"]["name"]), (False, "Tray"), "the system's entry is off for this user")
    st.set_other("hyprland", "autostart:tray.desktop", True)
    same((home / "autostart/tray.desktop").exists(), False, "on again: nothing left behind")
    before = len(calls)
    same([bool(st.set_other("hyprland", k, False)) for k in ("service:pipewire.service", "service:../x.service", lines[0]["key"], "junk")], [True] * 4, "nothing else can be changed")
    same(len(calls), before, "and systemd is not even asked")
    st.CONF, st.STATE, st.unit_dirs, st.autostart_dirs, st.systemctl, st.app_dirs = kept


# ---- the windows
class Clock:
    t = 1000.0
    def time(self): return self.t
    def sleep(self, s): self.t += s


class Desk:
    """windows come up at their time; moves are written down"""
    def __init__(self, script): self.script, self.moves, self.gone = script, [], {}
    def prepare(self, wanted): pass
    def windows(self):
        now = st.time.time() - 1000
        return [w for at, till, w in self.script if at <= now < till]
    def move(self, w, screen, n): self.moves.append((w["id"], n, screen))


def desk(script, wanted):
    st.time = Clock()
    names, tokens = {}, {}
    st.start = lambda info, token, screen: tokens.setdefault(info["app"] + str(len(tokens)), token) or True
    d = Desk([(a, b, dict(w)) for a, b, w in script])
    st.token_of = lambda pid: list(tokens.values())[pid] if isinstance(pid, int) and pid < len(tokens) else ""
    st.say = lambda text: None
    st.open_and_move(d, [dict(app=a, workspace=n, on=s, info={"app": a, "classes": c}) for a, n, s, c in wanted])
    return d.moves


E = 9999
win = lambda i, c, pid=None: {"id": i, "class": c, "pid": pid}
same(desk([(0, E, win(1, "ff")), (3, E, win(2, "FF"))], [("ff", 2, "A", ["ff"])]), [(2, 2, "A")], "a window that was there stays; the case of its name is no matter")
same(desk([(1, E, win(1, "kitty", 1)), (2, E, win(2, "kitty", 0))], [("kitty", 1, "A", ["kitty"]), ("kitty", 5, "B", ["kitty"])]),
     [(1, 5, "B"), (2, 1, "A")], "two of the same app, each by its own mark")
same(desk([(1, E, win(1, "ff", 0)), (2, E, win(2, "ff", 0))], [("ff", 1, "A", ["ff"]), ("ff", 3, "A", ["ff"])]),
     [(1, 1, "A"), (2, 3, "A")], "an app whose second start opens in the first one's program")
same(desk([(1, 4, win(1, "Discord")), (5, E, win(2, "discord"))], [("discord", 4, "A", ["discord"])]),
     [(1, 4, "A"), (2, 4, "A")], "the window behind a splash goes there too")
same(desk([(1, E, win(1, "ff")), (5, E, win(2, "ff"))], [("ff", 4, "A", ["ff"])]), [(1, 4, "A")], "a second window the user opens is left alone")
same(desk([(1, E, win(1, "other"))], [("ff", 4, "A", ["ff"])]), [], "someone else's window is left alone")
same(desk([(1, 3, win(1, "ff")), (40, E, win(2, "ff"))], [("ff", 4, "A", ["ff"])]), [(1, 4, "A")], "and one opened long after")

# ---- Hyprland: workspaces.lua gives each screen ten; the bar numbers them per screen
h, ran = st.Hyprland(), []
state = [{"id": i, "monitor": "eDP-1" if i <= 10 else "HDMI-A-1"} for i in range(1, 21)] + [{"id": -98, "monitor": "eDP-1"}]
st.run_json = lambda cmd: state if "workspaces" in cmd else None
same([h.workspace("eDP-1", 3), h.workspace("HDMI-A-1", 3), h.workspace("DP-9", 2)], [(3, True), (13, True), (21, False)], "the n-th of each screen")
st.subprocess = type("P", (), {"run": staticmethod(lambda cmd, **k: ran.append(cmd)), "DEVNULL": -3})
h.move({"id": "0xab"}, "HDMI-A-1", 2)
same(ran[0], ["hyprctl", "eval", 'hl.dispatch(hl.dsp.window.move({ workspace = "12", window = "address:0xab", follow = false }))'], "moved without following")


# ---- niri
class FakeNiri(st.Niri):
    """as niri does: a name is used once, the empty workspace at the end comes back only on the focused screen"""
    def __init__(self, ws): self.ws, self.focus, self.moved, self.next = ws, "eDP-1", [], 100
    def ask(self, r):
        if r == "Workspaces": return [dict(w, is_focused=w["output"] == "eDP-1" and w["idx"] == 1) for w in self.ws]
        name, a = next(iter(r["Action"].items()))
        if name == "FocusMonitor": self.focus = a["output"]
        if name == "FocusWorkspace": self.focus = next(w["output"] for w in self.ws if w["id"] == a["reference"]["Id"])
        if name == "MoveWindowToWorkspace": self.moved.append((a["window_id"], a["reference"]["Id"], a["focus"]))
        if name == "SetWorkspaceName" and not any(w["name"] == a["name"] for w in self.ws):
            w = next(w for w in self.ws if w["id"] == a["workspace"]["Id"])
            w["name"] = a["name"]
            if w["output"] == self.focus and w["idx"] == max(x["idx"] for x in self.ws if x["output"] == w["output"]):
                self.next += 1
                self.ws.append({"id": self.next, "idx": w["idx"] + 1, "output": w["output"], "name": None})
        return "Handled"


st.time = Clock()
n = FakeNiri([{"id": i, "idx": i, "output": "eDP-1", "name": str(i)} for i in range(1, 6)] + [{"id": 6, "idx": 6, "output": "eDP-1", "name": None}]
             + [{"id": 20, "idx": 1, "output": "HDMI-A-1", "name": None}])
n.prepare([{"on": "HDMI-A-1", "workspace": 3}, {"on": "eDP-1", "workspace": 7}])
same([w["name"] for w in n.of("HDMI-A-1")][:3], ["1 HDMI-A-1", "2 HDMI-A-1", "3 HDMI-A-1"], "missing workspaces are made, named as the shell names them")
same([n.slot(w) for w in n.of("eDP-1")], [1, 2, 3, 4, 5, 6, 7, 0], "and those above the bar's count")
same(n.focus, "eDP-1", "the focus goes back")
n.move({"id": 7}, "HDMI-A-1", 3)
same(n.moved, [(7, n.of("HDMI-A-1")[2]["id"], False)], "a window goes to the numbered one, without following")
begin = st.time.t
n.prepare([{"on": "eDP-1", "workspace": 2}])
same(st.time.t - begin < 2, True, "nothing to wait for when they are there")

# ---- labwc
apps = [dict(app=a, workspace=w, on=s, info={"classes": c}) for a, w, s, c in
        [("ff", 2, "HDMI-A-1", ["ff", "Fire*fox"]), ("kitty", 1, "eDP-1", ["kitty"]), ("kitty", 9, "eDP-1", ["Kitty"])]]
wave, rest = st.split_wave(apps)
same(([e["app"] for e in wave], [e["workspace"] for e in rest]), (["ff", "kitty"], [9]), "the same app twice opens one after the other")
for before in ("<labwc_config>\n  <windowRules />\n</labwc_config>\n", "<labwc_config>\n  <core/>\n</labwc_config>\n",
               '<labwc_config>\n  <windowRules>\n    <windowRule identifier="mine" skipTaskbar="yes" />\n  </windowRules>\n</labwc_config>\n'):
    text = st.put_rules(before, st.rules_xml(wave, 5))
    rules = ET.fromstring(text.encode()).findall("windowRules/windowRule")
    ours = [r for r in rules if r.get("identifier") != "mine"]
    same([(r.get("identifier"), [(a.get("name"), a.get("output") or a.get("to")) for a in r]) for r in ours],
         [("ff", [("MoveToOutput", "HDMI-A-1"), ("SendToDesktop", "2")]), ("Fire\\*fox", [("MoveToOutput", "HDMI-A-1"), ("SendToDesktop", "2")]),
          ("kitty", [("MoveToOutput", "eDP-1"), ("SendToDesktop", "1")])], "the rules")
    same(st.put_rules(text, st.rules_xml(wave, 5)), text, "put in twice, they are there once")
    after = st.put_rules(text, "")
    same([st.RULES[0] in after, "mine" in after, len(ET.fromstring(after.encode()).findall("windowRules/windowRule"))],
         [False, "mine" in before, int("mine" in before)], "taken out, and the user's own stay")

with tempfile.TemporaryDirectory() as tmp:
    st.RC = os.path.join(tmp, "rc.xml")
    plain = '<labwc_config>\n  <desktops number="4">\n  </desktops>\n  <windowRules />\n</labwc_config>\n'
    pathlib.Path(st.RC).write_text(plain)
    lab, ran = st.Labwc(), []
    st.subprocess.run = staticmethod(lambda cmd, **k: ran.append(cmd))
    lab.rules(wave); lab.rules(wave)
    same(ran, [["labwc", "--reconfigure"]], "read again only when something changed")
    pathlib.Path(st.RC).write_text(plain)       # the shell writes it whole as it starts
    lab.rules(wave)
    same((len(ran), st.RULES[0] in pathlib.Path(st.RC).read_text()), (2, True), "rules wiped meanwhile are put back")
    st.write_rules("")
    same(pathlib.Path(st.RC).read_text(), plain, "and at the end the file is as it was")
    same(st.rules_xml(rest, lab.count()).count('to="4"'), 1, "a workspace labwc does not have: its last one")

print("%d of %d failed" % (fails, checks) if fails else "startup: %d ok" % checks)
sys.exit(1 if fails else 0)

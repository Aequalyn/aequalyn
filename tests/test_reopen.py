#!/usr/bin/env python3
"""python3 tests/test_reopen.py -- what aequalyn-reopen opens again after a theme change, and what it leaves alone"""
import json, os, pathlib, struct, subprocess, sys, tempfile, time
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
os.environ.update(HOME=str(T), XDG_CONFIG_HOME=str(T / "c"), XDG_STATE_HOME=str(T / "s"), AEQUALYN_QS_CONFIG=str(T / "qs"), AEQUALYN_COMPOSITOR="niri")
(T / "c/aequalyn").mkdir(parents=True); (T / "qs").mkdir()
sys.dont_write_bytecode = True
M = SourceFileLoader("reopen", str(ROOT / "bin/aequalyn-reopen")).load_module()


def settings(look=None, wall=None, theme="theme:x"):
    (T / "c/aequalyn/settings.json").write_text(json.dumps({"appearance": look or {}, "wallpaper": {"mode": wall}}))
    (T / "qs/theme.conf").write_text(theme)


# --- a browser's arguments
A = M.session_args
ok(A([]) == [] and A(["https://a.b"]) == [], "a page it was started with is not opened twice")
ok(A(["--profile", "/p", "--no-remote", "x.html"]) == ["--profile", "/p", "--no-remote"], "its profile is kept")
ok(A(["--private-window"]) is None and A(["--kiosk", "x"]) is None, "private and kiosk windows are not repeated")

# --- a viewer's document
(T / "a b.pdf").write_text("x"); (T / "c.pdf").write_text("x")
ev, ink = M.APPS["Evince"], M.APPS["Inkscape"]
ok(M.document(ev, ["a b.pdf"], str(T), "a b.pdf — Report") == [str(T / "a b.pdf")], "the file it shows")
ok(M.document(ev, ["file://%s" % (T / "c.pdf")], "/", "c.pdf") == [str(T / "c.pdf")], "given as an address")
ok(M.document(ev, ["a b.pdf"], str(T), "c.pdf") is None, "another file is on now")
ok(M.document(ev, ["gone.pdf"], str(T), "gone.pdf") is None, "a file that is gone")
ok(M.document(ev, ["a b.pdf", "c.pdf"], str(T), "c.pdf") is None, "more than one")
ok(M.document(ev, ["--gapplication-service"], "/", "Document Viewer") == [], "nothing open")
ok(M.document(ev, [], "/", "c.pdf") is None, "opened from inside")
ok(M.document(ink, [], "/", "New document 1 - Inkscape") is None, "a new drawing is never closed")
ok(M.document(M.APPS["GIMP"], [], "/", "*[Untitled]-1.0 (RGB color) – GIMP") is None, "nor a picture being made")

# --- the saved session
def lz4(b):
    out, n = bytearray(), len(b)
    out.append(0xF0); n -= 15
    while n >= 255:
        out.append(255); n -= 255
    out.append(n)
    return bytes(out) + b
prof = T / "prof"; (prof / "sessionstore-backups").mkdir(parents=True)
for wins in (0, 1, 2):
    text = json.dumps({"windows": [{"tabs": [1] * 200}] * wins, "pad": "x" * 40}).encode()
    (prof / "sessionstore-backups/recovery.jsonlz4").write_bytes(b"mozLz40\0" + struct.pack("<I", len(text)) + lz4(text))
    ok(M.gecko_windows(str(prof)) == wins, "%d saved windows" % wins)
ok(M.unlz4(bytes([0x35]) + b"abc" + bytes([3, 0, 0x10]) + b"z") == b"abc" * 4 + b"z", "LZ4 repeats")
(prof / "sessionstore-backups/recovery.jsonlz4").write_bytes(b"mozLz40\0\1\0")
ok(M.gecko_windows(str(prof)) == 0 and M.gecko_windows("/nowhere") == 0, "a broken or missing one counts as none")

# --- the switches, and colours that change by themselves
settings({})
allowed, on, cfg = M.switches()
ok(allowed and on("browser") and on("kde") and on(""), "on unless turned off")
settings({"themeReopen": False, "themeAppsOff": ["kde"], "themeBrowser": False})
allowed, on, cfg = M.switches()
ok(not allowed and not on("browser") and not on("kde") and on("gimp"), "each switch counts")
settings({"themeApps": False})
on = M.switches()[1]
ok(on("browser") and not on("") and not on("gimp"), "apps off leaves the browsers' own switch")
for wall, theme, want in (("slideshow", "wallpaper", True), ("daytime", "wallpaper", True), ("static", "wallpaper", False), ("slideshow", "theme:x", False)):
    settings({}, wall, theme)
    ok(M.by_itself(M.switches()[2]) == want, "%s wallpapers with %s colours" % (wall, theme))


# --- the whole way, with a stand-in for an app
class Desk:
    """a session with one window for each running stand-in; a stubborn one does not close"""
    stubborn, more, moved, busy = False, 0, [], False

    def windows(self):
        out = []
        for d in M.glob.glob("/proc/[0-9]*"):
            pid = int(d[6:])
            if M.name_of(pid) == "aq-standin" and M.alive(pid):
                out += [{"id": (pid, n), "class": "standin", "pid": pid, "title": "Stand-in", "ws": 7, "busy": self.busy} for n in range(1 + self.more)]
        return out

    def close(self, win):
        if not self.stubborn:
            os.kill(win["pid"], 15)

    def back(self, win, ws):
        self.moved.append(ws)


exe = T / "aq-standin"; exe.symlink_to("/usr/bin/sleep")
M.SETTLE, M.CLOSE, M.SHOW = 0.3, 1.5, 5
M.APPS = {"Stand-in": M.App(["aq-standin"], ["standin"], "", "Stand-in")}
M.startup.read_app = lambda n: {"app": n, "name": n, "cmd": [str(exe), "60"], "cwd": "", "terminal": False, "classes": ["standin"]}
M.document = lambda *a: []
sound = set()
M.sounding = lambda: sound
M.shutil.which = lambda n: None
D = Desk()
M.Niri = lambda: D


def pids():
    return [w["pid"] for w in D.windows()]


def change(colours):
    M.main(["after", colours])


first = subprocess.Popen([str(exe), "60"])
time.sleep(0.2)
settings({})
change("a")
ok(pids() == [first.pid], "the first colours ever seen restart nothing")
change("a")
ok(pids() == [first.pid], "nor do the same ones again, as at login")
settings({"themeReopen": False}); change("b")
ok(pids() == [first.pid], "nor new ones with the switch off")
settings({}, "slideshow", "wallpaper"); change("c")
ok(pids() == [first.pid], "nor a slideshow's")
settings({}); D.more = 1; change("d")
ok(pids()[:1] == [first.pid], "nor an app with two windows")
D.more, D.busy = 0, True; change("e")
ok(pids() == [first.pid], "nor one that fills the screen")
D.busy, D.stubborn = False, True; change("f")
ok(pids() == [first.pid] and not D.moved, "one that stays open is not opened twice")
D.stubborn = False
hurry = subprocess.Popen([sys.executable, str(ROOT / "bin/aequalyn-reopen"), "after", "z"], env={**os.environ, "PATH": ""})
time.sleep(0.4)
change("g")
now = pids()
ok(len(now) == 1 and now != [first.pid] and D.moved == [7], "new colours open it again, where it was: %s %s" % (now, D.moved))
hurry.wait(20)
ok(json.loads((T / "s/aequalyn/reopen.json").read_text())["colours"] == "g", "of two quick changes only the last counts")
for p in pids():
    os.kill(p, 9)
first.wait()

print("reopen: " + ("%d ok" % count if not fails else "%d of %d failed" % (fails, count)))
sys.exit(1 if fails else 0)

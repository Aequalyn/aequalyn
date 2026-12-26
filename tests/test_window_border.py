#!/usr/bin/env python3
"""Live window borders: what aequalyn-window-border writes for each session, and what
borders.lua tells Hyprland, on a small stand-in for its Lua."""
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
BIN = ROOT / "bin" / "aequalyn-window-border"
LUA = ROOT / "config/hypr/aequalyn/borders.lua"
checks = fails = 0


def ok(cond, what):
    global checks, fails
    checks += 1
    if not cond:
        fails += 1
        print("FAIL", what)


def until(test, seconds=5):
    end = time.time() + seconds
    while time.time() < end:
        try:
            if test():
                return True
        except OSError:
            pass
        time.sleep(0.02)
    return False


def start(env):
    return subprocess.Popen([sys.executable, str(BIN), "run"], stdin=subprocess.PIPE, text=True, env=env)


def say(proc, line):
    proc.stdin.write(line + "\n")
    proc.stdin.flush()


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    home, run, tools = tmp / "home", tmp / "run", tmp / "tools"
    for d in (home / ".config/aequalyn", run / "aequalyn", tools):
        d.mkdir(parents=True)
    base = {"HOME": str(home), "XDG_RUNTIME_DIR": str(run), "PATH": "%s:/usr/bin:/bin" % tools}

    # ---- niri: a stand-in that answers, started as aequalyn-session starts it
    reads = []
    keeper = subprocess.Popen(["sleep", "60"], env=dict(base, RUST_LOG="niri=info,niri_config=error"))
    path = run / ("niri.wayland-1.%d.sock" % keeper.pid)
    server = socket.socket(socket.AF_UNIX)
    server.bind(str(path))
    server.listen()
    picture = run / "aequalyn/niri-border.kdl"

    def niri():
        while True:
            try:
                conn = server.accept()[0]
            except OSError:
                return
            for line in conn.makefile("r"):
                reads.append((time.time(), json.loads(line), picture.read_text()))
                conn.sendall(b'{"Ok":"Handled"}\n')
    threading.Thread(target=niri, daemon=True).start()
    env = dict(base, NIRI_SOCKET=str(path))
    out = subprocess.run([sys.executable, str(BIN), "ready"], env=env, capture_output=True, text=True).stdout
    ok(out == "yes\n", "niri: ready when its log was quieted")
    p = start(env)
    say(p, "go flow 6 30 #7AA2F7 #f7768e")
    ok(until(lambda: len(reads) > 12), "niri: reads its config for each picture")
    ok(reads[0][1] == {"Action": {"LoadConfigFile": {"path": None}}}, "niri: through its socket")
    ok('from="#7aa2f7" to="#f7768e" angle=45' in reads[0][2] and "RUST_LOG null" in reads[0][2], "niri: the border's gradient")
    angles = [int(r[2].split("angle=")[1].split()[0]) for r in reads]
    ok(angles == sorted(angles) and angles[-1] > angles[0], "niri: which goes round")
    ok((reads[12][0] - reads[0][0]) > 12 / 20 * 0.8, "niri: at most 20 pictures a second")
    link = home / ".config/niri/aequalyn/live.kdl"
    ok(link.is_symlink() and link.read_text() == picture.read_text(), "niri: from memory, not the disk")
    say(p, "cover flow 6 30 #7aa2f7 #f7768e")
    time.sleep(0.3)
    n = len(reads)
    time.sleep(0.4)
    ok(len(reads) == n, "niri: rests while covered")
    say(p, "go run 6 30 #7aa2f7")
    ok(until(lambda: 'to="#e4ecfd"' in reads[-1][2]), "niri: a light in the theme's colour")
    p.stdin.close()
    ok(p.wait(5) == 0 and "gradient" not in picture.read_text() and "gradient" not in reads[-1][2], "niri: still again when the shell goes")
    keeper.kill()
    plain = subprocess.Popen(["sleep", "60"], env=base)
    other = dict(base, NIRI_SOCKET=str(run / ("niri.wayland-1.%d.sock" % plain.pid)))
    out = subprocess.run([sys.executable, str(BIN), "ready"], env=other, capture_output=True, text=True).stdout
    ok(out == "login\n", "niri: from the next login when its log was not")

    # ---- Hyprland
    calls = tmp / "calls"
    (tools / "hyprctl").write_text('#!/bin/sh\necho "$@" >> %s\n' % calls)
    (tools / "hyprctl").chmod(0o755)
    state = run / "aequalyn/window-border.lua"
    p = start(dict(base, HYPRLAND_INSTANCE_SIGNATURE="x"))
    say(p, "off")
    time.sleep(0.2)
    ok(not state.exists() and not calls.exists(), "Hyprland: off from the start does nothing")
    say(p, "go flow 6 30 #7aa2f7")
    ok(until(lambda: calls.read_text().count("load(true)") == 1), "Hyprland: told once, and to start the turn")
    ok(state.read_text() == 'return { move = "flow", turn = 6, rest = false }\n', "Hyprland: what to do")
    say(p, "cover flow 6 30 #ffffff")
    time.sleep(0.3)
    ok(calls.read_text().count("load(") == 1, "Hyprland: an app over the screen, or other colours, change nothing")
    say(p, "rest flow 6 12 #7aa2f7")
    ok(until(lambda: "rest = true" in state.read_text()), "Hyprland: rests when told")
    ok(until(lambda: calls.read_text().count("load()") == 1), "Hyprland: resting starts nothing")
    say(p, "go flow 12 12 #7aa2f7")
    ok(until(lambda: calls.read_text().count("load(true)") == 2), "Hyprland: after a rest the turn is started again")
    say(p, "go flow 3 12 #7aa2f7")
    ok(until(lambda: calls.read_text().count("load()") == 2) and calls.read_text().count("load(true)") == 2, "Hyprland: another speed goes on turning")
    p.stdin.close()
    p.wait(5)
    ok("flow" in state.read_text(), "Hyprland: a shell that starts again does not make it blink")

    # ---- labwc, and what aequalyn-session asks
    (tools / "labwc").write_text("")
    (tools / "labwc").chmod(0o755)
    (tools / "ldd").write_text("#!/bin/sh\necho '	libwlroots-0.20.so => /usr/lib/libwlroots-0.20.so (0x1)'\n")
    (tools / "ldd").chmod(0o755)
    conf = home / ".config/aequalyn/settings.json"

    def ask(*what):
        return subprocess.run([sys.executable, str(BIN), *what], env=base, capture_output=True, text=True)

    ok(ask("wanted").returncode == 1 and ask("preload").stdout == "", "nothing is loaded without settings")
    conf.write_text('{"windowBorder": "flow", "liveStyles": false}')
    ok(ask("wanted").returncode == 1, "nor while live looks are off")
    conf.write_text('{"windowBorder": "flow"}')
    lib = ask("preload").stdout.strip()
    ok(ask("wanted").returncode == 0 and lib.endswith("aequalyn-labwc-border-0.20.so") and os.path.exists(lib), "labwc: its library")
    copy = home / ".local/lib/aequalyn/labwc/labwc"
    ok(ask("labwc").stdout.strip() == str(tools / "labwc") and not copy.exists(), "labwc: itself, when it has no rights of its own")
    (tools / "labwc").chmod(0o4755)
    ok(ask("labwc").stdout.strip() == str(copy) and copy.stat().st_mode & 0o7777 == 0o755, "labwc: a copy without them, when it has")
    (tools / "labwc").write_text("newer")
    (tools / "labwc").chmod(0o4755)
    ok(ask("labwc").returncode == 0 and copy.read_text() == "newer", "labwc: the copy follows an update")
    ask("crashed")
    ok(ask("preload").stdout == "", "labwc: not again after it crashed with it")
    (tools / "ldd").write_text("#!/bin/sh\necho 'libwlroots-0.99.so => x (0x1)'\n")
    ok(ask("preload").stdout == "", "labwc: never into one of another wlroots")

    # ---- borders.lua
    mock = tmp / "mock.lua"
    mock.write_text(r'''
local file, first = arg[1], arg[2]
out = {}
current = { colors = {}, angle = 45 }
for c in first:gmatch("%S+") do current.colors[#current.colors + 1] = c end
rules, timers, kicks, layers = {}, {}, 0, {}
local function later() local t = timers; timers = {}; for _, f in ipairs(t) do f() end end
hl = {
  get_config = function(k) if k == "general.col.active_border" then return current end end,
  config = function(t)
    local g = t.general.col.active_border
    current = { colors = {}, angle = g.angle }
    for i, c in ipairs(g.colors) do local rgb, a = c:match("rgba%((%x%x%x%x%x%x)(%x%x)%)"); current.colors[i] = "0x" .. a .. rgb end
  end,
  curve = function() end,
  timer = function(f, o) timers[#timers + 1] = f end,
  dispatch = function(d) kicks = kicks + 1 end,
  dsp = { workspace = { toggle_special = function(n) return n end } },
  get_active_window = function() return win end,
  get_active_special_workspace = function() return special end,
  get_layers = function() return layers end,
  -- as Hyprland: a speed over 100 is an error on the screen, and changes nothing
  animation = function(t) if t.speed > 100 or t.speed <= 0 then refused = true else anim = t end end,
  window_rule = function(t) t.on = true; t.set_enabled = function(self, v) self.on = v end; rules[#rules + 1] = t; return t end,
}
local function tell(tag)
  local on = 0
  for _, r in ipairs(rules) do if r.on then on = on + 1 end end
  print(tag, table.concat(current.colors, ","), anim.style, anim.speed, #rules, on)
end
local function state(s) local f = io.open(os.getenv("XDG_RUNTIME_DIR") .. "/aequalyn/window-border.lua", "w"); f:write(s); f:close() end
if arg[3] then aequalyn_gaming = { border = 3 } end
os.remove(os.getenv("XDG_RUNTIME_DIR") .. "/aequalyn/window-border.lua")
dofile(file); tell("start")
state('return { move = "flow", turn = 6, rest = false }'); aequalyn_borders.load(); tell("flow")
state('return { move = "flow", turn = 12, rest = false }'); aequalyn_borders.load(); tell("battery")
state('return { move = "run", turn = 20, rest = false }'); aequalyn_borders.load(); tell("slowest"); print("refused", tostring(refused))
state('return { move = "run", turn = 3, rest = false }'); aequalyn_borders.load(); tell("run")
aequalyn_borders.load(); tell("again")
state('return { move = "run", turn = 3, rest = true }'); aequalyn_borders.load(); tell("rest")
state('return { move = "none" }'); aequalyn_borders.load(); tell("none")
local function began(tag) later(); print(tag, kicks, #timers); kicks = 0 end
began("quiet")
state('return { move = "flow", turn = 6, rest = false }'); aequalyn_borders.load(true); began("nowindow")
win = { fullscreen = 0 }; aequalyn_borders.load(true); aequalyn_borders.load(true); began("begin")
layers = { { mapped = true, layer = 3, keyboard_interactivity = 1 } }; aequalyn_borders.load(true); began("menu")
layers = { { mapped = true, layer = 2, keyboard_interactivity = 0 } }; began("closed")
win.fullscreen = 2; aequalyn_borders.load(true); began("full"); win.fullscreen = 0; special = {}; began("scratch"); special = nil; began("back")
state('return { move = "flow", turn = 6, rest = true }'); aequalyn_borders.load(true); began("resting")
''')

    def hypr(colours, *more):
        r = subprocess.run([shutil.which("lua") or shutil.which("lua5.4"), str(mock), str(LUA), colours, *more],
                           env=base, capture_output=True, text=True)
        if r.returncode:
            print(r.stderr)
        return {l.split("\t")[0]: l.split("\t")[1:] for l in r.stdout.splitlines()}

    two = "0xff7aa2f7,0xfff7768e"
    r = hypr("0xff7aa2f7 0xfff7768e")
    ok(r["start"] == [two, "once", "0.01", "0", "0"], "nothing moves at first, and the border is as it was")
    ok(r["flow"][:3] == [two, "loop", "60"], "flow: the theme's own gradient turns")
    ok(r["battery"][1:3] == ["loop", "100"] and r["slowest"][1:3] == ["loop", "100"] and r["refused"] == ["nil"], "half the speed on battery stays within what Hyprland takes")
    ok(r["run"][0].count("0xff7aa2f7") == 4 and r["run"][0].endswith("0xffe4ecfd") and r["run"][2] == "30", "run: one light")
    ok(r["again"] == r["run"], "the same asked twice stays the same")
    ok(r["rest"][1] == "once", "rest: it stops")
    ok(r["none"] == r["start"], "off: the theme's border is back")
    ok(r["quiet"] == ["0", "0"] and r["resting"] == ["0", "0"], "the turn is not started by a reload, or at rest")
    ok(r["nowindow"] == ["0", "0"] and r["begin"] == ["2", "0"], "it starts at once for the window in use, once")
    ok(r["menu"] == ["0", "1"] and r["closed"] == ["2", "0"], "an open menu keeps the keyboard: it starts after it")
    ok(r["full"] == ["0", "1"] and r["scratch"] == ["0", "1"] and r["back"] == ["2", "0"], "nor over a full screen or the scratchpad")
    r = hypr("0xff7aa2f7")
    ok(len(r["flow"][0].split(",")) == 2 and r["none"][0] == "0xff7aa2f7", "a border of one colour gets a second to flow to")
    r = hypr("0xff7aa2f7 0xfff7768e", "gaming")
    ok(r["start"][3:] == ["0", "0"] and r["flow"][3:] == ["2", "2"] and r["none"][3:] == ["2", "0"], "gaming: a border for apps, only while it is live")
    plain.kill()

print("window border: %d ok" % (checks - fails) if not fails else "window border: %d of %d failed" % (fails, checks))
sys.exit(1 if fails else 0)

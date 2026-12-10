#!/usr/bin/env python3
"""python3 tests/test_wayland_wall.py -- aequalyn-wayland-wall's rules, without a compositor."""
import importlib.machinery, importlib.util, pathlib, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
loader = importlib.machinery.SourceFileLoader("wall", str(ROOT / "bin/aequalyn-wayland-wall"))
spec = importlib.util.spec_from_loader("wall", loader)
wall = importlib.util.module_from_spec(spec)
sys.modules["wall"] = wall
loader.exec_module(wall)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def client(allowed=None):
    c = wall.Client.__new__(wall.Client)
    c.allowed = (set(wall.SAFE) - wall.NEVER) | wall.GRANTED if allowed is None else allowed
    c.registries, c.offered = {2}, {}
    c.layer_shells, c.layer_surfaces = set(), {}
    c.wm_bases, c.positioners, c.xdg_surfaces, c.toplevels = set(), set(), set(), set()
    return c


def glob(name, iface):
    return struct.pack("<I", name) + wall.wstr(iface) + struct.pack("<I", 1)


T, B, L, R = wall.A_TOP, wall.A_BOTTOM, wall.A_LEFT, wall.A_RIGHT
shape = wall.Client.shape
ok(shape(T | B | L | R, 0, 0) == (T | L, wall.DEFAULT_W, wall.DEFAULT_H), "all four edges: a panel in a corner, not the screen")
ok(shape(T | L | R, 0, 2000) == (T | L | R, 0, wall.STRIP), "a full-width strip stays thin")
ok(shape(L | T | B, 3000, 0) == (L | T | B, wall.STRIP, 0), "a full-height side strip stays thin")
ok(shape(T, 5000, 5000) == (T, wall.PANEL, wall.PANEL), "a panel no bigger than PANEL x PANEL")
ok(shape(T | R, 120, 30) == (T | R, 120, 30), "a small widget stays as it asked")

c = client()
ok(c.event(2, 0, glob(5, "zwlr_screencopy_manager_v1")) is None, "screen capture is not offered")
ok(c.event(2, 0, glob(6, "zwp_virtual_keyboard_manager_v1")) is None, "typing for you is not offered")
ok(c.event(2, 0, glob(7, "zwlr_layer_shell_v1")) is not None, "layer shell is offered, under the rules")
ok(c.event(2, 0, glob(8, "xdg_wm_base")) is not None, "ordinary windows are offered")
ok(c.event(2, 0, glob(9, "zwp_keyboard_shortcuts_inhibit_manager_v1")) is None, "never switching off your shortcuts")
ok(c.event(2, 0, glob(10, "some_new_capture_v1")) is None, "something unknown is not offered")
bind = lambda name, iface, new: struct.pack("<I", name) + wall.wstr(iface) + struct.pack("<II", 1, new)
ok(c.request(2, 0, bind(5, "zwlr_screencopy_manager_v1", 20)) is None, "binding a hidden global ends the connection")
ok(c.request(2, 0, bind(8, "zwlr_layer_shell_v1", 21)) is None, "binding with a name that was not that global ends it")
ok(c.request(2, 0, bind(7, "zwlr_layer_shell_v1", 21)) is not None and 21 in c.layer_shells, "layer shell bound")
sends = c.request(21, 0, struct.pack("<IIII", 30, 10, 0, wall.LAYER_OVERLAY) + wall.wstr("fake"))
ok(struct.unpack_from("<I", sends[0][2], 12)[0] == wall.LAYER_TOP, "an overlay layer surface is made a top one")
ok(30 in c.layer_surfaces and len(sends) == 3, "its shape is sent with it")
kb = lambda k: struct.unpack("<I", c.request(30, 4, struct.pack("<I", k))[0][2])[0]
ok(kb(wall.KB_EXCLUSIVE) == wall.KB_ON_DEMAND and kb(wall.KB_NONE) == wall.KB_NONE, "never an exclusive keyboard")
ok(struct.unpack("<i", c.request(30, 2, struct.pack("<i", 500))[0][2])[0] == 0, "never reserving space")
ok(struct.unpack("<i", c.request(30, 2, struct.pack("<i", -1))[0][2])[0] == -1, "it may sit over a bar, reserving nothing")
ok(struct.unpack("<I", c.request(30, 8, struct.pack("<I", wall.LAYER_OVERLAY))[0][2])[0] == wall.LAYER_TOP, "never moved to overlay")
r = c.request(30, 1, struct.pack("<I", T | B | L | R))
ok(r[0] == (30, 1, struct.pack("<I", T | L)) and r[1][0:2] == (30, 0), "anchoring everywhere becomes a corner, with a size")
ok(c.event(1, 1, struct.pack("<I", 30)) is not None and 30 not in c.layer_surfaces, "a deleted surface is forgotten")

# popups and windows
c = client()
c.event(2, 0, glob(11, "xdg_wm_base"))
c.request(2, 0, bind(11, "xdg_wm_base", 40))
c.request(40, 1, struct.pack("<I", 41))                              # a positioner
ok(struct.unpack("<ii", c.request(41, 1, struct.pack("<ii", 5000, 4000))[0][2]) == (wall.PANEL, wall.PANEL),
   "a popup is no bigger than a panel")
c.request(40, 2, struct.pack("<II", 42, 10))                         # an xdg_surface
c.request(42, 1, struct.pack("<I", 43))                              # its toplevel
ok(c.request(43, 11, struct.pack("<I", 0)) == [], "a plugin window never goes fullscreen")
ok(c.request(43, 9, b"") == [(43, 9, b"")], "it may still be maximised")

print(f"wayland wall: {fails} failures")
sys.exit(1 if fails else 0)

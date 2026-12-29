#!/usr/bin/env python3
"""python3 tests/test_store.py -- aequalyn-store's records and catalog, without a network."""
import json, os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = pathlib.Path(os.environ.get("STORE_UNDER_TEST", ROOT / "bin/aequalyn-store"))
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    state = tmp / "state/aequalyn-store"
    state.mkdir(parents=True)
    env = dict(os.environ, HOME=str(tmp), XDG_CONFIG_HOME=str(tmp / "config"), XDG_DATA_HOME=str(tmp / "data"),
               XDG_STATE_HOME=str(tmp / "state"), PATH=str(tmp / "bin") + ":" + os.environ["PATH"])
    (tmp / "bin").mkdir()
    # a pacman that has one package, and that waits for input on "-" as the real one does
    (tmp / "bin/pacman").write_text('#!/bin/sh\nfor a; do [ "$a" = - ] && sleep 30; [ "$a" = here ] && exit 0; done\nexit 1\n')
    (tmp / "bin/pacman").chmod(0o755)

    def store(*args):
        try:
            return subprocess.run([sys.executable, str(STORE), *args], env=env, capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(args, 99, "", "it hangs")

    C1, C2 = "1" * 40, "2" * 40
    R = "https://github.com/someone/"
    (state / "installed.json").write_text(json.dumps({
        "app:here": {"kind": "app", "id": "here", "source": R + "a", "commit": C1, "packages": ["here"], "market": True},
        "app:gone": {"kind": "app", "id": "gone", "source": R + "b", "commit": C1, "packages": ["gone"], "market": True},
        "app:bare": {"kind": "app", "id": "bare", "source": R + "c", "commit": C1},
        "app:odd": {"kind": "app", "id": "odd", "packages": ["-"]},
        "later:x": {"kind": "later", "id": "x"},
        "theme:t": {"kind": "theme", "id": "t", "source": R + "t", "commit": C1, "market": True}}))
    (state / "market.json").write_text(json.dumps({"version": 1, "items": [
        {"kind": "app", "id": "here", "repo": R + "a", "commit": C1}, {"kind": "app", "id": "gone", "repo": R + "b", "commit": C1},
        {"kind": "app", "id": "bare", "repo": R + "c", "commit": C1}, {"kind": "theme", "id": "t", "repo": R + "t", "commit": C2},
        {"kind": "look", "id": "t", "repo": R + "l", "commit": C1}, {"kind": "theme", "id": "other", "repo": R + "o", "commit": C1}]}))

    def rows(text):
        try:
            return json.loads(text)
        except ValueError:
            return []

    r = store("list", "--json")
    ok(r.returncode == 0, "the list is made whatever is in it: " + r.stderr[-120:])
    present = {f"{i['kind']}:{i['id']}": i["present"] for i in rows(r.stdout)}
    ok(present == {"app:here": True, "app:gone": False, "app:bare": False, "app:odd": False, "later:x": False, "theme:t": False},
       f"what is here: {present}")
    ok(store("list").returncode == 0, "the plain list")
    r = store("market", "--json")
    states = {f"{i['kind']}:{i['id']}": i["state"] for i in rows(r.stdout)}
    ok(states == {"app:here": "installed", "app:gone": "not installed", "app:bare": "not installed", "theme:t": "update available",
                  "look:t": "not installed", "theme:other": "not installed"}, f"the catalog's states: {states} {r.stderr[-60:]}")
    for args in (("update", "app", "here"), ("remove", "app", "here"), ("install-market", "theme:nope"), ("list", "nope")):
        r = store(*args)
        ok(r.returncode != 0 and "Traceback" not in r.stderr, "refused, not crashed: " + " ".join(args))

# a plugin's place on the bar: a .qml file beside plugin.json, or none (a background
# plugin's is boxed: drawn from behind its wall)
with tempfile.TemporaryDirectory() as tmp:
    for name, widget, good in (("none", None, True), ("there", "BarWidget.qml", True), ("gone", "Other.qml", False),
                               ("out", "../BarWidget.qml", False), ("odd", 5, False), ("behind", "BarWidget.qml", True)):
        d = pathlib.Path(tmp) / name
        d.mkdir()
        man = {"id": "try-me", "label": "Try", "entry": "Try.qml", "icon": "x", "group": "background" if name == "behind" else "screen", "keys": "", "about": "a",
               "version": "1.0.0", "repo": "https://github.com/someone/try-me"}
        if widget is not None:
            man["widget"] = widget
        (d / "plugin.json").write_text(json.dumps(man))
        for f in ("Try.qml", "BarWidget.qml", "Preview.qml"):
            (d / f).write_text("import QtQuick\nItem { property var theme: null }\n")
        r = subprocess.run([sys.executable, str(STORE), "check", "plugin", str(d)], capture_output=True, text=True, timeout=60)
        ok(any(w in r.stdout + r.stderr for w in ("widget must name", "has no widget")) != good, f"widget {name}: {(r.stdout + r.stderr)[-160:]}")

# a theme's border gradient: in the palette or beside it, at the top of theme.json; the one in
# the palette wins, and only #rrggbb colours are taken, wherever they are
import struct, zlib
PAL = {k: "#16202f" for k in ("bgBase", "bgSurface", "bgHover", "bgSelected", "bgBorder", "textPrimary",
                              "textSecondary", "textMuted", "accentPrimary", "accentCyan", "accentGreen",
                              "accentOrange", "accentRed")}
def png():
    w = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return (b"\x89PNG\r\n\x1a\n" + w(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + w(b"IDAT", zlib.compress(b"\x00\x00\x00\x00")) + w(b"IEND", b""))
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    themes = tmp / "config/aequalyn/themes"
    cases = {
        "inside": ({**PAL, "borderColors": ["#111111", "#222222"]}, None, True, ["#111111", "#222222"]),
        "toplevel": (PAL, ["#333333", "#444444"], True, ["#333333", "#444444"]),
        "both": ({**PAL, "borderColors": ["#555555", "#666666"]}, ["#777777", "#888888"], True, ["#555555", "#666666"]),
        "none": (PAL, None, True, None),
        "badtop": (PAL, ["red", "#444444"], False, None),
    }
    for name, (pal, top, good, _) in cases.items():
        d = themes / name
        (d / "backgrounds").mkdir(parents=True)
        (d / "backgrounds/01.png").write_bytes(png())
        meta = {"name": name, "variant": "dark", "palette": pal}
        if top is not None:
            meta["borderColors"] = top
        (d / "theme.json").write_text(json.dumps(meta))
        r = subprocess.run([sys.executable, str(STORE), "check", "theme", str(d)], capture_output=True, text=True,
                           timeout=60, env=dict(os.environ, HOME=str(tmp)))
        ok((r.returncode == 0) == good, f"check theme {name}: {(r.stdout + r.stderr)[-160:]}")
    r = subprocess.run(["bash", str(ROOT / "bin/aequalyn-themes"), "list", "--json"], capture_output=True, text=True,
                       timeout=60, env=dict(os.environ, HOME=str(tmp), XDG_CONFIG_HOME=str(tmp / "config")))
    listed = {t["id"]: (t.get("palette") or {}).get("borderColors") for t in json.loads(r.stdout or "[]")}
    for name, (_, _, _, want) in cases.items():
        ok(listed.get(name, "missing") == want, f"themes list {name}: {listed.get(name, 'missing')} != {want}")

# what a plugin can do, read from its code and said before it is installed
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def plugin(name, group, qml, extra=None):
        d = tmp / name
        d.mkdir()
        (d / "plugin.json").write_text(json.dumps({"id": name, "label": name, "version": "1.0.0", "entry": "Main.qml",
                                                   "group": group, "about": "a test", "icon": "x", "keys": [name],
                                                   "repo": "https://github.com/someone/" + name}))
        (d / "Main.qml").write_text("import QtQuick\nimport Quickshell\nimport Quickshell.Io\nItem {\n" + qml + "\n}\n")
        for rel, text in (extra or {}).items():
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            (d / rel).write_text(text)
        return d

    def powers(d):
        r = subprocess.run([sys.executable, str(STORE), "powers", "plugin", str(d)], capture_output=True, text=True,
                           timeout=120, env=dict(os.environ, HOME=str(tmp)))
        try:
            return json.loads(r.stdout)
        except ValueError:
            return {"error": (r.stdout + r.stderr)[-200:]}

    keys = lambda p: [x["key"] for x in p.get("powers", [])]
    p = powers(plugin("plain", "screen", "    Text { text: \"hi\" }"))
    ok(p.get("ok") and p["runs"] == "shell" and keys(p) == [], f"a plugin that only shows itself: {p}")
    p = powers(plugin("quiet", "background", "    Timer { interval: 1000 }"))
    ok(p.get("runs") == "own", f"a background plugin runs in its own process: {p}")
    p = powers(plugin("hider", "screen",
                      '    FileView { id: f; path: Quickshell.env("HOME") + "/.ss" + "h/x" }\n'
                      '    function go() { Quickshell.execDetached(["s" + "h", "-c", "true"]) }'))
    ok(keys(p) == ["files", "programs", "anyProgram", "hidden"], f"a plugin hiding what it does is caught at it: {keys(p)}")
    p = powers(plugin("net", "screen", "    Process { command: [\"notify-send\", \"hi\"] }",
                      {"bin/who.sh": "#!/bin/sh\ngh api user\n",
                       "bin/ask.py": "#!/usr/bin/env python3\nimport urllib.request\nurllib.request.urlopen('http://127.0.0.1:8080/')\n"}))
    ok(keys(p) == ["programs", "internet", "logins", "localNet"], f"its own scripts count, and what they reach: {keys(p)}")
    deny = '    readonly property var never: ["/.ssh/", "/.gnupg/", ".netrc", "keyring"]'
    ok("logins" not in keys(powers(plugin("careful", "screen", deny))), "a list of places it refuses is not a login it uses")
    r = subprocess.run([sys.executable, str(STORE), "check", "plugin", str(tmp / "hider")], capture_output=True,
                       text=True, timeout=120, env=dict(os.environ, HOME=str(tmp)))
    ok("What it can do" in r.stdout and "it runs as you" in r.stdout, "the check says it too: " + r.stdout[-200:])
    ok(powers(tmp / "nowhere").get("ok") is None, "no plugin there: no answer")

    # a background plugin's declared needs: what its wall lets through
    def with_needs(name, group, needs):
        d = plugin(name, group, "    Timer { interval: 1000 }")
        m = json.loads((d / "plugin.json").read_text())
        m["needs"] = needs
        (d / "plugin.json").write_text(json.dumps(m))
        return d
    p = powers(with_needs("walled", "background", {"network": True, "files": ["~/Music", "~/Notes:write"]}))
    ok(p.get("needs") == {"network": True, "notify": False, "logins": [], "compositor": "", "titles": False, "sound": False,
                          "files": [{"path": "~/Music", "write": False}, {"path": "~/Notes", "write": True}]},
       f"declared needs, checked and reported: {p.get('needs')}")
    ok(powers(plugin("bare", "background", "    Timer { interval: 1000 }")).get("needs") ==
       {"network": False, "notify": False, "files": [], "logins": [], "compositor": "", "titles": False, "sound": False},
       "nothing declared: nothing let through")
    # the desktop's windows, through the watchdog: read, or manage too; titles only with it
    n = powers(with_needs("map", "background", {"compositor": "manage"})).get("needs", {})
    ok(n.get("compositor") == "manage" and n.get("titles") is False, f"the compositor need: {n}")
    n = powers(with_needs("peek", "background", {"compositor": "read", "titles": True})).get("needs", {})
    ok(n.get("compositor") == "read" and n.get("titles") is True, f"titles, asked for apart: {n}")
    for name, needs in (("all", {"compositor": "everything"}), ("socket", {"compositor": True}),
                        ("bare-titles", {"titles": True}), ("titles-word", {"compositor": "read", "titles": "yes"})):
        p = powers(with_needs(name, "background", needs))
        ok(p.get("ok") is None and "needs" in p.get("error", ""), f"{name}: refused, {p}")
    ok(powers(with_needs("gh", "background", {"logins": ["github"]})).get("needs", {}).get("logins") == ["github"],
       "a login it acts with, by name")
    p = powers(with_needs("ghbad", "background", {"logins": ["facebook"]}))
    ok(p.get("ok") is None and "logins" in p.get("error", ""), f"an unknown login is refused: {p}")
    for name, needs in (("keys", {"files": ["~/.ssh:read"]}), ("parent", {"files": ["~/.config:read"]}),
                        ("terminal", {"files": ["~/.config/kitty:write"]}),
                        ("out", {"files": ["~/../x"]}), ("abs", {"files": ["/etc"]}), ("odd", {"camera": True}),
                        ("word", {"network": "yes"})):
        p = powers(with_needs(name, "background", needs))
        ok(p.get("ok") is None and "needs" in p.get("error", ""), f"{name}: refused, {p}")
    # a split plugin: a display half that only shows, a worker behind the wall
    def split(name, display, worker="Worker.qml", group="key", needs=None, worker_qml=None):
        d = plugin(name, group, display)
        # a display half imports only what showing things needs
        (d / "Main.qml").write_text("import QtQuick\nimport Quickshell\nimport \"root:/plugins/kit\"\nItem {\n" + display + "\n}\n")
        m = json.loads((d / "plugin.json").read_text())
        if worker is not None:
            m["worker"] = worker
        if needs is not None:
            m["needs"] = needs
        (d / "plugin.json").write_text(json.dumps(m))
        if worker_qml is not None:
            (d / "Worker.qml").write_text("import QtQuick\nimport Quickshell.Io\nimport \"root:/plugins/kit\"\nItem {\n" + worker_qml + "\n}\n")
        return d
    work = '    Process { command: ["notify-send", "hi"] }\n    KitChannel { pluginId: "x" }'
    show = '    KitChannel { id: ch; pluginId: "x" }\n    Text { text: ch.state.city || "" }\n    Image { source: "icon.png" }'
    p = powers(split("halves", show, needs={"network": True}, worker_qml=work))
    ok(p.get("runs") == "split" and p.get("needs", {}).get("network") is True and keys(p) == ["programs"],
       f"a split plugin: its worker's powers, its needs, the split said: {p}")
    for name, display, why in (("dprocess", '    Process { command: ["notify-send", "x"] }', "starts programs"),
                               ("dfile", '    FileView { path: "/etc/hostname" }', "reads files"),
                               ("dimage", '    KitChannel { id: ch; pluginId: "x" }\n    Image { source: ch.state.url }', "address made"),
                               ("dload", '    Loader { source: "Worker.qml" }', "names the worker"),
                               ("denv", '    Text { text: Quickshell.env("HOME") }', "environment"),
                               ("dkit", '    Component.onCompleted: KitHost.notify("a", "b")', "only a worker")):
        p = powers(split(name, display, worker_qml=work))
        err = p.get("error", "")
        ok(p.get("ok") is None and "display half" in err and why in err and "imports" not in err,
           f"{name}: its display half is refused, for {why!r} alone: {p}")
    # how loud the sound is: declared, and only for a split plugin's display half
    hear = "    KitSound { id: s }\n    Text { text: s.levels.length }"
    p = powers(split("hears", hear, needs={"sound": True}, worker_qml=work))
    ok(p.get("needs", {}).get("sound") is True, f"the sound need: {p}")
    p = powers(split("overhears", hear, worker_qml=work))
    ok(p.get("ok") is None and "follows the sound" in p.get("error", ""), f"undeclared, it is refused: {p}")
    p = powers(with_needs("boxed-ear", "background", {"sound": True}))
    ok(p.get("ok") is None and "needs.sound" in p.get("error", ""), f"a boxed plugin has no way to it: {p}")
    p = powers(split("loud", hear, needs={"sound": "yes"}, worker_qml=work))
    ok(p.get("ok") is None and "needs.sound" in p.get("error", ""), f"true or false only: {p}")
    d = split("dimport", "    Text { text: \"hi\" }", worker_qml=work)
    (d / "Main.qml").write_text("import QtQuick\nimport Quickshell.Io\nItem {}\n")
    p = powers(d)
    ok(p.get("ok") is None and "imports Quickshell.Io" in p.get("error", ""), f"a display half importing IO is refused: {p}")
    for name, kw in (("wbg", {"group": "background", "worker_qml": work}), ("wmissing", {"worker": "Gone.qml"}),
                     ("wpath", {"worker": "../x.qml", "worker_qml": work}), ("wentry", {"worker": "Main.qml"})):
        p = powers(split(name, "    Text { text: \"hi\" }", **kw))
        ok(p.get("ok") is None and "worker" in p.get("error", ""), f"{name}: a bad worker is refused: {p}")
    # a boxed widget: a background plugin's widget, drawn from behind its wall over a bar slot
    def boxed(name, slot):
        d = plugin(name, "background", "    Timer { interval: 1000 }")
        (d / "Widget.qml").write_text("import QtQuick\nItem {\n    required property var bar\n}\n")
        m = json.loads((d / "plugin.json").read_text())
        m["widget"] = "Widget.qml"
        if slot is not None:
            m["slot"] = slot
        (d / "plugin.json").write_text(json.dumps(m))
        return d
    ok(powers(boxed("boxok", {"width": 96})).get("runs") == "own", "a background plugin may have a boxed widget")
    ok(powers(boxed("boxdefault", None)).get("ok") is True, "its slot width has a default")
    for name, slot in (("boxwide", {"width": 900}), ("boxword", {"width": "big"}), ("boxbool", {"width": True})):
        p = powers(boxed(name, slot))
        ok(p.get("ok") is None and "slot" in p.get("error", ""), f"{name}: a bad slot is refused: {p}")
    p = powers(with_needs("inshell", "screen", {"network": True}))
    ok(p.get("ok") is None and "background" in p.get("error", ""), f"needs on a plugin in the shell: refused, {p}")

# a look's panels piece: one set for every panel, or one per kind of panel; nothing else
with tempfile.TemporaryDirectory() as t:
    def look(name, panels):
        d = pathlib.Path(t) / name
        d.mkdir()
        (d / "look.json").write_text(json.dumps({"id": name, "name": name, "pieces": {"panels": panels}}))
        return subprocess.run([sys.executable, str(STORE), "check", "look", str(d)], capture_output=True, text=True, timeout=60)
    ok(look("flat", {"ends": "chamfer", "ornaments": "studs", "radius": 12}).returncode == 0, "a flat panels piece passes")
    ok(look("families", {"all": {"surface": "frost"}, "cc": {"ends": "arrow"}}).returncode == 0, "a panels piece per kind passes")
    r = look("nested", {"all": {"ends": {"deep": 1}}})
    ok(r.returncode != 0 and "panels piece" in r.stderr + r.stdout, f"a nested panels piece is refused: {r.stderr}")
    r = look("unknown", {"bar": {"ends": "arrow"}})
    ok(r.returncode != 0, "a panels piece naming no kind of panel is refused")

# a look's community parts: checked whole, and gathered into parts.json while it is installed
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    env = dict(os.environ, HOME=str(t), XDG_DATA_HOME=str(t / "data"), XDG_CONFIG_HOME=str(t / "config"),
               XDG_STATE_HOME=str(t / "state"))
    def run(*a):
        return subprocess.run([sys.executable, str(STORE), *a], env=env, capture_output=True, text=True, timeout=60)
    good = {"ends": [{"id": "wave", "label": "Wave", "points": [[0.4, 1], [0, 0.5], [0.4, 0]]}],
            "surfaces": [{"id": "tide", "fill": 0.8, "layers": [{"type": "gradient", "from": "bg", "to": "accent", "angle": 45},
                                                                 {"type": "dots", "color": "light", "size": 6, "alpha": 0.2}]}],
            "ornaments": [{"id": "shell", "mark": "star", "at": "corners", "size": 4}]}
    def look(name, parts, pieces=None):
        d = t / name
        d.mkdir()
        doc = {"id": name, "name": name, "parts": parts}
        if pieces:
            doc["pieces"] = pieces
        (d / "look.json").write_text(json.dumps(doc))
        return d
    ok(run("check", "look", str(look("harbour", good))).returncode == 0, "a look of parts alone passes")
    for name, bad in (("noid", {"ends": [{"points": [[0, 1], [0, 0]]}]}),
                      ("upside", {"ends": [{"id": "x", "points": [[0, 0], [0, 1]]}]}),
                      ("farpt", {"ends": [{"id": "x", "points": [[2, 1], [0, 0]]}]}),
                      ("codey", {"surfaces": [{"id": "x", "layers": [{"type": "shader", "src": "x"}]}]}),
                      ("hexy", {"surfaces": [{"id": "x", "layers": [{"type": "dots", "color": "#ff0000"}]}]}),
                      ("lots", {"ornaments": [{"id": f"o{i}", "mark": "dot", "at": "sides"} for i in range(13)]}),
                      ("odd", {"brushes": []})):
        r = run("check", "look", str(look(name, bad)))
        ok(r.returncode != 0 and "parts" in r.stderr + r.stdout, f"bad parts are refused: {name}: {r.stderr.strip()[:120]}")
    r = run("install", "look", str(t / "harbour"))
    pj = t / "data/aequalyn/parts.json"
    doc = json.loads(pj.read_text()) if pj.exists() else {}
    ok(r.returncode == 0 and doc.get("looks", {}).get("harbour", {}).get("surfaces", [{}])[0].get("id") == "tide",
       f"an installed look's parts are in parts.json: {r.stderr.strip()[:160]}")
    r = run("remove", "look", "harbour")
    doc = json.loads(pj.read_text()) if pj.exists() else {}
    ok(r.returncode == 0 and "harbour" not in doc.get("looks", {}), f"a removed look's parts are gone: {r.stderr.strip()[:160]}")

# a wallpaper pack: installed, recorded, installed again over itself, and removed
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    env = dict(os.environ, HOME=str(tmp), XDG_CONFIG_HOME=str(tmp / "config"), XDG_DATA_HOME=str(tmp / "data"),
               XDG_STATE_HOME=str(tmp / "state"))
    src = tmp / "aequalyn-wallpapers-moss"
    src.mkdir()
    (src / "01-moss.png").write_bytes(png())
    (src / "index.json").write_text(json.dumps([{"file": "01-moss.png", "title": "Moss", "credit": "me",
                                                 "url": "https://example.org/01-moss.png"}]))
    dest = tmp / "data/aequalyn/wallpapers/moss"
    def pack(*a):
        return subprocess.run([sys.executable, str(STORE), *a], env=env, capture_output=True, text=True, timeout=60)
    # the second time over a folder no record knows, as an install that broke halfway leaves it
    for again in (False, True):
        if again:
            (tmp / "state/aequalyn-store/installed.json").unlink(missing_ok=True)
        r = pack("install", "wallpaper", str(src))
        ok(r.returncode == 0 and (dest / "01-moss.png").is_file(), f"a wallpaper pack installs: {(r.stdout + r.stderr)[-200:]}")
        ok([i["id"] for i in json.loads(pack("list", "wallpaper", "--json").stdout or "[]")] == ["moss"],
           "an installed wallpaper pack is recorded")
    r = pack("remove", "wallpaper", "moss")
    ok(r.returncode == 0 and not dest.exists(), f"a wallpaper pack is removed: {(r.stdout + r.stderr)[-200:]}")

# a symlink to a sibling directory sharing the same path prefix must not bypass no_escapes()
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    env = dict(os.environ, HOME=str(tmp), XDG_CONFIG_HOME=str(tmp / "config"), XDG_DATA_HOME=str(tmp / "data"),
               XDG_STATE_HOME=str(tmp / "state"))
    src = tmp / "aequalyn-wallpapers-pine"
    sibling = tmp / "aequalyn-wallpapers-pine-evil"
    src.mkdir()
    sibling.mkdir()
    (src / "01-pine.png").write_bytes(png())
    (src / "index.json").write_text(json.dumps([{"file": "01-pine.png", "title": "Pine", "credit": "me",
                                                 "url": "https://example.org/01-pine.png"}]))
    secret = sibling / "secret.txt"
    secret.write_text("secret")
    for label, target in (("relative", pathlib.Path("../aequalyn-wallpapers-pine-evil/secret.txt")),
                          ("absolute", secret)):
        esc = src / "escape.txt"
        esc.unlink(missing_ok=True)
        esc.symlink_to(target)
        r = subprocess.run([sys.executable, str(STORE), "check", "wallpaper", str(src)],
                           env=env, capture_output=True, text=True, timeout=60)
        ok(r.returncode != 0 and "links outside the folder" in (r.stdout + r.stderr),
           f"no_escapes rejects {label} sibling-prefix symlink: {(r.stdout + r.stderr).strip()[:160]}")
        esc.unlink()
    # a symlink that stays inside the package root must still be accepted
    sub = src / "sub"
    sub.mkdir()
    (sub / "ok.txt").symlink_to("../index.json")
    r = subprocess.run([sys.executable, str(STORE), "check", "wallpaper", str(src)],
                       env=env, capture_output=True, text=True, timeout=60)
    ok(r.returncode == 0, f"no_escapes accepts in-tree symlink: {(r.stdout + r.stderr).strip()[:160]}")

print(f"store: {fails} failures")
sys.exit(1 if fails else 0)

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
ok(cmd == ["chromium", "--app=https://www.reddit.com/"],
   "a Chromium web app opens in the browser's own profile (its sign-ins) and passes no --class, "
   "which the browser's own windows would wear: %s" % cmd)
ok(wa.chromium_app_class({"url": "https://github.com/settings/profile"}, "chromium")
   == "chrome-github.com__settings_profile-Default", "Chromium's Wayland app id carries the URL's path")
fx = wa.launch_command(app, "firefox")
ok(fx == ["firefox", "--new-window", "https://www.reddit.com/"],
   "a Firefox web app opens in the browser's own profile too, for its sessions and cookies: %s" % fx)
# a web app's own browser wins while it is installed, the default otherwise
wa.browser_installed = lambda b: b in ("chromium", "brave", "firefox")
cfg = {"browser": "chromium"}
ok(wa.app_browser(dict(app, browser="brave"), cfg) == "brave", "a web app opens in its own browser")
ok(wa.app_browser(dict(app, browser="vivaldi"), cfg) == "chromium", "or the default one when its own is gone")
ok(wa.app_browser(app, cfg) == "chromium", "and the default one when it has none")
# the browsers stay on Wayland below scale 1 (one X11 process gives all its windows one class)
os = __import__("os")
for c in ("chromium", "brave", "google-chrome-stable", "vivaldi-stable"):
    ok(launch.is_browser(c), f"{c} is a browser")
ok(not launch.is_browser("discord"), "an Electron app is not")
# above scale 1 Chromium and Electron start on Wayland (sharp there), unless told otherwise
import io, contextlib, json
def dry(scale, cmd):
    launch.screen_scale = lambda name="": scale
    os.environ["AEQUALYN_LAUNCH_DRY_RUN"] = "1"
    os.environ["WAYLAND_DISPLAY"] = "wayland-1"
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        launch.main(["--", *cmd])
    return json.loads(out.getvalue())["cmd"]
ok(dry(1.5, ["discord"]) == ["discord", "--ozone-platform=wayland"], "an Electron app above 1 starts on Wayland")
ok(dry(2, ["chromium"]) == ["chromium", "--ozone-platform=wayland"], "a browser above 1 starts on Wayland")
ok(dry(1.5, ["discord", "--ozone-platform=x11"]) == ["discord", "--ozone-platform=x11"], "a platform it was given stays")
ok(dry(1.5, ["kitty"]) == ["kitty"], "other apps above 1 run as they are")
ok(dry(1, ["discord"]) == ["discord"], "at 1 nothing changes")
ok(dry(0.75, ["discord"])[:2] == ["discord", "--ozone-platform=x11"], "below 1 an Electron app still goes through XWayland")
# Java: the JetBrains IDEs (the <ide>-jre packages) the right size at any scale
import tempfile
def java(scale, cmd, **env):
    launch.screen_scale = lambda name="": scale
    keep = dict(os.environ)
    os.environ.update({"AEQUALYN_LAUNCH_DRY_RUN": "1", "WAYLAND_DISPLAY": "wayland-1", "DISPLAY": ":0"})
    for k in ("HYPRLAND_INSTANCE_SIGNATURE", "_JAVA_OPTIONS", "_JAVA_AWT_WM_NONREPARENTING"):
        os.environ.pop(k, None)
    os.environ.update(env)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        launch.main(["--", *cmd])
    os.environ.clear(); os.environ.update(keep)
    return json.loads(out.getvalue())
with tempfile.TemporaryDirectory() as d:
    ide = pathlib.Path(d, "clion")
    (ide / "bin").mkdir(parents=True); (ide / "jbr").mkdir()
    (ide / "product-info.json").write_text("{}")
    (ide / "bin/clion").write_bytes(b"\x7fELF"); (ide / "bin/clion").chmod(0o755)
    link = pathlib.Path(d, "start"); link.symlink_to(ide / "bin/clion")
    hypr = {"HYPRLAND_INSTANCE_SIGNATURE": "x"}
    r = java(0.75, [str(link)], **hypr)
    ok("toolkit.name=XToolkit" in r["env"]["_JAVA_OPTIONS"] and "uiScale=-1" in r["env"]["_JAVA_OPTIONS"], "an IDE below 1 on Hyprland is drawn at the screen's own pixels")
    ok(r["cmd"] == [str(link)] and "QT_SCALE_FACTOR" not in r["env"], "and gets no options for other kinds of app")
    ok("uiScale=1.3333" in java(0.75, [str(link)])["env"]["_JAVA_OPTIONS"], "on niri and labwc it is drawn larger")
    r = java(1.5, [str(link)], **hypr)
    ok("toolkit.name=WLToolkit" in r["env"]["_JAVA_OPTIONS"] and "uiScale=-1" in r["env"]["_JAVA_OPTIONS"], "above 1 it follows the screen on Wayland")
    ok("_JAVA_OPTIONS" not in java(1, [str(link)], **hypr)["env"], "at 1 its own options stay")
    ok(java(0.75, [str(link)], _JAVA_OPTIONS="-Xmx1g", **hypr)["env"]["_JAVA_OPTIONS"].startswith("-Xmx1g "), "options you set stay")
    ok(java(1, ["java", "-jar", "a.jar"])["env"] == {"_JAVA_AWT_WM_NONREPARENTING": "1"}, "any Java app: no waiting for a window frame")
    r = java(0.75, ["env", "BAMF_DESKTOP_FILE_HINT=/x.desktop", "discord"], **hypr)
    ok(r["cmd"][:4] == ["env", "BAMF_DESKTOP_FILE_HINT=/x.desktop", "discord", "--ozone-platform=x11"], "a snap started through env gets its options after its own name")
print("launch:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

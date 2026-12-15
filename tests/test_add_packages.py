#!/usr/bin/env python3
"""python3 tests/test_add_packages.py -- the installer's chosen apps, added at the first start with internet"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(pending, args=(), net=True, unknown="", broken="", sync=True, autologin=True, staged=True):
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        (t / "bin").mkdir(); (t / "aq/packages/profiles").mkdir(parents=True)
        (t / "aq/packages/profiles/creative.packages").write_text("# art\ngimp\nkrita   # paint\n")
        (t / "aq/packages/compositor-hyprland.packages").write_text("hyprland\nportal-hyprland\n")
        (t / "aq/packages/compositor-niri.packages").write_text("niri\nxwayland-satellite\n")
        (t / "aq/packages/compositor-labwc.packages").write_text("labwc\nlibinput\n")
        (t / "aq/packages/gaming-session.packages").write_text("gamescope\npython-evdev\n")
        (t / "aq/assets/wayland-sessions").mkdir(parents=True)
        for n in ("aequalyn", "aequalyn-niri", "aequalyn-gaming"):
            (t / f"aq/assets/wayland-sessions/{n}.desktop").write_text("[Desktop Entry]\n")
        (t / "aq/variants/labwc/assets/wayland-sessions").mkdir(parents=True)
        (t / "aq/variants/labwc/assets/wayland-sessions/aequalyn-labwc.desktop").write_text("[Desktop Entry]\n")
        (t / "aq/assets/udev").mkdir(parents=True)
        (t / "aq/assets/udev/71-aequalyn-pad.rules").write_text("# pad\n")
        (t / "aq/install.sh").write_text("#!/usr/bin/env bash\n# stage stub\n")
        (t / "home").mkdir(exist_ok=True)
        if staged:
            # the home trees a successful staging leaves behind (runuser is stubbed out)
            for rel in (".config/hypr/hyprland.lua", ".config/quickshell/shell.qml",
                        ".config/niri/aequalyn.kdl", ".config/quickshell-niri/shell.qml",
                        ".config/labwc/environment", ".config/quickshell-labwc/shell.qml",
                        ".config/aequalyn/gaming/hyprland.lua"):
                f = t / "home" / rel
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text("x\n")
        if autologin:
            (t / "autologin.conf").write_text("[Autologin]\nUser=u\nSession=aequalyn\nRelogin=false\n")
        if pending is not None:
            (t / "pending").write_text(pending)
        (t / "have").write_text("")
        stubs = {
            "ping": f"exit {0 if net else 1}", "pacman-key": "exit 0", "sleep": "exit 0",
            "runuser": f"echo \"RUNUSER $*\" >> {t}/runuser.log\nexit 0",
            "pacman": f'''echo "$*" >> {t}/calls
case "$1" in
  -Sy) exit {0 if sync else 1} ;;
  -Sp) case " {unknown} " in *" $4 "*) exit 1 ;; esac ;;
  -Su|-S) shift; for p in "$@"; do case "$p" in --*) ;; *) case " {broken} " in *" $p "*) exit 1 ;; esac ;; esac; done
          for p in "$@"; do case "$p" in --*) ;; *) echo "$p" >> {t}/have ;; esac; done ;;
  -Qq) grep -qx -- "$2" {t}/have ;;
  -Qqg) exit 1 ;;
esac'''}
        for k, v in stubs.items():
            (t / "bin" / k).write_text("#!/bin/bash\n" + v + "\n")
            (t / "bin" / k).chmod(0o755)
        r = subprocess.run(["unshare", "-r", "bash", str(ROOT / "bin/aequalyn-add-packages"), *args], capture_output=True, text=True, timeout=60,
                           env=dict(os.environ, PATH=f"{t}/bin:/usr/bin", AEQUALYN_PENDING=str(t / "pending"), AEQUALYN_ROOT=str(t / "aq"),
                                    AEQUALYN_SESSIONS_DIR=str(t / "sessions"), AEQUALYN_ETC_SESSIONS_DIR=str(t / "etc-sessions"),
                                    AEQUALYN_UDEV_DIR=str(t / "udev"), AEQUALYN_AUTOLOGIN_CONF=str(t / "autologin.conf"),
                                    AEQUALYN_BASE_COMPOSITORS=str(t / "base-compositors"), AEQUALYN_DAILY_COMPOSITORS=str(t / "daily-compositors"),
                                    AEQUALYN_PACMAN_LOG=str(t / "pacman.log"),
                                    AEQUALYN_TARGET_HOME=str(t / "home")))
        left = (t / "pending").read_text().split() if (t / "pending").exists() else None
        sess = {p.name for p in (t / "sessions").glob("*.desktop")} if (t / "sessions").exists() else set()
        auto = (t / "autologin.conf").read_text() if (t / "autologin.conf").exists() else None
        calls = (t / "runuser.log").read_text() if (t / "runuser.log").exists() else ""
        return r.returncode, set((t / "have").read_text().split()), left, r.stdout + r.stderr, sess, auto, calls


ok(run("gimp\nkrita\n")[:3] == (0, {"gimp", "krita"}, None), "all that waits is installed, once")
ok(run(None)[:3] == (0, set(), None), "nothing waiting, nothing done")
ok(run("gimp\n", net=False)[:3] == (1, set(), ["gimp"]), "without internet it stays waiting")
ok(run("gimp\n", sync=False)[:3] == (1, set(), ["gimp"]), "and when the mirrors fail")
ok(run("gimp\ngone\n", unknown="gone")[:3] == (0, {"gimp"}, None), "a name nobody knows is left out")
ok(run("gimp\nbad\nkrita\n", broken="bad")[:3] == (1, {"gimp", "krita"}, ["bad"]), "one that fails does not keep the others out, and is tried again")
ok(run("--config\n-x\nrm -rf\n;id\ngimp\n")[1] == {"gimp"}, "only package names are taken")
ok(run(None, ["--profile", "creative"])[:3] == (0, {"gimp", "krita"}, None), "a profile at any time")
ok(run(None, ["--profile", "../x"])[0] == 2 and run(None, ["--profile", "none"])[0] == 2, "no other profile")
# pulling a compositor later: its packages, its greeter entry, autologin follows
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "niri"])
ok(rc == 0 and {"niri", "xwayland-satellite"} <= have, "compositor niri: its packages are installed")
ok("install.sh" in calls and "AEQUALYN_COMPOSITORS=niri" in calls, "compositor niri: its session home is staged via install.sh")
ok(sess == {"aequalyn-niri.desktop"}, "compositor niri: its greeter entry lands")
ok(auto is not None and "Session=aequalyn-niri\n" in auto, "compositor niri: autologin now boots niri")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "labwc"])
ok(rc == 0 and {"labwc", "libinput"} <= have and sess == {"aequalyn-labwc.desktop"}
   and auto is not None and "Session=aequalyn-labwc\n" in auto, "compositor labwc: packages, entry, autologin")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "gaming"])
ok("AEQUALYN_GAMING_SESSION=true" in calls and "AEQUALYN_COMPOSITORS=hyprland" in calls, "compositor gaming: the hyprland+gaming home is staged")
ok(rc == 0 and {"hyprland", "gamescope", "python-evdev"} <= have and sess == {"aequalyn-gaming.desktop"}
   and auto is not None and "Session=aequalyn\n" in auto, "compositor gaming: hyprland + gaming packages, entry, daily autologin unchanged")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "hyprland"])
ok(rc == 0 and "hyprland" in have and sess == {"aequalyn.desktop"}
   and auto is not None and "Session=aequalyn\n" in auto, "compositor hyprland: packages, entry, autologin")
ok(run(None, ["--compositor", "wayland"])[0] == 2 and run(None, ["--compositor"])[0] == 2, "no other compositor")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "niri"], net=False)
ok(rc == 1 and have == set() and sess == set() and auto is not None and "Session=aequalyn\n" in auto,
   "offline pull: nothing installed, no entry, autologin untouched, tried again later")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "niri"], autologin=False)
ok(rc == 0 and sess == {"aequalyn-niri.desktop"} and auto is None, "no autologin config: entry lands, none is created")
rc, have, left, out, sess, auto, calls = run(None, ["--compositor", "niri"], staged=False)
ok(rc == 1 and sess == set() and "staging" in out and "could not stage" not in out
   and "staging the niri session failed" in out,
   "staging that leaves no home trees: loud failure, no greeter entry yet (re-run retries)")

print("add packages:", fails, "failures")
sys.exit(1 if fails else 0)

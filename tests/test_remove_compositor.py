#!/usr/bin/env python3
"""python3 tests/test_remove_compositor.py -- aequalyn remove compositor: packages and
greeter entries go, shared packages of remaining sessions stay, the ISO compositor and
the last daily one can never be removed, and removing gaming takes Hyprland with it
only when Hyprland is not a daily compositor of this system."""
import os, pathlib, subprocess, sys, tarfile, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run(name, have=(), base=None, daily=None, autologin="aequalyn", entries=(), paclog=None, home=(), current=""):
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        (t / "bin").mkdir()
        (t / "aq/packages").mkdir(parents=True)
        (t / "aq/packages/compositor-hyprland.packages").write_text("hyprland\nportal-hyprland\n")
        (t / "aq/packages/compositor-niri.packages").write_text("niri\nswayidle\nxwayland-satellite\n")
        (t / "aq/packages/compositor-labwc.packages").write_text("labwc\nlibinput\nswayidle\nwtype\n")
        (t / "aq/packages/gaming-session.packages").write_text("gamescope\npython-evdev\nwtype\n")
        (t / "have").write_text("".join(p + "\n" for p in have))
        (t / "removed").write_text("")
        if base is not None:
            (t / "base").write_text(base + "\n")
        if daily is not None:
            (t / "daily").write_text(daily + "\n")
        if autologin:
            (t / "autologin.conf").write_text(f"[Autologin]\nUser=u\nSession={autologin}\nRelogin=false\n")
        for e in entries:
            d = t / "sessions"; d.mkdir(exist_ok=True)
            (d / f"{e}.desktop").write_text("[Desktop Entry]\n")
            ed = t / "etc-sessions"; ed.mkdir(exist_ok=True)
            (ed / f"{e}.desktop").write_text("[Desktop Entry]\n")
        (t / "udev").mkdir(exist_ok=True)
        (t / "udev/71-aequalyn-pad.rules").write_text("# pad\n")
        # paclog: a list of transactions, each a list of package names installed in it
        _log = []
        for i, tx in enumerate(paclog or []):
            _log.append(f"[2026-12-15T10:00:0{i}+0000] [ALPM] transaction started")
            for p in tx:
                _log.append(f"[2026-12-15T10:00:0{i}+0000] [ALPM] installed {p} (1.0-1)")
            _log.append(f"[2026-12-15T10:00:1{i}+0000] [ALPM] transaction completed")
        (t / "pacman.log").write_text("\n".join(_log) + ("\n" if _log else ""))
        for rel in home:
            f = t / "home" / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("WP\n" if rel.endswith("wallpaper.conf") else "PAL\n" if "wallpaper-theme" in rel else "X\n")
        stub = f'''echo "$*" >> {t}/calls
case "$1" in
  -Qq) grep -qx -- "$2" {t}/have ;;
  -Qg) exit 1 ;;
  -Rns|-R)
    shift; for p in "$@"; do case "$p" in --*) ;; *) echo "$p" >> {t}/removed; sed -i "/^$p$/d" {t}/have ;; esac; done ;;
esac'''
        for k, v in (("pacman", stub), ("sleep", "exit 0")):
            (t / "bin" / k).write_text("#!/bin/bash\n" + v + "\n")
            (t / "bin" / k).chmod(0o755)
        r = subprocess.run(["unshare", "-r", "bash", str(ROOT / "bin/aequalyn-remove-compositor"), name],
                           capture_output=True, text=True, timeout=120,
                           env=dict(os.environ, PATH=f"{t}/bin:/usr/bin",
                                    AEQUALYN_ROOT=str(t / "aq"),
                                    AEQUALYN_BASE_COMPOSITORS=str(t / "base"),
                                    AEQUALYN_DAILY_COMPOSITORS=str(t / "daily"),
                                    AEQUALYN_SESSIONS_DIR=str(t / "sessions"),
                                    AEQUALYN_ETC_SESSIONS_DIR=str(t / "etc-sessions"),
                                    AEQUALYN_UDEV_DIR=str(t / "udev"),
                                    AEQUALYN_AUTOLOGIN_CONF=str(t / "autologin.conf"),
                                    AEQUALYN_PACMAN_LOG=str(t / "pacman.log"),
                                    AEQUALYN_TARGET_HOME=str(t / "home"),
                                    AEQUALYN_CURRENT_SESSION=current))
        removed = set((t / "removed").read_text().split())
        sess = {p.name for p in (t / "sessions").glob("*.desktop")} if (t / "sessions").exists() else set()
        auto = (t / "autologin.conf").read_text() if (t / "autologin.conf").exists() else ""
        daily_after = (t / "daily").read_text().strip() if (t / "daily").exists() else None
        base_after = (t / "base").read_text().strip() if (t / "base").exists() else None
        home_files = {str(p.relative_to(t / "home")) for p in (t / "home" / ".config").rglob("*") if p.is_file()} \
            if (t / "home" / ".config").exists() else set()
        backups, members = [], set()
        bdir = t / "home/.local/state/aequalyn"
        if bdir.exists():
            for b in sorted(bdir.glob("removed-*.tar.gz")):
                backups.append(b.name)
                with tarfile.open(b) as tf:
                    members |= set(tf.getnames())
        def probe(rel):
            f = t / "home" / rel
            return f.read_text().strip() if f.exists() else None
        shared = (probe(".config/quickshell/wallpaper.conf"),
                  probe(".config/quickshell/theme-switcher/wallpaper-theme.json"))
        return r.returncode, removed, sess, auto, daily_after, r.stdout + r.stderr, base_after, home_files, backups, members, shared


# pulled niri on a hyprland base: removable, entry gone, autologin stays hyprland
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "niri", "xwayland-satellite", "swayidle"),
                                     base="hyprland", daily="hyprland niri", entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and {"niri", "xwayland-satellite", "swayidle"} <= rem,
   "remove pulled niri: its packages go (nothing remaining needs swayidle)")
ok(sess == {"aequalyn.desktop"} and daily == "hyprland" and "Session=aequalyn\n" in auto,
   "remove pulled niri: entry gone, daily shrinks, autologin unchanged")

# the ISO compositor can never be removed
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("hyprland", have=("hyprland", "niri"), base="hyprland",
                                      daily="hyprland niri", entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem and sess == {"aequalyn.desktop", "aequalyn-niri.desktop"},
   "remove the ISO compositor: refused, nothing touched")

# the last daily one can never be removed either (even a pulled one on a system
# whose ISO compositor is somehow already gone -- belt and braces)
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("niri",), base="niri", daily="niri",
                                      autologin="aequalyn-niri", entries=("aequalyn-niri",))
ok(rc == 1 and not rem, "remove the only daily compositor: refused")

# the boot session itself can never be removed, even a pulled one
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "niri"), base="hyprland",
                                      daily="hyprland niri", autologin="aequalyn-niri",
                                      entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem and sess == {"aequalyn.desktop", "aequalyn-niri.desktop"},
   "remove the autologin runner: refused, nothing touched")

# base transfer: ISO hyprland, pulled niri and made it autologin -> hyprland may go,
# and niri becomes the protected base
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("hyprland", have=("hyprland", "portal-hyprland", "niri"),
                                      base="hyprland", daily="hyprland niri", autologin="aequalyn-niri",
                                      entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and {"hyprland", "portal-hyprland"} <= rem and "niri" not in rem
   and sess == {"aequalyn-niri.desktop"} and daily == "niri" and base_after == "niri"
   and "Session=aequalyn-niri\n" in auto,
   "transfer: remove the ISO compositor once another is the boot session; protection moves to it")

# no autologin config at all: base removal still transfers to the first remaining daily
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("hyprland", have=("hyprland", "niri"), base="hyprland",
                                      daily="hyprland niri", autologin="",
                                      entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and "hyprland" in rem and base_after == "niri" and daily == "niri",
   "transfer without autologin config: protection moves to the first remaining daily")

# shared packages of a remaining session stay: swayidle is in both lists
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("niri", "labwc", "swayidle", "libinput"), base="labwc",
                                      daily="niri labwc", autologin="aequalyn-labwc",
                                      entries=("aequalyn-niri", "aequalyn-labwc"))
ok(rc == 0 and "niri" in rem and "swayidle" not in rem and "libinput" not in rem,
   "remove niri with labwc staying: shared swayidle/libinput are kept")

# gaming on a niri base (hyprland present only for gaming): removing gaming takes hyprland
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("gaming", have=("niri", "hyprland", "portal-hyprland", "gamescope", "python-evdev", "wtype"),
                                      base="niri", daily="niri", autologin="aequalyn-niri",
                                      entries=("aequalyn-niri", "aequalyn-gaming", "aequalyn"))
ok(rc == 0 and {"gamescope", "python-evdev", "hyprland", "portal-hyprland"} <= rem
   and sess == {"aequalyn-niri.desktop"} and daily == "niri",
   "remove gaming (niri base): gaming + hyprland packages and entries go, niri stays")

# gaming on a hyprland base: hyprland stays
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("gaming", have=("hyprland", "gamescope", "python-evdev"),
                                      base="hyprland", daily="hyprland", entries=("aequalyn", "aequalyn-gaming"))
ok(rc == 0 and {"gamescope", "python-evdev"} <= rem and "hyprland" not in rem
   and sess == {"aequalyn.desktop"},
   "remove gaming (hyprland base): only gaming packages go")

# gaming on labwc base: wtype (shared with labwc) stays
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("gaming", have=("labwc", "wtype", "gamescope"), base="labwc",
                                      daily="labwc", autologin="aequalyn-labwc",
                                      entries=("aequalyn-labwc", "aequalyn-gaming"))
ok(rc == 0 and "gamescope" in rem and "wtype" not in rem and "labwc" not in rem,
   "remove gaming (labwc base): shared wtype and labwc stay")

# not-installed and invalid names
ok(run("gaming", have=("niri",), base="niri", daily="niri")[0] == 1, "remove gaming when not installed: refused")
ok(run("wayland")[0] == 2 and run("")[0] == 2, "an unknown compositor name is a usage error")

# no state files (pre-record install): autologin hyprland derives the base;
# niri (also installed) is removable, hyprland is not
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "niri"), entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and "niri" in rem, "no state files: derived base (autologin) protected, the other removable")
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("hyprland", have=("hyprland", "niri"), entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem, "no state files: the autologin compositor cannot be removed")

# gaming-only is not a reachable state: even with autologin on the gaming
# session, the last daily compositor cannot be removed (a daily always
# remains, so the user can never be stuck on the console alone)
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("hyprland", have=("hyprland", "gamescope"), base="hyprland",
                                      daily="hyprland", autologin="aequalyn-gaming",
                                      entries=("aequalyn", "aequalyn-gaming"))
ok(rc == 1 and not rem and sess == {"aequalyn.desktop", "aequalyn-gaming.desktop"},
   "autologin=gaming: the last daily still cannot be removed (never gaming-only)")

# no state files, autologin already flipped to a pulled niri by an earlier pull:
# the record must come from pacman's log (hyprland in the ISO transaction,
# niri only in a later one), not from the current autologin session
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "gamescope", "niri"),
                                      autologin="aequalyn-niri", paclog=[["hyprland", "gamescope"], ["niri"]],
                                      entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem and base_after == "hyprland",
   "no record + autologin already niri: base derived from pacman's log (hyprland), still boot-refused only")
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "gamescope", "niri"),
                                      autologin="aequalyn", paclog=[["hyprland", "gamescope"], ["niri"]],
                                      entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and "niri" in rem and base_after == "hyprland",
   "no record, log-derived base hyprland: pulled niri is removable")

# both installed by the ISO (same first transaction): both are base
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run("niri", have=("hyprland", "niri"),
                                      paclog=[["hyprland", "niri"]], entries=("aequalyn", "aequalyn-niri"))
ok(rc == 0 and "niri" in rem and base_after == "hyprland",
   "no record, both in the ISO transaction: niri removal transfers protection to hyprland")

# home trees: backed up first, then removed; other sessions' trees stay
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "niri", have=("hyprland", "niri"), base="hyprland", daily="hyprland niri",
    entries=("aequalyn", "aequalyn-niri"),
    home=(".config/quickshell-niri/shell.qml", ".config/niri/user-keys.kdl",
          ".config/quickshell/shell.qml", ".config/hypr/hyprland.lua"))
ok(rc == 0 and ".config/quickshell-niri/shell.qml" not in home_files
   and ".config/niri/user-keys.kdl" not in home_files
   and ".config/quickshell/shell.qml" in home_files and ".config/hypr/hyprland.lua" in home_files,
   "remove niri: its shell tree and config are gone from home, hyprland's stay")
ok(len(backups) == 1 and backups[0].startswith("removed-niri-")
   and any(m.endswith("user-keys.kdl") for m in members),
   "remove niri: the home trees were backed up first (user files included)")

# removing hyprland itself: tree + config go, canonical shared state survives
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "hyprland", have=("hyprland", "niri"), base="hyprland", daily="hyprland niri",
    autologin="aequalyn-niri", entries=("aequalyn", "aequalyn-niri"),
    home=(".config/quickshell/shell.qml", ".config/quickshell/wallpaper.conf",
          ".config/quickshell/theme-switcher/wallpaper-theme.json", ".config/hypr/aequalyn/user.lua",
          ".config/quickshell-niri/shell.qml"))
ok(rc == 0 and ".config/quickshell/shell.qml" not in home_files
   and ".config/hypr/aequalyn/user.lua" not in home_files
   and ".config/quickshell-niri/shell.qml" in home_files,
   "remove hyprland (transfer): hyprland tree+config gone, niri tree stays")
ok(shared == ("WP", "PAL"), "remove hyprland: shared wallpaper/palette state preserved in minimal quickshell/")

# gaming removal clears its home dirs (and hyprland's, when it only came for gaming)
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "gaming", have=("niri", "hyprland", "gamescope"), base="niri", daily="niri",
    autologin="aequalyn-niri", entries=("aequalyn-niri", "aequalyn-gaming", "aequalyn"),
    home=(".config/aequalyn/gaming/hyprland.lua", ".config/aequalyn/gaming-user.lua",
          ".config/quickshell/shell.qml", ".config/quickshell/wallpaper.conf", ".config/hypr/hyprland.lua"))
ok(rc == 0 and ".config/aequalyn/gaming/hyprland.lua" not in home_files
   and ".config/hypr/hyprland.lua" not in home_files
   and ".config/quickshell/shell.qml" not in home_files and shared[0] == "WP"
   and len(backups) == 2,
   "remove gaming (niri base): gaming + hyprland home trees gone (backed up), shared state kept")

# the session you are sitting in can never be removed, even when autologin
# points elsewhere and it would otherwise be removable (transfer-eligible)
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "hyprland", have=("hyprland", "niri"), base="hyprland", daily="hyprland niri",
    autologin="aequalyn-niri", current="hyprland", entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem and sess == {"aequalyn.desktop", "aequalyn-niri.desktop"},
   "sitting in hyprland: removing hyprland refused even though autologin is niri")
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "niri", have=("hyprland", "niri"), base="hyprland", daily="hyprland niri",
    autologin="aequalyn", current="niri", entries=("aequalyn", "aequalyn-niri"))
ok(rc == 1 and not rem, "sitting in niri: removing niri refused even though autologin is hyprland")
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "hyprland", have=("hyprland", "niri", "gamescope"), base="hyprland", daily="hyprland niri",
    autologin="aequalyn-niri", current="gaming", entries=("aequalyn", "aequalyn-niri", "aequalyn-gaming"))
ok(rc == 1 and not rem, "sitting in gaming: removing hyprland refused (gaming runs on it)")
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "gaming", have=("hyprland", "gamescope"), base="hyprland", daily="hyprland",
    current="gaming", entries=("aequalyn", "aequalyn-gaming"))
ok(rc == 1 and not rem, "sitting in gaming: removing gaming refused")

# never gaming-only, never nothing: with no daily compositor installed,
# gaming removal refuses too (it would take the Hyprland it runs on with it)
rc, rem, sess, auto, daily, out, base_after, home_files, backups, members, shared = run(
    "gaming", have=("hyprland", "gamescope"), base="", daily="",
    entries=("aequalyn-gaming",))
ok(rc == 1 and not rem and sess == {"aequalyn-gaming.desktop"},
   "no daily installed: removing gaming refused (never left with nothing)")

ok("date -u +%Y%m%d-%H%M%S" in (ROOT / "bin/aequalyn-remove-compositor").read_text(),
   "removal backups are UTC-stamped (restored from the UTC-clocked live ISO)")

print("remove compositor:", fails, "failures")
sys.exit(1 if fails else 0)

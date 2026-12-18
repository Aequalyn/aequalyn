#!/usr/bin/env python3
"""python3 tests/test_install_selection.py -- install.sh copies only the selected
sessions' trees into a fresh home (the installer's Desktop selection, passed as
AEQUALYN_COMPOSITORS / AEQUALYN_GAMING_SESSION): no other runner's shell, compositor
config or gaming config appears. With no selection in the env a fresh home still gets
every variant, and an update (also no env) keeps exactly the variants already there."""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def run_install(target, compositors=None, gaming=None, skel=False, session=None):
    env = dict(os.environ)
    for k in ("AEQUALYN_COMPOSITORS", "AEQUALYN_COMPOSITOR", "AEQUALYN_GAMING_SESSION"):
        env.pop(k, None)
    if session is not None:
        env["AEQUALYN_COMPOSITOR"] = session     # what every Aequalyn session exports
    if compositors is not None:
        env["AEQUALYN_COMPOSITORS"] = compositors
    if gaming is not None:
        env["AEQUALYN_GAMING_SESSION"] = gaming
    args = ["bash", str(ROOT / "install.sh"), "--target", str(target)]
    if skel:
        args.append("--skel")
    r = subprocess.run(args, capture_output=True, text=True, timeout=600, env=env)
    ok(r.returncode == 0, f"install.sh runs ({compositors}, gaming={gaming}): {r.stderr.strip()[-300:]}")


def has(target, rel):
    return (target / rel).exists()


with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)

    t = td / "niri-only"
    run_install(t, "niri", "false")
    ok(has(t, ".config/quickshell-niri/shell.qml"), "niri selected: niri shell tree installed")
    ok(has(t, ".config/niri/config.kdl"), "niri selected: niri config installed")
    ok(not has(t, ".config/quickshell/shell.qml"), "niri selected: no hyprland shell tree")
    ok(not has(t, ".config/quickshell-labwc/shell.qml"), "niri selected: no labwc shell tree")
    ok(not has(t, ".config/labwc/autostart"), "niri selected: no labwc config")
    ok(not has(t, ".config/hypr/hyprland.lua"), "niri selected: no hyprland config")
    ok(not has(t, ".config/aequalyn/gaming/hyprland.lua"), "gaming off: no gaming config")
    wd = t / ".local/bin/aequalyn-watchdog"
    ok(wd.is_symlink() and wd.exists(), "niri selected: watchdog link resolves into the niri tree")

    # an update with no selection in the env keeps the pruned set pruned
    run_install(t)
    ok(has(t, ".config/quickshell-niri/shell.qml") and not has(t, ".config/quickshell/shell.qml")
       and not has(t, ".config/hypr/hyprland.lua"), "update without env: still niri only")
    bks = list((t / ".local/state/aequalyn/backups").glob("before-update-*.tar.gz"))
    ok(len(bks) == 1 and bks[0].name[14:22].isdigit(), "the pre-update backup exists (UTC-stamped name)")

    t = td / "niri-gaming"
    run_install(t, "niri", "true")
    ok(has(t, ".config/quickshell-niri/shell.qml"), "niri+gaming: niri shell tree")
    ok(has(t, ".config/quickshell/shell.qml"), "niri+gaming: hyprland shell tree brought in for gaming")
    ok(has(t, ".config/hypr/hyprland.lua"), "niri+gaming: hyprland config (gaming loads parts of it)")
    ok(has(t, ".config/aequalyn/gaming/hyprland.lua"), "niri+gaming: gaming config")
    ok(not has(t, ".config/quickshell-labwc/shell.qml"), "niri+gaming: no labwc shell tree")

    t = td / "all"
    run_install(t)
    ok(all(has(t, f".config/{d}/shell.qml") for d in ("quickshell", "quickshell-niri", "quickshell-labwc")),
       "no selection env (standalone): every shell tree, as before")
    ok(has(t, ".config/hypr/hyprland.lua") and has(t, ".config/labwc/autostart")
       and has(t, ".config/aequalyn/gaming/hyprland.lua"), "no selection env: every compositor config + gaming")

    # an update run from a terminal in a labwc session (which exports
    # AEQUALYN_COMPOSITOR=labwc) still brings every installed desktop up to date
    for d in ("quickshell-niri", "quickshell-labwc"):
        (t / ".config" / d / "stale-marker").write_text("old")
    run_install(t, session="labwc")
    ok(all(not has(t, f".config/{d}/stale-marker") for d in ("quickshell-niri", "quickshell-labwc")),
       "update from inside a session: the niri and labwc shells are replaced too")
    ok(all(has(t, f".config/{d}/shell.qml") for d in ("quickshell", "quickshell-niri", "quickshell-labwc")),
       "update from inside a session: every shell tree stays")

print("install selection:", fails, "failures")
sys.exit(1 if fails else 0)

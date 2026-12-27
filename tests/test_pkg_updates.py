#!/usr/bin/env python3
"""aequalyn-pkg-updates reports what is installed, checks for updates and runs the
updates without ever mixing Arch and AUR choices or updating something missing.
Run: python3 tests/test_pkg_updates.py"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
# run as root, the command needs no sudo
ROOTS = "log " if os.geteuid() == 0 else "log sudo "
SCRIPT = ROOT / "bin/aequalyn-pkg-updates"


def stub(bin_dir, name, body):
    p = bin_dir / name
    p.write_text("#!/bin/sh\n" + body + "\n")
    p.chmod(0o755)
    return p


def harness():
    d = pathlib.Path(tempfile.mkdtemp(prefix="pkg-updates-"))
    bin_dir = d / "bin"
    home = d / "home"
    log = d / "calls.log"
    bin_dir.mkdir()
    home.mkdir()
    env = dict(os.environ)
    env["PATH"] = str(bin_dir)
    env["HOME"] = str(home)
    env["XDG_DATA_HOME"] = str(d / "data")
    env["XDG_STATE_HOME"] = str(d / "state")
    env["XDG_CACHE_HOME"] = str(d / "cache")
    env["CALLS"] = str(log)

    def call(*args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], env=env, capture_output=True, text=True, timeout=30)

    def calls():
        return log.read_text().splitlines() if log.exists() else []

    def log_stub():
        stub(bin_dir, "log", 'printf "%s\\n" "$*" >> "$CALLS"\n')

    return d, bin_dir, home, env, call, calls, log_stub, log


d, bin_dir, home, env, call, calls, log_stub, calls_log = harness()
try:
    # help has no side effects, even with no commands on PATH
    for flag in ("-h", "--help"):
        r = call(flag)
        assert r.returncode == 0 and "aequalyn-pkg-updates" in r.stdout, r.stderr
        assert "detect" in r.stdout and "update" in r.stdout
    assert calls() == [], "help ran something"

    # nothing installed: no sources at all
    out = json.loads(call("detect").stdout)
    assert out["sources"] == [], out
    assert not out["arch"] and not out["combinedArch"] and not out["snap"], out

    log_stub()
    stub(bin_dir, "pacman", 'printf "%s\\n" "log pacman $*" >> "$CALLS"; exit 0')
    stub(bin_dir, "yay", 'printf "%s\\n" "log yay $*" >> "$CALLS"; exit 0')
    stub(bin_dir, "flatpak", 'printf "%s\\n" "log flatpak $*" >> "$CALLS"; exit 0')
    out = json.loads(call("detect").stdout)
    assert out["arch"] and out["aurHelper"] == "yay" and out["combinedArch"], out
    assert out["flatpak"] and not out["snap"] and out["appimages"] == 0, out
    assert out["sources"] == ["arch", "flatpak"], out

    # check joins Arch and AUR into one source, and respects --sources
    stub(bin_dir, "checkupdates", 'printf "%s\\n" "foo 1.0 -> 1.1"; printf "%s\\n" "log checkupdates" >> "$CALLS"')
    stub(bin_dir, "yay", 'printf "%s\\n" "log yay $*" >> "$CALLS"; '
                         'if [ "$1" = "-Qua" ]; then printf "%s\\n" ":: Searching AUR" "bar 2-1 -> 3-1" "held 1-1 -> 2-1 [ignored]"; fi')
    stub(bin_dir, "flatpak", 'printf "%s\\n" "log flatpak $*" >> "$CALLS"; '
                             'if [ "$1" = "remote-ls" ]; then printf "%s\\n" "org.example.App"; fi')
    out = json.loads(call("check", "--sources", "arch,flatpak,snap,appimage").stdout)
    assert "arch" in out["sources"] and "flatpak" in out["sources"], out
    assert "snap" not in out["sources"] and "appimage" not in out["sources"], out
    assert out["sources"]["arch"]["count"] == 2, out
    assert out["sources"]["flatpak"]["count"] == 1, out
    assert out["total"] == 3 and out["available"] == ["arch", "flatpak"], out
    assert any("yay -Qua" in c for c in calls()), calls()

    # update arch uses the AUR helper alone: Arch + AUR in one command
    stub(bin_dir, "yay", 'printf "%s\\n" "yay $*" >> "$CALLS"')
    calls_log.write_text("")
    r = call("update", "arch")
    assert r.returncode == 0, r.stderr
    assert [c for c in calls() if c.startswith("yay ") and "--version" not in c] == ["yay -Syu"], calls()
    assert not any(c.startswith("pacman ") for c in calls()), calls()

    # snap detection and update
    stub(bin_dir, "snapd", 'exit 0')
    stub(bin_dir, "snap", 'printf "%s\\n" "log snap $*" >> "$CALLS"; '
                          'if [ "$1" = "version" ]; then printf "%s\\n" "snapd 2.70"; '
                          'elif [ "$1" = "refresh" ] && [ "$2" = "--list" ]; then '
                          'printf "%s\\n" "Name Version Rev Tracking Publisher Notes" "core22 2025 1 latest/stable canonical -"; fi')
    stub(bin_dir, "sudo", 'printf "%s\\n" "log sudo $*" >> "$CALLS"; exec "$@"')
    out = json.loads(call("detect").stdout)
    assert out["snap"] and "snap" in out["sources"], out
    out = json.loads(call("check", "--sources", "snap").stdout)
    assert out["sources"]["snap"]["count"] == 1, out
    calls_log.write_text("")
    r = call("update", "snap")
    assert r.returncode == 0, r.stderr + " | " + str(calls())
    assert ROOTS + "snap refresh" in calls(), calls()

    # AppImages: a file in ~/Applications is enough to make the source available
    apps = home / "Applications"
    apps.mkdir()
    (apps / "MyTool.AppImage").write_bytes(b"not a real image, only for detection")
    out = json.loads(call("detect").stdout)
    assert out["appimages"] == 1 and "appimage" in out["sources"], out

    # without an AUR helper, Arch is alone (no AUR choice at all)
    (bin_dir / "yay").unlink()
    out = json.loads(call("detect").stdout)
    assert out["arch"] and not out["combinedArch"] and out["aurHelper"] == "", out
    calls_log.write_text("")
    assert call("update", "arch").returncode == 0
    assert ROOTS + "pacman -Syu" in calls(), calls()
    assert not any(c.startswith("yay ") for c in calls()), calls()

    # a missing source is never updated
    (bin_dir / "flatpak").unlink()
    r = call("update", "flatpak")
    assert r.returncode != 0 and "not installed" in r.stderr, r

    # an AppImage from the Market follows the catalog alone, never its own update information;
    # one of yours is asked, and the catalog's others are not installed for you
    stub(bin_dir, "aequalyn-store", 'printf "%s\\n" "log store $*" >> "$CALLS"; '
                                     'case "$1" in '
                                     'refresh) exit ${OFFLINE:-0} ;; '
                                     'list) printf "%s\\n" "$MINE" ;; '
                                     'market) printf "%s\\n" '
                                     '\'[{"id":"app1","kind":"appimage","label":"App One","state":"update available"},'
                                     '{"id":"mine","kind":"appimage","label":"Same Name","state":"update available"},'
                                     '{"id":"app3","kind":"appimage","label":"New","state":"not installed"}]\' ;; esac')
    stub(bin_dir, "appimageupdatetool", 'printf "%s\\n" "log updater $*" >> "$CALLS"; '
                                         'if [ "$1" = "-j" ]; then case "$2" in *Silent*) exit 2;; esac; exit 1; fi; exit 0')
    for f in ("App1.AppImage", "Silent.AppImage"):
        (apps / f).write_bytes(b"x")
    env["MINE"] = json.dumps([{"id": "app1", "kind": "appimage", "label": "App One", "file": "App1.AppImage", "sha256": "abc"},
                              {"id": "mine", "kind": "appimage", "label": "MyTool", "file": "MyTool.AppImage", "sha256": ""}])
    got = json.loads(call("check", "--sources", "appimage").stdout)["sources"]["appimage"]
    assert got["items"] == ["App One", "MyTool"] and got["unchecked"] == 1 and got["error"] == "", got
    calls_log.write_text("")
    assert call("update", "appimage").returncode == 0
    assert [c for c in calls() if "install-market" in c] == ["log store install-market app1"], calls()
    assert [c.split("/")[-1] for c in calls() if " -O " in c] == ["MyTool.AppImage"], calls()
    env["OFFLINE"] = "1"
    got = json.loads(call("check", "--sources", "appimage").stdout)["sources"]["appimage"]
    assert got["error"], "a Market out of reach is not 'up to date'"
    (bin_dir / "appimageupdatetool").unlink()
    got = json.loads(call("check", "--sources", "appimage").stdout)["sources"]["appimage"]
    assert got["unchecked"] == 2, got

    # what could not be asked is an error, never "up to date"; nothing newer is not an error
    def arch(body, helper=None):
        stub(bin_dir, "checkupdates", body)
        if helper:
            stub(bin_dir, "yay", 'if [ "$1" = "--version" ]; then exit 0; fi; ' + helper)
        return json.loads(call("check", "--sources", "arch").stdout)["sources"]["arch"]
    assert arch("exit 2") == {"count": 0, "items": [], "error": ""}
    assert "fetch" in arch('echo "==> ERROR: Cannot fetch updates" >&2; exit 1')["error"]
    assert arch("exit 2", "exit 1")["error"] == ""
    assert arch("exit 2", 'echo "warning: foo is not in the AUR" >&2; exit 1')["error"] == ""
    got = arch('echo "a 1-1 -> 2-1"', 'echo "error: dial tcp: timeout" >&2; exit 1')
    assert got["count"] == 1 and "timeout" in got["error"], got

    # a helper that no longer starts (built for an older pacman) doesn't hold up Arch
    stub(bin_dir, "yay", "exit 127")
    assert json.loads(call("detect").stdout)["aurHelper"] == ""
    calls_log.write_text("")
    assert call("update", "arch").returncode == 0 and ROOTS + "pacman -Syu" in calls(), calls()

    # without pacman-contrib the lists are fetched into a copy of our own, never the system's
    (bin_dir / "checkupdates").unlink()
    assert "pacman-contrib" in json.loads(call("check", "--sources", "arch").stdout)["sources"]["arch"]["error"]
    stub(bin_dir, "fakeroot", 'shift; exec "$@"')
    stub(bin_dir, "pacman-conf", "echo " + str(d / "sysdb") + "/")
    stub(bin_dir, "pacman", 'printf "%s\\n" "log pacman $*" >> "$CALLS"; case "$1" in -Qu) echo "a 1-1 -> 2-1";; esac')
    calls_log.write_text("")
    got = json.loads(call("check", "--sources", "arch").stdout)["sources"]["arch"]
    assert got["items"] == ["a 1-1 -> 2-1"] and not got["error"], got
    own = str(d / "cache/aequalyn/pacman")
    for c in calls():
        if " -Sy" in c or " -Qu" in c:
            assert "--dbpath " + own in c, c
    assert os.readlink(own + "/local") == str(d / "sysdb/local")
    print("pkg updates: ok")
finally:
    import shutil
    shutil.rmtree(d, ignore_errors=True)

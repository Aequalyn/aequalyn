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
                         'if [ "$1" = "-Qua" ]; then printf "%s\\n" "bar: 2 -> 3"; fi')
    stub(bin_dir, "flatpak", 'printf "%s\\n" "log flatpak $*" >> "$CALLS"; '
                             'if [ "$2" = "remote-ls" ]; then printf "%s\\n" "org.example.App"; fi')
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
    assert [c for c in calls() if c.startswith("yay ")] == ["yay -Syu"], calls()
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
    assert "log sudo snap refresh" in calls(), calls()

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
    assert "log sudo pacman -Syu" in calls(), calls()
    assert not any(c.startswith("yay ") for c in calls()), calls()

    # a missing source is never updated
    (bin_dir / "flatpak").unlink()
    r = call("update", "flatpak")
    assert r.returncode != 0 and "not installed" in r.stderr, r

    # Market AppImages and self-updating AppImages
    stub(bin_dir, "aequalyn-store", 'printf "%s\\n" "log store $*" >> "$CALLS"; '
                                     'case "$1" in '
                                     'list) printf "%s\\n" \'[{"id":"app1","kind":"appimage","label":"App1","sha256":"abc"}]\' ;; '
                                     'market) printf "%s\\n" '
                                     '\'[{"id":"app1","kind":"appimage","state":"update available","sha256":"abc"}]\' ;; '
                                     'install-market) exit 0 ;; esac')
    stub(bin_dir, "appimageupdatetool", 'printf "%s\\n" "log updater $*" >> "$CALLS"; '
                                         'if [ "$1" = "-j" ]; then exit 1; fi; exit 0')
    calls_log.write_text("")
    assert call("update", "appimage").returncode == 0
    assert any(c.startswith("log store install-market app1") for c in calls()), calls()
    assert any(c.startswith("log updater -O ") and "MyTool.AppImage" in c for c in calls()), calls()

    out = json.loads(call("check", "--sources", "appimage").stdout)
    assert out["sources"]["appimage"]["count"] >= 2, out
    print("pkg updates: ok")
finally:
    import shutil
    shutil.rmtree(d, ignore_errors=True)

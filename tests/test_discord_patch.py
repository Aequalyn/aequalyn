#!/usr/bin/env python3
"""python3 tests/test_discord_patch.py -- aequalyn-discord-patch: the official
Discord (Arch stub layout, app-<version> downloaded per user) is Vencord-patched
like the official installer does it: app.asar -> _app.asar plus a tiny asar
requiring ~/.config/Vencord/dist/patcher.js. Re-patch on a fresh app-<version>
(Discord's updater), unpatch back to byte-identical stock, fail-soft when the
dist cannot be fetched, never touch a running Discord, respect themeApps.

Also: aequalyn-launch (dry-run or through a fake `discord` on PATH) invokes the
helper for Discord launches and never for other apps.
"""
import importlib.util, json, os, pathlib, struct, subprocess, sys, tempfile, time
from importlib.machinery import SourceFileLoader

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "bin/aequalyn-discord-patch"
LAUNCH = ROOT / "bin/aequalyn-launch"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def load(name, path):
    loader = SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


m = load("discord_patch", PATCH)

# --- tiny asar format (independent parse, same layout as the Go installer) ---
patcher = "/home/u/.config/Vencord/dist/patcher.js"
blob = m.tiny_asar_bytes(patcher)
data_size, header_size, header_obj_size, header_str_size = struct.unpack("<4i", blob[:16])
header = json.loads(blob[16:16 + header_str_size])
files = header["files"]
start = 16 + header_obj_size - 4
index = blob[start:start + files["index.js"]["size"]].decode()
pkg = blob[start + files["index.js"]["size"]:
           start + files["index.js"]["size"] + files["package.json"]["size"]].decode()
ok(data_size == 4 and header_size == header_obj_size + 4, "asar header sizes")
ok(index == 'require("%s")' % patcher, "asar index requires the patcher")
ok(json.loads(pkg) == {"name": "discord", "main": "index.js"}, "asar package.json")
ok(files["index.js"]["offset"] == "0"
   and int(files["package.json"]["offset"]) == files["index.js"]["size"], "asar offsets")


def make_home(td, theme_apps=True, dist=True, versions=("1.0.174",)):
    home = pathlib.Path(td)
    cfg = home / ".config"
    res = {}
    for v in versions:
        r = cfg / "discord" / ("app-" + v) / "resources"
        r.mkdir(parents=True)
        (r / "app.asar").write_bytes(b"STOCK-" + v.encode() + b"-" * 100000)
        res[v] = r
    (cfg / "aequalyn").mkdir(parents=True, exist_ok=True)
    (cfg / "aequalyn" / "settings.json").write_text(
        json.dumps({"appearance": {"themeApps": theme_apps}}))
    if dist:
        d = cfg / "Vencord" / "dist"
        d.mkdir(parents=True)
        (d / "patcher.js").write_text("// Vencord abc1234\n" + "// patcher\n" * 20)
        (d / "preload.js").write_text("// preload\n" * 20)
        (d / "renderer.js").write_text("// renderer\n" * 2000)
        (d / "renderer.css").write_text("/* css */\n" * 20)
    return home, cfg, res


def run_patch(home, *args, extra_env=None):
    env = dict(os.environ, HOME=str(home),
               XDG_CONFIG_HOME=str(home / ".config"),
               AEQUALYN_VENCORD_NO_DOWNLOAD="1")
    env.pop("AEQUALYN_LAUNCH_DRY_RUN", None)
    if extra_env:
        env.update(extra_env)
    return subprocess.run([sys.executable, str(PATCH), *args], env=env,
                          capture_output=True, text=True, timeout=60)


STOCK = b"STOCK-1.0.174" + b"-" * 100000

with tempfile.TemporaryDirectory() as td:
    home, cfg, res = make_home(td)
    r = res["1.0.174"]
    assert (r / "app.asar").read_bytes() == STOCK

    out = run_patch(home, "--check")
    ok(out.returncode == 1 and "stock (unpatched)" in out.stdout, "--check reports stock")

    out = run_patch(home)
    ok(out.returncode == 0, "patch exits 0: " + out.stderr[-200:])
    ok((r / "_app.asar").read_bytes() == STOCK, "stock preserved as _app.asar")
    ok((r / "app.asar").stat().st_size < 8192, "app.asar replaced by tiny asar")
    ok(str(cfg / "Vencord" / "dist" / "patcher.js").encode()
       in (r / "app.asar").read_bytes(), "tiny asar points at the dist patcher")

    out = run_patch(home, "--check")
    ok(out.returncode == 0 and "patched" in out.stdout, "--check reports patched")

    mt = (r / "app.asar").stat().st_mtime_ns
    time.sleep(0.02)
    out = run_patch(home)
    ok(out.returncode == 0 and (r / "app.asar").stat().st_mtime_ns == mt,
       "rerun on a patched install is a no-op")

    out = run_patch(home, "--unpatch")
    ok(out.returncode == 0, "unpatch exits 0")
    ok((r / "app.asar").read_bytes() == STOCK and not (r / "_app.asar").exists(),
       "unpatch restores byte-identical stock")

    # themeApps off: never patch
    home2, _c2, res2 = make_home(tempfile.mkdtemp(), theme_apps=False)
    run_patch(home2)
    ok((res2["1.0.174"] / "app.asar").read_bytes() == STOCK
       and not (res2["1.0.174"] / "_app.asar").exists(), "themeApps off leaves Discord stock")

    # no dist and downloads disabled: fail-soft, stock untouched
    home3, _c3, res3 = make_home(tempfile.mkdtemp(), dist=False)
    out = run_patch(home3)
    ok(out.returncode == 1, "missing dist fails (but soft)")
    ok((res3["1.0.174"] / "app.asar").read_bytes() == STOCK
       and not (res3["1.0.174"] / "_app.asar").exists(), "missing dist leaves stock untouched")

    # stale _app.asar next to a stock app.asar: replaced by the real stock
    home4, _c4, res4 = make_home(tempfile.mkdtemp())
    r4 = res4["1.0.174"]
    (r4 / "_app.asar").write_bytes(b"STALE-OLD-VERSION")
    run_patch(home4)
    ok((r4 / "_app.asar").read_bytes() == STOCK, "stale backup replaced with current stock")

    # fresh app-<version> (Discord self-update) is patched at next launch,
    # the one the Discord symlink points at wins over a newer stray dir
    home5, cfg5, res5 = make_home(tempfile.mkdtemp(), versions=("1.0.174", "1.0.200"))
    os.symlink("app-1.0.174/Discord", cfg5 / "discord" / "Discord")
    run_patch(home5)
    ok((cfg5 / "discord" / "app-1.0.174" / "resources" / "_app.asar").exists(),
       "symlink target app-<version> patched")
    ok(not (cfg5 / "discord" / "app-1.0.200" / "resources" / "_app.asar").exists(),
       "non-running app-<version> left alone")

    # a running Discord is never patched under its feet
    home6, cfg6, res6 = make_home(tempfile.mkdtemp())
    r6 = res6["1.0.174"]
    proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)",
                             str(cfg6 / "discord" / "app-1.0.174" / "Discord")],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.2)
        out = run_patch(home6)
        ok(out.returncode == 0 and (r6 / "app.asar").read_bytes() == STOCK,
           "running Discord skipped, not patched")
    finally:
        proc.kill()
        proc.wait()
    run_patch(home6)
    ok((r6 / "_app.asar").exists(), "patched once Discord has stopped")

    # not downloaded yet (fresh install, stub has not fetched the app): no-op ok
    home7 = pathlib.Path(tempfile.mkdtemp())
    (home7 / ".config" / "discord").mkdir(parents=True)
    out = run_patch(home7)
    ok(out.returncode == 0, "no app-<version> yet is a clean no-op")
    out = run_patch(home7, "--check")
    ok(out.returncode == 0 and "not downloaded" in out.stdout, "--check: not downloaded")

# --- aequalyn-launch wiring -----------------------------------------------------
with tempfile.TemporaryDirectory() as td:
    home, cfg, res = make_home(td)
    r = res["1.0.174"]
    bindir = home / "bin"
    bindir.mkdir()
    fake = bindir / "discord"
    fake.write_text('#!/bin/sh\necho "$@" >> "%s"\n' % (home / "launched.txt"))
    fake.chmod(0o755)
    env = dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(cfg),
               PATH="%s:/usr/bin:/bin" % bindir,
               AEQUALYN_VENCORD_NO_DOWNLOAD="1")
    for k in ("HYPRLAND_INSTANCE_SIGNATURE", "NIRI_SOCKET", "WAYLAND_DISPLAY",
              "AEQUALYN_LAUNCH_DRY_RUN", "XDG_CONFIG_HOME"):
        env.pop(k, None)
    env["XDG_CONFIG_HOME"] = str(cfg)

    # dry run: prints the command, patches nothing, launches nothing
    out = subprocess.run([sys.executable, str(LAUNCH), "--", "discord"],
                         env=dict(env, AEQUALYN_LAUNCH_DRY_RUN="1"),
                         capture_output=True, text=True, timeout=60)
    ok(out.returncode == 0, "launch dry-run exits 0")
    ok((r / "app.asar").read_bytes() == STOCK, "launch dry-run does not patch")

    # real run through the fake discord on PATH: patched, then launched
    out = subprocess.run([sys.executable, str(LAUNCH), "--", "discord"],
                         env=env, capture_output=True, text=True, timeout=60)
    ok(out.returncode == 0, "launch exits 0: " + out.stderr[-200:])
    ok((r / "_app.asar").read_bytes() == STOCK, "launch patched Discord first")
    ok((home / "launched.txt").exists(), "launch then started Discord")

    # a non-Discord app never triggers the helper
    home2, _c2, res2 = make_home(tempfile.mkdtemp())
    other = bindir / "kitty"
    other.write_text('#!/bin/sh\necho "$@" >> "%s"\n' % (home2 / "launched.txt"))
    other.chmod(0o755)
    env2 = dict(env, HOME=str(home2), XDG_CONFIG_HOME=str(home2 / ".config"))
    out = subprocess.run([sys.executable, str(LAUNCH), "--", "kitty"],
                         env=env2, capture_output=True, text=True, timeout=60)
    ok(out.returncode == 0
       and (res2["1.0.174"] / "app.asar").read_bytes() == STOCK,
       "non-Discord launches do not patch")

print("discord-patch:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

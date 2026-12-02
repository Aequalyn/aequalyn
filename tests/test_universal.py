#!/usr/bin/env python3
"""aequalyn-universal asks the compositor in use for the focused app: Super+C in a terminal
copies (Ctrl+Shift+C) on niri and on labwc alike, never interrupts it with Ctrl+C."""
import pathlib, shutil, subprocess, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
# one copy: every variant's bin lands in the same ~/.local/bin, the last one wins
assert not list(ROOT.glob("variants/*/bin/aequalyn-universal"))

def keys(key, niri_app=None, labwc_app=None):
    d = pathlib.Path(tempfile.mkdtemp())
    try:
        log = d / "log"
        def stub(name, body):
            f = d / name; f.write_text("#!/bin/bash\n" + body + "\n"); f.chmod(0o755)
        stub("niri", f'echo \'{{"app_id": "{niri_app}"}}\'')
        stub("aequalyn-qs-ipc", f'echo \'"{labwc_app}"\'')
        stub("wtype", f'echo "$*" > {log}')
        env = {"PATH": f"{d}:/usr/bin"}
        if niri_app is not None: env["NIRI_SOCKET"] = str(d / "niri.sock")
        subprocess.run(["sh", str(ROOT / "bin/aequalyn-universal"), key], env=env, check=True)
        for _ in range(50):
            if log.exists() and log.read_text(): break
            time.sleep(0.05)
        return log.read_text().strip()
    finally:
        shutil.rmtree(d, ignore_errors=True)

assert keys("c", niri_app="kitty") == "-M ctrl -M shift c"
assert keys("c", niri_app="firefox") == "-M ctrl c"
assert keys("v", labwc_app="foot") == "-M ctrl -M shift v"
assert keys("v", labwc_app="org.gnome.Nautilus") == "-M ctrl v"
assert keys("x", niri_app="kitty") == "-M ctrl x"
assert subprocess.run(["sh", str(ROOT / "bin/aequalyn-universal"), "q"], capture_output=True).returncode == 2
print("test_universal: ok")

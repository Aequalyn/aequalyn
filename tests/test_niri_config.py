#!/usr/bin/env python3
"""niri warns at every load of its config while an optional include is missing,
and loads none of it when one does not parse. Aequalyn's aequalyn.kdl includes
user-keys.kdl and cursor.kdl that way, though both are written only once there
is something to write: the session start seeds them empty, and
aequalyn-niri-cursor keeps cursor.kdl (as an empty cursor block) when no cursor
setting is left. aequalyn-niri-binds must write a bind niri loads. With niri
installed, the result is validated.
Run: python3 tests/test_niri_config.py"""
import os, pathlib, re, shutil, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
CURSOR = ROOT / "variants/niri/bin/aequalyn-niri-cursor"

d = pathlib.Path(tempfile.mkdtemp())
try:
    gen = d / "niri/aequalyn"
    env = {"PATH": os.environ.get("PATH", "/usr/bin"), "XDG_CONFIG_HOME": str(d), "HOME": str(d)}
    # never the running compositor: the tool asks it to reload its config
    assert "NIRI_SOCKET" not in env

    # 1. The session start seeds the files (the lines of its niri branch).
    src = (ROOT / "bin/aequalyn-session-start").read_text()
    m = re.search(r'^[ \t]*NIRI_GEN=.*?> "\$NIRI_GEN/input\.kdl"', src, re.M | re.S)
    assert m, "aequalyn-session-start no longer seeds the niri include files"
    seed = ["bash", "-c", 'set -uo pipefail\nXDG_CONFIG_HOME="$1"\n' + m.group(0), "bash", str(d)]
    subprocess.run(seed, check=True)
    user_keys, cursor, inp = gen / "user-keys.kdl", gen / "cursor.kdl", gen / "input.kdl"
    rules_seed, layer_seed = gen / "window-rules.kdl", gen / "layer-rules.kdl"
    assert user_keys.exists() and cursor.exists() and inp.exists() \
        and rules_seed.exists() and layer_seed.exists(), "the include files were not seeded"
    seeded = cursor.read_text()
    assert re.search(r"cursor\s*\{\s*\}", seeded), "cursor.kdl is not an empty cursor block: " + seeded
    seeded_input = inp.read_text()
    assert re.search(r"^\s+tap\s*$", seeded_input, re.M) \
        and re.search(r"^\s+natural-scroll\s*$", seeded_input, re.M), \
        "input.kdl is not seeded with tap and natural-scroll: " + seeded_input
    # a file that is there is the person's: seeding leaves it alone
    user_keys.write_text('// mine\nbinds { Mod+T spawn-sh "kitty"; }\n')
    inp.write_text('// mine\ninput {\n    touchpad {\n    }\n}\n')
    layer_seed.write_text('// mine\nlayer-rule {\n}\n')
    subprocess.run(seed, check=True)
    assert user_keys.read_text() == '// mine\nbinds { Mod+T spawn-sh "kitty"; }\n', "user-keys.kdl was overwritten"
    assert inp.read_text() == '// mine\ninput {\n    touchpad {\n    }\n}\n', "input.kdl was overwritten"
    assert layer_seed.read_text() == '// mine\nlayer-rule {\n}\n', "layer-rules.kdl was overwritten"

    # 2. aequalyn-niri-cursor: nothing set is an empty block, not a deleted file.
    def apply(*args):
        return subprocess.run([str(CURSOR), "apply", *args], env=env, capture_output=True, text=True)

    def status():
        return subprocess.run([str(CURSOR), "status"], env=env, capture_output=True, text=True).stdout.strip()

    cursor.unlink()
    assert apply().stdout.strip() == "ok" and cursor.exists(), "apply with nothing to set removed cursor.kdl"
    assert re.search(r"cursor\s*\{\s*\}", cursor.read_text()), cursor.read_text()
    assert status() == "niri's own cursor", status()
    assert apply().stdout.strip() == "unchanged", "an unchanged file is written again"
    r = apply("--theme", "breeze_cursors", "--size", "24", "--hide-typing", "on", "--hide-after", "5")
    assert r.returncode == 0 and r.stdout.strip() == "ok", r.stderr
    text = cursor.read_text()
    for setting in ('xcursor-theme "breeze_cursors"', "xcursor-size 24", "hide-when-typing",
                    "hide-after-inactive-ms 5000"):
        assert re.search(r"^\s+" + re.escape(setting) + r"\s*$", text, re.M), "missing its own line: " + setting
    assert status() == text.strip(), status()
    assert apply("--hide-after", "0").stdout.strip() == "ok"
    assert cursor.exists() and re.search(r"cursor\s*\{\s*\}", cursor.read_text()), cursor.read_text()

    # 2b. aequalyn-niri-apply writes input.kdl from the Input settings: taps and
    # natural scrolling are on by default and follow the settings when turned off.
    import json as _json
    NIRI_APPLY = ROOT / "variants/niri/bin/aequalyn-niri-apply"
    aequalyn_dir = d / "aequalyn"
    aequalyn_dir.mkdir(parents=True, exist_ok=True)

    def write_settings(niri_settings):
        (aequalyn_dir / "settings.json").write_text(_json.dumps({"niri": niri_settings}))

    def run_apply():
        return subprocess.run([str(NIRI_APPLY)], env=env, capture_output=True, text=True)

    write_settings({})
    r = run_apply()
    assert r.returncode == 0, r.stderr
    text = inp.read_text()
    assert re.search(r"^\s+tap\s*$", text, re.M) \
        and re.search(r"^\s+natural-scroll\s*$", text, re.M) \
        and 'click-method "button-areas"' in text, "default input.kdl: " + text
    write_settings({"tapToClick": False, "naturalScroll": False, "clickfingerBehavior": False})
    r = run_apply()
    assert r.returncode == 0, r.stderr
    text = inp.read_text()
    assert not re.search(r"^\s+tap\s*$", text, re.M) \
        and not re.search(r"^\s+natural-scroll\s*$", text, re.M) \
        and 'click-method "button-areas"' in text, "turned-off input.kdl: " + text
    write_settings({"tapToClick": True, "naturalScroll": False})
    r = run_apply()
    assert r.returncode == 0, r.stderr
    text = inp.read_text()
    assert re.search(r"^\s+tap\s*$", text, re.M) \
        and not re.search(r"^\s+natural-scroll\s*$", text, re.M), "tap-only input.kdl: " + text
    write_settings({"clickfingerBehavior": True})
    r = run_apply()
    assert r.returncode == 0, r.stderr
    text = inp.read_text()
    assert 'click-method "clickfinger"' in text, "clickfinger input.kdl: " + text
    write_settings({})

    # 3. aequalyn-niri-binds: a bind is written as niri loads it (the shape of
    #    keys.kdl), and a line written the old way is put right.
    BINDS = ROOT / "variants/niri/bin/aequalyn-niri-binds"
    binds = lambda *args: subprocess.run([str(BINDS), *args], env=env, capture_output=True, text=True)

    r = binds("add", "Mod+T", 'kitty --name "term"')
    assert r.returncode == 0 and r.stdout.strip() == "ok", r.stderr
    added = 'binds {\n    Mod+T { spawn-sh "kitty --name \\"term\\""; }\n}\n'
    assert user_keys.read_text().endswith(added), user_keys.read_text()
    assert re.search(r'"count":2', binds("status").stdout), binds("status").stdout
    assert binds("remove", "Mod+T").returncode == 0 and "Mod+T" not in user_keys.read_text()

    user_keys.write_text('// Aequalyn user binds (aequalyn-niri-binds)\n'
                         'binds { Mod+T spawn-sh "kitty"; }\n')
    binds("list")
    assert user_keys.read_text() == '// Aequalyn user binds (aequalyn-niri-binds)\nbinds {\n    Mod+T { spawn-sh "kitty"; }\n}\n', \
        user_keys.read_text()
    user_keys.write_text('// mine\nbinds { Mod+Shift+E quit; }\n')
    binds("list")
    assert user_keys.read_text() == '// mine\nbinds { Mod+Shift+E quit; }\n', "a line that is not ours was changed"

    # 4. niri itself: a config with the includes loads without a warning.
    if shutil.which("niri"):
        (d / "niri/config.kdl").write_text(
            'include optional=true "aequalyn/user-keys.kdl"\n'
            'include optional=true "aequalyn/cursor.kdl"\n'
            'include optional=true "aequalyn/input.kdl"\n')
        binds("reset")
        binds("add", "Mod+T", "kitty")
        r = subprocess.run(["niri", "validate", "--config", str(d / "niri/config.kdl")],
                           env=env, capture_output=True, text=True)
        out = r.stdout + r.stderr
        assert r.returncode == 0 and "config is valid" in out, out
        assert "optional include not found" not in out, out
    print("test_niri_config: ok")
finally:
    shutil.rmtree(d, ignore_errors=True)

#!/usr/bin/env python3
"""aequalyn-session hands the user's service manager this desktop before it starts.

The service manager outlives a login. Left with the last desktop's AEQUALYN_COMPOSITOR
(niri's config puts it there), the file dialog portal it starts at the next login brings
up that desktop's shell, which the session then has to replace.
"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what)
    fails += 0 if cond else 1


with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    home, fake, run = td / "home", td / "bin", td / "run"
    for d in (home / ".config/labwc", home / ".config/quickshell-labwc", fake, run):
        d.mkdir(parents=True)
    (home / ".config/labwc/environment").write_text("")
    (home / ".config/quickshell-labwc/shell.qml").write_text("")
    calls = td / "calls"
    (fake / "systemctl").write_text(f'#!/bin/sh\necho "$*" >> "{calls}"\n')
    # the compositor: notes the order of things and ends the session at once
    (fake / "labwc").write_text(f'#!/bin/sh\necho "compositor started" >> "{calls}"\n')
    for f in fake.iterdir():
        f.chmod(0o755)
    env = {"HOME": str(home), "XDG_RUNTIME_DIR": str(run), "PATH": f"{fake}:/usr/bin:/bin",
           "XDG_CURRENT_DESKTOP": "labwc", "NIRI_SOCKET": "/run/user/1000/niri.old.sock"}
    r = subprocess.run(["bash", str(ROOT / "bin/aequalyn-session"), "--runner", "labwc"],
                       env=env, capture_output=True, text=True, timeout=60)
    ok(r.returncode == 0, "the session ends cleanly")
    lines = calls.read_text().splitlines() if calls.exists() else []
    unset = next((l for l in lines if l.startswith("--user unset-environment")), "")
    sets = next((l for l in lines if l.startswith("--user set-environment")), "")
    ok(all(v in unset for v in ("NIRI_SOCKET", "HYPRLAND_INSTANCE_SIGNATURE", "AEQUALYN_QS_CONFIG", "QS_CONFIG_PATH")),
       "the last desktop's sockets and shell folder are taken out of the service manager")
    ok("AEQUALYN_COMPOSITOR=labwc" in sets and "XDG_CURRENT_DESKTOP=labwc" in sets,
       "this desktop is put in it")
    ok(lines.index("compositor started") > max(lines.index(unset), lines.index(sets)) if unset and sets and "compositor started" in lines else False,
       "before the compositor starts")

# With automatic login a log out starts the next desktop in the same login: an update that
# replaced the script in the meantime is the one that starts it.
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    home, fake, run, own = td / "home", td / "bin", td / "run", td / "own"
    for d in (home / ".config/labwc", home / ".config/quickshell-labwc", fake, run, own):
        d.mkdir(parents=True)
    (home / ".config/labwc/environment").write_text("")
    (home / ".config/quickshell-labwc/shell.qml").write_text("")
    said = td / "said"
    (own / "aequalyn-session").write_text((ROOT / "bin/aequalyn-session").read_text())
    (own / "aequalyn-logout").write_text("#!/bin/sh\n")
    (td / "newer").write_text(f'#!/bin/bash\necho "newer $*" >> "{said}"\n')
    (fake / "systemctl").write_text("#!/bin/sh\n")
    (fake / "labwc").write_text(f'''#!/bin/sh
echo "desktop" >> "{said}"
[ -e "{td}/newer" ] || exit 0
chmod 755 "{td}/newer"; mv "{td}/newer" "{own}/aequalyn-session"; : > "{run}/aequalyn-relogin"
''')
    for f in (*fake.iterdir(), *own.iterdir()):
        f.chmod(0o755)
    env = {"HOME": str(home), "XDG_RUNTIME_DIR": str(run), "PATH": f"{fake}:/usr/bin:/bin"}
    subprocess.run([str(own / "aequalyn-session"), "--runner", "labwc"], env=env, capture_output=True, timeout=60)
    ok(said.read_text().splitlines() == ["desktop", "newer --runner labwc"], "after an update the next desktop of a login starts with the new script")

print("session env:", fails, "failures")
sys.exit(1 if fails else 0)

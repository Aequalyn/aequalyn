#!/usr/bin/env python3
"""aequalyn-web-notifications with a stand-in browser: it starts one only while none is open,
starts it again after it is closed, gives up on one that never stays, and stops only its own."""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "bin/aequalyn-web-notifications"
FAKE = r'''#!/usr/bin/env python3
import os, sys, time
from pathlib import Path
home = Path(os.environ["XDG_CONFIG_HOME"])
with open(home / "starts", "a") as f: f.write(" ".join(sys.argv[1:]) + "\n")
if (home / "refuses").exists(): sys.exit(0)
lock = home / "chromium/SingletonLock"
lock.parent.mkdir(exist_ok=True)
lock.unlink(missing_ok=True)
lock.symlink_to(f"pc-{os.getpid()}")
time.sleep(60)
'''


def until(what, secs=20):
    end = time.monotonic() + secs
    while time.monotonic() < end:
        if what():
            return True
        time.sleep(0.2)
    return False


def alive(pid):
    try:
        return Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError:
        return False


def main():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "bin").mkdir()
        fake = t / "bin/chromium"
        fake.write_text(FAKE)
        fake.chmod(0o755)
        os.symlink(sys.executable, t / "bin/python3")
        env = {"PATH": str(t / "bin"), "XDG_CONFIG_HOME": str(t), "HOME": str(t)}
        run = lambda *a: subprocess.run([sys.executable, TOOL, *a], env=env, capture_output=True, text=True)
        starts = lambda: (t / "starts").read_text().splitlines() if (t / "starts").exists() else []
        pid = lambda: int(os.readlink(t / "chromium/SingletonLock").rsplit("-", 1)[1])

        assert json.loads(run("list").stdout) == [{"key": "chromium", "label": "Chromium", "kept": False}]
        # one the person opened: left alone, and never stopped
        own = subprocess.Popen([str(fake)], env=env)
        assert until(lambda: (t / "chromium/SingletonLock").is_symlink())
        keeper = subprocess.Popen([sys.executable, TOOL, "keep", "chromium"], env=env)
        time.sleep(4)
        assert len(starts()) == 1, "nothing is started beside an open browser"
        assert run("stop", "chromium").returncode == 0 and alive(own.pid), "stop leaves the person's own"
        # closed: kept running without a window from now on
        own.terminate(); own.wait()
        assert until(lambda: len(starts()) == 2 and pid() != own.pid)
        assert "--no-startup-window" in starts()[1]
        assert json.loads(run("list").stdout)[0]["kept"] is True
        first = pid()
        keeper.terminate(); keeper.wait()
        assert alive(first), "it goes on when the shell restarts"
        assert run("stop", "chromium").returncode == 0 and until(lambda: not alive(first), 5)
        # a lock left by a crash, its number now another program's, is not a browser
        (t / "chromium/SingletonLock").unlink()
        (t / "chromium/SingletonLock").symlink_to("pc-1")
        assert json.loads(run("list").stdout)[0]["kept"] is False
        # one that never stays is given up
        (t / "refuses").touch()
        (t / "starts").unlink()
        r = run("keep", "chromium")
        assert r.returncode == 3 and len(starts()) == 3, (r.returncode, starts())
        assert run("keep", "nothing-here").returncode == 3
        assert run("bogus").returncode == 2
    print("web-notifications: ok")


if __name__ == "__main__":
    main()

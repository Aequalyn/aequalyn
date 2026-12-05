#!/usr/bin/env python3
"""python3 tests/test_migration_tree.py -- a lost /usr/share/aequalyn is cloned back and re-applied"""
import os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261205-3.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def git(*args, cwd):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   cwd=cwd, check=True, capture_output=True)


def run(env):
    return subprocess.run(["bash", str(MIG)], env=env, capture_output=True, text=True)


with tempfile.TemporaryDirectory() as tmp:
    t = pathlib.Path(tmp)

    # a small Aequalyn remote and shell remote
    src = t / "src"
    (src / "bin").mkdir(parents=True)
    (src / "config").mkdir()
    (src / "install.sh").write_text(f'#!/usr/bin/env bash\necho "$@" >> {t}/calls\n')
    (src / "bin/aequalyn-update").write_text("#!/bin/sh\n")
    (src / "config/a.conf").write_text("a\n")
    git("init", "-q", "-b", "main", cwd=src)
    git("add", "-A", cwd=src)
    git("commit", "-qm", "init", cwd=src)
    remote = t / "remote"
    remote.mkdir()
    git("clone", "-q", "--bare", str(src), str(remote / "aequalyn.git"), cwd=t)

    ssrc = t / "ssrc"
    ssrc.mkdir()
    (ssrc / "f").write_text("s\n")
    git("init", "-q", "-b", "main", cwd=ssrc)
    git("add", "-A", cwd=ssrc)
    git("commit", "-qm", "init", cwd=ssrc)
    git("clone", "-q", "--bare", str(ssrc), str(remote / "aequalyn-shell.git"), cwd=t)

    home = t / "home/u"
    home.mkdir(parents=True)
    base = dict(os.environ, AEQUALYN_GIT="file://" + str(remote), AEQUALYN_MIGRATION_HOMES=str(home))

    # the tree is gone (only the running migration is left)
    root = t / "root"
    (root / "migrations").mkdir(parents=True)
    r = run(dict(base, AEQUALYN_ROOT=str(root)))
    ok(r.returncode == 0, "it runs: " + r.stderr)
    ok((root / "install.sh").is_file() and (root / ".git").is_dir(), "the tree is cloned back")
    ok((root / "shell").is_dir(), "the shell is cloned too")
    ok("--owner" in (t / "calls").read_text(), "install.sh is run for the home")

    # a complete tree is left alone
    (t / "calls").unlink()
    r = run(dict(base, AEQUALYN_ROOT=str(root)))
    ok(r.returncode == 0, "a second run is fine")
    ok(not (t / "calls").exists(), "a complete tree runs nothing")

    # a clone that lost files is repaired in place, untracked things are kept
    root2 = t / "root2"
    git("clone", "-q", str(remote / "aequalyn.git"), str(root2), cwd=t)
    (root2 / "install.sh").unlink()
    (root2 / "marker").write_text("1\n")
    r = run(dict(base, AEQUALYN_ROOT=str(root2)))
    ok(r.returncode == 0, "the clone is repaired: " + r.stderr)
    ok((root2 / "install.sh").is_file(), "lost files are back")
    ok((root2 / "marker").is_file(), "untracked files are kept")

print("migration tree:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

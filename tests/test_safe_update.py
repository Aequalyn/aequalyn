#!/usr/bin/env python3
"""An update can't leave this machine broken.

This runs the real aequalyn-update and the real install.sh, on a machine made in a folder, and breaks
the update in every way one breaks: a step that fails, a script that can't run, Ctrl + C, the power
going, a shell that doesn't come up or doesn't stay up, a desktop that never starts. Each time, every
file has to be as it was. It also fails when an update changes a file aequalyn-safe doesn't keep:
whoever adds such a file adds it there too (system_parts, home_parts).
"""
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time

CORE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SHELL = os.environ.get("AEQUALYN_SHELL_SRC") or os.path.join(CORE, "../aequalyn-shell")
if not os.path.isdir(SHELL):
    print("safe update: skipped, aequalyn-shell is not beside this repository")
    sys.exit(0)
# its parts run side by side, each on a machine of its own; one by its name: test_safe_update.py stop
PARTS = ("broken", "scripts", "stop", "login")
PART = sys.argv[1] if len(sys.argv) > 1 else ""
if PART not in PARTS:
    runs = [(p, subprocess.Popen([sys.executable, os.path.abspath(__file__), p], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for p in PARTS]
    worst = 0
    for p, one in runs:
        print("safe update, %s:\n%s" % (p, one.communicate()[0].strip()), flush=True)
        worst = worst or one.returncode
    sys.exit(worst)
TOP = tempfile.mkdtemp(prefix="safe-")
n = bad = 0
T0 = time.time()


def ok(good, what, more=""):
    global n, bad
    n += 1
    if os.environ.get("SHOW"):
        print("%5.1f %s %s" % (time.time() - T0, "ok  " if good else "FAIL", what), flush=True)
    if not good:
        bad += 1
        print("FAIL %s%s" % (what, "\n  " + str(more)[-1500:] if more else ""))


def sh(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def git(folder, *a):
    r = sh("git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a)
    if r.returncode:
        raise SystemExit(r.stderr)
    return r.stdout


def write(path, text, mode=0o644):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    os.chmod(path, mode)


# ---- GitHub, in a folder: the real core and shell, small themes, no old migrations
UP = TOP + "/github"
for name, src in (("aequalyn", CORE), ("aequalyn-shell", SHELL)):
    os.makedirs(UP)if not os.path.isdir(UP) else None
    d = "%s/%s.git" % (UP, name)
    os.makedirs(d)
    files = [f for f in git(src, "ls-files", "-co", "--exclude-standard").splitlines() if os.path.lexists(os.path.join(src, f)) and not f.startswith(("docs/", "tests/", "common/docs/", "migrations/"))
             and not (f.endswith((".png", ".jpg", ".webp", ".svg", ".ttf")) and os.path.getsize(os.path.join(src, f)) > 60000)]
    subprocess.run(["tar", "-C", src, "-cf", d + ".tar", "-T", "-"], input="\n".join(files), text=True, check=True)
    subprocess.run(["tar", "-C", d, "-xf", d + ".tar"], check=True)
    os.remove(d + ".tar")
write(UP + "/aequalyn.git/migrations/1.sh", "exit 0\n")
write(UP + "/aequalyn-themes.git/themes/basalt/colors.toml", "a = 1\n")
write(UP + "/aequalyn-pkgs.git/lists/desktop.packages", "kitty\n")
write(UP + "/aequalyn-installer.git/lib/apply.sh", "echo installer\n")
REPOS = ("aequalyn", "aequalyn-shell", "aequalyn-themes", "aequalyn-pkgs", "aequalyn-installer")
for r in REPOS:
    d = "%s/%s.git" % (UP, r)
    git(d, "init", "-q", "-b", "main")
    git(d, "add", "-A")
    git(d, "commit", "-qm", "one")


def push(repo, files, drop=()):
    d = "%s/%s.git" % (UP, repo)
    for p, text in files.items():
        mode = os.stat(d + "/" + p).st_mode & 0o777 if os.path.exists(d + "/" + p) else 0o755
        write(d + "/" + p, text, mode)
    for p in drop:
        os.remove(d + "/" + p)
    git(d, "add", "-A")
    git(d, "commit", "-qm", "next")


# ---- the machine, in a folder; the desktop on it is a stand-in that a test can break
M = TOP + "/machine"
HOME, ROOT, BIN, VAR = M + "/home", M + "/share/aequalyn", M + "/bin", M + "/var"
ENV = dict(os.environ, HOME=HOME, AEQUALYN_ROOT=ROOT, AEQUALYN_BIN_DIR=BIN, AEQUALYN_VAR=VAR, AEQUALYN_SRC=VAR + "/src", AEQUALYN_GIT="file://" + UP,
           AEQUALYN_SDDM_DIR=M + "/sddm", AEQUALYN_FONT_DIR=M + "/fonts", AEQUALYN_UNIT_DIR=M + "/units", XDG_RUNTIME_DIR=M + "/run", XDG_CONFIG_HOME=HOME + "/.config",
           PATH=M + "/fake:" + BIN + ":/usr/bin:/bin", AEQUALYN_COMPOSITOR="labwc", LC_ALL="C.UTF-8", AEQUALYN_SAFE_WAIT="5 2.5", AEQUALYN_SEED_WEBAPPS="0")
for k in ("SUDO_USER", "HYPRLAND_INSTANCE_SIGNATURE", "NIRI_SOCKET", "AEQUALYN_QS_CONFIG", "XDG_STATE_HOME", "XDG_CACHE_HOME", "XDG_DATA_HOME", "WAYLAND_DISPLAY"):
    ENV.pop(k, None)
for d in (HOME, ROOT, BIN, VAR, M + "/run", M + "/sddm", M + "/units"):
    os.makedirs(d)
# the shell: it comes up unless the config says otherwise, and answers while it runs
write(M + "/fake/qs", """#!/bin/bash
c=; for a in "$@"; do [[ $a == /* ]] && c=$a; done
if [[ " $* " == *" ipc "* ]]; then [[ -f $c/shell.qml ]] && pgrep -f "fake/qs -p $c\\$" >/dev/null && echo "target aequalyn"; exit; fi
grep -q NO-START "$c/shell.qml" && exit 1
if [[ -z $UP ]]; then UP=1 setsid "$0" -p "$c" </dev/null >/dev/null 2>&1 & exit 0; fi
grep -q SHORT "$c/shell.qml" && exec timeout 1 tail -f /dev/null
while :; do sleep 1; done
""", 0o755)
write(M + "/fake/labwc", "#!/bin/bash\n[[ $# -gt 0 ]] && exit\nwhile :; do sleep 1; done\n", 0o755)
# what would start the whole session starts the shell
START = '#!/bin/bash\nexec qs -n -d -p "$HOME/.config/quickshell-labwc"\n'
for c in ("sudo",):
    write(M + "/fake/" + c, '#!/bin/bash\nexec "$@"\n', 0o755)
for c in ("notify-send", "systemctl", "hyprctl", "gio", "fc-cache", "aequalyn-watchdog"):
    write(M + "/fake/" + c, "#!/bin/bash\n[[ ${0##*/} == notify-send ]] && printf '%%s\\n' \"$*\" >> %s/notified\n[[ ${0##*/} != aequalyn-watchdog ]]\n" % M, 0o755)
write(M + "/fake/aequalyn-session-start", START, 0o755)
# the updater ends and looks for programs by name: here only this machine's, never those of the
# desktop this test runs on, or of its other parts
for c in ("pgrep", "pkill"):
    write(M + "/fake/" + c, """#!/bin/bash
a=(); sig=; for x in "$@"; do case $x in -TERM|-KILL) sig=$x ;; *) a+=("$x") ;; esac; done
rc=1; for p in $(/usr/bin/pgrep "${a[@]}"); do
    tr '\\0' '\\n' < /proc/$p/environ 2>/dev/null | grep -qxF "HOME=$HOME" || continue
    [[ $p == $$ ]] && continue
    rc=0; if [[ ${0##*/} == pgrep ]]; then echo $p; else kill ${sig:--TERM} $p; fi
done; exit $rc
""", 0o755)
write(M + "/fake/aequalyn-shell-restart", '#!/bin/bash\npkill -f "qs -p $HOME/.config" ; sleep .3; exec qs -n -d -p "$HOME/.config/quickshell-labwc"\n', 0o755)
SAFE_TOOL = ROOT + "/bin/aequalyn-safe"


def desktop(on=True):
    subprocess.run(["pkill", "-f", HOME + "/.config"], capture_output=True)
    subprocess.run(["pkill", "-f", M + "/fake/labwc"], capture_output=True)
    time.sleep(.2)
    if on:
        subprocess.Popen([M + "/fake/labwc"], env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def update(*a, seconds=170, **k):
    return subprocess.run(["bash", BIN + "/aequalyn-update", *a], env=dict(ENV, **k), capture_output=True, text=True, timeout=seconds)


def safe(*a, tool=None, **k):
    return subprocess.run([sys.executable, tool or VAR + "/safe/aequalyn-safe", *a], env=dict(ENV, **k), capture_output=True, text=True, timeout=170)


# what may be different after going back: where it is kept, logs, backups, git's own files, caches
def own(p):
    return any(x in p for x in ("/.git/", "/safe/", "/backups/", "__pycache__", "/.cache/", "/session.log", "/pre-edge", "/state/aequalyn/channel", "/run/")) or p.endswith(("/FETCH_HEAD", "/lock"))


def tree():
    out = {}
    for d, dirs, files in os.walk(M):
        dirs[:] = [x for x in dirs if x not in (".git", "fake", "__pycache__")]
        for f in files + [x for x in dirs if os.path.islink(os.path.join(d, x))]:
            p = os.path.join(d, f)
            if own(p + ("/" if os.path.isdir(p) else "")) or f == "notified":
                continue
            out[p] = "-> " + os.readlink(p) if os.path.islink(p) else "%s %o" % (hashlib.sha1(open(p, "rb").read()).hexdigest(), os.stat(p).st_mode & 0o777)
    return out


def same(was, what, out=""):
    now = tree()
    diff = sorted(p for p in set(was) | set(now) if was.get(p) != now.get(p))
    ok(not diff, what, "\n  ".join(p.replace(M, "") + (" (new)" if p not in was else " (gone)" if p not in now else " (changed)") for p in diff[:25]) + "\n" + out)
    return not diff


try:
    # the first install, as the installer makes it
    for r, d in (("aequalyn", ROOT), ("aequalyn-shell", ROOT + "/shell")):
        shutil.rmtree(d, ignore_errors=True)
        sh("git", "clone", "-q", "file://%s/%s.git" % (UP, r), d)
    for f in os.listdir(ROOT + "/bin"):
        shutil.copy2(ROOT + "/bin/" + f, BIN)
    desktop()
    r = update("--channel", "edge")
    ok(r.returncode == 0 and "Your settings are as you left them" in r.stdout, "an update works", r.stdout + r.stderr)
    st = json.loads(safe("status").stdout)
    ok(st["phase"] == "good" and json.load(open(VAR + "/safe/state.json"))["phase"] == "good", "and is proven by the shell that came up", st)
    ok("aequalyn-safe boot" in open(M + "/units/aequalyn-safe.service").read() and os.path.islink(M + "/units/multi-user.target.wants/aequalyn-safe.service"), "its service is in place")
    # what people change
    s = HOME + "/.config/aequalyn/settings.json"
    d = json.load(open(s)); d["mine"] = "kept"; json.dump(d, open(s, "w"))
    write(HOME + "/.config/kitty/kitty.conf", "mine\n")
    write(HOME + "/.config/aequalyn/themes/own/colors.toml", "b = 2\n")
    update()
    base = tree()
    SHQ = "variants/labwc/shell.qml"
    good_shell = open(UP + "/aequalyn-shell.git/" + SHQ).read()

    def broken(what, files, repo="aequalyn-shell", drop=(), want="is back", undo=True, **k):
        before = {p: open("%s/%s.git/%s" % (UP, repo, p)).read() if os.path.exists("%s/%s.git/%s" % (UP, repo, p)) else None for p in list(files) + list(drop)}
        push(repo, files, drop)
        t = time.time()
        r = update(**k)
        ok(r.returncode != 0 and want in r.stderr, what + ": said", r.stdout[-800:] + r.stderr)
        same(base, what + ": every file is as it was", r.stderr)
        ok(safe("check").returncode == 0, what + ": and the shell runs")
        if undo:
            push(repo, {p: v for p, v in before.items() if v is not None}, [p for p, v in before.items() if v is None])
        return time.time() - t

    if PART == "broken":
        broken("a shell that doesn't start", {SHQ: good_shell + "\n// NO-START\n", "variants/labwc/extra.qml": "new\n"})
        broken("a shell that starts and stops again", {SHQ: good_shell + "\n// SHORT\n"})
    if PART == "scripts":
        broken("a script that can't run", {"bin/aequalyn-lock": "#!/usr/bin/env bash\nif then\n", "bin/aequalyn-newer": "#!/bin/sh\n:\n"}, "aequalyn", want="can't run")
        broken("a step that fails", {"install.sh": open(UP + "/aequalyn.git/install.sh").read().replace("# 4. Wallpaper + first-run state\n", "false\n"), "bin/aequalyn-newer": "#!/bin/sh\n:\n"}, "aequalyn")
        broken("a migration that fails", {"migrations/2.sh": "echo x > %s/.config/hypr/keybinds.lua\nexit 1\n" % HOME}, "aequalyn")
        broken("an update that breaks what puts it back", {"bin/aequalyn-safe": "#!/usr/bin/env python3\nraise SystemExit(7)\n", "bin/aequalyn-newer": "#!/bin/sh\n:\n", "migrations/3.sh": "exit 9\n"}, "aequalyn")

    if PART == "stop":
        # stopped in the middle
        for name, sig, wait_for in (("Ctrl + C", signal.SIGINT, "re-applying"), ("a closed terminal", signal.SIGHUP, "running migrations")):
            push("aequalyn", {"bin/aequalyn-newer": "#!/bin/sh\necho %s\n" % name, "migrations/2.sh": "sleep 3\n"})
            p = subprocess.Popen(["bash", BIN + "/aequalyn-update"], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
            for line in p.stdout:
                if wait_for in line:
                    break
            time.sleep(.6)
            os.killpg(p.pid, sig)
            out = p.stdout.read()
            p.wait(60)
            ok(p.returncode != 0 and "is back" in out, name + ": said", out)
            same(base, name + ": every file is as it was", out)

        # the power goes: nothing could be put back then, so the next start does it
        def cut(at):
            p = subprocess.Popen(["bash", BIN + "/aequalyn-update"], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
            for line in p.stdout:
                if at in line:
                    break
            time.sleep(.8)
            os.killpg(p.pid, signal.SIGKILL)
            p.wait()
            ok(tree() != base, "power cut: something had changed")
        cut("running migrations")
        safe("boot")
        same(base, "a power cut: the next start puts every file back")
        cut("re-applying")
        safe("login")
        safe("boot")
        same(base, "a power cut, at the login first: the same")

    if PART == "login":
        # updated where no desktop runs, and it never comes up
        desktop(False)
        push("aequalyn-shell", {SHQ: good_shell + "\n// NO-START\n"})
        r = update()
        ok(r.returncode == 0 and "next login" in r.stdout, "without a desktop, the next login tells", r.stdout[-600:] + r.stderr)
        safe("login"); safe("login")
        ok(tree() != base, "two logins are given to it")
        safe("login"); safe("boot")
        same(base, "then it is taken back before the desktop starts")
        desktop()
        open(M + "/notified", "w").close()
        safe("session")
        ok("0.2" in open(M + "/notified").read(), "and you are told which version is back", open(M + "/notified").read())
        # the same, with a login that gets far enough to see it
        desktop(False)
        update()
        safe("login")
        desktop()
        r = sh("bash", "-c", "exit 0")
        safe("session")
        safe("boot")
        same(base, "a shell that doesn't come up at login is taken back right there")
        # never logged in to at all
        desktop(False)
        update()
        for _ in range(3):
            safe("boot")
        ok(tree() != base, "three starts are given to it")
        safe("boot")
        same(base, "then the start of the computer takes it back, your part too")

        # the last one that worked is what is kept, however many broken ones come
        desktop(False)
        update(); update()
        safe("login"); safe("login"); safe("login"); safe("boot")
        same(base, "two unproven updates in a row: still the last that worked")

    if PART == "broken":
        # a good one after all that, then back by hand: your settings stay
        desktop()
        push("aequalyn-shell", {SHQ: good_shell + "\n// NEWER\n"})
        r = update()
        ok(r.returncode == 0 and "NEWER" in open(HOME + "/.config/quickshell-labwc/shell.qml").read(), "a good update comes in again", r.stdout[-500:] + r.stderr)
        d = json.load(open(s)); d["mine"] = "changed since"; json.dump(d, open(s, "w"))
        write(HOME + "/.config/quickshell/wallpaper.conf", "/my/picture.jpg")
        ok(json.loads(safe("status").stdout)["can"], "and can be gone back from")
        r = update("--back")
        ok(r.returncode == 0 and "NEWER" not in open(HOME + "/.config/quickshell-labwc/shell.qml").read(), "--back", r.stdout + r.stderr)
        ok((json.load(open(s))["mine"], open(HOME + "/.config/quickshell/wallpaper.conf").read()) == ("changed since", "/my/picture.jpg"), "your settings and wallpaper stay")

        # no room to keep what works: no update
        r = subprocess.run([sys.executable, "-c", "import shutil,sys,runpy,collections; u=collections.namedtuple('u','total used free'); shutil.disk_usage=lambda p:u(1,1,1000); sys.argv=['x','save','home','--id','1']; runpy.run_path(%r, run_name='__main__')" % SAFE_TOOL], env=ENV, capture_output=True, text=True)
        ok(r.returncode != 0 and "isn't room" in r.stderr, "no room: nothing is updated", r.stderr)
        # no way around it
        text = open(CORE + "/bin/aequalyn-update").read()
        ok(text.index("safe home save") < text.index("sync_clone \"$AQ_ROOT\"") and text.index("safe home save") < text.index('bash "$AQ_ROOT/install.sh"'), "it is kept before anything is changed")
        ok("--no-safe" not in text and "AEQUALYN_NO_SAFE" not in text, "and there is no option to skip it")
finally:
    desktop(False)
    shutil.rmtree(TOP, ignore_errors=True)
print("safe update: %d checks, %d failed" % (n, bad))
sys.exit(1 if bad else 0)

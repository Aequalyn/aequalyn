#!/usr/bin/env python3
"""aequalyn-foot-live: what open foot windows are told, from foot.ini as foot reads it, and that
only foot's own terminals are written to."""
import importlib.machinery
import importlib.util
import os
import pathlib
import pty
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
BIN = ROOT / "bin" / "aequalyn-foot-live"
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("foot_live", str(BIN))
spec = importlib.util.spec_from_loader("foot_live", loader)
live = importlib.util.module_from_spec(spec)
loader.exec_module(live)
checks = fails = 0


def ok(cond, what):
    global checks, fails
    checks += 1
    if not cond:
        fails += 1
        print("FAIL", what)


with tempfile.TemporaryDirectory() as tmp:
    home = pathlib.Path(tmp)
    foot = home / ".config" / "foot"
    foot.mkdir(parents=True)
    (foot / "colors.ini").write_text("[colors-dark]\nbackground=101820\nforeground=EEEEEE\nregular1=ff0000\nalpha=0.94\n")
    (foot / "cursor.ini").write_text("[cursor]\nstyle=beam\nblink=no\n[colors-dark]\ncursor=101010 ff30ff\n")
    ini = foot / "foot.ini"
    ini.write_text("# mine\ninclude=%s\nfont=Mono:size=11\ninclude=cursor.ini\n[colors-dark]\nregular1=00ff00  # my red\n[scrollback]\nlines=5\n" % (foot / "colors.ini"))
    conf = live.load(str(ini), {})
    codes = live.colour_codes(conf)
    ok("\033]11;[94]#101820\033\\" in codes and "\033]10;#eeeeee\033\\" in codes, "the colours of an included file, see-through kept")
    ok("\033]4;1;#00ff00\033\\" in codes and "ff0000" not in codes, "the user's own line wins over the included one")
    ok("\033]12;#ff30ff\033\\" in codes, "the cursor's colour, not its letter's")
    ok(live.cursor_code(conf) == "\033[6 q", "a steady beam")
    for style, blink, n in (("block", "yes", 1), ("block", "no", 2), ("underline", "yes", 3), ("underline", "no", 4), ("beam", "yes", 5), ("odd", "odd", 2)):
        ok(live.cursor_code({"cursor": {"style": style, "blink": blink}}) == "\033[%d q" % n, "%s, blinking %s" % (style, blink))
    ok(live.cursor_code({}) == "\033[2 q" and live.colour_codes({}) == "", "nothing set: foot's block, and no colours")
    ok("\033]12;#aabbcc" in live.colour_codes({"colors": {"foreground": "aabbcc"}}), "no cursor colour: the text's, as foot shows it")
    ok(live.colour_codes({"colors-dark": {"background": "red\033]0;x", "alpha": "much"}}) == "", "nothing that is not a colour gets through")
    (foot / "loop.ini").write_text("include=loop.ini\n")
    ok(live.load(str(foot / "loop.ini"), {}) == {}, "a file that includes itself ends")

    # a stand-in named foot, with a child on a terminal; and another program with one
    def stand_in(name):
        exe = home / name
        shutil.copy(os.path.realpath(sys.executable), exe)
        master, slave = pty.openpty()
        p = subprocess.Popen([str(exe), "-c", "import subprocess,sys; subprocess.run(['sleep', '20'], stdin=%d)" % slave],
                             pass_fds=[slave], stdin=subprocess.DEVNULL, env={**os.environ, "PYTHONHOME": sys.base_prefix})
        os.close(slave)
        return p, master

    def heard(master):
        os.set_blocking(master, False)
        try:
            return os.read(master, 65536).decode()
        except OSError:
            return ""

    (a, foots), (b, other) = stand_in("foot"), stand_in("notfoot")
    time.sleep(1.5)
    env = {**os.environ, "HOME": tmp, "XDG_CONFIG_HOME": str(home / ".config")}
    subprocess.run([sys.executable, str(BIN)], env=env, check=True)
    first = heard(foots)
    subprocess.run([sys.executable, str(BIN), "--cursor"], env=env, check=True)
    second = heard(foots)
    ok("#101820" in first and " q" not in first, "an open window is given the colours, its cursor left alone")
    ok("#101820" in second and "\033[6 q" in second, "and the cursor when asked")
    ok(heard(other) == "", "another program's terminal hears nothing")
    for p in (a, b):
        subprocess.run(["pkill", "-P", str(p.pid)])
        p.wait(5)

print("foot live: %d checks, %d failures" % (checks, fails))
sys.exit(1 if fails else 0)

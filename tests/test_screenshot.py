#!/usr/bin/env python3
"""python3 tests/test_screenshot.py -- aequalyn-screenshot with stand-ins for grim, slurp, wl-copy,
the shell and niri: what is saved and copied, who gets the picture next, and that a screen held
still is always let go."""
import os, pathlib, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
PNG_END = bytes.fromhex("0000000049454e44ae426082")
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


STANDINS = {
    "grim": 'echo "grim $*" >> "$LOG"; printf picture > "${@: -1}"',
    "slurp": 'cat > "$BOX/boxes"; echo "slurp $*" >> "$LOG"; [ -e "$BOX/cancel" ] && exit 1; [ -e "$BOX/held" ] && echo held-while-choosing >> "$LOG"; echo "1,2 30x40"',
    "wl-copy": 'cat > "$BOX/clip"; echo "wl-copy $*" >> "$LOG"',
    "notify-send": 'echo "notify $*" >> "$LOG"',
    # the shell: a warning first, as Quickshell may, then its answer; a freeze as the plugin does it
    "aequalyn-qs-ipc": '''echo "shell $3 ${*:4}" >> "$LOG"; echo "WARN something"
if [ "$3" = freeze ]; then
    [ -e "$BOX/freezes" ] || { echo no; exit; }
    ( exec 3< "$4/hold"; touch "$BOX/held"; echo ok > "$4/ready"; cat <&3; rm "$BOX/held"; echo let-go >> "$LOG" ) >/dev/null 2>&1 &
    echo ok
else cat "$BOX/answer"; fi''',
    "niri": 'echo "niri $*" >> "$LOG"; [ -e "$BOX/oldniri" ] && exit 2; ( sleep 0.2; printf half > "$5"; sleep 0.2; cat "$BOX/png" > "$5" ) >/dev/null 2>&1 &',
    "hyprctl": 'case "$1" in monitors) echo \'[{"activeWorkspace":{"id":3},"specialWorkspace":{"id":0}}]\';; clients) cat "$BOX/clients";; esac',
}


class Desk:
    """a home of its own, with the stand-ins first on the path"""
    def __init__(self, answer="edit", freezes=True, **env):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="aequalyn-shot-test-"))
        self.home, self.run_dir, bin_ = self.dir / "home", self.dir / "run", self.dir / "home/.local/bin"
        bin_.mkdir(parents=True)
        self.run_dir.mkdir()
        for name, body in STANDINS.items():
            (bin_ / name).write_text("#!/bin/bash\n" + body + "\n")
            (bin_ / name).chmod(0o755)
        (self.dir / "answer").write_text(answer + "\n")
        (self.dir / "png").write_bytes(b"\x89PNG" + PNG_END)
        if freezes:
            self.touch("freezes")
        self.env = {k: v for k, v in os.environ.items() if k not in ("NIRI_SOCKET", "HYPRLAND_INSTANCE_SIGNATURE")}
        self.env.update(HOME=str(self.home), XDG_RUNTIME_DIR=str(self.run_dir), LOG=str(self.dir / "log"), BOX=str(self.dir), **env)

    def touch(self, name, text=""):
        (self.dir / name).write_text(text)

    def run(self, *args):
        (self.dir / "log").write_text("")
        r = subprocess.run([str(ROOT / "bin/aequalyn-screenshot"), *args], env=self.env, capture_output=True, text=True, timeout=20)
        time.sleep(0.15)
        self.log = (self.dir / "log").read_text()
        return r

    def shots(self):
        d = self.home / "Pictures/Screenshots"
        return sorted(p.name for p in d.glob("*")) if d.exists() else []


# the editor takes it: nothing is copied behind its back
d = Desk()
r = d.run("region-clip")
out = r.stdout.strip()
ok(r.returncode == 0 and pathlib.Path(out).read_text() == "picture", "a part is saved and its path printed")
ok("held-while-choosing" in d.log and "let-go" in d.log, "the screen is held while choosing, then let go")
ok(d.log.index("grim") < d.log.index("let-go"), "the picture is taken before the screen moves again")
ok(f"shell taken {out} true" in d.log and "wl-copy" not in d.log and "notify" not in d.log, "the editor has it from there")
ok(not (d.dir / "held").exists() and not list(d.run_dir.iterdir()), "nothing is left behind")
ok("grim -g 1,2 30x40" in d.log, "the part that was chosen")

# cancelled
d.touch("cancel")
r = d.run("region-clip")
ok(r.returncode == 1 and "grim" not in d.log and "shell taken" not in d.log and "let-go" in d.log, "Esc while choosing takes nothing and lets go")
ok(len(d.shots()) == 1 and not list(d.run_dir.iterdir()), "and leaves nothing")

# no editor: the shell says only a message, is down, or has the freeze turned off
for answer, freezes in (("quiet", True), ("", False), ("Target not found.", False)):
    d = Desk(answer, freezes)
    r = d.run("region-clip")
    ok(r.returncode == 0 and "wl-copy --type image/png" in d.log and "copied to clipboard" in d.log, f"copied, with a message ({answer!r})")
    r = d.run("full-file")
    ok("wl-copy" not in d.log and "notify" in d.log and "slurp" not in d.log, f"only saved, with a message ({answer!r})")
d = Desk("message")
d.run("full-clip")
ok("-A edit=Edit" in d.log and "wl-copy" in d.log, "a message with a way to edit it")

# windows to click on: Hyprland's, on the workspace shown
win = '{"mapped":%s,"hidden":false,"workspace":{"id":%d},"at":[%d,20],"size":[300,200]}'
d = Desk(HYPRLAND_INSTANCE_SIGNATURE="x")
d.touch("clients", "[" + ",".join([win % ("true", 3, 10), win % ("true", 4, 11), win % ("false", 3, 12)]) + "]")
d.run("region-clip")
ok((d.dir / "boxes").read_text().split("\n")[0] == "10,20 300x200" and "11,20" not in (d.dir / "boxes").read_text(), "only the windows on screen")
d = Desk()
d.run("region-clip")
ok((d.dir / "boxes").read_text() == "", "no empty line for slurp, which takes it for a broken box")

# a window: niri takes it itself, and the file is waited for until it is whole
d = Desk(NIRI_SOCKET="x")
r = d.run("window-clip")
ok(pathlib.Path(r.stdout.strip()).read_bytes().endswith(PNG_END) and "slurp" not in d.log, "niri's own picture of the window, whole")
d.touch("oldniri")
d.run("window-clip")
ok("slurp -o -r" in d.log, "an older niri lets you choose")

# what the editor asks for when it closes
d = Desk()
original = pathlib.Path(d.run("full-clip").stdout.strip())
def edited():
    p = d.run_dir / "aequalyn-screenshot-1.png"
    p.write_text("edited")
    return p
p = edited()
r = d.run("finish", "save", str(p), str(original))
ok(r.stdout.strip() == str(original.with_name(original.stem + "-edited.png")) and "wl-copy" not in d.log and not p.exists(), "saved next to the original")
r = d.run("finish", "both", str(edited()), str(original))
ok(r.stdout.strip().endswith("-edited-2.png") and (d.dir / "clip").read_text() == "edited", "saved again beside it, and copied")
ok(original.read_text() == "picture", "the original stays as it was")
d.run("finish", "copy", str(original), str(original))
ok((d.dir / "clip").read_text() == "picture" and original.exists() and len(d.shots()) == 3, "left as it came: copied, nothing new")
other = d.dir / "mine.png"
other.write_text("mine")
d.run("finish", "copy", str(other), str(original))
ok(other.exists(), "only the editor's own working copy is thrown away")
ok(d.run("finish", "burn", "a", "b").returncode == 2, "nothing else is done")

# the last one again
os.utime(original, (time.time() + 60,) * 2)
d.run("edit")
ok(f"shell open {original} false" in d.log, "the newest picture opens")
ok(Desk().run("edit").returncode == 1, "none yet: says so")

# every session's keys reach it
for f in ("config/hypr/keybinds.lua", "variants/niri/bin/aequalyn-niri-keys", "variants/labwc/bin/aequalyn-labwc-apply"):
    ok("aequalyn-screenshot" in (ROOT / f).read_text(), f"{f} uses it")

print("screenshot: %d failed" % fails if fails else "screenshot: ok")
sys.exit(1 if fails else 0)

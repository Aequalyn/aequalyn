#!/usr/bin/env python3
"""aequalyn-plugged: photos come over once, whole, by day, and the device stays as it was."""
import json
import os
import sys
import tempfile
import time
from importlib.machinery import SourceFileLoader

HOME = tempfile.mkdtemp()
os.environ.update(HOME=HOME, XDG_STATE_HOME=HOME + "/state", XDG_CONFIG_HOME=HOME + "/config")
P = SourceFileLoader("plugged", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "aequalyn-plugged")).load_module()
n = bad = 0


def ok(got, want, what):
    global n, bad
    n += 1
    if got != want:
        bad += 1
        print("FAIL %s\n  got  %r\n  want %r" % (what, got, want))


ok([P.kind_of(i, u) for i, u in ((["phone"], ""), ([], "mtp://x"), (["camera-photo"], ""), ([], "gphoto2://x"), (["media-flash-sd", "media-flash"], ""), (["drive-harddisk-usb"], ""), (["drive-removable-media-usb"], ""), (["media-optical"], ""))],
   ["phone", "phone", "camera", "camera", "card", "drive", "usb", "disc"], "what it is")
ok(P.pictures(), HOME + "/Pictures", "no folder chosen")
os.makedirs(HOME + "/config")
open(HOME + "/config/user-dirs.dirs", "w").write('XDG_PICTURES_DIR="$HOME/Imagini"\n')
ok(P.pictures(), HOME + "/Imagini", "the folder's own name")
try:
    import gi
    gi.require_version("Gio", "2.0")
    from gi.repository import Gio, GLib
except (ImportError, ValueError):
    print("plugged: %d checks, %d failed (no PyGObject here: importing not tried)" % (n, bad))
    sys.exit(1 if bad else 0)
CARD, TO = HOME + "/card", HOME + "/Imagini/Imported"
DAY = time.mktime((2026, 12, 24, 20, 0, 0, 0, 0, -1))


def put(path, text="photo", at=DAY):
    path = os.path.join(CARD, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)
    os.utime(path, (at, at))


def tree(top):
    return sorted(os.path.relpath(os.path.join(d, f), top) for d, _, fs in os.walk(top) for f in fs)


for f in ("DCIM/100/IMG_1.JPG", "DCIM/100/IMG_2.cr2", "DCIM/101/IMG_1.JPG", "DCIM/.thumb/x.jpg", "DCIM/100/notes.txt", "Music/cover.jpg"):
    put(f, f)
put("DCIM/100/MOV.mp4", "film", DAY + 86400)
os.symlink("/etc/passwd", CARD + "/DCIM/100/link.jpg")
before, told = tree(CARD), []
bring = lambda: P.bring(Gio, GLib, Gio.File.new_for_path(CARD), TO, lambda a, b: told.append((a, b)))
ok(bring(), (4, 0, 0), "all that is new")
ok(tree(TO), ["2026-12-24/IMG_1 (2).JPG", "2026-12-24/IMG_1.JPG", "2026-12-24/IMG_2.cr2", "2026-12-25/MOV.mp4"], "by day, two of one name both kept")
ok(({open(TO + "/2026-12-24/" + f).read() for f in ("IMG_1.JPG", "IMG_1 (2).JPG")}, int(os.path.getmtime(TO + "/2026-12-24/IMG_2.cr2"))), ({"DCIM/100/IMG_1.JPG", "DCIM/101/IMG_1.JPG"}, int(DAY)), "whole, with their day")
ok((told[0], told[-1]), ((0, 4), (4, 4)), "told as it goes")
ok(tree(CARD), before, "the card is as it was")
os.remove(TO + "/2026-12-25/MOV.mp4")
ok(bring(), (0, 4, 0), "never twice, one you threw away neither")
put("DCIM/100/IMG_3.JPG")
ok(bring(), (1, 4, 0), "only the new one")
CARD = HOME + "/phone"
put("Internal storage/DCIM/Camera/a.jpg")
put("Internal storage/Android/media/b.jpg")
ok(bring(), (1, 0, 0), "a phone's own folder")
CARD = HOME + "/stick"
put("holiday/c.png")
ok(bring(), (1, 0, 0), "a stick without a camera's folder")
os.chmod(TO, 0o555)
put("holiday/d.png", "d", DAY + 9 * 86400)
if os.geteuid():
    ok(bring(), (0, 1, 1), "no room to write: said, and tried again the next time")
os.chmod(TO, 0o755)
ok([x for x in tree(TO) if x.endswith(".part")], [], "nothing half done is left")
ok(isinstance(json.load(open(P.DONE)), list), True, "what was brought is remembered")
print("plugged: %d checks, %d failed" % (n, bad))
sys.exit(1 if bad else 0)

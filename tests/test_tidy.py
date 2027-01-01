#!/usr/bin/env python3
"""aequalyn-tidy: only the files a rule means, never over another, never half, and all of it back."""
import json
import os
import subprocess
import sys
import tempfile
import time
from importlib.machinery import SourceFileLoader

HOME = os.path.realpath(tempfile.mkdtemp())
os.environ.update(HOME=HOME, XDG_STATE_HOME=HOME + "/.state", XDG_DATA_HOME=HOME + "/.data")
BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "aequalyn-tidy")
T = SourceFileLoader("tidy", BIN).load_module()
n = bad = 0


def ok(got, want, what):
    global n, bad
    n += 1
    if got != want:
        bad += 1
        print("FAIL %s\n  got  %r\n  want %r" % (what, got, want))


def put(path, days=1, text="x"):
    path = os.path.join(HOME, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    os.utime(path, (time.time() - days * 86400,) * 2)
    return path


real_stat, LATER = os.stat, [0]


class Aged:                                     # st_ctime can't be set: the tests age it with st_mtime
    def __init__(self, s):
        self.s = s

    def __getattr__(self, k):
        return self.s.st_mtime if k == "st_ctime" else getattr(self.s, k)


def plan(*rs):
    os.stat = lambda p, *a, **k: Aged(real_stat(p, *a, **k))
    try:
        return T.plan(list(rs))
    finally:
        os.stat = real_stat


def rule(**k):
    return dict({"id": "r", "on": True, "from": HOME + "/Downloads", "to": "folder", "folder": HOME + "/Pictures", "match": {"kinds": ["pictures"]}}, **k)


names = lambda p: sorted(os.path.basename(x["from"]) for x in p)
for f in ("a.JPG", "b.png", "c.pdf", "big.iso", "d.png.part", ".hidden.png", "e.webp", "sub/f.png", "repo/.git/x", "repo/logo.png", "x.tar.gz"):
    put("Downloads/" + f)
put("Downloads/e.webp.crdownload")
os.symlink(HOME + "/Downloads/b.png", HOME + "/Downloads/link.png")
put("Downloads/now.png", 0)
ok(names(plan(rule())), ["a.JPG", "b.png"], "pictures: whole, seen, still ones")
ok(names(plan(rule(below=True))), ["a.JPG", "b.png", "f.png"], "the folders in it too, never a project")
ok(names(plan(rule(match={"ext": "pdf, .tar.gz"}))), ["c.pdf", "x.tar.gz"], "by their ending")
ok(names(plan(rule(match={"name": "b"}))), ["b.png", "big.iso"], "by a word in the name")
ok(names(plan(rule(match={"name": "?.p*"}))), ["b.png", "c.pdf"], "by a pattern")
ok(names(plan(rule(match={"files": ["C.pdf"], "kinds": ["pictures"]}))), ["c.pdf"], "one file, and nothing else")
ok(names(plan(rule(match={"kinds": ["installers"]}, days=30, to="trash"))), [], "not old enough")
put("Downloads/big.iso", 40)
ok(plan(rule(match={"kinds": ["installers"]}, days=30, to="trash"))[0]["to"], "", "old enough, to the bin")
with open(HOME + "/Downloads/a.JPG"):
    ok(names(plan(rule())), ["b.png"], "one that is open is left alone")
ok(names(plan(rule(id="1", match={"name": "a.j"}), rule(id="2"))), ["a.JPG", "b.png"], "the first rule that means it has it")
p = plan(rule(by="kind", folder=HOME + "/Downloads", match={"kinds": ["pictures", "documents"]}, below=True))
ok(sorted(os.path.relpath(x["to"], HOME) for x in p), ["Downloads/Documents/c.pdf", "Downloads/Pictures/a.JPG", "Downloads/Pictures/b.png", "Downloads/Pictures/f.png"], "sorted where they are")
ok(plan(rule(by="month"))[0]["to"].split("/")[-2], time.strftime("%Y-%m", time.localtime(time.time() - 86400)), "by month")

for bad_, why in (({"from": "/etc"}, "only folders of yours"), ({"from": ""}, "choose a folder"), ({"from": "relative"}, "choose a folder"), ({"from": HOME + "/.config"}, "not a hidden folder"), ({"from": HOME + "/gone"}, "that folder is not there"),
                  ({"folder": "/usr/share"}, "only folders of yours"), ({"folder": HOME + "/Downloads"}, "they are there already"), ({"match": {}}, "say which files, or how old"), ({"to": "delete"}, "choose where they go"),
                  ({"from": HOME, "below": True}, "not everything in your home folder"), ({"from": HOME + "/Downloads/../../../etc"}, "only folders of yours")):
    ok(T.wrong(rule(**bad_)) if bad_.get("from") != HOME + "/.config" or os.makedirs(HOME + "/.config", exist_ok=True) is None else "", why, "refused: %r" % bad_)
    ok(plan(rule(**bad_)), [], "and not run")

# doing it, and back
put("Pictures/b.png", text="the other b")
T.STILL = -1
save = lambda *rs: (os.makedirs(T.DIR, exist_ok=True), open(T.RULES, "w").write(json.dumps({"rules": list(rs)})))
save(rule(), rule(id="off", on=False, match={"name": "c"}), rule(id="ask", ask=True, match={"ext": "pdf"}))
r = T.run([x for x in T.rules() if not x.get("ask")])
ok(sorted(os.listdir(HOME + "/Pictures")), ["a.JPG", "b (2).png", "b.png", "now.png"], "moved, never over another")
ok((open(HOME + "/Pictures/b.png").read(), r["failed"]), ("the other b", 0), "the one that was there is as it was")
ok(os.path.exists(HOME + "/Downloads/c.pdf"), True, "one that asks waits")
ok(T.undo(), {"back": 3, "lost": 0}, "taken back")
ok((sorted(os.listdir(HOME + "/Pictures")), os.path.exists(HOME + "/Downloads/a.JPG")), (["b.png"], True), "as before")
T.run([rule(by="month")])
T.undo()
ok(sorted(os.listdir(HOME + "/Pictures")), ["b.png"], "the folder made for it goes too")
link, os.link = os.link, lambda *a: (_ for _ in ()).throw(OSError(18, "other disk"))
T.run([rule(match={"files": ["a.jpg"]})])
os.link = link
ok((os.path.exists(HOME + "/Pictures/a.JPG"), os.path.exists(HOME + "/Downloads/a.JPG"), [x for x in os.listdir(HOME + "/Pictures") if x.endswith(".part")]), (True, False, []), "to another disk")

# the bin, with a stand-in for gio
os.makedirs(HOME + "/bin")
open(HOME + "/bin/gio", "w").write('#!/bin/sh\nT="$XDG_DATA_HOME/Trash"; mkdir -p "$T/files" "$T/info"; b=$(basename "$3"); mv "$3" "$T/files/$b"; printf "[Trash Info]\\nPath=%s\\nDeletionDate=2027-01-01T10:00:00\\n" "$3" > "$T/info/$b.trashinfo"\n')
os.chmod(HOME + "/bin/gio", 0o755)
os.environ["PATH"] = HOME + "/bin:" + os.environ["PATH"]
T.run([rule(to="trash", match={"files": ["c.pdf"]})])
ok(os.path.exists(HOME + "/Downloads/c.pdf"), False, "in the bin")
ok((T.undo()["back"], os.path.exists(HOME + "/Downloads/c.pdf")), (1, True), "and out of it")

run = lambda *a: subprocess.run([sys.executable, BIN, *a], capture_output=True, text=True)
ok(json.loads(run("check").stdout), {"r": "", "off": "", "ask": ""}, "check")
ok(run("undo", "nope").returncode, 1, "nothing by that name")
os.remove(T.RULES)
ok(json.loads(run("run").stdout)["done"], [], "no rules, nothing done")
print("tidy: %d checks, %d failed" % (n, bad))
sys.exit(1 if bad else 0)

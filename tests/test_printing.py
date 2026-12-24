#!/usr/bin/env python3
"""python3 tests/test_printing.py -- aequalyn-printing: finding, adding, printing and the root half.

CUPS itself is not needed: what its commands answer is written here, and the commands are small
scripts in a temp dir that note how they were called."""
import contextlib, importlib.machinery, importlib.util, io, json, os, pathlib, struct, sys, tempfile, types

ROOT = pathlib.Path(__file__).resolve().parent.parent
loader = importlib.machinery.SourceFileLoader("printing", str(ROOT / "bin/aequalyn-printing"))
sys.dont_write_bytecode = True
P = importlib.util.module_from_spec(importlib.util.spec_from_loader("printing", loader))
loader.exec_module(P)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def answer(f, *a, stdin=""):
    """What a command prints, as JSON, and its exit code"""
    said, before = io.StringIO(), sys.stdin
    sys.stdin = io.StringIO(stdin)
    code = 0
    try:
        with contextlib.redirect_stdout(said):
            f(*a)
    except SystemExit as e:
        code = e.code
    finally:
        sys.stdin = before
    return json.loads(said.getvalue().strip().splitlines()[-1]), code


# ---- the printers around --------------------------------------------------------------------
LPINFO = """\
Device: uri = socket
        class = network
        info = AppSocket/HP JetDirect
        make-and-model = Unknown
        device-id =
        location =
Device: uri = serial:/dev/ttyS0?baud=115200
        class = serial
        info = Serial Port #1
        make-and-model = Unknown
Device: uri = ipps://Office%20Laser._ipps._tcp.local/
        class = network
        info = Acme Laser 2000 (driverless)
        make-and-model = Acme Laser 2000
        device-id = MFG:Acme;MDL:Laser 2000;CMD:PDF;
        location = Hall
Device: uri = dnssd://Office%20Laser._pdl-datastream._tcp.local/
        class = network
        info = Office Laser
        make-and-model = Acme Laser 2000
Device: uri = usb://HP/LaserJet%201020?serial=JL123
        class = direct
        info = HP LaserJet 1020
        make-and-model = HP LaserJet 1020
        device-id = MFG:Hewlett-Packard;MDL:HP LaserJet 1020;CMD:ACL;
Device: uri = usb://EPSON/ET-2750%20Series?serial=5&interface=1
        class = direct
        info = EPSON ET-2750 Series
        make-and-model = EPSON ET-2750 Series
Device: uri = ipp://EPSON%20ET-2750%20Series%20(USB)._ipp._tcp.local/
        class = network
        info = EPSON ET-2750 Series (driverless)
        make-and-model = EPSON ET-2750 Series
"""
found = P.devices(LPINFO)
ok([d["title"] for d in found] == ["EPSON ET-2750 Series (USB)", "HP LaserJet 1020", "Office Laser"],
   f"each printer once, on this computer first: {[d['title'] for d in found]}")
by = {d["title"]: d for d in found}
ok(by["Office Laser"]["uri"].startswith("ipps:") and by["Office Laser"]["location"] == "Hall", "the best way to reach it, with its place")
ok(by["EPSON ET-2750 Series (USB)"]["modern"] and by["EPSON ET-2750 Series (USB)"]["usb"], "a USB one that speaks IPP needs no driver")
ok(not by["HP LaserJet 1020"]["modern"], "an old USB one does")
two = P.devices("".join(f"Device: uri = ipp://Laser%20{n}._ipp._tcp.local/?uuid=0000000{n}-0000-0000-0000-000000000000\n"
                        "        info = Laser (driverless)\n        make-and-model = Laser\n" for n in (1, 2)))
ok(len(two) == 2, "two of one model are two")
ok(P.devices("") == [], "nothing around, nothing found")

# ---- an address by hand -----------------------------------------------------------------------
ok(P.address("192.168.1.20") == ["ipp://192.168.1.20/ipp/print", "socket://192.168.1.20:9100"], "a number, both ways")
ok(P.address("printer.lan:631") == ["ipp://printer.lan:631/ipp/print"], "a name with its port")
ok(P.address("ipps://a.local/ipp/print") == ["ipps://a.local/ipp/print"], "a whole address stays")
for bad in ("", "file:///etc/passwd", "ipp://a b", "-h", "a;b", "$(id)", "smb://x", "ipp://a\nb", "x" * 1001):
    ok(P.address(bad) == [], f"not an address: {bad[:20]!r}")
ok(P.queue_name("Acme Laser (hall) №2", set()) == "Acme_Laser_hall_2" and P.queue_name("Ă", set()) == "Printer", "a name CUPS takes")
ok(P.queue_name("Acme", {"acme", "acme_2"}) == "Acme_3", "never one that is taken")
ok(P.hide("ipp://me:secret@host/ipp") == "ipp://host/ipp", "a password in an address is not shown")

# ---- drivers -------------------------------------------------------------------------------------
LIST = [{"driver": "a", "title": "HP LaserJet 1020 Foomatic/foo2zjs"}, {"driver": "b", "title": "HP LaserJet 10200"},
        {"driver": "c", "title": "Generic PCL"}]
ok([d["driver"] for d in P.matching("HP LaserJet 1020", LIST)] == ["a"], "the very model, never one that starts like it")
ok(P.matching("Some Printer", LIST) == [], "no number, no guess")

# ---- what CUPS answers -----------------------------------------------------------------------------
def at(tag, name, value):
    return struct.pack(">bH", tag, len(name)) + name.encode() + struct.pack(">H", len(value)) + value


head = struct.pack(">bbHi", 2, 0, 0, 1) + b"\x01" + at(0x47, "attributes-charset", b"utf-8")
data = head + b"\x04" + at(0x42, "printer-name", b"One") + at(0x23, "printer-state", struct.pack(">i", 5)) \
    + at(0x44, "printer-state-reasons", b"media-empty-error") + at(0x44, "", b"paused") \
    + b"\x04" + at(0x42, "printer-name", b"Two") + at(0x13, "printer-info", b"") + b"\x03"
got = P.parse(data)
ok([P.first(g, "printer-name") for g in got] == ["One", "Two"] and got[0]["printer-state-reasons"] == ["media-empty-error", "paused"]
   and got[1]["printer-info"] == [None], "printers and their values")
ok(P.parse(struct.pack(">bbHi", 2, 0, 0x0406, 1) + b"\x03") == [], "no printer is no fault")
try:
    P.parse(b"")
    ok(False, "an empty answer is a fault")
except P.IppError:
    pass
ok(P.trouble(["media-empty-error"]) == "Out of paper" and P.trouble(["none"]) == "", "what is wrong, in words")
ok(P.trouble(["none"], "The printer may not exist or is unavailable at this time.") == "It can't be reached: is it on?", "one that is off")


def done(code=0, out="", err=""):
    return types.SimpleNamespace(returncode=code, stdout=out, stderr=err)


ok(P.why(done(1, err="lpadmin: Forbidden"), "x").startswith("Only an administrator"), "not allowed")
ok(P.why(done(1, err="lpadmin: Unable to connect to \"x\""), "x").startswith("The printer did not answer"), "not there")
ok(P.why(done(1), "x") == "x", "nothing said")

# ---- adding ------------------------------------------------------------------------------------------
calls = []
P.printers = lambda: []
P.installed = lambda: True


def fake(cmd, timeout=60, **kw):
    calls.append(cmd)
    if cmd[0] == "lpinfo":
        return done(out="a HP LaserJet 1020 Foomatic\n" if "HP LaserJet 1020" in cmd else "g Generic PCL Laser Printer\n" if "Generic" in cmd else "")
    return done()


P.run = fake
P.packages_for = lambda make: [{"name": "hplip", "source": "arch"}]
P.reachable = lambda uri: True
d, code = answer(P.cmd_add, stdin=json.dumps({"uri": "ipps://x._ipps._tcp.local/", "title": "Hall"}))
put = next(c for c in calls if c[0] == "lpadmin")
ok(d == {"ok": True, "name": "Hall"} and code == 0 and put[put.index("-m") + 1] == "everywhere", "a modern one: no driver")
ok(["lpadmin", "-d", "Hall"] in calls, "the first one is printed on")
calls.clear()
d, code = answer(P.cmd_add, stdin=json.dumps({"uri": "usb://HP/LaserJet%201020", "make": "HP LaserJet 1020"}))
ok(d.get("ok") and any("a" == c[c.index("-m") + 1] for c in calls if c[0] == "lpadmin" and "-m" in c), "an old one, with its driver")
d, code = answer(P.cmd_add, stdin=json.dumps({"uri": "usb://Zorg/Q9", "make": "Zorg Q9"}))
ok(d.get("need") == "driver" and d["packages"] and d["drivers"][0]["driver"] == "g" and code == 1, "one nobody knows: what may help")
for bad in ("", "[]", '{"uri": "file:///x"}', '{"uri": "usb://a", "driver": "-x"}', '{"uri": "usb://a", "driver": "a b"}'):
    calls.clear()
    d, code = answer(P.cmd_add, stdin=bad)
    ok(d["ok"] is False and not any(c[0] == "lpadmin" for c in calls), f"refused: {bad}")

# ---- printing --------------------------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    kinds = {"a.pdf": (b"%PDF-1.4", "ready"), "a.txt": ("ăîș".encode(), "ready"), "a.zip": (b"PK\3\4", ""), "a.bin": (b"\0\1", ""),
             "a.docx": (b"PK\3\4", "office"), "a.webp": (b"RIFF1234WEBP", "picture"), "a.jpg": (b"\xff\xd8\xff\xe0", "ready"),
             "empty.txt": (b"", ""), "fake.pdf": (b"\x7fELF\x02\x01", ""), "a.svg": (b"<svg/>", "picture")}
    for n, (data, want) in kinds.items():
        (t / n).write_bytes(data)
        ok(P.kind(t / n) == want, f"{n} is {want or 'not printable'}")
    P.printers = lambda: [{"name": "Hall", "title": "Hall", "default": True}]
    calls.clear()
    d, code = answer(P.cmd_print, [str(t / "a.pdf"), str(t / "a.zip")])
    ok(not d["ok"] and calls == [], "none is printed when one can't be")
    d, code = answer(P.cmd_print, [str(t / "a.pdf"), str(t / "a.txt")])
    ok(d["count"] == 2 and [c[0] for c in calls] == ["lp", "lp"] and calls[0][-2] == "--", "each its own job")
    P.printers = lambda: []
    ok(answer(P.cmd_print, [str(t / "a.pdf")])[0].get("need") == "printer", "no printer yet")
    page = P.test_page("Laser (hall) \\ №")
    ok(page.startswith(b"%PDF-1.4") and page.endswith(b"%%EOF\n") and rb"\(hall\) \\ ?" in page, "a test page that is a PDF")

    # ---- the files root changes ------------------------------------------------------------------------
    arch = "# x\nhosts: mymachines resolve [!UNAVAIL=return] files myhostname dns\nnetworks: files\n"
    new = P.with_mdns(arch)
    ok("hosts: mymachines mdns_minimal [NOTFOUND=return] resolve [!UNAVAIL=return] files myhostname dns\n" in new
       and P.with_mdns(new) == new, "names on the network, asked for once")
    ok(P.with_mdns("passwd: files\n") == "passwd: files\n", "no hosts line, no change")
    ok(P.with_group("SystemGroup sys root\n", {"wheel"}) == "SystemGroup sys root wheel\n"
       and P.with_group("SystemGroup sys root wheel\n", {"wheel"}) == "SystemGroup sys root wheel\n"
       and P.with_group("SystemGroup sys\n", {"users"}) == "SystemGroup sys\n", "administrators may change printers, others not")

    P.NSSWITCH, P.CUPS_FILES = t / "nsswitch.conf", t / "cups-files.conf"
    P.NSSWITCH.write_text(arch)
    os.chmod(P.NSSWITCH, 0o644)
    P.CUPS_FILES.write_text("SystemGroup sys root wheel\n")
    P.stage_path = lambda: t / "printing.json"
    geteuid, os.geteuid = os.geteuid, lambda: 0
    P.subprocess = types.SimpleNamespace(run=lambda c, **k: (calls.append(c), done(P.pacman))[1], DEVNULL=None)
    P.pacman = 0
    P.run = lambda c, *a, **k: (calls.append(c), done(1 if c[0] == "pacman" and c[-1] in ("cups", "ipp-usb") else 0))[1]
    for bad in ("", "{}", '{"on": 1}', '{"on": true, "x": 1}', "[true]"):
        (t / "printing.json").write_text(bad)
        calls.clear()
        d, code = answer(P.cmd_gate_apply)
        ok(not d["ok"] and calls == [], f"root refuses {bad!r}")
    (t / "printing.json").write_text('{"on": true}')
    d, code = answer(P.cmd_gate_apply)
    ok(d == {"ok": True, "on": True} and ["pacman", "-S", "--needed", "--noconfirm", "--", "cups", "ipp-usb"] in calls, "only what is missing is installed")
    ok("mdns_minimal" in P.NSSWITCH.read_text() and (t / "nsswitch.conf.before-aequalyn").read_text() == arch
       and P.NSSWITCH.stat().st_mode & 0o777 == 0o644, "nsswitch.conf changed, as it was kept beside it")
    ok(["systemctl", "enable", "--now", "avahi-daemon.service", "cups.socket", "cups.path"] in calls, "started when needed")
    P.pacman = 1
    before = P.NSSWITCH.read_text()
    d, code = answer(P.cmd_gate_apply)
    ok(not d["ok"] and "Update the computer first" in d["error"] and P.NSSWITCH.read_text() == before, "a failed install changes nothing else")
    (t / "printing.json").write_text('{"on": false}')
    calls.clear()
    d, code = answer(P.cmd_gate_apply)
    ok(d == {"ok": True, "on": False} and calls == [["systemctl", "disable", "--now", "cups.socket", "cups.path", "cups.service"]], "off is only its service")
    os.geteuid = lambda: 1000
    ok(not answer(P.cmd_gate_apply)[0]["ok"], "never without root")
    os.geteuid = geteuid

print("printing:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

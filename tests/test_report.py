#!/usr/bin/env python3
"""python3 tests/test_report.py -- aequalyn-report: what is in a report, what never is, and how it is handed over.

The programs it asks (coredumpctl, hyprctl, pacman, wl-copy, xdg-open...) are small scripts in a temp dir."""
import importlib.machinery, importlib.util, json, os, pathlib, stat, subprocess, sys, tempfile, time, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "bin/aequalyn-report"
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("report", str(TOOL))
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("report", loader))
loader.exec_module(R)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


# ---- what is taken out -------------------------------------------------------------------------
clean = R.Cleaner([("Casa Pop 5G", "<network>"), ("ana-tower", "<computer>"), ("Ana Pop", "<name>"), ("ana", "<user>")], "/home/ana")
for said, want in [
    ("open /home/ana/Documents/My tax letter.pdf", "open ~/<file>"),
    ('open "/home/ana/Pictures/a b.png" failed', 'open "~/<file>" failed'),
    ("file:///home/ana/.config/quickshell/shell.qml:3: TypeError", "~/.config/quickshell/shell.qml:3: TypeError"),
    ("/home/ana/.local/state/aequalyn/session.log", "~/.local/state/aequalyn/session.log"),
    ("/home/ana/.config/aequalynX/secret", "~/<file>"),
    ("/home/bob/notes", "~/<file>"),
    ("/run/media/ana/My Disk/film.mkv", "<drive>"),
    ("ana@example.co.uk wrote", "<e-mail> wrote"),
    ("GET https://ana:pw@host/x?key=1 failed", "GET <link> failed"),
    ("joined Casa Pop 5G on ANA-TOWER", "joined <network> on <computer>"),
    ("banana for Ana", "banana for <user>"),
    ("from 192.168.1.20 and fe80::1c2b:3d4e and 2001:db8:0:0:1:2:3:4", "from <address> and <address> and <address>"),
    ("mac a4:5e:60:c2:11:0f, dev_A4_5E_60_C2_11_0F", "mac <device>, dev_A4_5E_60_C2_11_0F"),
    ("wifi password: hunter two", "wifi password: <hidden>"),
    ('{"api_key": "abc"}', '{"api_key": <hidden>'),
    ("ghp_16C7e42F292c6912E7710c838347Ae178B4a", "<code>"),
    ("id 123e4567-e89b-12d3-a456-426614174000", "id <id>"),
    ("[2026-12-24 12:04:16] shell restarting in 2s", "[2026-12-24 12:04:16] shell restarting in 2s"),
    ("at 12:04:16 QObject::connect(QQuickItem, x)", "at 12:04:16 QObject::connect(QQuickItem, x)"),
    ("std::vector<int>::push_back", "std::vector<int>::push_back"),
    ("Mesa 25.3.1", "Mesa 25.3.1"),
]:
    ok(clean(said) == want, f"{said!r} -> {clean(said)!r}, not {want!r}")

w = R.worries("\n".join(["10:01 WARN: x is null at 3", "fine", "10:02 WARN: x is null at 9", "ERROR: other"]))
ok(w == ["10:02 WARN: x is null at 9   (2 times)", "ERROR: other"], f"a warning is said once: {w}")

# ---- the form's address ------------------------------------------------------------------------
f = R.form("The bar vanished & came back\nafter waking up")
q = urllib.parse.parse_qs(urllib.parse.urlsplit(f).query)
ok(q == {"template": ["problem.yml"], "title": ["The bar vanished & came back"], "what": ["The bar vanished & came back\nafter waking up"]}, f"form: {q}")
for long in ("word " * 4000, "ă" * 9000):
    f = R.form(long)
    ok(len(f) <= R.LONGEST and f.endswith("%E2%80%A6") and len(f) > R.LONGEST - 40, f"a long story is cut to fit: {len(f)}")
ok(R.form("") == R.FORM + "?template=problem.yml", "nothing said")
yml = (ROOT / ".github/ISSUE_TEMPLATE/problem.yml").read_text()
ok("id: what\n" in yml and "id: report\n" in yml, "the form has the fields its address fills in")

# ---- a whole report ----------------------------------------------------------------------------
T = pathlib.Path(tempfile.mkdtemp())
home, state = T / "home/ana", T / "home/ana/.local/state/aequalyn"
for d in (T / "bin", T / "run", T / "sys", state / "watchdog/logs", home / ".local/share/aequalyn/plugins/cava"): d.mkdir(parents=True)


def script(name, body):
    p = T / "bin" / name
    p.write_text("#!/bin/sh\n" + body + "\n"); p.chmod(0o755)


(T / "sys/VERSION").write_text("0.1.31.0\n")
(home / ".local/share/aequalyn/plugins/cava/plugin.json").write_text('{"id": "cava-wallpaper", "version": "0.3.0"}')
(state / "watchdog/watchdog.log").write_text("[2026-12-24 12:04:16] failure shell: crashed: exit code -11\n[2026-12-24 12:04:17] nothing special\n")
(state / "watchdog/logs/shell.log").write_text(f"WARN scene: {home}/.config/quickshell/Bar.qml[3:1]: TypeError\nINFO: window title My bank\nWARN: cannot open {home}/Private/diary.txt\n")
(state / "watchdog/logs/root-pacman.log").write_text("error: secret root thing\n")
(state / "session.log").write_text("[aequalyn-session] warning: slow\n")
script("coredumpctl", '''[ "$1" = info ] && { cat <<X
           PID: 42 (quickshell)
  Command Line: qs -p /home/ana/secret
                Stack trace of thread 42:
                #0  0x00007f12aabbccdd _ZN7QObject5eventEP6QEvent (libQt6Core.so.6 + 0x1)
                #1  0x00007f12aabbccde main (quickshell + 0x2)

                Stack trace of thread 43:
                #0  0x00007f12aabbccdf poll (libc.so.6 + 0x3)
X
exit; }
echo '[{"time":1766580000000000,"pid":41,"sig":6,"exe":"/usr/bin/private-app"},{"time":1766580000000000,"pid":42,"sig":11,"exe":"/usr/bin/quickshell"}]' ''')
script("hyprctl", '''[ "$1" = monitors ] && echo '[{"width":2560,"height":1600,"refreshRate":165.0,"scale":1.6,"serial":"SN123"}]' || echo "config error in line 3" ''')
script("pacman", 'printf "quickshell 0.3.0-1\\nfirefox 140-1\\nqt6-base 6.10.1-1\\n"')
script("lspci", 'echo "00:02.0 VGA compatible controller: Intel Corporation Iris Xe (rev 0c)"; echo "00:03.0 Audio device: Other"')
script("nmcli", 'echo "Casa Pop 5G"')
script("systemctl", '[ "$1" = --user ] && exit 0; echo "openvpn-client@anas-office.service loaded failed failed VPN"')
script("journalctl", 'echo "private-app[9]: segfault at 0"; echo "i915 0000:00:02.0: [drm] GPU HANG: ecode 12"; echo "usb 1-1: Product: Ana phone"')
script("xdg-user-dir", f'echo "{home}/Descărcări"')
script("wl-copy", f'[ -e {T}/noclip ] && exit 1; cat > {T}/clip')
script("xdg-open", f'echo "$1" > {T}/opened')
env = {**os.environ, "HOME": str(home), "PATH": f"{T}/bin:{os.environ['PATH']}", "XDG_RUNTIME_DIR": str(T / "run"),
       "AEQUALYN_SYSTEM": str(T / "sys"), "HYPRLAND_INSTANCE_SIGNATURE": "x"}
for k in ("XDG_STATE_HOME", "XDG_DATA_HOME", "NIRI_SOCKET"): env.pop(k, None)
# root is refused (its files would be root's): as somebody else where the tests run as root
AS = ["setpriv", "--reuid", "65534", "--regid", "65534", "--clear-groups"] if os.geteuid() == 0 else []
if AS:
    subprocess.run(["chown", "-R", "65534:65534", str(T)], check=True)


def tool(*a):
    r = subprocess.run([*AS, sys.executable, str(TOOL), *a], env=env, capture_output=True, text=True)
    return r


ok("first" in json.loads(tool("send", "github").stdout)["error"], "nothing is sent that was not gathered")
c = json.loads(tool("collect").stdout); text = c["text"]
ok(c["ok"] and c["crashes"] == 1, "one crash of the desktop's own")
for has in ("Aequalyn: 0.1.31.0", "Session: hyprland", "2560x1600 at 165 Hz, scale 1.6", "quickshell 0.3.0-1", "cava-wallpaper 0.3.0",
            "quickshell  signal 11", "#0  _ZN7QObject5eventEP6QEvent (libQt6Core.so.6 + 0x1)", "failure shell: crashed: exit code -11",
            "~/.config/quickshell/Bar.qml[3:1]: TypeError", "config error in line 3", "openvpn-client@.service", "GPU HANG", "Intel Corporation Iris Xe",
            "warning: slow"):
    ok(has in text, f"the report has {has!r}")
for no in ("private-app", "My bank", "diary", "Private", "/home/", "SN123", "Casa", "office", "phone", "firefox", "Audio", "secret", "thread 43", "poll", "Descă"):
    ok(no not in text, f"the report has no {no!r}")
kept = T / "run/aequalyn/report.txt"
ok(kept.read_text() == text and stat.S_IMODE(kept.stat().st_mode) == 0o600, "kept as shown, for this person only")


def opened():
    for _ in range(40):
        if (T / "opened").exists() and (u := (T / "opened").read_text().strip()):
            (T / "opened").unlink(); return u
        time.sleep(0.05)
    return ""


d = json.loads(tool("send", "github", "It broke; $(touch x)").stdout)
ok(d == {"ok": True, "copied": True, "file": "", "opened": True}, f"github: {d}")
ok((T / "clip").read_text() == text and "what=It%20broke%3B%20%24%28touch%20x%29" in opened(), "exactly the shown report is copied, the words are in the form")
d = json.loads(tool("send", "discord", "It broke").stdout)
f = pathlib.Path(d["file"])
ok(f.parent.name == "Descărcări" and f.read_text() == "What happened:\nIt broke\n\n" + text and opened() == R.DISCORD, f"discord: {d}")
ok(stat.S_IMODE(f.stat().st_mode) == 0o600, "the file is this person's")
d = json.loads(tool("send", "file").stdout)
ok(d["file"] and d["file"] != str(f) and not d["opened"] and not (T / "opened").exists(), f"a second file, no browser: {d}")
(T / "noclip").touch()
ok(not json.loads(tool("send", "copy").stdout)["ok"], "a copy that failed is not called done")
d = json.loads(tool("send", "github").stdout)
ok(d["ok"] and not d["copied"] and pathlib.Path(d["file"]).exists() and opened(), "without a clipboard, a file")
(T / "bin/xdg-open").unlink()
ok(tool("send", "elsewhere").returncode == 2 and tool("nonsense").returncode == 2, "anything else is refused")
r = tool("save", "from", "a", "console")
ok(r.returncode == 0 and "Saved: " in r.stdout and "github.com/Aequalyn/aequalyn" in r.stdout, "from a text console")
ok(tool().stdout.splitlines()[2:] == text.splitlines()[2:], "shown as it is gathered")

print("test_report:", "FAILED" if fails else "ok", fails or "")
sys.exit(bool(fails))

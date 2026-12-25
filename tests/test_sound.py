#!/usr/bin/env python3
"""python3 tests/test_sound.py -- aequalyn-sound with stand-ins for systemd and PipeWire: odd
settings are put right, a change goes into the filter that runs, off leaves nothing running, and
the sums that keep loud music from distorting."""
import importlib.machinery, importlib.util, json, math, os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


box = pathlib.Path(tempfile.mkdtemp(prefix="aequalyn-sound-test-"))
for d in ("home", "bin", "run", "ladspa"):
    (box / d).mkdir()
STANDINS = {
    # a unit that is on is a file named after it
    "systemctl": '''echo "systemctl ${*:2}" >> "$BOX/log"; u="$BOX/unit-${!#}"
case "$2" in
    is-active) [ -e "$u" ];;
    enable|restart) [ ! -e "$BOX/broken" ] || { echo "it is masked" >&2; exit 1; }; touch "$u";;
    disable) rm -f "$u";;
esac''',
    "pw-cli": 'echo "pw-cli $*" >> "$BOX/log"; [ ! -e "$BOX/deaf" ]',
    "pw-dump": 'cat "$BOX/dump"',
    "pipewire": 'echo "pipewire $*" >> "$BOX/log"',
    "pw-record": 'head -c 20000 /dev/zero > "${!#}"; echo "record" >> "$BOX/log"',
    "pw-play": 'echo "play" >> "$BOX/log"',
}
for name, body in STANDINS.items():
    (box / "bin" / name).write_text("#!/bin/bash\n" + body + "\n")
    (box / "bin" / name).chmod(0o755)
(box / "dump").write_text("[]")
env = {k: v for k, v in os.environ.items() if not k.startswith("XDG_")}
env.update(HOME=str(box / "home"), XDG_RUNTIME_DIR=str(box / "run"), BOX=str(box), PATH=f"{box}/bin:{ROOT}/bin:{env['PATH']}", LADSPA_PATH=str(box / "ladspa"))
SETTINGS = box / "home/.local/state/aequalyn/sound/settings.json"


def run(*args):
    global log
    (box / "log").write_text("")
    r = subprocess.run([str(ROOT / "bin/aequalyn-sound"), *args], env=env, capture_output=True, text=True, timeout=30)
    log = (box / "log").read_text()
    try:
        return json.loads(r.stdout.strip().split("\n")[-1])
    except ValueError:
        return {"code": r.returncode, "out": r.stdout, "err": r.stderr}


def put(**d):
    return run("set", json.dumps(d))


# at first: nothing on, nothing touched
d = run("status")
ok(d["ok"] and not d["equalizer"]["on"] and not d["microphone"]["on"] and not d["cleaner"], "off at first")
ok(not SETTINGS.exists() and log == "", "looking changes nothing")

# on, changed, off
d = put(equalizer={"on": True})
unit = box / "home/.config/systemd/user/aequalyn-sound@.service"
ok(d["ok"] and "enable --now aequalyn-sound@equalizer.service" in log and "daemon-reload" in log, "on: its service starts")
ok(f'ExecStart="{ROOT}/bin/aequalyn-sound" run %i' in unit.read_text(), "which runs this command")
d = put(equalizer={"preset": "own", "bands": [6, 0, 0, 0, 0, 0, 0, 0, 0, 0]})
ok('"b0:Gain" 6.0' in log and '"room:Mult" 0.50' in log and "restart" not in log and "enable" not in log, "a change goes into the one that runs")
ok(d["equalizer"]["on"] and json.loads(SETTINGS.read_text())["equalizer"]["bands"][0] == 6, "and is kept")
put(equalizer={"preset": "own"})
ok("pw-cli" not in log and "enable" not in log, "the same again does nothing")
(box / "deaf").touch()
put(equalizer={"bands": [3] + [0] * 9})
ok("restart aequalyn-sound@equalizer.service" in log, "one that does not listen is started again")
(box / "deaf").unlink()
put(equalizer={"on": False})
ok("disable --now aequalyn-sound@equalizer.service" in log and not list(box.glob("unit-*")), "off: stopped, also at the next login")
d = put(equalizer={"on": True})
ok(d["equalizer"]["bands"][0] == 3, "on again as it was left")
d = run("toggle", "equalizer")
ok(not d["equalizer"]["on"], "toggled")

# odd settings
for odd in ([1, 2], "x", [0] * 9 + [None], [True] * 10, [float("nan")] * 10):
    ok(put(equalizer={"bands": odd})["equalizer"]["bands"][0] == 3, f"not bands: {odd!r}")
ok(put(equalizer={"bands": [99] + [-99] * 9})["equalizer"]["bands"] == [12.0] + [-12.0] * 9, "never past 12 dB")
ok(put(equalizer={"preset": 'a" b'}, microphone={"strength": "huge"}, more=1)["microphone"]["strength"] == "normal", "unknown choices are left out")
ok(put(equalizer="x", microphone=3)["ok"] and run("set", "{")["ok"] is False and run("set", "[]")["ok"], "nor anything else")
SETTINGS.write_text("{ broken")
ok(run("status")["equalizer"]["on"] is False, "a broken file is the settings at first")

# the microphone: needs its package
d = put(microphone={"on": True})
ok(not d["ok"] and "noise-suppression-for-voice" in d["error"] and "enable" not in log, "not without its package")
(box / "ladspa/librnnoise_ladspa.so").touch()
d = put(microphone={"on": True, "strength": "strong"})
ok(d["ok"] and d["cleaner"] and "enable --now aequalyn-sound@microphone.service" in log, "with it, on")
put(microphone={"strength": "light"})
ok('"noise:VAD Threshold (%)" 0.0' in log, "its strength changes while it runs")
(box / "ladspa/librnnoise_ladspa.so").unlink()
ok(run("run", "microphone").get("code") == 0 and "pipewire" not in log, "package removed later: the service ends quietly")
put(microphone={"on": False})
(box / "broken").touch()
d = put(equalizer={"on": True})
ok(not d["ok"] and "masked" in d["error"] and not run("status")["equalizer"]["on"], "a service that does not start: said, and off again")
(box / "broken").unlink()

# trying the microphone keeps nothing
ok(run("listen")["ok"] and log.split() == ["record", "play"] and not list((box / "run").glob("*.wav")), "recorded, played, thrown away")

# what the service starts, with the channels of the speakers in use
speakers = lambda pos: [{"metadata": [{"key": "default.audio.sink", "value": {"name": "s"}}]},
                        {"info": {"props": {"node.name": "s", "media.class": "Audio/Sink", "audio.position": pos}}}]
conf = box / "run/aequalyn-sound/equalizer.conf"
for pos, want in (("FL,FR,FC,LFE,SL,SR", "FL FR FC LFE SL SR"), (["FL", "FR"], "FL FR"), ("[ MONO ]", "FL FR"), ("FL }", "FL FR")):
    (box / "dump").write_text(json.dumps(speakers(pos)))
    run("run", "equalizer")
    ok(f"pipewire -c {conf}" in log and f"audio.position = [ {want} ]" in conf.read_text(), f"channels {pos}")
text = conf.read_text()
ok(text.count("{") == text.count("}") and text.count("bq_peaking") == 10 and "filter.smart = true" in text, "ten bands, placed by WirePlumber")

# the sums
loader = importlib.machinery.SourceFileLoader("aequalyn_sound", str(ROOT / "bin/aequalyn-sound"))
s = importlib.util.module_from_spec(importlib.util.spec_from_loader("aequalyn_sound", loader))
sys.dont_write_bytecode = True
loader.exec_module(s)
ok(abs(s.response([0, 0, 0, 0, 0, 6, 0, 0, 0, 0], 1000) - 6) < 0.01, "a band alone does what it says")
ok(s.room([0] * 10) == 1 and s.room([-6] * 10) == 1, "nothing raised, nothing turned down")
for g in ([12] * 10, [6, 5, 4, 2, 0, 0, 0, 0, 0, 0], [0, 12, 12, 0, -12, 0, 0, 7, 0, 0]):
    loudest = max(s.response(g, 20 * 1000 ** (i / 999)) for i in range(1000)) + 20 * math.log10(s.room(g))
    ok(-0.05 < loudest < 0.05, f"the loudest is as loud as before: {g}")

print("sound: %d failed" % fails if fails else "sound: ok")
sys.exit(1 if fails else 0)

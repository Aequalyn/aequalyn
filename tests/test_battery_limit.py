#!/usr/bin/env python3
"""python3 tests/test_battery_limit.py -- aequalyn-battery-limit against a stubbed UPower.

The real limit is the kernel's or the firmware's; here busctl is a small script
and sysfs is a file in a temp dir, so every state (on, off, once, refused, a
firmware-only limit) can be visited without touching the machine.
"""
import os, pathlib, subprocess, sys, tempfile, textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "bin/aequalyn-battery-limit"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


BUSCTL = textwrap.dedent("""\
    #!/usr/bin/env bash
    # a stand-in for busctl: one UPower battery, its properties from files
    threshold_file="$FAKE_SYSFS/charge_control_end_threshold"
    enabled() {
        if [[ -r $threshold_file ]]; then
            (( $(cat "$threshold_file") < 100 )) && echo true || echo false
        else
            cat "$FAKE_ENABLED" 2>/dev/null || echo false
        fi
    }
    case "$1" in
        --no-pager) echo "/org/freedesktop/UPower/devices/battery_BAT0" ;;
        get-property)
            case "${@: -1}" in
                PowerSupply) echo "b true" ;;
                ChargeThresholdSupported) echo "b ${FAKE_SUPPORTED:-true}" ;;
                NativePath) echo 's "BAT0"' ;;
                ChargeThresholdEnabled) echo "b $(enabled)" ;;
                ChargeEndThreshold) echo "u $(cat "$threshold_file" 2>/dev/null || echo 0)" ;;
                ChargeStartThreshold) echo "u 75" ;;
                ChargeThresholdSettingsSupported) echo "u ${FAKE_SETTINGS_MASK:-0}" ;;
                *) exit 1 ;;
            esac ;;
        call)
            want="${@: -1}"
            [[ ${FAKE_REFUSE:-0} == 1 ]] && exit 0
            if [[ $want == true ]]; then
                printf 80 > "$threshold_file"
                printf true > "$FAKE_ENABLED"
            else
                printf 100 > "$threshold_file"
                printf false > "$FAKE_ENABLED"
            fi ;;
        *) exit 1 ;;
    esac
""")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        stub = tmp / "stub"
        stub.mkdir()
        busctl = stub / "busctl"
        busctl.write_text(BUSCTL)
        busctl.chmod(0o755)
        sysfs = tmp / "power_supply/BAT0"
        sysfs.mkdir(parents=True)
        (sysfs / "charge_control_end_threshold").write_text("100\n")
        enabled = tmp / "enabled"
        state = tmp / "state"

        def run(*args, **env):
            e = dict(os.environ,
                     AEQUALYN_BATTERY_STATE_DIR=str(state),
                     AEQUALYN_POWER_SUPPLY_PATH=str(tmp / "power_supply"),
                     FAKE_SYSFS=str(sysfs), FAKE_ENABLED=str(enabled),
                     PATH=f"{stub}:{os.environ['PATH']}")
            e.update({k: str(v) for k, v in env.items()})
            return subprocess.run([str(SCRIPT), *args], capture_output=True, text=True, env=e)

        def threshold():
            return int((sysfs / "charge_control_end_threshold").read_text().strip())

        ok(run("status").stdout.strip() == "off", "a fresh battery with no limit reads off")

        r = run("on")
        ok(r.returncode == 0 and threshold() == 80, "on writes the hardware threshold")
        ok(run("status").stdout.strip() == "on", "and the state reads on")

        r = run("once")
        ok(r.returncode == 0 and threshold() == 100, "once lets the battery charge fully")
        ok((state / "top-up-once").is_file(), "once leaves the marker the shell watches")
        ok(run("status").stdout.strip() == "once", "and the state reads once")

        # from once, toggle gives up the top-up and turns the limit off
        run("toggle")
        ok(threshold() == 100 and not (state / "top-up-once").exists(), "toggle from once turns the limit off")
        run("toggle")
        ok(threshold() == 80 and run("status").stdout.strip() == "on", "toggle from off turns it on")

        run("off")
        ok(threshold() == 100 and run("status").stdout.strip() == "off", "off releases the limit")

        # a driver that takes the call but keeps charging to 100% is not "on"
        r = run("on", FAKE_REFUSE=1)
        ok(r.returncode != 0, "on fails when the kernel did not take the threshold")
        ok("did not take effect" in r.stderr, "and says why")
        ok(run("status").stdout.strip() == "off", "the state stays off")

        # firmware-only: no sysfs file, UPower's flag is all there is
        (sysfs / "charge_control_end_threshold").unlink()
        enabled.write_text("false")
        run("on", FAKE_REFUSE=1)
        ok(run("status").stdout.strip() == "off", "a firmware limit follows UPower's flag (off)")
        run("on")
        ok(run("status").stdout.strip() == "on", "a firmware limit follows UPower's flag (on)")

        # the fields the bar's battery panel reads
        out = run("status", "--shell", FAKE_SETTINGS_MASK=4).stdout
        fields = dict(line.split("\t", 1) for line in out.splitlines() if "\t" in line)
        ok(fields.get("state") == "on" and fields.get("supported") == "1", "status --shell names the state")
        ok(fields.get("mode") == "firmware", "a firmware-only limit says so")
        ok(fields.get("start") == "75", "the start threshold is passed on")

        (sysfs / "charge_control_end_threshold").write_text("80\n")
        out = run("status", "--shell").stdout
        fields = dict(line.split("\t", 1) for line in out.splitlines() if "\t" in line)
        ok(fields.get("mode") == "threshold", "a sysfs threshold is the threshold mode")
        ok(fields.get("end") == "80", "the end threshold is passed on")

        # nothing to limit on this machine
        r = run("status", FAKE_SUPPORTED="false")
        ok(r.stdout.strip() == "unsupported", "a machine without support says so")
        r = run("on", FAKE_SUPPORTED="false")
        ok(r.returncode != 0 and "not supported" in r.stderr, "on refuses without support")

    print("battery limit:", "ok" if not fails else f"{fails} failed")
    return 1 if fails else 0


sys.exit(main())

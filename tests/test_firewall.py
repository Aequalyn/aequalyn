#!/usr/bin/env python3
"""python3 tests/test_firewall.py -- aequalyn-firewall's ruleset and its checks, without touching the system."""
import json, os, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FW = ROOT / "bin/aequalyn-firewall"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def fw(*args, env=None):
    return subprocess.run([sys.executable, str(FW), *args], capture_output=True, text=True, timeout=60,
                          env=dict(os.environ, **(env or {})))


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def render(state):
        f = tmp / "state.json"
        f.write_text(json.dumps(state))
        return fw("render", str(f))

    r = render({"on": True, "allow": ["mdns", "steam"], "ports": [["tcp", "8080"], ["udp", "6000-6010"]]})
    text = r.stdout
    ok(r.returncode == 0 and "policy drop" in text, "a ruleset that drops what comes in: " + r.stderr)
    ok("ct state { established, related } accept" in text and "iif lo accept" in text, "replies and loopback pass")
    ok("hook forward" not in text, "forwarding is left alone (Docker, VMs, Waydroid)")
    ok('"waydroid*"' in text and '"docker*"' in text, "VM and container bridges pass")
    ok("ip saddr @lan4 udp dport 5353 accept" in text and "ip6 saddr @lan6 tcp dport 27036-27037 accept" in text,
       "allowed apps, from the local network only")
    ok("tcp dport 8080" in text and "udp dport 6000-6010" in text, "your own ports")
    ok("53317" not in text, "an app not allowed stays closed")
    ok(all(" dport " not in l or "saddr @lan" in l or "saddr fe80::/10" in l for l in text.splitlines()), "every opening is local-network only")
    if shutil.which("unshare") and shutil.which("nft"):
        f = tmp / "rules.nft"
        f.write_text(text)
        c = subprocess.run(["unshare", "-rn", "nft", "-c", "-f", str(f)], capture_output=True, text=True, timeout=30)
        ok(c.returncode == 0 or "Operation not permitted" in c.stderr, "nft accepts the ruleset: " + c.stderr[-300:])

    for bad, why in (({"allow": ["ssh"]}, "unknown service"), ({"ports": [["tcp", "70000"]]}, "not a port"),
                     ({"ports": [["sctp", "80"]]}, "tcp|udp"), ({"ports": [["tcp", "9-3"]]}, "not a port"),
                     ({"ports": [["tcp", "80; drop"]]}, "not a port"), ({"ports": [["tcp", "1"]] * 17}, "16")):
        r = render(bad)
        ok(r.returncode != 0 and why in r.stdout, f"{bad}: refused ({why}): {r.stdout}")

    # the root half: never as a user, and never over an nftables someone set up themselves
    r = fw("gate-apply")
    ok(r.returncode != 0 and "root" in r.stdout, "gate-apply refuses to run as a user")
    home = tmp / "home"
    (home / ".config/aequalyn").mkdir(parents=True)
    (home / ".config/aequalyn/settings.json").write_text(json.dumps(
        {"firewall": {"on": True, "allow": {"steam": False}, "ports": [["tcp", "8080"]]}}))
    r = fw("status", env={"HOME": str(home), "AEQUALYN_FIREWALL_CONF": str(tmp / "nftables.conf")})
    try:
        st = json.loads(r.stdout)
    except ValueError:
        st = {}
    ok(st.get("chosen") is True and st.get("on") is False, f"chosen on, not on yet: {st}")
    by = {s["key"]: s for s in st.get("services", [])}
    ok(by.get("mdns", {}).get("allowed") is True, "mDNS on by default")
    ok(by.get("steam", {}).get("allowed") is False, "an app turned off stays off")
    ok(st.get("ports") == [["tcp", "8080"]], f"your ports: {st.get('ports')}")

print(f"firewall: {fails} failures")
sys.exit(1 if fails else 0)

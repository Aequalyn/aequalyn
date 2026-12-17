#!/usr/bin/env python3
"""python3 tests/test_boot.py -- aequalyn-boot's decisions, on a made-up root; nothing here is changed."""
import importlib.util, os, pathlib, subprocess, sys, tempfile
from importlib.machinery import SourceFileLoader

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent.parent
loader = SourceFileLoader("boot", str(ROOT / "bin/aequalyn-boot"))
boot = importlib.util.module_from_spec(importlib.util.spec_from_loader("boot", loader))
loader.exec_module(boot)
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


NV = "MODULES=(nvidia nvidia_modeset nvidia_uvm nvidia_drm btrfs)\nHOOKS=(base udev autodetect microcode modconf kms keyboard keymap block plymouth encrypt filesystems fsck)\n"
PLAIN = "MODULES=(btrfs)\nHOOKS=(base udev autodetect microcode modconf kms keyboard keymap block plymouth filesystems fsck)\n"
t, why = boot.lean_image(NV, {"amdgpu"})
ok("MODULES=(amdgpu btrfs)" in t and " kms " not in t and " encrypt filesystems " in t and len(why) == 2, "screen on AMD: no NVIDIA in the image, the rest stays")
t, why = boot.lean_image(NV, {"nvidia"})
ok("MODULES=(nvidia nvidia_modeset nvidia_uvm nvidia_drm btrfs)" in t and " kms " not in t, "screen on NVIDIA: its driver stays, nouveau goes")
ok("nvidia_drm" in boot.lean_image(NV, {"nouveau"})[0], "the live system's nouveau is an NVIDIA screen")
ok("nvidia_drm" in boot.lean_image(NV, {"amdgpu", "nvidia"})[0], "screens on both: NVIDIA stays")
for on in (set(), {"?"}, {"virtio_gpu"}):
    ok(boot.lean_image(NV, on) == (NV, []), f"not sure, not touched: {on}")
ok(boot.lean_image(PLAIN, {"amdgpu"}) == (PLAIN, []), "no NVIDIA: as it is")
ok(boot.lean_image(t, {"nvidia"})[1] == [], "a second time changes nothing")

late = boot.late_gpu(PLAIN, {"amdgpu"})
ok("MODULES=(btrfs)" in late[0] and " kms " not in late[0] and late[1], "the chip's driver after the image")
ok(boot.late_gpu(boot.lean_image(NV, {"amdgpu"})[0], {"amdgpu"})[1] == [], "never on an encrypted disk")
for on in ({"nvidia"}, {"amdgpu", "nvidia"}, set(), {"virtio_gpu"}):
    ok(boot.late_gpu(PLAIN, on) == (PLAIN, []), f"only for a chip alone: {on}")
ok(boot.early_splash("[Daemon]\nTheme=a\n") == "[Daemon]\nUseSimpledrm=1\nTheme=a\n" and boot.early_splash("") == "[Daemon]\nUseSimpledrm=1\n", "the splash without a driver")

base = {"nvme", "btrfs", "usbhid", "dm_crypt", "nvidia", "nouveau", "aesni_intel"}
ok(boot.image_lost(base, {"nvme", "btrfs", "usbhid", "dm_crypt"}, False) == [], "only graphics went")
ok(boot.image_lost(base, {"nvme", "btrfs", "usbhid", "dm_crypt"}, True) == ["aesni_intel"], "a cipher matters on an encrypted disk")
ok(boot.image_lost(base, {"btrfs", "aesni_intel", "dm_crypt"}, False) == ["nvme", "usbhid"], "a disk or keyboard driver always does")

ok(boot.quick_menu("timeout: 3\n/Linux\n  protocol: linux\n")[0].startswith("timeout: 1\n"), "one system: a short wait")
for text in ("timeout: 3\n/Windows\n  protocol: efi\n", "timeout: 10\n/Linux\n", "timeout: 0\n", "timeout: no\n", ""):
    ok(boot.quick_menu(text) == (text, []), "another system, or a wait of your own: " + text[:12].strip())

b = boot.parse_startup("Startup finished in 5.553s (firmware) + 5.093s (loader) + 1.100s (kernel) + 2.200s (initrd) + 1min 6.096s (userspace) = 1min 20.042s.")
ok(b == {"firmware": 5.553, "loader": 5.093, "kernel": 3.3, "userspace": 66.096, "total": 80.042}, "systemd's times: " + str(b))
shipped = "[Unit]\nAfter=remote-fs.target nss-user-lookup.target network.target home.mount\n"
ok("After=remote-fs.target nss-user-lookup.target home.mount\n" in boot.sessions_unit(shipped), "the login screen's order without the network")
ok(boot.sessions_unit("[Unit]\nAfter=home.mount\n") == "", "nothing to do once systemd drops it itself")

with tempfile.TemporaryDirectory() as tmp:
    r = pathlib.Path(tmp)
    def put(p, text):
        (r / p).parent.mkdir(parents=True, exist_ok=True)
        (r / p).write_text(text)
    put("etc/mkinitcpio.conf", NV); put("boot/limine.conf", "timeout: 3\n/Linux\n  protocol: linux\n")
    put("usr/lib/systemd/system/systemd-user-sessions.service", shipped)
    put("etc/sddm.conf.d/a.conf", "[Autologin]\nUser=me\n")
    put("sys/class/drm/card1-eDP-1/status", "connected\n"); put("sys/bus/amdgpu/x", "")
    (r / "sys/class/drm/card1/device").mkdir(parents=True)
    (r / "sys/class/drm/card1/device/driver").symlink_to(r / "sys/bus/amdgpu")
    env = dict(os.environ, AEQUALYN_BOOT_ROOT=tmp)
    def tool(*a): return subprocess.run([sys.executable, str(ROOT / "bin/aequalyn-boot"), *a], env=env, capture_output=True, text=True)
    tool("tune", "--dry-run")
    ok((r / "etc/mkinitcpio.conf").read_text() == NV, "a dry run changes nothing")
    ok(tool("tune", "--config-only").returncode == 0 and "(amdgpu btrfs)" in (r / "etc/mkinitcpio.conf").read_text(), "tune")
    ok((r / "etc/modules-load.d/aequalyn-nvidia.conf").exists(), "signed in by itself: both GPUs are there first")
    ok("Nothing to change" in tool("tune", "--dry-run").stdout, "tuned once is tuned")
    (r / "sys/class/drm/card1-eDP-1").exists() and tool("wait-screen", "amdgpu")
    put("etc/mkinitcpio.conf", PLAIN.replace(" kms", " kms")); put("etc/plymouth/plymouthd.conf", "[Daemon]\nTheme=a\n")
    ok(tool("tune", "--config-only", "--late-gpu").returncode == 0 and "wait-screen amdgpu" in (r / "etc/systemd/system/sddm.service.d/aequalyn-screen.conf").read_text()
       and "UseSimpledrm=1" in (r / "etc/plymouth/plymouthd.conf").read_text(), "the login screen waits for the driver")
    ok("Nothing to change" in tool("tune", "--dry-run", "--late-gpu").stdout, "late once is late")
    put("boot/limine.conf", "timeout: 1\n/Linux\n  protocol: linux\n/New\n")
    tool("undo")
    ok((r / "etc/mkinitcpio.conf").read_text() == NV and not (r / "etc/modules-load.d/aequalyn-nvidia.conf").exists()
       and (r / "boot/limine.conf").read_text() == "timeout: 3\n/Linux\n  protocol: linux\n/New\n", "undo puts it back and keeps newer menu entries")
print("boot:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

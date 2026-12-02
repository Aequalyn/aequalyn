#!/usr/bin/env python3
"""aequalyn-wallpaper keeps live wallpapers off the NVIDIA card on hybrid graphics (a CUDA
client there breaks suspend), and leaves every other machine's mpv options as they are."""
import pathlib, re, shutil, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "bin/aequalyn-wallpaper").read_text()
# the two helpers alone, as the script defines them
FUNCS = re.search(r"^nvidia_beside_another_gpu\(\) \{.*?(?=^show_video\(\))", SRC, re.S | re.M).group(0)

def drm(base, cards):
    for card, vendor in cards.items():
        (base / card / "device").mkdir(parents=True)
        if vendor: (base / card / "device/vendor").write_text(vendor + "\n")
    return base

def options(sysfs, opts):
    return subprocess.run(["bash", "-c", "set -uo pipefail\n" + FUNCS + '\nlive_options "$1"', "_", opts],
                          env={"PATH": "/usr/bin", "AEQUALYN_DRM_SYSFS": str(sysfs)},
                          capture_output=True, text=True, check=True).stdout

d = pathlib.Path(tempfile.mkdtemp())
try:
    hybrid = drm(d / "hybrid", {"card0": "0x10de", "card1": "0x8086", "card1-eDP-1": ""})
    shipped = "no-audio loop panscan=1.0 hwdec=auto"
    I = " gpu-hwdec-interop=vaapi"  # libmpv would preload the CUDA interop too
    assert options(hybrid, shipped) == "no-audio loop panscan=1.0 hwdec=vaapi,vaapi-copy" + I
    assert options(hybrid, "loop hwdec=auto-safe") == "loop hwdec=vaapi,vaapi-copy" + I
    assert options(hybrid, "hwdec=yes no-audio") == "hwdec=vaapi,vaapi-copy no-audio" + I
    assert options(hybrid, "loop hwdec=auto-copy") == "loop hwdec=vaapi-copy" + I
    assert options(hybrid, "loop hwdec=vaapi") == "loop hwdec=vaapi" + I
    # no hardware decoding, or none named: still no CUDA interop
    assert options(hybrid, "loop hwdec=no") == "loop hwdec=no" + I
    assert options(hybrid, "no-audio loop") == "no-audio loop" + I
    assert options(hybrid, "") == I.strip()
    # a decoder or an interop named by hand is the user's choice
    assert options(hybrid, "loop hwdec=nvdec") == "loop hwdec=nvdec"
    assert options(hybrid, "loop hwdec=nvdec-copy,vaapi") == "loop hwdec=nvdec-copy,vaapi"
    assert options(hybrid, "hwdec=auto gpu-hwdec-interop=all") == "hwdec=vaapi,vaapi-copy gpu-hwdec-interop=all"
    # AMD + NVIDIA is hybrid too
    assert options(drm(d / "amd", {"card0": "0x1002", "card1": "0x10de"}), shipped).endswith("hwdec=vaapi,vaapi-copy" + I)
    # NVIDIA alone (NVDEC is its only hardware decoder), no NVIDIA, no DRM: untouched
    assert options(drm(d / "nv", {"card0": "0x10de", "card0-DP-1": ""}), shipped) == shipped
    assert options(drm(d / "intel", {"card0": "0x8086"}), shipped) == shipped
    assert options(d / "missing", shipped) == shipped
    # mpvpaper gets the steered options
    assert re.search(r'opts=\$\(live_options "\$\(setting \.wallpaper\.liveOptions ', SRC)
finally:
    shutil.rmtree(d, ignore_errors=True)
print("test_wallpaper: ok")

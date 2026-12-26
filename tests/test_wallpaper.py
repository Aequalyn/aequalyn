#!/usr/bin/env python3
"""aequalyn-wallpaper keeps live wallpapers off the NVIDIA card on hybrid graphics (a CUDA
client there breaks suspend), and leaves every other machine's mpv options as they are. A
preview is made once, and again when its wallpaper has changed."""
import os, pathlib, re, shutil, subprocess, tempfile, time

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
    # a preview is kept while its wallpaper stays the same and made again when that changes
    funcs = re.search(r"^stale\(\) .*?(?=^thumb_worker\(\))", SRC, re.S | re.M).group(0)
    worker = re.search(r"^thumb_worker\(\) .*?^}\n", SRC, re.S | re.M).group(0)
    tools, cache = d / "tools", d / "cache"
    tools.mkdir(); (cache / "thumbs").mkdir(parents=True)
    for tool in ("magick", "ffmpeg"):  # copies the picture it is given and counts
        (tools / tool).write_text('#!/bin/bash\necho made >> "$MADE"\nfor a; do f=${a%"[0]"}; [[ $f == "$SRC_DIR"/* ]] && s=$f; o=$a; done\ncp "$s" "$o"\n')
        (tools / tool).chmod(0o755)
    (tools / "ionice").write_text('#!/bin/bash\nshift 2; exec "$@"\n'); (tools / "ionice").chmod(0o755)
    (tools / "nice").write_text('#!/bin/bash\nshift 2; exec "$@"\n'); (tools / "nice").chmod(0o755)
    walls, made = d / "walls", d / "made"
    walls.mkdir()
    def preview(call, f):
        made.write_text("")
        out = subprocess.run(["bash", "-c", "set -uo pipefail\n" + funcs + worker + call, "_", str(f)], check=False,
                             env={"PATH": f"{tools}:/usr/bin:/bin", "CACHE": str(cache), "MADE": str(made), "SRC_DIR": str(walls)},
                             capture_output=True, text=True).stdout
        return pathlib.Path(out).read_text(), made.read_text().count("made")
    for name, call in (("a.jpg", 'image_thumb "$1" 1'), ("b.mp4", 'video_frame "$1"'),
                       ("c.jpg", 'image_thumb "$1" >/dev/null; thumb_worker; while [[ -e $CACHE/thumbs/.queue || -e $CACHE/thumbs/.queue.work ]]; do sleep .05; done; image_thumb "$1"')):
        f = walls / name
        f.write_text("old"); os.utime(f, (time.time() - 60,) * 2)
        assert preview(call, f) == ("old", 1), name
        assert preview(call, f) == ("old", 0), name
        f.write_text("new"); os.utime(f, (time.time() + 1,) * 2); time.sleep(1.1)
        assert preview(call, f) == ("new", 1), name
        assert preview(call, f) == ("new", 0), name
finally:
    shutil.rmtree(d, ignore_errors=True)
print("test_wallpaper: ok")

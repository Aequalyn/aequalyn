#!/usr/bin/env python3
"""Make the Fastfetch logos and their catalogue: config/fastfetch/logos/.

    scripts/fastfetch-logos.py --src <folder of Aequalyn logo PNGs> --builtin <folder of
                               Fastfetch's own logo .txt files> [--out config/fastfetch/logos]

The Aequalyn logos are drawn from the transparent PNGs of the mark, the wordmark and the
lockup, in five text styles, in one colour that Fastfetch takes from the terminal (so they
follow the theme); the PNGs themselves are offered as pictures for kitty. Fastfetch's own
Arch Linux logos are listed by name and need no file: a plain copy of each (colour codes taken out)
is kept only for the Control Center's previews. catalog.json lists every logo, in order.
Run it again after changing a logo; its output is committed.
"""
import argparse
import json
import re
import shutil
from pathlib import Path

from PIL import Image, ImageFilter

# what each Aequalyn picture is, and the text logos drawn from it
SHAPES = {
    "mark":     {"file": "aequalyn-mark-mono-light.png", "name": "Mark", "cols": 32},
    "bold":     {"file": "aequalyn-mark-mono-light.png", "name": "Bold mark", "cols": 32, "grow": 0.035},
    "small":    {"file": "aequalyn-mark-mono-light.png", "name": "Small mark", "cols": 18},
    "wordmark": {"file": "aequalyn-wordmark-light.png", "name": "Wordmark", "cols": 46, "top": True},
    "lockup":   {"file": "aequalyn-lockup-light.png", "name": "Lockup", "cols": 52, "top": True},
}
STYLES = {  # style: (name, cell width in pixels, cell height in pixels)
    "braille":  ("Braille", 2, 4),
    "blocks":   ("Blocks", 2, 2),
    "half":     ("Half blocks", 1, 2),
    "shade":    ("Shade", 1, 1),
    "ascii":    ("Classic", 1, 1),
}
DRAWN = [(s, st) for s in ("mark", "bold", "wordmark", "lockup") for st in STYLES] + [("small", "braille"), ("small", "half")]
PICTURES = [  # (id, file, name, columns wanted, logo above the details); the rows follow the picture
    ("picture-mark", "aequalyn-mark-light.png", "Mark", 22, False),
    ("picture-mark-tile", "aequalyn-mark-dark.png", "Mark on a tile", 22, False),
    ("picture-mark-mono", "aequalyn-mark-mono-light.png", "Mark, one colour", 22, False),
    ("picture-mark-bold", "aequalyn-mark-small-bold.png", "Bold mark on a tile", 18, False),
    ("picture-wordmark", "aequalyn-wordmark-light.png", "Wordmark", 48, True),
    ("picture-wordmark-dark", "aequalyn-wordmark-dark.png", "Wordmark, dark", 48, True),
    ("picture-lockup", "aequalyn-lockup-light.png", "Lockup", 52, True),
    ("picture-lockup-dark", "aequalyn-lockup-dark.png", "Lockup, dark", 52, True),
    ("picture-horizon", "aequalyn-horizon.png", "Horizon", 40, True),
]
CELL_PX = 10  # about how wide a terminal cell is in pixels: a picture is never drawn larger than it is


def picture_box(path, cols):
    """columns and rows that hold the picture at its own proportions (a cell is twice as tall as
    wide), never wider than its own pixels allow, so it is neither stretched nor blown up"""
    w, h = Image.open(path).size
    cols = max(4, min(cols, w // CELL_PX))
    rows = max(1, round(cols * h / w / 2))
    # rows are whole lines: take the columns back from them, so the box has the picture's shape
    return max(4, min(round(rows * 2 * w / h), w // CELL_PX)), rows
# Fastfetch's own logos offered in the gallery: Arch Linux's only, which Aequalyn is built on
BUILTIN = [
    ("arch", "Arch Linux"), ("arch2", "Arch Linux, outline"), ("arch3", "Arch Linux, solid"),
    ("arch_small", "Arch Linux, small"), ("arch_old", "Arch Linux, classic"),
]
RAMP_ASCII = " .:-=+*#%@"
RAMP_SHADE = " ░▒▓█"
QUAD = {  # top-left, top-right, bottom-left, bottom-right
    (0, 0, 0, 0): " ", (1, 0, 0, 0): "▘", (0, 1, 0, 0): "▝", (1, 1, 0, 0): "▀",
    (0, 0, 1, 0): "▖", (1, 0, 1, 0): "▌", (0, 1, 1, 0): "▞", (1, 1, 1, 0): "▛",
    (0, 0, 0, 1): "▗", (1, 0, 0, 1): "▚", (0, 1, 0, 1): "▐", (1, 1, 0, 1): "▜",
    (0, 0, 1, 1): "▄", (1, 0, 1, 1): "▙", (0, 1, 1, 1): "▟", (1, 1, 1, 1): "█",
}


def mask_of(path, grow=0.0):
    """the logo's shape: its alpha, cropped to what is drawn"""
    a = Image.open(path).convert("RGBA").getchannel("A")
    if grow:
        size = max(3, int(a.width * grow) | 1)
        a = a.filter(ImageFilter.MaxFilter(size))
    return a.crop(a.getbbox())


def draw(mask, cols, style):
    """text art of a shape, `cols` characters wide; a terminal cell is about twice as tall as wide"""
    _, cw, ch = STYLES[style]
    w = cols * cw
    rows = max(1, round(cols * mask.height / mask.width / 2))
    h = rows * ch
    px = mask.resize((w, h), Image.LANCZOS).load()
    on = lambda x, y: px[x, y] >= 128
    lines = []
    for r in range(rows):
        line = ""
        for c in range(cols):
            if style == "braille":
                dots = [(0, 0, 0x01), (0, 1, 0x02), (0, 2, 0x04), (1, 0, 0x08), (1, 1, 0x10), (1, 2, 0x20), (0, 3, 0x40), (1, 3, 0x80)]
                bits = sum(b for dx, dy, b in dots if on(c * 2 + dx, r * 4 + dy))
                line += chr(0x2800 + bits) if bits else " "
            elif style == "blocks":
                line += QUAD[(on(c * 2, r * 2), on(c * 2 + 1, r * 2), on(c * 2, r * 2 + 1), on(c * 2 + 1, r * 2 + 1))]
            elif style == "half":
                t, b = on(c, r * 2), on(c, r * 2 + 1)
                line += "█" if t and b else "▀" if t else "▄" if b else " "
            else:
                ramp = RAMP_SHADE if style == "shade" else RAMP_ASCII
                line += ramp[min(len(ramp) - 1, px[c, r] * len(ramp) // 256)]
        lines.append(line.rstrip())
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines) + "\n"


def plain_builtin(text):
    """Fastfetch's own logo without its colour codes ($1 .. $9), for a preview"""
    return re.sub(r"\$\d", "", text).replace("$$", "$")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", required=True)
    ap.add_argument("--builtin", required=True)
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "config/fastfetch/logos"))
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    (out / "builtin").mkdir(parents=True)
    cat = [{"id": "ae", "name": "ae", "group": "aequalyn", "style": "Original", "kind": "text",
            "file": "../aequalyn.txt", "about": "The mark as Aequalyn has always shown it."}]
    for shape, style in DRAWN:
        s = SHAPES[shape]
        lid = f"{shape}-{style}"
        art = draw(mask_of(src / s["file"], s.get("grow", 0)), s["cols"], style)
        (out / f"{lid}.txt").write_text(art)
        cat.append({"id": lid, "name": s["name"], "group": "aequalyn", "style": STYLES[style][0], "kind": "text",
                    "file": f"{lid}.txt", "top": bool(s.get("top"))})
    for lid, f, name, want, top in PICTURES:
        shutil.copy(src / f, out / f"{lid}.png")
        cols, rows = picture_box(src / f, want)
        cat.append({"id": lid, "name": name, "group": "picture", "style": "Picture", "kind": "picture",
                    "file": f"{lid}.png", "cols": cols, "rows": rows, "top": top})
    for name, shown in BUILTIN:
        txt = Path(a.builtin) / f"{name}.txt"
        (out / "builtin" / f"{name}.txt").write_text(plain_builtin(txt.read_text()))
        cat.append({"id": f"builtin-{name}", "name": shown, "group": "builtin", "style": "Fastfetch", "kind": "builtin",
                    "source": name, "file": f"builtin/{name}.txt"})
    (out / "catalog.json").write_text(json.dumps({"logos": cat}, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(cat)} logos: {sum(c['group'] == 'aequalyn' for c in cat)} Aequalyn text, "
          f"{sum(c['group'] == 'picture' for c in cat)} pictures, {sum(c['group'] == 'builtin' for c in cat)} Fastfetch")


if __name__ == "__main__":
    main()

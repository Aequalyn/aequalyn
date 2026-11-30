#!/usr/bin/env python3
"""Make the Fastfetch logos and their catalogue: config/fastfetch/logos/.

    scripts/fastfetch-logos.py --src <folder of Aequalyn logo PNGs> --builtin <folder of
                               Fastfetch's own logo .txt files> [--out config/fastfetch/logos]

The Aequalyn text logos are drawn from the mark's own geometry and the wordmark's picture
(the lockup puts the two side by side), as dots, pixels or solid blocks, in one colour that Fastfetch takes from the terminal (so they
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

from PIL import Image, ImageDraw

# what each Aequalyn picture is, and the text logos drawn from it
# what each text logo is drawn from: the mark from its own geometry (assets/.../ae-mark.svg),
# the wordmark from its picture, the lockup from both; and how wide it is drawn
SHAPES = {
    "mark":          {"from": "mark", "name": "Mark", "cols": 28},
    "small":         {"from": "mark", "name": "Small mark", "cols": 16},
    "large":         {"from": "mark", "name": "Large mark", "cols": 40},
    "wordmark":      {"from": "wordmark", "name": "Wordmark", "cols": 46, "top": True},
    "wordmark-large": {"from": "wordmark", "name": "Large wordmark", "cols": 64, "top": True},
    "lockup":        {"from": "lockup", "name": "Mark and wordmark", "cols": 84, "top": True},
}
STYLES = {  # style: (name shown, cell width in pixels, cell height in pixels)
    "braille":  ("Dots", 2, 4),
    "blocks":   ("Pixels", 2, 2),
    "half":     ("Solid", 1, 2),
}
DRAWN = [(s, st) for s in ("mark", "wordmark", "lockup") for st in STYLES] + \
        [("small", "half"), ("small", "braille"), ("large", "half"), ("large", "blocks"),
         ("wordmark-large", "half"), ("wordmark-large", "blocks")]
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
QUAD = {  # top-left, top-right, bottom-left, bottom-right
    (0, 0, 0, 0): " ", (1, 0, 0, 0): "▘", (0, 1, 0, 0): "▝", (1, 1, 0, 0): "▀",
    (0, 0, 1, 0): "▖", (1, 0, 1, 0): "▌", (0, 1, 1, 0): "▞", (1, 1, 1, 0): "▛",
    (0, 0, 0, 1): "▗", (1, 0, 0, 1): "▚", (0, 1, 0, 1): "▐", (1, 1, 0, 1): "▜",
    (0, 0, 1, 1): "▄", (1, 0, 1, 1): "▙", (0, 1, 1, 1): "▟", (1, 1, 1, 1): "█",
}


def mark_mask(scale=8):
    """the Aequalyn mark from its own geometry (ae-mark.svg: viewBox 100 130 320 200, the shapes
    moved down 20.5, strokes 29.7 wide): the a's ring and stem, the e's arc, its round end and bar"""
    w = 29.7 * scale
    X = lambda v: (v - 100) * scale
    Y = lambda v: (v + 20.5 - 130) * scale
    im = Image.new("L", (int(320 * scale), int(200 * scale)), 0)
    d = ImageDraw.Draw(im)
    r = 64 * scale
    for cx in (188.8, 316.8):  # a ring around each centre; the e keeps 40 to 360 degrees of its own
        box = [X(cx) - r - w / 2, Y(204.8) - r - w / 2, X(cx) + r + w / 2, Y(204.8) + r + w / 2]
        if cx == 188.8:
            d.ellipse(box, outline=255, width=int(w))
        else:
            d.arc(box, 40, 360, fill=255, width=int(w))
    ex, ey = X(365.8), Y(245.9)  # the e's round end
    d.ellipse([ex - w / 2, ey - w / 2, ex + w / 2, ey + w / 2], fill=255)
    d.rectangle([X(252.8) - w / 2, Y(204.8), X(252.8) + w / 2, Y(283.6)], fill=255)  # the a's stem
    d.rectangle([X(252.8), Y(204.8) - w / 2, X(380.8), Y(204.8) + w / 2], fill=255)  # the e's bar
    return im.crop(im.getbbox())


def picture_mask(path):
    """a logo picture's shape: its alpha, cropped to what is drawn"""
    a = Image.open(path).convert("RGBA").getchannel("A")
    return a.crop(a.getbbox())


def lockup_mask(src):
    """the mark beside the wordmark: a little shorter than the word, centred on it, a third apart"""
    word = picture_mask(src / "aequalyn-wordmark-light.png")
    mark = mark_mask()
    h = round(word.height * 0.85)
    mark = mark.resize((round(mark.width * h / mark.height), h), Image.LANCZOS)
    gap = word.height // 3
    im = Image.new("L", (mark.width + gap + word.width, word.height), 0)
    im.paste(mark, (0, (word.height - h) // 2))
    im.paste(word, (mark.width + gap, 0))
    return im


def shape_mask(kind, src):
    if kind == "mark":
        return mark_mask()
    if kind == "wordmark":
        return picture_mask(src / "aequalyn-wordmark-light.png")
    return lockup_mask(src)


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
        art = draw(shape_mask(s["from"], src), s["cols"], style)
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

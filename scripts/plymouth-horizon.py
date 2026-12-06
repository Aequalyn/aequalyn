#!/usr/bin/env python3
"""python3 scripts/plymouth-horizon.py -- the pictures of the Horizon boot splash (plymouth/aequalyn).

Plymouth draws nothing itself: it shows PNG pictures and moves, fades and scales them. So
everything the splash shows is made here, at 1080p (the script scales it to the screen):

  wordmark.png              the aequalyn name
  waves-{0,1,2}.png         the horizon, three layers of four lines; each repeats every 960 px,
                            so the script drifts a layer by moving it and wrapping it
  waves-lit-{0,1,2}.png     the same lines brighter: the boot's progress lights them up from the left
  cover.png                 the background's colour with a soft left edge: it slides right over
                            the bright lines as the boot goes on
  field.png, field-wrong.png  the disk password's field, and the field after a wrong one
  label.png, label-wrong.png  "Disk password", "Wrong password, try again" (in the Aequalyn font,
                            so the early boot system needs no fonts of its own)
  lock.png, dot.png         the lock in the field, one dot per typed character

Needs Pillow. Run it again after changing a colour or a shape here.
"""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "plymouth/aequalyn"
FONT = ROOT / "assets/sddm/aequalyn/Aequalyn-Regular.ttf"
WORD = ROOT / "assets/brand/aequalyn-white.png"
BG = (11, 15, 16)               # #0b0f10, as in the script's background
ACCENT = (79, 193, 176)         # #4fc1b0
TEXT = (221, 229, 227)          # #dde5e3
MUTED = (116, 134, 138)         # #74868a
RED = (224, 108, 108)           # #e06c6c
SS = 4                          # drawn 4x larger, then reduced: smooth edges

PERIOD = 960                    # every wave repeats every PERIOD px: a layer wraps by that much
STRIP_W, STRIP_H = 3 * PERIOD, 330


def save(img, name):
    img.save(OUT / name, optimize=True)


def waves(layer, alpha_of):
    """four lines of one layer; their phase, size and harmonic set apart by line and layer"""
    img = Image.new("RGBA", (STRIP_W * SS, STRIP_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for j in range(4):
        k = layer * 4 + j
        base = 97 + 10 * k
        amp = 2 * (22 + 10 * math.sin(k * 1.7))
        ph, ph2 = k * 1.3, k * 0.7
        pts = []
        for x in range(0, STRIP_W + 1, 4):
            t = 2 * math.pi * x / PERIOD
            y = base + amp * math.sin(t + ph) + 0.25 * amp * math.sin(2 * t + ph2)
            pts.append((x * SS, y * SS))
        d.line(pts, fill=ACCENT + (alpha_of(k),), width=int(2.4 * SS), joint="curve")
    return img.resize((STRIP_W, STRIP_H), Image.LANCZOS)


def field(border):
    w, h = 560, 84
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((SS, SS, w * SS - SS, h * SS - SS), radius=h * SS // 2,
                        fill=(20, 26, 27, 235), outline=border + (255,), width=3 * SS)
    return img.resize((w, h), Image.LANCZOS)


def label(text, color):
    f = ImageFont.truetype(str(FONT), 26 * SS)
    box = f.getbbox(text)
    img = Image.new("RGBA", (box[2] - box[0] + 8 * SS, box[3] - box[1] + 12 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((4 * SS - box[0], 6 * SS - box[1]), text, font=f, fill=color + (255,))
    return img.resize((img.width // SS, img.height // SS), Image.LANCZOS)


def lock():
    w, h = 28, 34
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.arc((5 * SS, 1 * SS, 23 * SS, 22 * SS), 180, 360, fill=MUTED + (255,), width=3 * SS)
    d.line((6.5 * SS, 11 * SS, 6.5 * SS, 15 * SS), fill=MUTED + (255,), width=3 * SS)
    d.line((21.5 * SS, 11 * SS, 21.5 * SS, 15 * SS), fill=MUTED + (255,), width=3 * SS)
    d.rounded_rectangle((2 * SS, 14 * SS, 26 * SS, 33 * SS), radius=4 * SS, fill=MUTED + (255,))
    return img.resize((w, h), Image.LANCZOS)


def dot():
    img = Image.new("RGBA", (16 * SS, 16 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(img).ellipse((SS, SS, 15 * SS, 15 * SS), fill=TEXT + (255,))
    return img.resize((16, 16), Image.LANCZOS)


def cover():
    """the background's colour, opaque, with a 120 px soft edge on its left"""
    w, h, edge = 1920, STRIP_H, 120
    img = Image.new("RGBA", (w, h), BG + (255,))
    for x in range(edge):
        a = int(255 * (x / edge) ** 1.5)
        for y in range(h):
            img.putpixel((x, y), BG + (a,))
    return img


def main():
    word = Image.open(WORD).convert("RGBA")
    word = word.resize((460, round(460 * word.height / word.width)), Image.LANCZOS)
    save(word, "wordmark.png")
    for layer in range(3):
        save(waves(layer, lambda k: int(255 * (0.10 + 0.05 * (k % 4)))), f"waves-{layer}.png")
        save(waves(layer, lambda k: int(255 * 0.45)), f"waves-lit-{layer}.png")
    save(cover(), "cover.png")
    save(field(ACCENT), "field.png")
    save(field(RED), "field-wrong.png")
    save(label("Disk password", MUTED), "label.png")
    save(label("Wrong password, try again", RED), "label-wrong.png")
    save(lock(), "lock.png")
    save(dot(), "dot.png")
    print("made", len(list(OUT.glob("*.png"))), "pictures in", OUT)


if __name__ == "__main__":
    main()

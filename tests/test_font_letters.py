#!/usr/bin/env python3
"""The Aequalyn fonts hold every letter of the languages Aequalyn speaks, and every copy of
them is the same. Reads the fonts' own table, so it needs nothing installed."""
import hashlib, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LETTERS = {
    "Romanian": "ăâîșțĂÂÎȘȚ„”", "Dutch": "éëïöüáó", "French": "àâæçéèêëîïôœùûüÿÀÂÆÇÉÈÊËÎÏÔŒÙÛÜ«»’\u00a0\u202f",
    "Spanish": "áéíñóúüÁÉÍÑÓÚÜ¿¡ªº«»", "German": "äöüßÄÖÜẞ„“‚‘–", "Polish": "ąćęłńóśźżĄĆĘŁŃÓŚŹŻ„”",
    "Finnish": "äöåšžÄÖÅŠŽ”", "Portuguese": "ãõáâàçéêíóôúÃÕÁÂÀÇÉÊÍÓÔÚ«»ªº", "Swedish": "åäöéÅÄÖÉ”",
    "Norwegian": "æøåéèòóôÆØÅ«»", "Danish": "æøåéÆØÅÉ»«",
}


def covered(path):
    d = path.read_bytes()
    tables = {d[12 + i * 16:16 + i * 16]: struct.unpack(">II", d[20 + i * 16:28 + i * 16]) for i in range(struct.unpack(">H", d[4:6])[0])}
    at = tables[b"cmap"][0]; out = set()
    for i in range(struct.unpack(">H", d[at + 2:at + 4])[0]):
        s = at + struct.unpack(">I", d[at + 8 + i * 8:at + 12 + i * 8])[0]
        if struct.unpack(">H", d[s:s + 2])[0] != 4: continue
        n = struct.unpack(">H", d[s + 6:s + 8])[0] // 2
        ends = struct.unpack(">%dH" % n, d[s + 14:s + 14 + n * 2]); starts = struct.unpack(">%dH" % n, d[s + 16 + n * 2:s + 16 + n * 4])
        for a, b in zip(starts, ends): out.update(range(a, b + 1))
    return out


bad = 0
for font in sorted((ROOT / "assets/fonts").glob("*.ttf")):
    have = covered(font)
    for lang, letters in LETTERS.items():
        miss = [c for c in letters if ord(c) not in have]
        if miss: bad += 1; print("%s has no %s for %s" % (font.name, " ".join(miss), lang))
real = hashlib.md5((ROOT / "assets/fonts/Aequalyn-Regular.ttf").read_bytes()).digest()
for copy in ROOT.glob("assets/sddm/*/Aequalyn-Regular.ttf"):
    if hashlib.md5(copy.read_bytes()).digest() != real: bad += 1; print("%s is another font" % copy.relative_to(ROOT))
print("font letters: %d languages, %s" % (len(LETTERS), "ok" if not bad else "%d wrong" % bad)); sys.exit(bool(bad))

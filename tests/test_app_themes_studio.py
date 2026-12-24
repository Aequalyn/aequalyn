#!/usr/bin/env python3
"""python3 tests/test_app_themes_studio.py -- the apps of aequalyn-app-themes-studio.

In a home of its own, with stand-ins for the programs: GIMP, darktable, Blender,
mpv, VLC, Telegram, Element and the JetBrains IDEs take the palette, change with
it, and give back the user's files exactly as they were.
"""
import ast, json, pathlib, re, subprocess, sys, tempfile, xml.dom.minidom, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEN = ROOT / "bin/aequalyn-app-themes"
fails = count = 0


def ok(cond, what):
    global fails, count
    count += 1
    if not cond:
        fails += 1
        print("FAIL", what)


DARK = {"name": "Aequalyn", "bgBase": "#0e1718", "bgSurface": "#141f22", "bgHover": "#19282b", "bgSelected": "#223e44",
        "bgBorder": "#26373b", "textPrimary": "#e0e1e5", "textSecondary": "#a5a8ac", "textMuted": "#6c7274",
        "accentPrimary": "#4fc1b0", "accentCyan": "#6fb7d8", "accentGreen": "#99c14f", "accentOrange": "#6fd8ad",
        "accentRed": "#ef6b73"}
LIGHT = {**DARK, "name": "Day", "bgBase": "#f0f6f7", "bgSurface": "#e6eff2", "bgHover": "#dce9ec", "bgSelected": "#c8dfe4",
         "bgBorder": "#c6d8dd", "textPrimary": "#1d2027", "textSecondary": "#4d5156", "textMuted": "#81868a",
         "accentPrimary": "#2a766b"}
BINS = ["gimp", "darktable", "blender", "mpv", "vlc", "Telegram", "element-desktop"]
IDS = ["gimp", "darktable", "blender", "mpv", "vlc", "telegram", "element", "jetbrains"]
GIMP, DT, BL, IDE = ".config/GIMP/3.2", ".config/darktable", ".config/blender/5.3", ".config/JetBrains/IdeaIC2025.3"
OSC, TG = ".config/mpv/script-opts/osc.conf", ".local/share/aequalyn/telegram/Aequalyn.tdesktop-theme"
EL, LAF = ".config/Element/config.json", IDE + "/options/laf.xml"
JAR = ".local/share/JetBrains/IdeaIC2025.3/aequalyn/lib/aequalyn.jar"

# what the programs bring, and what is there once they have run
NEEDED = {
    "share/gimp/3.0/themes/Default/common-dark.css": "", "share/gimp/3.2/themes/Default/common-dark.css": "",
    "share/gimp/3.2/themes/Default/common-light.css": "", "share/darktable/themes/darktable.css": "",
    GIMP + "/toolrc": "", DT + "/darktablerc": "a=b\n", BL + "/config/recent-files.txt": "",
    ".config/vlc/vlcrc": "[qt] # Qt interface\n\n# Use a dark palette (boolean)\n#qt-dark-palette=0\n\n[core]\n",
    IDE + "/options/other.xml": "", ".config/JetBrains/IdeaIC2022.1/options/laf.xml": "<old/>",
}
SEEDED = {
    GIMP + "/gimprc": '# mine\n(theme "System")\n(undo-levels 9)\n(theme-color-scheme system)\n',
    DT + "/darktablerc-common": "themes/usercss=true\nui_last/theme=darktable\nz=1\n",
    OSC: "layout=bottombar\nbackground_color=#111111",
    EL: '{\n  "brand": "Mine",\n  "default_theme": "light",\n  "setting_defaults": {"custom_themes": [{"name": "Own", "colors": {}}], "x": 1}\n}\n',
    LAF: '<application>\n  <component name="LafManager" autodetect="true">\n    <laf themeId="ExperimentalLight" />\n    <preferred-dark-laf themeId="ExperimentalDark" />\n  </component>\n</application>',
}


class Home:
    def __init__(self, td, files, bins=BINS):
        self.home = pathlib.Path(td)
        for rel, text in files.items():
            p = self.home / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        (self.home / "bin").mkdir()
        for name in bins:
            (self.home / "bin" / name).write_text("#!/bin/sh\nexit 1\n")
            (self.home / "bin" / name).chmod(0o755)
        self.env = {"HOME": str(self.home), "PATH": str(self.home / "bin"), "LANG": "C.UTF-8", "XDG_CURRENT_DESKTOP": "Hyprland"}
        self.switches(True, [])

    def switches(self, on, off):
        p = self.home / ".config/aequalyn/settings.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"appearance": {"themeApps": on, "themeAppsOff": off}}))

    def run(self, pal=None, *args):
        r = subprocess.run([sys.executable, str(GEN), *(args or ["-"])], env=self.env, text=True,
                           input=json.dumps(pal) if pal else None, capture_output=True, timeout=60)
        ok(r.returncode == 0 and "warning" not in r.stderr, "runs without a warning: " + r.stderr[-400:])
        return r.stdout

    def files(self):
        return {str(p.relative_to(self.home)): p.read_bytes() for p in sorted(self.home.rglob("*"))
                if p.is_file() and not str(p.relative_to(self.home)).startswith(("bin/", ".local/state/", ".config/aequalyn/"))}

    def text(self, rel):
        p = self.home / rel
        return p.read_text() if p.is_file() else ""


def differ(a, b):
    return [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]


for label, extra in (("with the user's own files", SEEDED), ("with none", {})):
    with tempfile.TemporaryDirectory() as td:
        h = Home(td, {**NEEDED, **extra})
        before = h.files()
        listed = [x["id"] for x in json.loads(h.run(None, "--list"))]
        ok([x for x in listed if x in IDS] == IDS, "--list names every installed app: %s" % listed)
        h.run(DARK)
        dark = h.files()

        css = h.text(GIMP + "/themes/Aequalyn/gimp.css")
        ok("@define-color bg-color #141f22;" in css and "/share/gimp/3.2/themes/Default/common-dark.css" in css, "gimp: colours over the newest Default")
        rc = h.text(GIMP + "/gimprc")
        ok(rc.count("(theme ") == 1 and '(theme "Aequalyn")' in rc and "(theme-color-scheme dark)" in rc, "gimp uses it: " + rc)
        rc = h.text(DT + ("/darktablerc-common" if extra else "/darktablerc"))
        ok(rc.count("ui_last/theme=") == 1 and "ui_last/theme=aequalyn" in rc, "darktable uses it, in the file it reads first")
        ok("darkroom_bg_color #777777" in h.text(DT + "/themes/aequalyn.css"), "darktable: photos stay on neutral grey")
        ast.parse(h.text(BL + "/scripts/startup/aequalyn_theme.py"))
        ok(json.loads(h.text(BL + "/scripts/aequalyn-theme.json"))["acc"] == "#4fc1b0", "blender has the colours")
        ok(h.text(OSC).rstrip().splitlines()[-1].startswith("#") and "background_color=#0e1718" in h.text(OSC), "mpv: ours comes last")
        ok("\nqt-dark-palette=1" in h.text(".config/vlc/vlcrc"), "vlc is dark")
        with zipfile.ZipFile(h.home / TG) as z:
            names, tg = z.namelist(), z.read("colors.tdesktop-theme").decode()
        keys = dict(re.findall(r"^(\w+): ([^;]+);$", tg, re.M))
        ok(names == ["colors.tdesktop-theme", "tiled.png"] and len(keys) > 500, "telegram: a theme with every colour")
        ok(all(re.fullmatch(r"#[0-9a-f]{6}([0-9a-f]{2})?", v) or v in keys for v in keys.values()), "telegram: every value is a colour or a name")
        el = json.loads(h.text(EL))
        ok(el["default_theme"] == "custom-Aequalyn" and el["setting_defaults"]["custom_themes"][-1]["is_dark"], "element uses it")
        with zipfile.ZipFile(h.home / JAR) as z:
            theme = json.loads(z.read("aequalyn.theme.json"))
            for name in ("META-INF/plugin.xml", "aequalyn.xml"):
                xml.dom.minidom.parseString(z.read(name))
        ok(theme["dark"] and theme["parentTheme"] == "ExperimentalDark", "jetbrains: a dark theme")
        laf = h.text(LAF)
        xml.dom.minidom.parseString(laf)
        ok(laf.count("<laf ") == 1 and 'themeId="org.aequalyn.theme"' in laf and "autodetect" not in laf, "jetbrains uses it")
        ok(h.text(".config/JetBrains/IdeaIC2022.1/options/laf.xml") == "<old/>", "an IDE too old for it is left alone")
        if extra:
            ok("(undo-levels 9)" in h.text(GIMP + "/gimprc") and el["brand"] == "Mine" and el["setting_defaults"]["x"] == 1
               and el["setting_defaults"]["custom_themes"][0]["name"] == "Own" and "preferred-dark-laf" in laf, "the user's other settings stay")

        h.run(DARK)
        ok(not differ(dark, h.files()), "%s: the same colours again change nothing: %s" % (label, differ(dark, h.files())))
        h.run(LIGHT)
        light = h.files()
        ok("common-light.css" in h.text(GIMP + "/themes/Aequalyn/gimp.css") and "(theme-color-scheme light)" in h.text(GIMP + "/gimprc"), "gimp turns light")
        ok("\nqt-dark-palette=0" in h.text(".config/vlc/vlcrc"), "vlc turns light")
        ok(not json.loads(h.text(EL))["setting_defaults"]["custom_themes"][-1]["is_dark"], "element turns light")
        ok(not {GIMP + "/themes/Aequalyn/gimp.css", TG, JAR, OSC} - set(differ(dark, light)), "and the rest has other colours")

        h.switches(True, ["gimp", "element"])
        h.run(LIGHT)
        ok(not [k for k in differ(before, h.files()) if "GIMP" in k or "Element" in k], label + ": the two turned off are as they were")
        h.switches(True, [])
        h.run(LIGHT)
        ok(not differ(light, h.files()), "%s: on again: %s" % (label, differ(light, h.files())))
        h.switches(False, [])
        for _ in range(2):
            h.run(LIGHT)
            ok(not differ(before, h.files()), "%s: all off gives every file back: %s" % (label, differ(before, h.files())))

# --- changed while it was on: what the user or the app wrote stays ------------------------
with tempfile.TemporaryDirectory() as td:
    h = Home(td, {**NEEDED, **SEEDED})
    h.run(DARK)
    (h.home / LAF).write_text(h.text(LAF).replace("org.aequalyn.theme", "Darcula"))
    (h.home / BL / "scripts/aequalyn-theme-before.xml").write_text("<bpy/>")
    (h.home / DT / "darktablerc-common").write_text("new=1\n" + h.text(DT + "/darktablerc-common"))
    h.run(LIGHT)
    ok('themeId="Darcula"' in h.text(LAF), "jetbrains: a theme chosen in the IDE since stays")
    h.run(None, "--cleanup")
    ok('themeId="Darcula"' in h.text(LAF) and "aequalyn" not in h.text(LAF), "and after it is off")
    ok(h.text(DT + "/darktablerc-common") == "new=1\n" + SEEDED[DT + "/darktablerc-common"], "darktable: only our line goes")
    ok((h.home / BL / "scripts/startup/aequalyn_theme.py").exists() and not (h.home / BL / "scripts/aequalyn-theme.json").exists(),
       "blender: the script stays for one more start, to give the theme back")

with tempfile.TemporaryDirectory() as td:
    h = Home(td, {k: v for k, v in {**NEEDED, **SEEDED}.items() if "JetBrains" not in k}, bins=[])
    before = h.files()
    h.run(DARK)
    ok(not differ(before, h.files()), "an app that is not installed is left alone: %s" % differ(before, h.files()))

print("app-themes-studio: " + ("%d ok" % count if not fails else "%d of %d failed" % (fails, count)))
sys.exit(1 if fails else 0)

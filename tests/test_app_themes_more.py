#!/usr/bin/env python3
"""python3 tests/test_app_themes_more.py -- the apps of aequalyn-app-themes-more.

In a home of its own, with stand-ins for the programs: every app takes the
palette, changes with it, and gives back the user's files exactly as they were,
turned off one by one or all together.
"""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEN = ROOT / "bin/aequalyn-app-themes"
fails = count = 0


def ok(cond, what):
    global fails, count
    count += 1
    if not cond:
        fails += 1
        print("FAIL", what)


DARK = {"name": "Aequalyn", "bgBase": "#0e1718", "bgSurface": "#141f22",
        "bgHover": "#19282b", "bgSelected": "#223e44", "bgBorder": "#26373b",
        "textPrimary": "#e0e1e5", "textSecondary": "#a5a8ac", "textMuted": "#6c7274",
        "accentPrimary": "#4fc1b0", "accentCyan": "#6fb7d8", "accentGreen": "#99c14f",
        "accentOrange": "#6fd8ad", "accentRed": "#ef6b73"}
LIGHT = {**DARK, "name": "Day", "bgBase": "#f0f6f7", "bgSurface": "#e6eff2", "bgHover": "#dce9ec",
         "bgSelected": "#c8dfe4", "bgBorder": "#c6d8dd", "textPrimary": "#1d2027",
         "textSecondary": "#4d5156", "textMuted": "#81868a", "accentPrimary": "#2a766b"}
BINS = ["alacritty", "ghostty", "konsole", "xfce4-terminal", "tmux", "zellij", "bat", "helix", "nvim",
        "cava", "zathura", "qutebrowser", "thunderbird", "obsidian", "obs", "kate"]
IDS = ["alacritty", "ghostty", "konsole", "xfce4-terminal", "tmux", "zellij", "bat", "helix", "neovim",
       "cava", "zathura", "qutebrowser", "thunderbird", "obsidian", "obs", "kde"]
FF, TB = ".mozilla/firefox/ab.default", ".thunderbird/cd.default"
VAULT = "Notes"

# what a user may have: their own values, comments, and lines like ours
SEEDED = {
    ".config/alacritty/alacritty.toml": '# mine\n[general]\nimport = [\n  "~/own.toml",\n]\n\n[font]\nsize = 11\n',
    ".config/ghostty/config": "# mine\nfont-size = 12\ntheme = nord\n",
    ".config/konsolerc": "[Desktop Entry]\nDefaultProfile=Mine.profile\n\n[MainWindow]\nState=x\n",
    ".local/share/konsole/Mine.profile": "[Appearance]\nColorScheme=Breeze\nFont=Hack,11\n\n[General]\nName=Mine\n",
    ".tmux.conf": "set -g mouse on\nrun '~/.tmux/plugins/tpm/tpm'",
    ".config/zellij/config.kdl": 'keybinds { }\ntheme "nord"\nmouse_mode true\n',
    ".config/bat/config": "--style=numbers\n--theme=TwoDark\n",
    ".config/helix/config.toml": '# mine\ntheme = "onedark"\n\n[editor]\ntheme = "not this one"\n',
    ".config/nvim/init.lua": "vim.cmd.colorscheme('habamax')\n",
    ".config/cava/config": "[general]\nbars = 20\n[color]\ngradient = 0\n",
    ".config/zathura/zathurarc": "set guifont x\n",
    ".config/qutebrowser/config.py": "config.load_autoconfig(False)\nc.zoom.default = 110\n",
    ".config/kdeglobals": "[Colors:View]\nBackgroundNormal=1,2,3\n\n[General]\nColorScheme=BreezeDark\nfixed=Hack\n\n[KDE]\nSingleClick=false\n",
    ".config/obs-studio/user.ini": "[General]\nA=1\n\n[Appearance]\nTheme=com.obsproject.Yami.Acri\nPadding=4\n",
    TB + "/chrome/userChrome.css": '@import "mine.css";\n#tabs { color: red }\n',
    TB + "/user.js": 'user_pref("a.b", 1);\n',
    VAULT + "/.obsidian/appearance.json": json.dumps({"theme": "obsidian", "enabledCssSnippets": ["mine"]}, indent=2),
}
# what each needs to be found at all
NEEDED = {
    ".mozilla/firefox/profiles.ini": "[Profile0]\nName=default\nIsRelative=1\nPath=ab.default\n\n[Profile1]\nPath=never.used\n",
    FF + "/prefs.js": "", TB + "/prefs.js": "",
    ".thunderbird/profiles.ini": "[Profile0]\nIsRelative=1\nPath=cd.default\n\n[Profile1]\nPath=never.used\n",
    ".config/obs-studio/user.ini": "[General]\nA=1\n",
    VAULT + "/.obsidian/app.json": "{}",
}


class Home:
    def __init__(self, td, files, bins=BINS):
        self.home = pathlib.Path(td)
        for rel, text in files.items():
            p = self.home / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        vaults = self.home / ".config/obsidian/obsidian.json"
        vaults.parent.mkdir(parents=True, exist_ok=True)
        vaults.write_text(json.dumps({"vaults": {"1": {"path": str(self.home / VAULT)}, "2": {"path": "/gone"}}}))
        b = self.home / "bin"
        b.mkdir()
        for name in bins:
            (b / name).write_text("#!/bin/sh\nexit 1\n")
            (b / name).chmod(0o755)
        # only this one: an app installed on this machine must not count
        (b / "sh").symlink_to(shutil.which("sh"))
        # a stand-in for xfconf that keeps its values in files
        (b / "xfconf-query").write_text('''#!%s
import os, sys
a = sys.argv[1:]
p = os.path.join(os.environ["HOME"], "xfconf", a[a.index("-p") + 1].replace("/", "_"))
if "-r" in a:
    os.path.exists(p) and os.remove(p)
elif "-s" in a:
    open(p, "w").write(a[a.index("-s") + 1])
elif os.path.exists(p):
    print(open(p).read())
''' % sys.executable)
        (b / "xfconf-query").chmod(0o755)
        self.env = {"HOME": str(self.home), "PATH": str(b), "LANG": "C.UTF-8",
                    "XDG_CURRENT_DESKTOP": "Hyprland"}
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
        out = {}
        for p in sorted(self.home.rglob("*")):
            rel = str(p.relative_to(self.home))
            if p.is_file() and not rel.startswith(("bin/", ".local/state/", ".config/aequalyn/")):
                out[rel] = p.read_text()
        return out

    def text(self, rel):
        p = self.home / rel
        return p.read_text() if p.is_file() else ""


def differ(a, b):
    return [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]


for label, extra in (("with the user's own files", SEEDED), ("with none", {})):
    with tempfile.TemporaryDirectory() as td:
        h = Home(td, {**NEEDED, **extra})
        (h.home / "xfconf").mkdir()
        if extra:
            (h.home / "xfconf/_color-background").write_text("#123123")
        before = h.files()
        listed = json.loads(h.run(None, "--list"))
        ok([x["id"] for x in listed if x["id"] in IDS] == IDS, "--list names every installed app")
        ok(h.files() == before, "--list changes nothing")

        h.run(DARK)
        dark = h.files()
        for rel in (".config/alacritty/aequalyn.toml", ".config/ghostty/aequalyn-colors",
                    ".local/share/konsole/Aequalyn.colorscheme", ".config/tmux/aequalyn.conf",
                    ".config/zellij/themes/aequalyn.kdl", ".config/helix/themes/aequalyn.toml",
                    ".config/nvim/colors/aequalyn.lua", ".config/nvim/plugin/aequalyn-theme.lua",
                    ".config/zathura/aequalyn-colors", ".config/qutebrowser/aequalyn.py",
                    TB + "/chrome/aequalyn.css",
                    VAULT + "/.obsidian/snippets/aequalyn.css", ".config/obs-studio/themes/Aequalyn.ovt",
                    ".local/share/color-schemes/Aequalyn.colors"):
            ok(rel in dark, "%s: %s written" % (label, rel))
        ok(".thunderbird/never.used/user.js" not in dark, "an unused profile is left alone")
        ok(not [k for k in differ(before, dark) if ".mozilla" in k], "Firefox is aequalyn-browser-theme's: not touched")

        al = tomllib.loads(h.text(".config/alacritty/alacritty.toml"))
        ok(al["general"]["import"][-1] == "~/.config/alacritty/aequalyn.toml", "alacritty: ours is the last import")
        ok(tomllib.loads(h.text(".config/alacritty/aequalyn.toml"))["colors"]["primary"]["background"] == "#0e1718", "alacritty colours")
        hx = tomllib.loads(h.text(".config/helix/config.toml"))
        ok(hx["theme"] == "aequalyn", "helix uses the theme")
        ok(tomllib.loads(h.text(".config/helix/themes/aequalyn.toml"))["ui.background"]["bg"] == "#0e1718", "helix colours")
        ok(re.findall(r"^theme .*$", h.text(".config/zellij/config.kdl"), re.M) == ['theme "aequalyn"'], "zellij has one theme")
        ok(re.findall(r"^--theme.*$", h.text(".config/bat/config"), re.M) == ['--theme="ansi"'], "bat has one theme")
        ok(h.text(".config/ghostty/config").rstrip().splitlines()[-2] == "config-file = ?aequalyn-colors", "ghostty includes ours last")
        chrome = h.text(TB + "/chrome/userChrome.css")
        rules = re.sub(r"/\*.*?\*/", "", chrome, flags=re.S).split("\n")
        ok([x for x in rules if x.strip()][0] == '@import url("aequalyn.css");', "thunderbird: the import is the first rule")
        ok("legacyUserProfileCustomizations" in h.text(TB + "/user.js"), "thunderbird reads userChrome.css")
        kde = h.text(".config/kdeglobals")
        ok("[UiSettings]\nColorScheme=Aequalyn\n" in kde, "kde apps outside Plasma are told the scheme")
        ok("ColorScheme=Aequalyn\n" in kde and kde.count("[Colors:View]") == 1 and "BackgroundNormal=14,23,24" in kde, "kde colours")
        ok("Theme=org.aequalyn.Desktop\n" in h.text(".config/obs-studio/user.ini"), "obs theme chosen")
        snippets = json.loads(h.text(VAULT + "/.obsidian/appearance.json"))["enabledCssSnippets"]
        ok(snippets[-1] == "aequalyn", "obsidian snippet on")
        ok((h.home / "xfconf/_color-background").read_text() == "#0e1718", "xfce terminal colours")
        if extra:
            hx_text = h.text(".config/helix/config.toml")
            ok(hx["editor"]["theme"] == "not this one" and "# mine" in hx_text, "helix: only the root theme changes")
            ok(al["general"]["import"][0] == "~/own.toml" and al["font"]["size"] == 11, "alacritty keeps the user's import")
            ok("SingleClick=false" in kde and "fixed=Hack" in kde, "kde keeps the rest")
            ok(snippets[0] == "mine", "obsidian keeps the user's snippet")
            ok("load_autoconfig()" not in h.text(".config/qutebrowser/config.py"), "qutebrowser: the user's config.py decides")
        else:
            ok("config.load_autoconfig()" in h.text(".config/qutebrowser/config.py"), "qutebrowser keeps settings made inside it")

        h.run(DARK)
        ok(not differ(dark, h.files()), "%s: the same colours again change nothing: %s" % (label, differ(dark, h.files())))
        h.run(LIGHT)
        light = h.files()
        ok('background = "light"' in light[".config/nvim/colors/aequalyn.lua"], "neovim turns light")
        ok("color-scheme: light" in light[TB + "/chrome/aequalyn.css"], "thunderbird turns light")
        ok("#0e1718" not in "".join(v for k, v in light.items() if "equalyn" in k), "no dark colour is left behind")

        # one app off gives back that app only
        h.switches(True, ["helix", "kde"])
        h.run(LIGHT)
        now = h.files()
        ok(not [k for k in differ(before, now) if "helix" in k or "kdeglobals" in k or "color-schemes" in k],
           label + ": the two turned off are as they were")
        ok(".config/ghostty/aequalyn-colors" in now, "the others still follow")
        h.switches(True, [])
        h.run(LIGHT)
        ok(not differ(light, h.files()), "%s: on again: %s" % (label, differ(light, h.files())))

        # all off gives everything back, byte for byte
        h.switches(False, [])
        h.run(LIGHT)
        ok(not differ(before, h.files()), "%s: all off gives every file back: %s" % (label, differ(before, h.files())))
        h.run(LIGHT)
        ok(not differ(before, h.files()), label + ": off twice changes nothing")

# --- edited while it was on: the user's edits stay ------------------------------------
with tempfile.TemporaryDirectory() as td:
    h = Home(td, {**NEEDED, **SEEDED})
    h.run(DARK)
    for rel, old, new in ((".config/helix/config.toml", 'theme = "aequalyn"', 'theme = "gruvbox"'),
                          (".config/alacritty/alacritty.toml", "size = 11", "size = 15"),
                          (".tmux.conf", "mouse on", "mouse off")):
        p = h.home / rel
        ok(old in p.read_text(), rel + " can be edited")
        p.write_text(p.read_text().replace(old, new))
    h.run(None, "--cleanup")
    ok(h.text(".config/helix/config.toml").count('theme = "gruvbox"') == 1, "a theme chosen since stays")
    al = tomllib.loads(h.text(".config/alacritty/alacritty.toml"))
    ok(al["font"]["size"] == 15 and al["general"]["import"] == ["~/own.toml"], "alacritty: only our import goes")
    ok(h.text(".tmux.conf").startswith("set -g mouse off\nrun") and "aequalyn" not in h.text(".tmux.conf"), "tmux: only our block goes")

# --- 0.1.16.0 dressed Firefox from here as well: its part goes, the browsers' own stays ---
MARK = ("/* aequalyn colours: added by Aequalyn, removed when app colours are turned off */\n%s\n"
        "/* end of aequalyn colours */\n")
for browsers in (True, False):
    with tempfile.TemporaryDirectory() as td:
        own = '@import "aequalyn.css"; /* Aequalyn */\n' if browsers else ""
        mine = "#tabs { color: red }\n"
        first = MARK % '@import url("aequalyn.css");' + own + mine
        h = Home(td, {**NEEDED, FF + "/chrome/userChrome.css": first, FF + "/chrome/aequalyn.css": "x",
                      FF + "/chrome/userContent.css": MARK % '@import url("aequalyn-pages.css");',
                      FF + "/chrome/aequalyn-pages.css": "x",
                      FF + "/user.js": 'user_pref("a.b", 1);\n' + (MARK % "user_pref(1);").replace("/*", "//").replace(" */", "")})
        at = str(h.home / FF)
        keys = {"firefox:userChrome.css:" + at: "/chrome/userChrome.css", "firefox:userContent.css:" + at: "/chrome/userContent.css",
                "firefox:user.js:" + at: "/user.js"}
        saved = {k: {"path": at + v, "existed": "Content" not in v} for k, v in keys.items()}
        saved["file:" + at + "/chrome/userContent.css"] = {"text": None, "after": "", "exact": False}
        st = h.home / ".local/state/aequalyn/app-themes-backup.json"
        st.parent.mkdir(parents=True)
        st.write_text(json.dumps({"backups": saved}))
        for _ in range(2):
            h.run(DARK)
            now = h.files()
            ok(now[FF + "/chrome/userChrome.css"] == own + mine, "0.1.16.0's line is out of userChrome.css")
            ok((FF + "/chrome/aequalyn.css" in now) == browsers, "the colours stay only for the Browsers switch")
            ok(FF + "/chrome/userContent.css" not in now and FF + "/chrome/aequalyn-pages.css" not in now, "and the new tab page's part goes")
            ok(now[FF + "/user.js"] == 'user_pref("a.b", 1);\n', "user.js too")
        ok("firefox" not in st.read_text(), "nothing is remembered of it")

# --- nothing installed: nothing written; Plasma keeps its own colours -------------------
with tempfile.TemporaryDirectory() as td:
    h = Home(td, {**NEEDED, **SEEDED}, bins=[])
    before = h.files()
    h.run(DARK)
    ok(not differ(before, h.files()), "an app that is not installed is left alone: %s" % differ(before, h.files()))
with tempfile.TemporaryDirectory() as td:
    h = Home(td, {**NEEDED, **SEEDED}, bins=["kate"])
    h.env["XDG_CURRENT_DESKTOP"] = "KDE"
    before = h.files()
    h.run(DARK)
    ok(not differ(before, h.files()), "on Plasma, kdeglobals is Plasma's: %s" % differ(before, h.files()))

print("app-themes-more: " + ("%d ok" % count if not fails else "%d of %d failed" % (fails, count)))
sys.exit(1 if fails else 0)

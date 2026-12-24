#!/usr/bin/env python3
"""python3 tests/test_app_themes.py -- aequalyn-app-themes: Vesktop, Discord,
Zed and VS Code follow the 13-key desktop palette.

Covers: palette validation (injection rejected), dark/light derivation,
syntax contrast over every shipped folder theme, and a fake-HOME integration
run (settings merges preserve unrelated user keys, reruns are no-ops,
--cleanup / themeApps=false restore the backed-up settings).
"""
import importlib.util, json, os, pathlib, subprocess, sys, tempfile, time
from importlib.machinery import SourceFileLoader

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEN = ROOT / "bin/aequalyn-app-themes"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


loader = SourceFileLoader("app_themes", str(GEN))
spec = importlib.util.spec_from_loader("app_themes", loader)
m = importlib.util.module_from_spec(spec)
sys.modules["app_themes"] = m
loader.exec_module(m)

DARK = {"name": "Aequalyn", "bgBase": "#0e1718", "bgSurface": "#141f22",
        "bgHover": "#19282b", "bgSelected": "#223e44", "bgBorder": "#26373b",
        "textPrimary": "#e0e1e5", "textSecondary": "#a5a8ac", "textMuted": "#6c7274",
        "accentPrimary": "#4fc1b0", "accentCyan": "#6fb7d8", "accentGreen": "#99c14f",
        "accentOrange": "#6fd8ad", "accentRed": "#ef6b73",
        "borderColors": ["#4fc1b0", "#6fb7d8"]}
LIGHT = {"name": "Aequalyn Day", "bgBase": "#f0f6f7", "bgSurface": "#e6eff2",
         "bgHover": "#dce9ec", "bgSelected": "#c8dfe4", "bgBorder": "#c6d8dd",
         "textPrimary": "#1d2027", "textSecondary": "#4d5156", "textMuted": "#81868a",
         "accentPrimary": "#2a766b", "accentCyan": "#297699", "accentGreen": "#5b762a",
         "accentOrange": "#217955", "accentRed": "#c8323e",
         "borderColors": ["#2a766b", "#297699"]}

# --- validation ---------------------------------------------------------------
ok(m.clean_palette(DARK) is not None, "dark palette accepted")
ok(m.clean_palette(LIGHT) is not None, "light palette accepted")
bad = dict(DARK); bad["bgBase"] = "red; } body{display:none} #"
ok(m.clean_palette(bad) is None, "css injection in bgBase rejected")
bad = dict(DARK); del bad["accentRed"]
ok(m.clean_palette(bad) is None, "missing key rejected")
bad = dict(DARK); bad["borderColors"] = ["nope", "#123456"]
ok("borderColors" not in m.clean_palette(bad), "bad borderColors dropped, palette kept")

# --- derivation ---------------------------------------------------------------
dd, dl = m.Derived(m.clean_palette(DARK)), m.Derived(m.clean_palette(LIGHT))
ok(dd.light is False and dl.light is True, "dark/light derivation from bgBase")
ok(m.Derived(m.clean_palette(DARK), "light").light is True, "explicit variant wins")
css = m.vesktop_css(dd, "Aequalyn")
ok("--background-primary: #0e1718" in css and "@name Aequalyn" in css, "vesktop css dark")
os.environ.pop("AEQUALYN_APP_THEMES_ONLY", None)
ok("discord" in m.only_apps(), "discord is a fan-out target by default")
ok("--background-primary: #f0f6f7" in m.vesktop_css(dl), "vesktop css light")
zdoc = m.zed_theme_doc(dd, "Aequalyn")
zt = zdoc["themes"][0]
ok(zt["appearance"] == "dark" and zt["style"]["editor.background"] == "#0e1718", "zed dark")
ok(m.zed_theme_doc(dl, "Aequalyn")["themes"][0]["appearance"] == "light", "zed light")
st = zt["style"]
for key in ("editor.background", "editor.foreground", "surface.background",
            "text", "border", "element.selected", "terminal.ansi.red",
            "terminal.ansi.bright_cyan", "syntax", "players", "accents"):
    ok(key in st, "zed style has " + key)
ok(len(st["players"]) == 8, "zed players == 8")
ok(sum(1 for k in st if k.startswith("terminal.ansi.")) >= 24, "zed ansi >= 24")
for cap in ("keyword", "string", "function", "type", "comment", "number",
            "variable", "property", "diff.plus", "diff.minus"):
    ok(cap in st["syntax"], "zed syntax has " + cap)
hexre = __import__("re").compile(r"^#[0-9a-fA-F]{6,8}$")
for k, v in st.items():
    if k in ("syntax", "players", "accents"):
        continue
    ok(v is None or (isinstance(v, str) and hexre.match(v)), "zed value hex: " + k)
wc = m.vscode_workbench_colors(dl)
for key in ("editor.background", "editor.foreground", "sideBar.background",
            "statusBar.background", "tab.activeBackground", "terminal.ansiRed",
            "terminal.ansiBrightCyan", "editorBracketHighlight.foreground1",
            "button.background", "list.activeSelectionBackground"):
    ok(key in wc, "vscode colour " + key)
ok(wc["editor.background"] == "#f0f6f7", "vscode light bg")
tk = m.vscode_token_customizations(dd)
ok(len(tk["textMateRules"]) >= 20, "vscode token rules")
ok(m.vscode_semantic_customizations(dd)["enabled"] is True, "vscode semantic on")

# --- contrast over every shipped folder theme (if the sibling repo is here) --
themes_dir = ROOT.parent / "aequalyn-themes" / "themes"
checked = 0
if themes_dir.is_dir():
    for tj in sorted(themes_dir.glob("*/theme.json")):
        meta = json.loads(tj.read_text())
        pal = m.clean_palette(meta.get("palette") or {})
        if pal is None:
            continue
        d = m.Derived(pal, meta.get("variant") if meta.get("variant") in ("dark", "light") else None)
        checked += 1
        for role, col in d.syntax().items():
            need = 2.0 if (role.startswith("comment") or role == "predictive") \
                else 2.5 if role == "punctuation" else 3.0
            ok(m.contrast(col, d.base) >= need,
               "%s syntax %s contrast" % (meta.get("name"), role))
        z = m.zed_style(d)
        ok(z["syntax"]["keyword"]["color"] is not None, meta.get("name") + " zed builds")

# --- fake-HOME integration ------------------------------------------------------
with tempfile.TemporaryDirectory() as td:
    home = pathlib.Path(td)
    cfg = home / ".config"
    (cfg / "vesktop/settings").mkdir(parents=True)
    (cfg / "zed").mkdir(parents=True)
    (cfg / "Code/User").mkdir(parents=True)
    # an official Discord that has run (app downloaded) but was never patched:
    # Vencord's settings get seeded by aequalyn-app-themes
    (cfg / "discord/app-1.0.174/resources").mkdir(parents=True)
    (cfg / "discord/app-1.0.174/resources/app.asar").write_bytes(b"STOCK" * 30000)
    (cfg / "aequalyn").mkdir(parents=True)
    (cfg / "vesktop/settings/settings.json").write_text(json.dumps(
        {"useQuickCss": True, "enabledThemes": ["other.css"],
         "plugins": {"X": {"enabled": True}}}))
    (cfg / "zed/settings.json").write_text(
        '{\n  // user comment\n  "theme": "One Dark",\n  "buffer_font_family": "Mono",\n}\n')
    (cfg / "Code/User/settings.json").write_text(
        '{\n  // user comment\n  "editor.fontSize": 14,\n'
        '  "workbench.colorCustomizations": {"editor.background": "#123456", "my.custom": "#abcdef"},\n'
        '  "editor.tokenColorCustomizations": {"keywords": "#111111"}\n}\n')
    (cfg / "aequalyn/settings.json").write_text(json.dumps({"appearance": {"themeApps": True}}))
    env = dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(cfg),
               XDG_DATA_HOME=str(home / ".local/share"),
               XDG_STATE_HOME=str(home / ".local/state"))
    pal = home / "pal.json"
    pal.write_text(json.dumps(DARK))

    def run(*args, inp=None):
        return subprocess.run([sys.executable, str(GEN), *args], env=env,
                              input=inp, capture_output=True, text=True)

    r = run(str(pal))
    ok(r.returncode == 0, "generator exits 0: " + r.stderr[-300:])
    css_p = cfg / "vesktop/themes/aequalyn.theme.css"
    ok(css_p.is_file() and "--background-primary: #0e1718" in css_p.read_text(), "vesktop css written")
    vs = json.loads((cfg / "vesktop/settings/settings.json").read_text())
    ok(vs["enabledThemes"] == ["other.css", "aequalyn.theme.css"] and vs["plugins"]["X"]["enabled"],
       "vesktop settings merged, others preserved")
    dcss_p = cfg / "Vencord/themes/aequalyn.theme.css"
    ok(dcss_p.is_file() and "--background-primary: #0e1718" in dcss_p.read_text(),
       "discord (Vencord) css written")
    ds = json.loads((cfg / "Vencord/settings/settings.json").read_text())
    ok(ds == {"enabledThemes": ["aequalyn.theme.css"]}, "discord settings seeded")
    zs = json.loads((cfg / "zed/settings.json").read_text())
    ok(zs["theme"] == {"mode": "dark", "dark": "Aequalyn", "light": "Aequalyn"}
       and zs["buffer_font_family"] == "Mono", "zed settings (JSONC) merged")
    ok((cfg / "zed/themes/aequalyn.json").is_file(), "zed theme written")
    cs = json.loads((cfg / "Code/User/settings.json").read_text())
    ok(cs["editor.fontSize"] == 14 and cs["workbench.colorCustomizations"]["my.custom"] == "#abcdef"
       and cs["workbench.colorCustomizations"]["editor.background"] == "#0e1718",
       "vscode settings merged, user keys preserved")
    ok(cs["editor.tokenColorCustomizations"]["keywords"] != "#111111", "vscode tokens applied")

    mtimes = {p: p.stat().st_mtime_ns for p in
              [css_p, dcss_p, cfg / "Vencord/settings/settings.json",
               cfg / "zed/themes/aequalyn.json", cfg / "Code/User/settings.json"]}
    time.sleep(0.02)
    r = run(str(pal))
    ok(r.returncode == 0, "second run exits 0")
    ok(all(p.stat().st_mtime_ns == v for p, v in mtimes.items()), "rerun is a no-op (mtime)")

    pal.write_text(json.dumps(LIGHT))
    r = run(str(pal))
    ok(r.returncode == 0, "light run exits 0")
    zdoc2 = json.loads((cfg / "zed/themes/aequalyn.json").read_text())
    ok(zdoc2["themes"][0]["appearance"] == "light", "zed flips to light")
    ok("--background-primary: #f0f6f7" in dcss_p.read_text(), "discord css flips to light")
    ok(json.loads((cfg / "zed/settings.json").read_text())["theme"]["mode"] == "light",
       "zed mode flips to light")

    # dark -> dark: settings.json content is identical, but the theme file
    # changed, so settings must be rewritten anyway as Zed's reload trigger
    pal.write_text(json.dumps(DARK))
    run(str(pal))
    zs_path = cfg / "zed/settings.json"
    mt = zs_path.stat().st_mtime_ns
    time.sleep(0.02)
    dark2 = dict(DARK); dark2["accentPrimary"] = "#ff0000"
    pal.write_text(json.dumps(dark2))
    run(str(pal))
    ok(zs_path.stat().st_mtime_ns != mt, "zed settings touched on dark->dark switch")
    ok(json.loads((cfg / "zed/themes/aequalyn.json").read_text())
       ["themes"][0]["appearance"] == "dark", "zed stays dark on dark->dark")

    r = run("--cleanup")
    ok(r.returncode == 0, "cleanup exits 0")
    ok(not css_p.exists(), "cleanup removes vesktop css")
    ok(not dcss_p.exists(), "cleanup removes discord css")
    ds = json.loads((cfg / "Vencord/settings/settings.json").read_text())
    ok("enabledThemes" not in ds, "cleanup discord un-seeds enabledThemes")
    ok((cfg / "discord/app-1.0.174/resources/app.asar").read_bytes() == b"STOCK" * 30000,
       "cleanup leaves the stock Discord asar alone")
    vs = json.loads((cfg / "vesktop/settings/settings.json").read_text())
    ok(vs["enabledThemes"] == ["other.css"], "cleanup vesktop restore")
    zs = json.loads((cfg / "zed/settings.json").read_text())
    ok(zs.get("theme") == "One Dark" and zs["buffer_font_family"] == "Mono", "cleanup zed restore")
    cs = json.loads((cfg / "Code/User/settings.json").read_text())
    ok(cs["workbench.colorCustomizations"] == {"editor.background": "#123456", "my.custom": "#abcdef"}
       and cs["editor.tokenColorCustomizations"] == {"keywords": "#111111"}
       and "editor.semanticTokenColorCustomizations" not in cs
       and "editor.bracketPairColorization.independentColorPoolPerBracketType" not in cs
       and cs["editor.fontSize"] == 14, "cleanup vscode restore")

    # themeApps=false path also cleans up
    run(str(pal))
    ok(css_p.is_file(), "reapply after cleanup")
    (cfg / "aequalyn/settings.json").write_text(json.dumps({"appearance": {"themeApps": False}}))
    pal.write_text(json.dumps(DARK))
    r = run(str(pal))
    ok(r.returncode == 0 and not css_p.exists() and not dcss_p.exists(),
       "themeApps off cleans up")

# --- discord: existing Vencord settings are merged, then restored --------------
with tempfile.TemporaryDirectory() as td:
    home = pathlib.Path(td)
    cfg = home / ".config"
    (cfg / "Vencord/settings").mkdir(parents=True)
    (cfg / "Vencord/settings/settings.json").write_text(json.dumps(
        {"enabledThemes": ["mine.css"], "notifyAboutUpdates": False}))
    (cfg / "aequalyn").mkdir(parents=True)
    (cfg / "aequalyn/settings.json").write_text(json.dumps({"appearance": {"themeApps": True}}))
    env = dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(cfg),
               XDG_DATA_HOME=str(home / ".local/share"),
               XDG_STATE_HOME=str(home / ".local/state"))
    pal = home / "pal.json"
    pal.write_text(json.dumps(DARK))

    def run2(*args):
        return subprocess.run([sys.executable, str(GEN), *args], env=env,
                              capture_output=True, text=True)

    r = run2(str(pal))
    ok(r.returncode == 0, "discord merge run exits 0: " + r.stderr[-200:])
    ds = json.loads((cfg / "Vencord/settings/settings.json").read_text())
    ok(ds == {"enabledThemes": ["mine.css", "aequalyn.theme.css"],
              "notifyAboutUpdates": False}, "discord settings merged, others preserved")
    r = run2("--cleanup")
    ok(r.returncode == 0, "discord cleanup exits 0")
    ds = json.loads((cfg / "Vencord/settings/settings.json").read_text())
    ok(ds == {"enabledThemes": ["mine.css"], "notifyAboutUpdates": False},
       "cleanup discord restore")
    ok(not (cfg / "Vencord/themes/aequalyn.theme.css").exists(), "cleanup discord css gone")

# --- turned off with nothing taken over: the user's own settings stay as written ----
with tempfile.TemporaryDirectory() as td:
    home = pathlib.Path(td)
    cfg = home / ".config"
    (cfg / "zed").mkdir(parents=True)
    (cfg / "Code/User").mkdir(parents=True)
    (home / "dotfiles").mkdir()
    zed_text = '{\n  // mine\n  "theme": "One Dark",\n}\n'
    code_text = '{\n  // mine\n  "editor.fontSize": 14,\n}\n'
    (home / "dotfiles/zed.json").write_text(zed_text)
    (home / "dotfiles/zed.json").chmod(0o600)
    (cfg / "zed/settings.json").symlink_to(home / "dotfiles/zed.json")
    (cfg / "Code/User/settings.json").write_text(code_text)
    (cfg / "aequalyn").mkdir()
    switch = cfg / "aequalyn/settings.json"
    switch.write_text(json.dumps({"appearance": {"themeApps": False}}))
    env = dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(cfg),
               XDG_DATA_HOME=str(home / ".local/share"),
               XDG_STATE_HOME=str(home / ".local/state"))
    pal = home / "pal.json"
    pal.write_text(json.dumps(DARK))
    cmd = [sys.executable, str(GEN), str(pal)]
    subprocess.run(cmd, env=env, capture_output=True)
    ok((cfg / "zed/settings.json").read_text() == zed_text, "off keeps the user's own Zed theme")
    ok((cfg / "Code/User/settings.json").read_text() == code_text, "off keeps VS Code's comments")

    # two runs at once, as on every theme change: the backup holds the user's value
    switch.write_text(json.dumps({"appearance": {"themeApps": True}}))
    runs = [subprocess.Popen(cmd, env=env, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL) for _ in range(4)]
    ok(all(r.wait(60) == 0 for r in runs), "runs side by side all succeed")
    ok((cfg / "zed/settings.json").is_symlink(), "a linked settings file stays a link")
    ok((home / "dotfiles/zed.json").stat().st_mode & 0o777 == 0o600, "and keeps its permissions")
    ok(json.loads((home / "dotfiles/zed.json").read_text())["theme"]["dark"] == "Aequalyn",
       "the change reaches the linked file")
    subprocess.run([sys.executable, str(GEN), "--cleanup"], env=env, capture_output=True)
    ok(json.loads((home / "dotfiles/zed.json").read_text())["theme"] == "One Dark",
       "the user's theme comes back after runs side by side")

print("app-themes: %s (%d shipped palettes contrast-checked)"
      % ("ok" if not fails else f"{fails} failed", checked))
sys.exit(1 if fails else 0)

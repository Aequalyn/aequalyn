#!/usr/bin/env python3
"""python3 tests/test_gaming.py -- the gaming session: its games, its five slots, its session"""
import json, os, pathlib, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
GAME = ROOT / "bin/aequalyn-game"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    home, run, fake = tmp / "home", tmp / "run", tmp / "bin"
    for d in (home, run, fake):
        d.mkdir()
    # Steam: a library elsewhere, a game, a tool that is not one
    lib = tmp / "games"
    steam = home / ".local/share/Steam"
    (steam / "steamapps").mkdir(parents=True)
    (lib / "steamapps").mkdir(parents=True)
    (steam / "steamapps/libraryfolders.vdf").write_text('"libraryfolders"\n{\n "1"\n {\n  "path"  "%s"\n }\n}\n' % lib)
    (lib / "steamapps/appmanifest_620.acf").write_text('"AppState"\n{\n "appid" "620"\n "name" "Portal 2"\n}\n')
    (steam / "steamapps/appmanifest_1493710.acf").write_text('"AppState"\n{\n "appid" "1493710"\n "name" "Proton Experimental"\n}\n')
    (steam / "appcache/librarycache").mkdir(parents=True)
    (steam / "appcache/librarycache/620_library_600x900.jpg").write_bytes(b"jpg")
    # apps filed as games, and ones that are not
    apps = home / ".local/share/applications"
    apps.mkdir(parents=True)
    (apps / "kart.desktop").write_text("[Desktop Entry]\nType=Application\nName=Kart\nExec=kart --fullscreen %U\nIcon=kart\nCategories=Game;ArcadeGame;\n")
    (apps / "editor.desktop").write_text("[Desktop Entry]\nType=Application\nName=Editor\nExec=editor\nCategories=Utility;\n")
    (apps / "hidden.desktop").write_text("[Desktop Entry]\nType=Application\nName=Hidden\nExec=h\nCategories=Game;\nNoDisplay=true\n")
    (apps / "steam.desktop").write_text("[Desktop Entry]\nType=Application\nName=Steam\nExec=steam\nCategories=Game;\n")
    # Hyprland, the shell and gamescope, as logs
    log = tmp / "calls.log"
    for name in ("hyprctl", "qs", "gamescope"):
        body = f'#!/bin/sh\necho "{name} $*" >> "{log}"\n'
        if name == "hyprctl":
            body += 'case "$1" in monitors) echo \'[{"focused":true,"width":2560,"height":1440,"scale":1.25}]\';; clients) cat "%s/clients.json" 2>/dev/null || echo "[]";; esac\n' % tmp
        if name == "gamescope":
            body += 'while [ "$1" != "--" ]; do shift; done; shift; exec "$@"\n'
        (fake / name).write_text(body)
        (fake / name).chmod(0o755)
    env = dict(os.environ, HOME=str(home), XDG_RUNTIME_DIR=str(run), XDG_DATA_HOME=str(home / ".local/share"),
               XDG_DATA_DIRS=str(tmp / "none"), PATH=f"{fake}:{os.environ['PATH']}")
    game = lambda *a, **k: subprocess.run([sys.executable, str(GAME), *a], env=env, capture_output=True, text=True, **k)

    games = json.loads(game("list", "--json").stdout)
    ids = [g["id"] for g in games]
    ok(ids == ["desktop:kart.desktop", "steam:620", "desktop:steam.desktop"], f"Steam's games, the apps filed as games and Steam, by name: {ids}")
    ok(next(g for g in games if g["id"] == "desktop:steam.desktop")["source"] == "Launcher", "Steam is on the Launchers tab")
    ok(games[1]["art"].endswith("620_library_600x900.jpg"), "a Steam game has its cover")
    ok(games[0]["icon"] == "kart", "an app has its icon")

    # five games at once, a sixth refused
    a = subprocess.Popen([sys.executable, str(GAME), "run", "--", "sleep", "30"], env=env)
    b = subprocess.Popen([sys.executable, str(GAME), "run", "--", "sleep", "30"], env=env)
    for _ in range(100):
        if len(json.loads(game("state", "--json").stdout)["slots"]) == 2:
            break
        time.sleep(0.1)
    more = [subprocess.Popen([sys.executable, str(GAME), "run", "--", "sleep", "30"], env=env) for _ in range(3)]
    for _ in range(100):
        st = json.loads(game("state", "--json").stdout)
        if len(st["slots"]) == 5 and all("child" in g for g in st["slots"].values()):
            break
        time.sleep(0.1)
    ok(sorted(st["slots"]) == ["1", "2", "3", "4", "5"], f"five games, a slot each: {st}")
    sixth = game("run", "--", "sleep", "1")
    ok(sixth.returncode == 3 and "every slot" in sixth.stderr, "a sixth game waits for a free slot")
    calls = log.read_text()
    ok(all('hyprctl dispatch hl.dsp.focus({ workspace = "%d" })' % n in calls for n in range(1, 6)), "each on its own workspace")
    ok("gamescope -f -W 2560 -H 1440 -w 2560 -h 1440 -- sleep 30" in calls, "a game runs in gamescope at the screen's own pixels, whatever its scale")
    ok("qs ipc call console hide" in calls, "the console steps aside for the game")

    ok(game("focus", "2").returncode == 0 and json.loads(game("state", "--json").stdout)["last"] == "2", "a slot is shown")
    ok(game("focus", "6").returncode == 1, "there is no sixth slot")
    mine = {p_.pid for p_ in more}
    for slot, g_ in list(st["slots"].items()):
        if g_["pid"] in mine:
            game("close", slot)
    for p_ in more:
        p_.wait(timeout=10)
    st = json.loads(game("state", "--json").stdout)
    ok(len(st["slots"]) == 2 and {g_["pid"] for g_ in st["slots"].values()} == {a.pid, b.pid}, "closed, their slots are free")
    ok(sorted(st["slots"]) == ["1", "2"], "the first two are in slots 1 and 2")

    # the game in slot 1 ends: the console comes back over the other one
    log.write_text("")
    first = a if st["slots"]["1"]["pid"] == a.pid else b
    second = b if first is a else a
    game("close", "1")
    first.wait(timeout=10)
    calls = log.read_text()
    ok('workspace = "2"' in calls and "qs ipc call console show" in calls, "a game that ends brings the console back over the other")
    st = json.loads(game("state", "--json").stdout)
    ok(list(st["slots"]) == ["2"] and st["last"] == "2", "its slot is free; the other is the one to go back to")
    log.write_text("")
    ok(game("resume").returncode == 0 and 'workspace = "2"' in log.read_text(), "closing the console goes back to that game")

    game("close", "2")
    second.wait(timeout=10)
    ok(game("resume").returncode == 1, "with no game running there is nothing to go back to")
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "both slots are free again")

    # a launcher (Heroic here): a window of its own, followed with all it starts, ended as a whole
    (fake / "heroic").write_text(f"""#!/bin/sh
setsid sleep 300 &
echo $! >> {tmp}/heroic.kids
sleep 300
""")
    (fake / "heroic").chmod(0o755)
    (apps / "heroic.desktop").write_text("[Desktop Entry]\nType=Application\nName=Heroic Games Launcher\nExec=heroic %U\n")
    ok(next(g_ for g_ in json.loads(game("list", "--json").stdout) if g_["id"] == "desktop:heroic.desktop")["source"] == "Launcher",
       "Heroic is on the Launchers tab")
    lenv = dict(env, AEQUALYN_LAUNCHER_BARE="2")
    clients = tmp / "clients.json"
    def launcher_slot():
        for _ in range(100):
            st_ = json.loads(game("state", "--json").stdout)
            sl = next(((k, v) for k, v in st_["slots"].items() if v["id"] == "desktop:heroic.desktop" and "session" in v), None)
            if sl:
                return sl
            time.sleep(0.1)
        return None, {}
    def dead(pid):
        try:
            with open("/proc/%d/stat" % pid) as f:
                return f.read().rsplit(")", 1)[1].split()[0] == "Z"
        except OSError:
            return True
    def kids():
        return [int(x) for x in (tmp / "heroic.kids").read_text().split()] if (tmp / "heroic.kids").exists() else []
    old = subprocess.Popen([str(fake / "heroic")], env=env, start_new_session=True)   # a copy in the tray
    time.sleep(0.5)
    log.write_text("")
    run_ = subprocess.Popen([sys.executable, str(GAME), "run", "desktop:heroic.desktop"], env=lenv)
    slot, info = launcher_slot()
    ok(slot and info.get("window") and not info.get("handsOver"), f"a launcher takes a slot as a window: {info}")
    ok(old.wait(timeout=10) is not None, "its copy already running (in the tray) is ended first")
    ok("gamescope" not in log.read_text(), "not in gamescope")
    ok(game("run", "desktop:heroic.desktop").returncode == 0 and len(json.loads(game("state", "--json").stdout)["slots"]) == 1,
       "started again it is shown, not a second copy")
    clients.write_text(json.dumps([{"address": "0x9", "class": "heroic", "pid": int(info["session"]), "workspace": {"name": slot}}]))
    for _ in range(50):
        if json.loads(game("state", "--json").stdout)["slots"].get(slot, {}).get("seen"):
            break
        time.sleep(0.1)
    ok(json.loads(game("state", "--json").stdout)["slots"][slot].get("seen"), "its window up: it has shown")
    mine = [int(info["session"])] + kids()[-1:]
    game("close", slot)
    run_.wait(timeout=15)
    ok(all(dead(p_) for p_ in mine), "closed: the launcher and what it started in a session of its own are ended")
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "and its slot is free")
    # its window closed while it stays on in the tray: ended too, the slot free
    run_ = subprocess.Popen([sys.executable, str(GAME), "run", "desktop:heroic.desktop"], env=lenv)
    slot, info = launcher_slot()
    clients.write_text(json.dumps([{"address": "0x9", "class": "heroic", "pid": int(info["session"]), "workspace": {"name": slot}}]))
    time.sleep(2)
    clients.write_text("[]")
    run_.wait(timeout=20)
    ok(dead(int(info["session"])) and all(dead(p_) for p_ in kids()), "its window closed: all of it is ended")
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "and the slot is free")
    clients.unlink()

    # a Steam game: started through Steam, followed by what Steam says it runs (any game, a
    # native one too, whatever its window is called), with time for a first start
    reg = home / ".steam"; reg.mkdir()
    (fake / "steam").write_text(f"""#!/bin/sh
echo "steam $*" >> {log}
[ "$1" = "-silent" ] || exit 0
( sleep 1; printf '"Registry"\\n{{\\n "RunningAppID"\\t\\t"620"\\n}}\\n' > {reg}/registry.vdf
  sleep 3; printf '"Registry"\\n{{\\n "RunningAppID"\\t\\t"0"\\n}}\\n' > {reg}/registry.vdf ) &
exec sleep 30
""")
    (fake / "steam").chmod(0o755)
    log.write_text("")
    senv = dict(env, AEQUALYN_STEAM_POLL="0.3", AEQUALYN_STEAM_WAIT="20")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(GAME), "run", "steam:620"], env=senv, capture_output=True, text=True, timeout=40)
    took = time.time() - t0
    calls = log.read_text()
    ok(r.returncode == 0 and "steam -silent steam://rungameid/620" in calls, "a Steam game starts through Steam: " + r.stderr[-200:])
    ok(3 < took < 15, f"its slot lasts while Steam runs it, with no window of a known name ({took:.1f}s)")
    ok("qs ipc call console show" in calls and "did not start" not in calls, "when it ends, the console comes back")
    subprocess.run(["pkill", "-f", str(fake / "steam")])
    # one that never starts: the console comes back and says so
    (fake / "steam").write_text(f"#!/bin/sh\necho \"steam $*\" >> {log}\nexec sleep 30\n"); (fake / "steam").chmod(0o755)
    (reg / "registry.vdf").write_text('"Registry"\n{\n "RunningAppID"\t\t"0"\n}\n')
    log.write_text("")
    r = subprocess.run([sys.executable, str(GAME), "run", "steam:620"], env=dict(senv, AEQUALYN_STEAM_WAIT="2"),
                       capture_output=True, text=True, timeout=40)
    calls = log.read_text()
    ok(r.returncode == 1 and "qs ipc call console show" in calls and "console sayAbout %1 did not start Portal 2" in calls,
       "a game that never starts brings the console back, saying so")
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "and frees its slot")
    subprocess.run(["pkill", "-f", str(fake / "steam")])
    # X closes every process of a Steam game (Steam marks them), native or Proton
    marked = subprocess.Popen(["sleep", "60"], env=dict(os.environ, SteamAppId="620"))
    other = subprocess.Popen(["sleep", "60"], env=dict(os.environ, SteamAppId="621"))
    (run / "aequalyn/games.json").write_text(json.dumps({"slots": {"1": {"id": "steam:620", "name": "x", "pid": os.getpid()}}}))
    game("close", "1")
    time.sleep(0.3)
    ok(marked.poll() is not None and other.poll() is None, "closing a Steam game ends its processes, and only its own")
    other.kill(); (run / "aequalyn/games.json").write_text("{}")

    # closed before it shows (Steam still updating or compiling): the slot is free at once, and
    # the game Steam brings up after is ended as it comes
    (fake / "steam").write_text(f"#!/bin/sh\necho \"steam $*\" >> {log}\nwhile :; do sleep 1; done\n")
    (fake / "steam").chmod(0o755)
    (reg / "registry.vdf").write_text('"Registry"\n{\n "RunningAppID"\t\t"0"\n}\n')
    log.write_text("")
    slow = subprocess.Popen([sys.executable, str(GAME), "run", "steam:620"], env=senv,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    for _ in range(50):
        st = json.loads(game("state", "--json").stdout)
        if st["slots"]:
            break
        time.sleep(0.1)
    ok(list(st["slots"]) == ["1"] and not st["slots"]["1"].get("seen"), f"a game starting holds its slot: {st}")
    t0 = time.time()
    game("close", "1")
    for _ in range(50):
        if json.loads(game("state", "--json").stdout)["slots"] == {}:
            break
        time.sleep(0.1)
    ok(time.time() - t0 < 3 and json.loads(game("state", "--json").stdout)["slots"] == {},
       "closing a game that has not shown frees its slot at once")
    calls = log.read_text()
    ok("qs ipc call console show" in calls and "did not start" not in calls, "the console comes back, saying nothing failed")
    late = subprocess.Popen(["sleep", "60"], env=dict(os.environ, SteamAppId="620"))
    try:
        late.wait(timeout=5)
    except subprocess.TimeoutExpired:
        late.kill()
    ok(late.returncode is not None and late.returncode < 0, "the game that comes after is ended")
    try:
        slow.wait(timeout=10)
    except subprocess.TimeoutExpired:
        slow.kill()
    ok(slow.returncode == 0 and "Traceback" not in slow.stderr.read(), "and its run ends once it is gone")
    subprocess.run(["pkill", "-f", str(fake / "steam")])
    # one that has shown is followed to its end, and close only ends it
    (run / "aequalyn/games.json").write_text(json.dumps({"slots": {"1": {"id": "steam:620", "name": "x",
                                                                       "pid": os.getpid(), "seen": True}}}))
    ok(game("close", "1").returncode == 0, "closing a game that has shown does not touch its run")
    (run / "aequalyn/games.json").write_text("{}")

    # the game launchers, filed as games or not, and the Minecraft instances of Prism Launcher
    (apps / "org.vinegarhq.Sober.desktop").write_text("[Desktop Entry]\nType=Application\nName=Sober\nExec=sober %u\nIcon=org.vinegarhq.Sober\nCategories=Utility;\n")
    (apps / "minecraft-launcher.desktop").write_text("[Desktop Entry]\nType=Application\nName=Minecraft Launcher\nExec=minecraft-launcher\nIcon=minecraft-launcher\n")
    (apps / "tl.desktop").write_text("[Desktop Entry]\nType=Application\nName=TLauncher\nExec=tlauncher\nCategories=Utility;\n")
    (apps / "fjord-shortcut.desktop").write_text("[Desktop Entry]\nType=Application\nName=Creative\nExec=fjordlauncher -l Creative\nCategories=Game;\n")
    (apps / "prism-shortcut.desktop").write_text("[Desktop Entry]\nType=Application\nName=Survival\nExec=prismlauncher --launch Survival\nCategories=Game;\n")
    prism = home / ".local/share/PrismLauncher"
    (prism / "instances/Survival/minecraft").mkdir(parents=True)
    (prism / "instances/Survival/instance.cfg").write_text("[General]\nInstanceType=OneSix\nname=Survival World\n")
    (prism / "instances/_LAUNCHER_TEMP").mkdir()
    (prism / "instances/_LAUNCHER_TEMP/instance.cfg").write_text("name=temp\n")
    (prism / "instances/empty").mkdir()
    games = {g["id"]: g for g in json.loads(game("list", "--json").stdout)}
    ok(games.get("desktop:org.vinegarhq.Sober.desktop", {}).get("name") == "Roblox (Sober)"
       and games["desktop:org.vinegarhq.Sober.desktop"]["source"] == "Launcher", f"Sober is Roblox, a launcher: {sorted(games)}")
    ok(games.get("desktop:minecraft-launcher.desktop", {}).get("source") == "Launcher", "Minecraft's launcher is listed")
    ok(games.get("desktop:tl.desktop", {}).get("source") == "Launcher" and "desktop:fjord-shortcut.desktop" not in games,
       "a Minecraft launcher is known by its name, whatever its file is called; a fork's shortcut is not listed twice")
    ok(games.get("minecraft:prismlauncher:Survival", {}).get("name") == "Survival World"
       and games["minecraft:prismlauncher:Survival"]["source"] == "Prism Launcher", "a Prism Launcher instance is a game")
    ok(not [g for g in games if g.endswith(("_LAUNCHER_TEMP", ":empty"))] and "desktop:prism-shortcut.desktop" not in games,
       "not its temporary ones, not a folder with no instance, not its shortcut twice")
    ok(not [g for g in games.values() if "dir" in g], "where a game lives is not listed")
    (fake / "prismlauncher").write_text(f'#!/bin/sh\necho "prismlauncher $*" >> "{log}"\n'
                                        f'(cd "{prism}/instances/Survival/minecraft" && setsid sleep 3 >/dev/null 2>&1 &)\nexit 0\n')
    (fake / "prismlauncher").chmod(0o755)
    log.write_text("")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(GAME), "run", "minecraft:prismlauncher:Survival"], env=senv,
                       capture_output=True, text=True, timeout=40)
    took, calls = time.time() - t0, log.read_text()
    ok(r.returncode == 0 and "prismlauncher --launch Survival" in calls, "an instance starts through its launcher: " + r.stderr[-200:])
    ok(2 < took < 10, f"its slot lasts while Minecraft runs from the instance ({took:.1f}s)")

    # a Minecraft launcher that hands itself over: its loader ends, the launcher it started runs,
    # then the game it starts; the slot lasts until the last of them is gone, and not in gamescope
    (fake / "tlauncher").write_text(f'#!/bin/sh\necho "tlauncher $*" >> "{log}"\n'
                                    '(sleep 1; (sleep 2) & sleep 1) >/dev/null 2>&1 &\nexit 0\n')
    (fake / "tlauncher").chmod(0o755)
    log.write_text("")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(GAME), "run", "desktop:tl.desktop"], env=senv,
                       capture_output=True, text=True, timeout=40)
    took, calls = time.time() - t0, log.read_text()
    ok(r.returncode == 0 and "tlauncher" in calls and "gamescope" not in calls, "a hand-off launcher starts as itself: " + r.stderr[-200:])
    ok(3 < took < 12, f"its slot lasts past its loader and its launcher, until the game is gone ({took:.1f}s)")
    ok("qs ipc call console show" in calls and "did not start" not in calls, "then the console comes back")

    # a slot whose game died with the session is free
    (run / "aequalyn/games.json").write_text(json.dumps({"slots": {"1": {"id": "x", "name": "x", "pid": 999999}}}))
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "a game that is gone holds no slot")
    ok(game("run", "steam:abc").returncode != 0, "a Steam id is a number")

    # Lutris and Heroic: their installed games, started through them, followed by the game's directory
    import sqlite3
    lutris = home / ".local/share/lutris"
    (lutris / "coverart").mkdir(parents=True)
    (lutris / "coverart/world.jpg").write_bytes(b"jpg")
    nfs = tmp / "Games/world"; nfs.mkdir(parents=True)
    db = sqlite3.connect(lutris / "pga.db")
    db.executescript("""CREATE TABLE games (id INTEGER PRIMARY KEY, name TEXT, slug TEXT, runner TEXT, installed INTEGER,
                        directory TEXT, configpath TEXT);
        CREATE TABLE categories (id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE games_categories (game_id INTEGER, category_id INTEGER);
        INSERT INTO categories VALUES (1, '.hidden');
        INSERT INTO games_categories VALUES (4, 1);""")
    db.executemany("INSERT INTO games VALUES (?,?,?,?,?,?,?)", [
        (1, "World", "world", "wine", 1, str(nfs), "world-1"), (2, "Gone", "gone", "wine", 0, "", ""),
        (3, "Portal 2", "portal-2", "steam", 1, "", ""), (4, "Secret", "secret", "linux", 1, "/x", "")])
    db.commit(); db.close()
    heroic = home / ".config/heroic"
    (heroic / "legendaryConfig/legendary").mkdir(parents=True); (heroic / "icons").mkdir()
    rl = tmp / "Games/Heroic/rocket"; rl.mkdir(parents=True)
    (heroic / "legendaryConfig/legendary/installed.json").write_text(json.dumps({
        "Sugar": {"title": "Rocket", "install_path": str(rl), "is_dlc": False},
        "dlc1": {"title": "A DLC", "install_path": str(rl), "is_dlc": True}}))
    (heroic / "icons/Sugar.jpg").write_bytes(b"jpg")
    (apps / "Rocket.desktop").write_text("[Desktop Entry]\nType=Application\nName=Rocket\nExec=xdg-open heroic://launch?appName=Sugar&runner=legendary\nCategories=Game;\n")
    games = {g["id"]: g for g in json.loads(game("list", "--json").stdout)}
    ok("lutris:1" in games and games["lutris:1"]["art"].endswith("coverart/world.jpg") and games["lutris:1"]["source"] == "Lutris",
       f"Lutris's installed games, with their covers: {sorted(games)}")
    ok(not {"lutris:2", "lutris:3", "lutris:4"} & set(games), "not one uninstalled, hidden, or Steam's twice")
    ok("heroic:legendary:Sugar" in games and games["heroic:legendary:Sugar"]["art"].endswith("icons/Sugar.jpg")
       and "heroic:legendary:dlc1" not in games, "Heroic's installed games, with their covers, without DLC")
    ok("desktop:Rocket.desktop" not in games and "dir" not in games["lutris:1"], "a launcher's shortcut is not listed twice")
    # the launcher hands the game over and returns; the game runs from its directory a while
    for name in ("lutris", "heroic"):
        (fake / name).write_text(f'#!/bin/sh\necho "{name} $*" >> "{log}"\n'
                                 f'case "$*" in *rungameid*) d="{nfs}";; *) d="{rl}";; esac\n'
                                 '(cd "$d" && setsid sleep 3 >/dev/null 2>&1 &)\nexit 0\n')
        (fake / name).chmod(0o755)
    for gid, called in (("lutris:1", "lutris lutris:rungameid/1"),
                        ("heroic:legendary:Sugar", "heroic --no-gui heroic://launch?appName=Sugar&runner=legendary")):
        log.write_text("")
        t0 = time.time()
        r = subprocess.run([sys.executable, str(GAME), "run", gid], env=senv, capture_output=True, text=True, timeout=40)
        took, calls = time.time() - t0, log.read_text()
        ok(r.returncode == 0 and called in calls, f"{gid} starts through its launcher: {r.stderr[-200:]}")
        ok(2 < took < 10, f"its slot lasts while the game runs, after the launcher is gone ({took:.1f}s)")
        ok("qs ipc call console show" in calls and "did not start" not in calls, "when it ends, the console comes back")
    # X ends the game's processes, and only those
    mine = subprocess.Popen(["sleep", "60"], cwd=rl)
    other = subprocess.Popen(["sleep", "60"], cwd=nfs)
    (run / "aequalyn/games.json").write_text(json.dumps({"slots": {"1": {"id": "heroic:legendary:Sugar", "name": "x",
                                                                       "pid": os.getpid(), "dir": str(rl)}}}))
    game("close", "1")
    time.sleep(0.3)
    ok(mine.poll() is not None and other.poll() is None, "closing a Heroic game ends its processes, and only its own")
    other.kill(); (run / "aequalyn/games.json").write_text("{}")

    # the session's helpers gone (it is ending): the game still frees its slot
    # (gamescope stays the fake one: the host's own would try to open a display)
    only_gs = tmp / "only-gamescope"
    only_gs.mkdir(exist_ok=True)
    (only_gs / "gamescope").symlink_to(fake / "gamescope")
    bare = {k: v for k, v in env.items()
            if k not in ("WAYLAND_DISPLAY", "DISPLAY", "HYPRLAND_INSTANCE_SIGNATURE", "NIRI_SOCKET", "SWAYSOCK")}
    bare["PATH"] = f"{only_gs}:/usr/bin:/bin"
    r = subprocess.run([sys.executable, str(GAME), "run", "--", "true"], env=bare, capture_output=True, text=True, timeout=20)
    ok(r.returncode == 0 and "Traceback" not in r.stderr, "without Hyprland or the shell it ends cleanly: " + r.stderr[-200:])
    ok(json.loads(game("state", "--json").stdout)["slots"] == {}, "and its slot is free")

# the session: its runner, its config, its entry in the greeter
session = (ROOT / "bin/aequalyn-session").read_text()
ok("runner == gaming" in session and 'Hyprland --config "$HOME/.config/aequalyn/gaming/hyprland.lua"' in session,
   "the gaming runner is Hyprland with its own config")
ok('rm -f "$state" "$marker" "$run/aequalyn/gaming"' in session, "the shell's marker goes with the session")
conf = (ROOT / "config/aequalyn/gaming/hyprland.lua").read_text()
ok('hl.env("AEQUALYN_GAMING", "1")' in conf and "aequalyn-pad" in conf and "aequalyn-session-start" in conf,
   "the session starts the shell (as the console) and the controller")
ok("allow_tearing" not in conf and "immediate" not in conf and "vrr" not in conf,
   "no forced tearing or adaptive sync (some drivers take the session down with them)")
ok('match = { class = "^(gamescope|steam_app_.*)$" },\n    fullscreen = true' in conf and 'class = ".*"' not in conf,
   "only games go full screen: Steam's window and dialogs stay windows")
entry = (ROOT / "assets/wayland-sessions/aequalyn-gaming.desktop").read_text()
ok("Exec=/usr/share/aequalyn/bin/aequalyn-session --runner gaming" in entry, "the greeter offers it")
ok('KERNEL=="uinput"' in (ROOT / "assets/udev/71-aequalyn-pad.rules").read_text(), "the controller may make its keyboard")
mig = (ROOT / "migrations/20261201-4.sh").read_text()
ok("aequalyn-gaming.desktop" in mig and "71-aequalyn-pad.rules" in mig and "gamescope python-evdev" in mig,
   "existing installs get the entry, the rule and the packages")
for m in ("20261201-4.sh", "20261201-5.sh"):
    t = (ROOT / "migrations" / m).read_text()
    ok('bash "$root/bin/aequalyn-add-packages"' in t and "exit 3" in t,
       m + ": packages come through aequalyn-add-packages (the databases fetched, the system brought up to date with them)")
    ok("retry_later" in t and "ExecStart=/usr/bin/bash /usr/share/aequalyn/bin/aequalyn-add-packages" in t,
       m + ": what cannot be added now is added at the next start with internet, on any install")
r = subprocess.run(["luac5.4", "-p", str(ROOT / "config/aequalyn/gaming/hyprland.lua")], capture_output=True, text=True) \
    if subprocess.run(["sh", "-c", "command -v luac5.4"], capture_output=True).returncode == 0 else None
ok(r is None or r.returncode == 0, "the config is valid Lua")
start = (ROOT / "bin/aequalyn-session-start").read_text()
ok('elif [[ ${AEQUALYN_GAMING:-} == 1 ]]; then' in start and 'pkill -u "$UID" -x hypridle' in start,
   "the gaming session has no idle lock or suspend (a controller is no input to hypridle)")
# the shell runs aequalyn-idle again on every settings reload: it must not bring hypridle back
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    (t / "bin").mkdir()
    (t / "bin/hypridle").write_text("#!/bin/sh\ntouch \"$HOME/started\"\n")
    (t / "bin/hypridle").chmod(0o755)
    env = {**os.environ, "HOME": str(t), "XDG_CONFIG_HOME": str(t / "cfg"), "XDG_STATE_HOME": str(t / "state"),
           "PATH": f"{t / 'bin'}:{os.environ['PATH']}", "AEQUALYN_GAMING": "1"}
    subprocess.run([str(ROOT / "bin/aequalyn-idle")], env=env, capture_output=True, timeout=10)
    time.sleep(0.3)
    ok(not (t / "started").exists(), "aequalyn-idle starts no hypridle in the gaming session")
ok('${AEQUALYN_GAMING:-} != 1 ]] && command -v aequalyn-hyprbars' in start, "its games get no titlebars")
pad = (ROOT / "bin/aequalyn-pad").read_text()
ok("console-open" in pad and "BTN_MODE" in pad and '"console", "toggle"' in pad, "the Guide button opens the console; the rest only while it is open")
# the controller, where python-evdev is installed: keys only while the console is open
try:
    import importlib.util, types
    from importlib.machinery import SourceFileLoader
    import evdev  # noqa: F401
except ImportError:
    evdev = None
if evdev:
    with tempfile.TemporaryDirectory() as run:
        os.environ["XDG_RUNTIME_DIR"] = run
        loader = SourceFileLoader("pad", str(ROOT / "bin/aequalyn-pad"))
        pad = importlib.util.module_from_spec(importlib.util.spec_from_loader("pad", loader))
        loader.exec_module(pad)
        E, sent = pad.E, []
        kb = types.SimpleNamespace(write=lambda t, c, v: sent.append((c, v)), syn=lambda: None)
        p = pad.Pads.__new__(pad.Pads); p.reset(); p.kb, p.wtype = kb, None
        dev = types.SimpleNamespace(path="/dev/input/event9", absinfo=lambda c: types.SimpleNamespace(min=-32768, max=32767))
        ev = lambda t, c, v: types.SimpleNamespace(type=t, code=c, value=v)
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1))
        ok(sent == [], "a game has the controller: nothing is typed")
        os.makedirs(run + "/aequalyn"); open(run + "/aequalyn/console-open", "w").close()
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 0))
        ok(sent == [(E.KEY_ENTER, 1), (E.KEY_ENTER, 0)], "A is Enter in the console")
        sent.clear(); p.event(dev, ev(E.EV_ABS, E.ABS_X, 30000)); p.event(dev, ev(E.EV_ABS, E.ABS_X, 31000))
        ok(sent == [(E.KEY_RIGHT, 1), (E.KEY_RIGHT, 0)], "the stick moves once, not with every wobble")
        sent.clear(); p.held[E.KEY_RIGHT] = 0; p.repeat()
        ok(sent == [(E.KEY_RIGHT, 1), (E.KEY_RIGHT, 0)], "a held direction repeats")
        p.held.clear(); p.event(dev, ev(E.EV_ABS, E.ABS_X, 0))
        inp = open(run + "/aequalyn/input").read().split()
        ok(inp[0] == "pad" and abs(float(inp[1]) - time.time()) < 5, "the controller's use is told to the shell")

        # the on-screen keyboard: Y opens it, the controller moves on it and types
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_NORTH, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_NORTH, 0))
        osk = json.load(open(run + "/aequalyn/osk.json"))
        ok(osk["open"] and osk["rows"][1][0]["label"] == "q" and sent == [], "Y opens the keyboard, on q, typing nothing")
        p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_RIGHT, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_RIGHT, 0))
        ok(json.load(open(run + "/aequalyn/osk.json"))["col"] == 1 and sent == [], "the D-pad moves on the keyboard, not in the app")
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1))
        ok(sent == [(E.KEY_W, 1), (E.KEY_W, 0)], "A types the key chosen")
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_TL, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1))
        ok(sent == [(E.KEY_LEFTSHIFT, 1), (E.KEY_W, 1), (E.KEY_W, 0), (E.KEY_LEFTSHIFT, 0), (E.KEY_W, 1), (E.KEY_W, 0)],
           "LB makes the next letter a capital, once")
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_SELECT, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_WEST, 1))
        ok(sent == [(E.KEY_BACKSPACE, 1), (E.KEY_BACKSPACE, 0), (E.KEY_SPACE, 1), (E.KEY_SPACE, 0)], "Select erases, X is a space")
        p.osk["row"], p.osk["col"] = 3, 10  # erase, at the end of the fourth row
        p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_DOWN, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_DOWN, 0))
        ok(p.rows()[p.osk["row"]][p.osk["col"]]["label"] == "Done", "down goes to the nearest key of the next row")
        p.command("osk press 0 3")
        ok(sent[-2:] == [(E.KEY_4, 1), (E.KEY_4, 0)], "a click on a key types it too")
        p.event(dev, ev(E.EV_KEY, E.BTN_TR, 1)); p.command("osk press 0 1")
        ok(sent[-4:] == [(E.KEY_LEFTSHIFT, 1), (E.KEY_2, 1), (E.KEY_2, 0), (E.KEY_LEFTSHIFT, 0)], "RB brings the symbols")
        os.remove(run + "/aequalyn/console-open"); p.repeat()
        ok(not json.load(open(run + "/aequalyn/osk.json"))["open"], "a game takes the screen: the keyboard goes")

        # an app has the screen: a text field brings the keyboard, the controller types on it
        cycled = []; p.cycle = cycled.append
        p.osk.update(symbols=False, shift=False, row=1, col=0)
        p.field(True); p.clicked()
        ok(not p.osk["open"], "a game's text field brings no keyboard")
        open(run + "/aequalyn/console-apps", "w").close()
        p.field(False); p.field(True)
        ok(not p.osk["open"], "a page putting the cursor in a field as it loads brings no keyboard")
        p.clicked()
        ok(json.load(open(run + "/aequalyn/osk.json"))["open"], "A on an app's text field brings the keyboard")
        p.repeat()
        ok(p.osk["open"], "the keyboard stays over the app")
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 0))
        ok(sent == [(E.KEY_Q, 1), (E.KEY_Q, 0)], "A types into the app")
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_START, 1))
        ok(sent == [(E.KEY_ENTER, 1), (E.KEY_ENTER, 0)], "Start sends what was typed")
        p.event(dev, ev(E.EV_KEY, E.BTN_TL, 1))
        ok(cycled == [] and p.osk["shift"], "LB is Shift on the keyboard, not the previous app")
        # what the keyboard types into an app goes to its text field itself, not as keys
        import socket as _so
        _a, _b = _so.socketpair()
        given = []
        class FakeFields:
            serial, active = 0, True
            def fileno(self): return _a.fileno()
            def changes(self):
                try: _a.recv(64)
                except BlockingIOError: raise
                self.serial += 1; return []
            def commit(self, t): given.append(t); return True
        _a.setblocking(False)
        p.fields = FakeFields(); p.osk["shift"] = False
        sent.clear(); p.type_text("a")
        ok(given == ["a"] and sent == [], "text goes to the app's text field itself, not as keys")
        _b.send(b"."); t0 = time.monotonic(); p.type_text(" ")
        ok(given == ["a", " "] and time.monotonic() - t0 < 0.1, "the field answered: the next piece (a space) goes at once")
        t0 = time.monotonic(); p.type_text("b")
        ok(given == ["a", " ", "b"] and time.monotonic() - t0 >= 0.15,
           "one pressed before the field answered waits for it a moment, then goes anyway")
        open(run + "/aequalyn/console-open", "w").close(); os.remove(run + "/aequalyn/console-apps")
        p.type_text("c")
        ok(given == ["a", " ", "b"] and sent == [(E.KEY_C, 1), (E.KEY_C, 0)], "in the console it is typed as keys")
        os.remove(run + "/aequalyn/console-open"); open(run + "/aequalyn/console-apps", "w").close()
        p.fields = None; p.osk["shift"] = True; _a.close(); _b.close()
        p.osk["shift"] = False; p.field(False)
        ok(not json.load(open(run + "/aequalyn/osk.json"))["open"], "the field lets the keyboard go: it goes")
        p.event(dev, ev(E.EV_KEY, E.BTN_TR, 1))
        ok(cycled == ["next"], "without the keyboard RB is the next app")
        p.event(dev, ev(E.EV_KEY, E.BTN_NORTH, 1)); p.field(False)
        ok(p.osk["open"], "Y brings the keyboard over an app, and a field letting go does not take it")
        p.event(dev, ev(E.EV_KEY, E.BTN_NORTH, 1))
        ok(not p.osk["open"], "Y takes it away")
        p.event(dev, ev(E.EV_KEY, E.BTN_NORTH, 1)); sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_EAST, 1))
        ok(not p.osk["open"] and sent == [], "B (Circle) closes it too, erasing nothing")
        p.field(True); p.clicked(); os.remove(run + "/aequalyn/console-apps"); p.repeat()
        ok(not p.osk["open"], "a game takes the screen from the app: the keyboard goes")

        # over an app the controller is a pointer: a click on a text field brings the keyboard
        moved = []
        p.mouse = types.SimpleNamespace(write=lambda t, c, v: moved.append((t, c, v)), syn=lambda: None)
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1))
        ok(moved == [], "no pointer while a game has the screen")
        open(run + "/aequalyn/console-apps", "w").close()
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1))
        ok(moved == [(E.EV_KEY, E.BTN_LEFT, 1)] and sent == [], "A presses the pointer's button over an app")
        p.field(False); p.field(True)
        ok(not p.osk["open"] and p.look_at > 0, "the field takes the keyboard: a moment later it is looked at")
        p.look_at = time.monotonic() - 0.01; p.repeat()
        ok(p.osk["open"], "the text field clicked brings the keyboard")
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 0))
        ok(moved[-1] == (E.EV_KEY, E.BTN_LEFT, 0) and sent == [], "letting A go lets the button go, the keyboard up or not")
        p.event(dev, ev(E.EV_ABS, E.ABS_X, 32767))
        ok(p.osk["col"] == 1 and not any(m[0] == E.EV_REL for m in moved), "with the keyboard up the stick moves on it")
        p.event(dev, ev(E.EV_ABS, E.ABS_X, 0)); p.osk_toggle(False); moved.clear()
        p.field(False); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 0))
        p.look_at = time.monotonic() - 0.01; p.repeat()
        ok(not p.osk["open"], "A on anything but a text field brings no keyboard")
        moved.clear()
        p.event(dev, ev(E.EV_ABS, E.ABS_X, 32767)); p.event(dev, ev(E.EV_ABS, E.ABS_RY, -32768))
        ok(p.gliding() and p.held == {}, "the left stick leans: the pointer moves, no arrows")
        p.glided = time.monotonic() - 0.04; p.repeat()
        xs = [m[2] for m in moved if m[:2] == (E.EV_REL, E.REL_X)]
        ws = [m[2] for m in moved if m[:2] == (E.EV_REL, E.REL_WHEEL)]
        ok(xs and 40 <= xs[0] <= 60 and not any(m[:2] == (E.EV_REL, E.REL_Y) for m in moved), f"the pointer goes right, at its speed: {xs}")
        ok(ws == [] and p.rest[2] > 0.4, "the right stick scrolls up, a notch at a time")
        p.event(dev, ev(E.EV_ABS, E.ABS_X, 0)); p.event(dev, ev(E.EV_ABS, E.ABS_RY, 0))
        ok(not p.gliding(), "the sticks back in the middle: it stops")
        moved.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_WEST, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_WEST, 0))
        ok(moved == [(E.EV_KEY, E.BTN_RIGHT, 1), (E.EV_KEY, E.BTN_RIGHT, 0)], "X is a right click")
        sent.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_EAST, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_DOWN, 1)); p.event(dev, ev(E.EV_KEY, E.BTN_DPAD_DOWN, 0))
        ok(sent == [(E.KEY_ESC, 1), (E.KEY_ESC, 0), (E.KEY_DOWN, 1), (E.KEY_DOWN, 0)], "B is Escape, the D-pad the arrows")
        moved.clear(); p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 1)); os.remove(run + "/aequalyn/console-apps"); p.repeat()
        ok(moved == [(E.EV_KEY, E.BTN_LEFT, 1), (E.EV_KEY, E.BTN_LEFT, 0)], "a game takes the screen mid-press: the button goes up")
        p.event(dev, ev(E.EV_KEY, E.BTN_SOUTH, 0))

        # the input method's messages, as a compositor sends them
        import socket, struct
        a, b = socket.socketpair()
        f = pad.Fields.__new__(pad.Fields)
        f.sock, f.buf, f.next, f.out = a, b"", 3, []
        f.seat = f.manager = f.im = None
        f.pending = f.active = f.fresh = False
        f.serial = 0
        f.registry = 2
        msg = lambda o, op, body=b"": struct.pack("<II", o, ((8 + len(body)) << 16) | op) + body
        def glob(n, iface):
            s = iface.encode() + b"\0"
            return msg(2, 0, struct.pack("<II", n, len(s)) + s + b"\0" * (-len(s) % 4) + struct.pack("<I", 1))
        whole = glob(1, "wl_seat") + glob(2, "zwp_input_method_manager_v2") + msg(5, 0) + msg(5, 5)
        b.sendall(whole[:13]); a.setblocking(False)
        ok(f.changes() == [], "half a message waits for the rest")
        b.sendall(whole[13:])
        ok(f.changes() == [True] and f.im == 5, "a field taking the keyboard is told")
        b.sendall(msg(5, 3, b"\0" * 4) + msg(5, 5))
        ok(f.changes() == [], "a field's changes are not a new field")
        ok(f.serial == 2 and f.commit("a b"), "a field that has the keyboard is given text")
        got = b.recv(4096)
        body = b"a b\0"
        ok(got.endswith(msg(5, 0, struct.pack("<I", len(body)) + body) + msg(5, 3, struct.pack("<I", 2))),
           "as the text itself (spaces too), then a commit answering the field's last word")
        b.sendall(msg(5, 1) + msg(5, 5))
        ok(f.changes() == [False], "the field letting it go is told")
        b.sendall(msg(5, 6))
        try:
            f.changes(); ok(False, "another input method on the seat stops it")
        except OSError:
            pass
        a.close(); b.close()
# the screens: the apps on another screen, when there is one; five apps at once
import importlib.util as _ilu
from importlib.machinery import SourceFileLoader as _SFL
_l = _SFL("aequalyn_game", str(GAME))
g = _ilu.module_from_spec(_ilu.spec_from_loader("aequalyn_game", _l)); _l.exec_module(g)
two = [{"name": "DP-1", "width": 2560, "height": 1440, "refreshRate": 144}, {"name": "HDMI-A-1", "width": 1920, "height": 1080, "refreshRate": 60}]
one = two[:1]
conf = {"screen": "", "mirror": False, "split": True}
lua = g.screens_lua(two, conf)
ok('for n = 1, 6 do pcall(hl.workspace_rule, { workspace = tostring(n), persistent = true, monitor = "DP-1" })' in lua
   and 'workspace = "7", persistent = true, monitor = "HDMI-A-1"' in lua, "split: the games and the console on one screen, the apps on the other")
ok('workspace = "7", persistent = true, monitor = "DP-1"' in g.screens_lua(one, conf), "one screen: the apps stay with the console")
ok('workspace = "7", persistent = true, monitor = "DP-1"' in g.screens_lua(two, dict(conf, split=False)), "not split: the same as one screen")
ok(g.apps_screen(two, dict(conf, mirror=True)) == "" and g.apps_screen(two, dict(conf, screen="HDMI-A-1")) == "DP-1",
   "mirrored there is no other screen; the apps go to whichever is not the console's")
calls_, wins_ = [], []
g.dispatch = calls_.append
g.quiet = lambda cmd: calls_.append(" ".join(cmd))
g.monitors_all = lambda: two
g.gaming_conf = lambda: dict(conf)
g.windows_of = lambda pred: [c for c in wins_ if pred(c)]
g.entry_of = lambda i: {"Name": i, "Exec": i}
g.exec_of = lambda i: ["true"]
win = lambda n, cls, ws: {"address": "0x%x" % n, "class": cls, "title": cls, "workspace": {"name": ws}, "mapped": True}
wins_[:] = [win(1, "firefox", "7"), win(2, "discord", "7"), win(3, "spotify", "6"), win(4, "steam", "6"),
            win(5, "aequalyn-console-terminal", "6"), win(6, "steam_app_620", "6"), win(7, "firefox", "7")]
ok([a["class"] for a in g.open_apps()] == ["firefox", "discord", "spotify"], "the apps open: one each, never Steam, the terminal or a game")
ok(g.apps_ws() == "7", "split with two screens: the apps' own workspace")
g.subprocess = type("S", (), {"Popen": staticmethod(lambda *a, **k: calls_.append("started")), "DEVNULL": None})
calls_.clear(); ok(g.open_app("kodi.desktop") == 0 and 'hl.dsp.focus({ workspace = "7" })' in calls_ and "started" in calls_,
                   "an app opens on the other screen")
wins_ += [win(8, "kodi", "7"), win(9, "gimp", "7")]
calls_.clear(); ok(g.open_app("vlc.desktop") == 4 and "started" not in calls_ and any("Five apps" in c for c in calls_),
                   "a sixth app waits for one to close")
calls_.clear(); ok(g.open_app("firefox.desktop") == 0 and any("address:0x1" in c for c in calls_), "an app open already is shown")
calls_.clear(); ok(g.open_app("steam.desktop") == 0 and 'hl.dsp.focus({ workspace = "6" })' in calls_, "Steam stays on the console's screen")
calls_.clear(); ok(g.window("close", "0x2") == 0 and calls_ == ['hl.dsp.window.close({ window = "address:0x2" })'], "an app is closed from the Playing tab")
ok(g.window("close", "0x4") == 1, "only an app's window")
try:
    g.window("focus", "0x1; rm"); ok(False, "an address is checked")
except SystemExit:
    pass
g.gaming_conf = lambda: dict(conf, split=False)
ok(g.apps_ws() == "6", "not split: the console's workspace")

# the update looks for the controller reader under `set -Eeuo pipefail`: outside the gaming
# session there is none, and that must not stop the update (it once did, as "restarting the shell")
upd = (ROOT / "bin/aequalyn-update").read_text()
line = next((l.strip() for l in upd.splitlines() if l.strip().startswith("_pad=$(pgrep")), "")
r = subprocess.run(["bash", "-c", 'set -Eeuo pipefail; RUN_UID=999999; trap "echo TRAPPED" ERR; ' + line + '; echo "pad=[$_pad]"'],
                   capture_output=True, text=True)
ok(line != "" and r.returncode == 0 and "TRAPPED" not in r.stdout and "pad=[]" in r.stdout,
   "the update goes on when no controller reader runs")
print("gaming:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)

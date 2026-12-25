-- Aequalyn Gaming -- the Hyprland configuration of the gaming session.
--
-- Started by `aequalyn-session --runner gaming` (the greeter's "Aequalyn Gaming"). It shares
-- the desktop's screens, look, colours, environment and input (the files under
-- ~/.config/hypr), and replaces the rest: no bar, dock or tiling, a full-screen console
-- (the shell's console plugin) and games that each run in gamescope, full screen, on a
-- workspace of their own (aequalyn-game): five at once, 1 to 5, the console over them on 6,
-- the apps on 6 too, or on 7 on another screen when they are put there.
--
-- Updates replace this file. Your own changes go in ~/.config/aequalyn/gaming-user.lua,
-- loaded last.

hl.config({ debug = { enable_stdout_logs = 1 } })

local HOME = os.getenv("HOME") or ""

local function load(path, optional)
    if optional and not io.open(path, "r") then return end
    local ok, err = pcall(dofile, path)
    if not ok then print("[aequalyn-gaming] could not load " .. path .. ": " .. tostring(err)) end
end

-- what the desktop has: screens, look, colours, environment, keyboard and pointer
hl.monitor({ output = "", mode = "preferred", position = "auto", scale = 1 })
pcall(dofile, HOME .. "/.config/hypr/monitors.lua")
-- then the gaming session's own: every screen at scale 1, the console and the games on the
-- screen picked in its settings, or every screen showing it (aequalyn-game screen writes it)
load(HOME .. "/.config/aequalyn/gaming-screens.lua", true)
load(HOME .. "/.config/hypr/aequalyn/look.lua")
load(HOME .. "/.config/hypr/aequalyn/colors.lua")
load(HOME .. "/.config/hypr/environment.lua")
load(HOME .. "/.config/hypr/input.lua")
hl.env("AEQUALYN_GAMING", "1")   -- the shell shows the console, not the desktop

-- a console, not a desktop: no gaps or borders around a game. Tearing and adaptive sync stay
-- as Hyprland has them by default (off): forced on, some graphics drivers take the whole
-- session down the moment a game's window comes up.
local ok_border, border = pcall(hl.get_config, "general.border_size")
_G.aequalyn_gaming = { border = ok_border and border or 0 }   -- for an app's window, when it is live
pcall(hl.config, {
    general = { gaps_in = 0, gaps_out = 0, border_size = 0 },
    decoration = { rounding = 0 },
    misc = { disable_hyprland_logo = true, disable_splash_rendering = true },
})
load(HOME .. "/.config/hypr/aequalyn/borders.lua", true)   -- live window borders, on apps only
-- the pointer is for the mouse: it hides while the controller or the keyboard is used
-- (the controller types through a keyboard), and comes back when the mouse moves
pcall(hl.config, { cursor = { inactive_timeout = 3, hide_on_key_press = true } })

-- the five game slots, the console's own workspace under them (6) and the apps' own (7),
-- which aequalyn-game screen puts on another screen when the apps are put there
for n = 1, 7 do
    pcall(hl.workspace_rule, { workspace = tostring(n), persistent = true })
end

-- the games full screen: Steam's (steam_app_<id>) and every one run in gamescope. Not every
-- window: Steam's own window and its dialogs (sign in, install, Proton's first start) stay
-- windows, so the console can tell them from a game and they never cover one.
pcall(hl.window_rule, {
    name = "aequalyn-gaming-fullscreen",
    match = { class = "^(gamescope|steam_app_.*)$" },
    fullscreen = true,
})
-- Minecraft full screen too, whichever launcher starts it (Prism, PolyMC, MultiMC, the official
-- one, ...): the game's window is named after it ("Minecraft", "Minecraft* 1.21.1", "Lunar
-- Client 1.20.4 ..."), the launchers' windows are not, so they stay windows.
pcall(hl.window_rule, {
    name = "aequalyn-gaming-minecraft",
    match = { title = "^(Minecraft\\*?( [0-9].*)?|Lunar Client \\(?[0-9].*)$" },
    fullscreen = true,
})
pcall(hl.window_rule, {
    name = "aequalyn-gaming-minecraft-class",
    match = { class = "^(Minecraft\\*?( [0-9].*)?)$" },
    fullscreen = true,
})
-- the console's terminal (Settings, then Terminal) floats; the console then puts it exactly in
-- the right part of its Settings tab (this is where it shows until then)
pcall(hl.window_rule, {
    name = "aequalyn-gaming-terminal",
    match = { class = "^aequalyn-console-terminal$" },
    float = true,
    suppress_event = "maximize fullscreen",   -- a lone window is maximized otherwise
    border_size = 0,
    size = "monitor_w*0.5 monitor_h*0.65",
    move = "monitor_w*0.46 monitor_h*0.17",
})
hl.layer_rule({ name = "aequalyn-gaming-console", match = { namespace = "aequalyn-console" }, no_anim = true })

-- the session's start: the same glue as the desktop's (the shell, under its watchdog),
-- then the controller, which drives the console
hl.on("hyprland.start", function()
    hl.exec_cmd("dbus-update-activation-environment --systemd WAYLAND_DISPLAY XDG_CURRENT_DESKTOP XDG_SESSION_TYPE")
    hl.exec_cmd("systemctl --user import-environment WAYLAND_DISPLAY XDG_CURRENT_DESKTOP")
    hl.exec_cmd("gnome-keyring-daemon --start --components=secrets,pkcs11,ssh")
    hl.exec_cmd("bash " .. HOME .. "/.local/bin/aequalyn-session-start")
    hl.exec_cmd("python3 " .. HOME .. "/.local/bin/aequalyn-pad")
    -- the screens as they are now (one plugged in since, a first start): rewritten and
    -- reloaded only when that changes anything
    hl.exec_cmd("python3 " .. HOME .. "/.local/bin/aequalyn-game screen --apply")
end)
-- a screen plugged in or out: the same
pcall(hl.on, "monitor.added", function() hl.exec_cmd("python3 " .. HOME .. "/.local/bin/aequalyn-game screen --apply") end)
pcall(hl.on, "monitor.removed", function() hl.exec_cmd("python3 " .. HOME .. "/.local/bin/aequalyn-game screen --apply") end)

-- keys, for a keyboard next to the controller. The Guide button does the same as Super + Tab.
local M = "SUPER"
hl.bind(M .. " + TAB",      hl.dsp.exec_cmd("qs ipc call console toggle"))
hl.bind(M .. " + ESCAPE",   hl.dsp.exec_cmd("qs ipc call console toggle"))
for n = 1, 5 do
    hl.bind(M .. " + " .. n, hl.dsp.exec_cmd("python3 " .. HOME .. "/.local/bin/aequalyn-game focus " .. n))
end
hl.bind(M .. " + Q",        hl.dsp.window.close())
hl.bind(M .. " + COMMA",    hl.dsp.exec_cmd("qs ipc call aequalyn settings"))
hl.bind(M .. " + SHIFT + E", hl.dsp.exec_cmd("bash " .. HOME .. "/.local/bin/aequalyn-logout"))
for _, b in ipairs({
    { "XF86AudioRaiseVolume",  "wpctl set-volume -l 1 @DEFAULT_AUDIO_SINK@ 5%+" },
    { "XF86AudioLowerVolume",  "wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-" },
    { "XF86AudioMute",         "wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle" },
    { "XF86MonBrightnessUp",   "brightnessctl set 5%+" },
    { "XF86MonBrightnessDown", "brightnessctl set 5%-" },
}) do
    hl.bind(b[1], hl.dsp.exec_cmd(b[2]), { locked = true, repeating = true })
end

load(HOME .. "/.config/aequalyn/gaming-user.lua", true)

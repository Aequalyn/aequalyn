------------------------------------------------------------------ environment
-- The display manager starts Hyprland with a base PATH that omits ~/.local/bin.
-- Keybinds call the aequalyn-* helpers by name, so add it here or every such
-- bind (Print, XF86SelectiveScreenshot, aequalyn-lock, ...) fails silently.
local HOME_DIR = os.getenv("HOME") or ""
local USER_BIN = HOME_DIR .. "/.local/bin"
local SHARE_BIN = "/usr/share/aequalyn/bin"
local CURRENT_PATH = os.getenv("PATH") or ""
-- ~/.local/bin first, then the packaged /usr/share/aequalyn/bin: the display
-- manager may ship helpers in the system copy ahead of the user's, and a
-- stale system copy must not shadow the current one install.sh /
-- aequalyn-update wrote (aequalyn-session-start enforces the same order).
local rest = {}
for part in (CURRENT_PATH .. ":"):gmatch("(.-):") do
    if part ~= "" and part ~= USER_BIN and part ~= SHARE_BIN then
        rest[#rest + 1] = part
    end
end
local new_path = USER_BIN .. ":" .. SHARE_BIN
if #rest > 0 then new_path = new_path .. ":" .. table.concat(rest, ":") end
if new_path ~= CURRENT_PATH then hl.env("PATH", new_path) end

-- Java knows few window managers by name; under any other its windows stay empty or offset
hl.env("_JAVA_AWT_WM_NONREPARENTING", "1")
hl.env("XCURSOR_SIZE", "24")
hl.env("HYPRCURSOR_SIZE", "24")
hl.env("XDG_CURRENT_DESKTOP", "Hyprland")
-- Drop a socket inherited from an earlier niri login, so nothing started from
-- here mistakes this session for niri.
hl.env("NIRI_SOCKET", "")
hl.env("XDG_SESSION_TYPE", "wayland")
hl.env("QT_QPA_PLATFORMTHEME", "qt6ct")
-- Aequalyn FM serves every app's Open/Save dialog through the portal; GTK 3
-- only asks the portal when this is set
hl.env("GTK_USE_PORTAL", "1")
hl.env("GTK_THEME", "adw-gtk3-dark")
hl.env("XCURSOR_THEME", "Bibata-Modern-Ice")


-- Aequalyn: apps the right size at any screen scale.
--
-- A screen scaled below 1 (0.75, 0.5) shows more, but everything on it is drawn smaller than
-- its own pixels. Wayland apps started from the desktop are scaled back up by aequalyn-launch;
-- X11 apps (through XWayland) would be drawn at scale 1 and shrunk, which blurs their text.
-- With a screen below 1, XWayland draws at the screen's own pixels instead: sharp, and the
-- size the app was made for. At 1 and above nothing changes here (aequalyn-launch starts
-- Chromium and Electron apps on Wayland there, which keeps them sharp). This runs when the
-- config loads; Monitor Manager does the same when it changes a scale live.
--
-- Updates replace this file; your own settings go in user.lua.

local function lowest_scale()
    local path = (os.getenv("HOME") or "") .. "/.config/hypr/monitors.lua"
    local f = io.open(path, "r")
    if not f then return 1 end
    local text = f:read("*a")
    f:close()
    local low = 1
    for s in text:gmatch("scale%s*=%s*([%d%.]+)") do
        local n = tonumber(s)
        if n and n > 0 and n < low then low = n end
    end
    return low
end

if lowest_scale() < 1 then
    pcall(hl.config, { xwayland = { force_zero_scaling = true } })
end

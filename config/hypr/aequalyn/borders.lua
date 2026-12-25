-- aequalyn/borders.lua -- live window borders (Control Center, Window look).
--
-- Hyprland can turn a border's gradient round by itself (the "borderangle" animation). What to
-- do is in $XDG_RUNTIME_DIR/aequalyn/window-border.lua, written by aequalyn-window-border,
-- which then calls _G.aequalyn_borders.load(); a config reload reads it again here.
--
--   flow  the border's own gradient turns
--   run   the border's first colour, with a light that goes round
--
-- Loaded before user.lua, so what is set there wins.

local B = {}
_G.aequalyn_borders = B

local CONFIG = "general.col.active_border"
local FILE = (os.getenv("XDG_RUNTIME_DIR") or "") .. "/aequalyn/window-border.lua"
local ours, theirs, console   -- the gradient set here, the one it stands in for, the console's rule

local function gradient()
  local ok, value = pcall(hl.get_config, CONFIG)
  if not ok or type(value) ~= "table" or type(value.colors) ~= "table" then return nil end
  local colors = {}
  for _, c in ipairs(value.colors) do
    local alpha, rgb = tostring(c):match("^0[xX](%x%x)(%x%x%x%x%x%x)$")
    if rgb then colors[#colors + 1] = (rgb .. alpha):lower() end
  end
  if #colors == 0 then return nil end
  return { colors = colors, angle = tonumber(value.angle) or 0 }
end

local function same(a, b)
  return a and b and table.concat(a.colors, " ") == table.concat(b.colors, " ")
end

local function set(g)
  local colors = {}
  for i, c in ipairs(g.colors) do colors[i] = "rgba(" .. c .. ")" end
  pcall(hl.config, { general = { col = { active_border = { colors = colors, angle = g.angle } } } })
end

-- halfway to white
local function lighter(c, by)
  return (c:sub(1, 6):gsub("%x%x", function(h)
    local v = tonumber(h, 16)
    return string.format("%02x", math.floor(v + (255 - v) * by + 0.5))
  end)) .. c:sub(7, 8)
end

local function wanted()
  local ok, w = pcall(dofile, FILE)
  if not ok or type(w) ~= "table" or (w.move ~= "flow" and w.move ~= "run") then return nil end
  return { move = w.move, turn = math.max(1, math.min(10, tonumber(w.turn) or 6)), rest = w.rest == true }
end

function B.load()
  local w = wanted()
  -- the gradient as it is without this
  local now = gradient()
  if now and not same(now, ours) then theirs = now end
  ours = nil
  local g = theirs
  if w and g then
    local first = g.colors[1]
    if w.move == "run" then
      g = { colors = { first, first, first, first, lighter(first, 0.8) }, angle = g.angle }
    elseif #g.colors < 2 then
      g = { colors = { first, lighter(first, 0.55) }, angle = g.angle }
    end
    ours = g
  end
  if g and not same(g, now) then set(g) end

  -- Hyprland only repeats the turn of windows that opened with the animation on. So it is on
  -- while nothing moves too, as one turn too short to be drawn: windows already open join in
  -- as soon as they are focused.
  pcall(hl.curve, "aequalyn-even", { type = "bezier", points = { { 0, 0 }, { 1, 1 } } })
  local moving = w and not w.rest
  pcall(hl.animation, {
    leaf = "borderangle", enabled = true, bezier = "aequalyn-even",
    speed = moving and w.turn * 10 or 0.01, style = moving and "loop" or "once",
  })

  -- the gaming session has no borders; its apps (workspaces 6 and 7, never a game) get one
  if _G.aequalyn_gaming then
    local size = tonumber(_G.aequalyn_gaming.border) or 0
    if w and not console then
      console = {}
      for _, n in ipairs({ "6", "7" }) do
        local ok, rule = pcall(hl.window_rule, {
          name = "aequalyn-live-border-" .. n, match = { workspace = n }, border_size = size })
        if ok then console[#console + 1] = rule end
      end
    end
    for _, rule in ipairs(console or {}) do pcall(function() rule:set_enabled(w ~= nil) end) end
  end
end

pcall(B.load)
return B

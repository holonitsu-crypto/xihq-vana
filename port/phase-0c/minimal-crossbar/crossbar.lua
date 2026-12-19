-- Phase 0C minimal crossbar visual proof.
--
-- The visual layer is deliberately independent from the existing Pad Bars mod.
-- It uses Vana HUD primitives and native spell/ability/item icons.
--
-- Physical button ordering matches the audited Pad Bars order:
--   up, right, down, left, y, b, a, x
--
-- Eight sets are available. Each set has left and right action sides.
-- This is a proof profile, not the final 48-slot production crossbar.

local actions = require("actions")

local M = {}

local BUTTONS = {
  "up",
  "right",
  "down",
  "left",
  "y",
  "b",
  "a",
  "x",
}

local LABELS = {
  up = "UP",
  right = "RIGHT",
  down = "DOWN",
  left = "LEFT",
  y = "Y",
  b = "B",
  a = "A",
  x = "X",
}

local state = {
  hud_visible = true,
  set = 1,
  side = "none",
  active_chord = "none",
  double_tap = "none",
  last_action = "none",
  last_error = nil,
  dispatch_count = 0,
  duplicate_count = 0,
  proof_count = 0,
}

local function default_binding()
  return {
    kind = "none",
    id = nil,
    target = nil,
    label = "",
  }
end

local function default_set()
  local result = {
    left = {},
    right = {},
    lt_rt = {},
    rt_lt = {},
    double_lt = {},
    double_rt = {},
  }

  for _, button in ipairs(BUTTONS) do
    result.left[button] = default_binding()
    result.right[button] = default_binding()
    result.lt_rt[button] = default_binding()
    result.rt_lt[button] = default_binding()
    result.double_lt[button] = default_binding()
    result.double_rt[button] = default_binding()
  end

  return result
end

local function ensure_profile()
  storage.account.xihq_vana_crossbar = storage.account.xihq_vana_crossbar or {}
  local profile = storage.account.xihq_vana_crossbar

  profile.sets = profile.sets or {}
  for set = 1, 8 do
    profile.sets[tostring(set)] = profile.sets[tostring(set)] or default_set()
  end
  local proof = profile.sets["1"].left.a
  if proof and proof.kind == "none" then
    proof.kind = "attack"
    proof.label = "ATTACK"
  end

  return profile
end

local function current_set()
  local profile = ensure_profile()
  return profile.sets[tostring(state.set)]
end

local function binding_for(side, button)
  local set = current_set()
  if not set or not set[side] then
    return nil
  end
  return set[side][button]
end

local function slot_x(index, width)
  local gap = math.floor(width * 0.08)
  return -((width * 8) + (gap * 7)) + ((index - 1) * (width + gap))
end

local function remove_hud()
  for _, button in ipairs(BUTTONS) do
    hud.remove("xihq_vana_0c_slot_" .. button)
    hud.remove("xihq_vana_0c_icon_" .. button)
    hud.remove("xihq_vana_0c_label_" .. button)
  end

  hud.remove("xihq_vana_0c_header")
  hud.remove("xihq_vana_0c_footer")
end

local function binding_label(binding)
  if not binding then
    return ""
  end

  if type(binding.label) == "string" and binding.label ~= "" then
    return binding.label:sub(1, 10)
  end

  if binding.kind == "spell" then
    local record = res.spell(binding.id)
    return record and (record.name or "SPELL"):sub(1, 10) or "SPELL"
  end

  if binding.kind == "ability" or binding.kind == "weaponskill" then
    local record = res.ability(binding.id)
    return record and (record.name or "ABILITY"):sub(1, 10) or "ABILITY"
  end

  if binding.kind == "item" then
    local record = res.item(binding.id)
    return record and (record.name or "ITEM"):sub(1, 10) or "ITEM"
  end

  if binding.kind == "attack" then
    return "ATTACK"
  end

  if binding.kind == "target" then
    return "TARGET"
  end

  return ""
end

local function icon_spec(binding)
  if not binding or not actions.is_supported(binding) then
    return nil
  end

  if binding.kind == "spell" then
    return { kind = "spell", id = binding.id }
  end

  if binding.kind == "ability" or binding.kind == "weaponskill" then
    return { kind = "ability", id = binding.id }
  end

  if binding.kind == "item" then
    return { kind = "item", id = binding.id }
  end

  return nil
end

local function make_slot(index, button, binding, active, screen, ui_scale)
  local size = math.floor(48 * ui_scale)
  local x = slot_x(index, size)
  local y = -math.floor(128 * ui_scale)

  local background = active and { 35, 105, 180, 230 } or { 10, 15, 24, 210 }
  local border = active and { 150, 220, 255, 255 } or { 80, 100, 120, 230 }

  hud.rect("xihq_vana_0c_slot_" .. button, {
    x = x,
    y = y,
    w = size,
    h = size,
    colour = background,
    border = border,
    border_width = math.max(1, math.floor(2 * ui_scale)),
    layer = 50,
  })

  local icon = icon_spec(binding)
  if icon then
    hud.icon("xihq_vana_0c_icon_" .. button, {
      x = x + math.floor(size * 0.10),
      y = y + math.floor(size * 0.08),
      size = math.floor(size * 0.80),
      icon = icon,
      layer = 51,
    })
  end

  local text = binding_label(binding)
  if text ~= "" then
    hud.text("xihq_vana_0c_label_" .. button, {
      x = x + math.floor(size / 2),
      y = y + size + math.floor(2 * ui_scale),
      align = "centre",
      text = text,
      size = 0.75,
      colour = { 225, 240, 255, 255 },
      bg = { 0, 0, 0, 180 },
      layer = 52,
    })
  end

  hud.text("xihq_vana_0c_slot_" .. button .. "_key", {
    x = x + math.floor(size / 2),
    y = y + math.floor(size * 0.38),
    align = "centre",
    text = LABELS[button],
    size = 0.65,
    colour = { 190, 215, 235, 220 },
    visible = not icon,
    layer = 52,
  })
end

local function side_bindings()
  if state.side == "left" then
    return "left"
  elseif state.side == "right" then
    return "right"
  elseif state.side == "lt_rt" then
    return "lt_rt"
  elseif state.side == "rt_lt" then
    return "rt_lt"
  elseif state.side == "double_lt" then
    return "double_lt"
  elseif state.side == "double_rt" then
    return "double_rt"
  end

  return "left"
end

local recovery_module = require("recovery")

local function recovery_status()
  local value = recovery_module.status()
  if type(value) == "table" then
    return value
  end

  return {
    suspended = false,
    holding = false,
  }
end

local function recovery_text()
  local status = recovery_status()
  if status.suspended then
    return "SUSPENDED"
  end
  if status.holding then
    return "RECOVERING"
  end
  return "ACTIVE"
end

function M.refresh()
  if not settings.get("show_hud") or not state.hud_visible then
    remove_hud()
    return
  end

  local screen = hud.screen()
  local ui_scale = screen.ui_scale or 1
  local visible_side = side_bindings()
  local set = current_set()

  remove_hud()

  for index, button in ipairs(BUTTONS) do
    local binding = set[visible_side][button]
    make_slot(
      index,
      button,
      binding,
      state.side ~= "none",
      screen,
      ui_scale
    )
  end

  hud.text("xihq_vana_0c_header", {
    x = -math.floor(420 * ui_scale),
    y = -math.floor(218 * ui_scale),
    text = ("XIHQ 0C  SET %d  %s  %s"):format(
      state.set,
      state.side == "none" and "READY" or string.upper(state.side),
      recovery_text()
    ),
    size = 0.85,
    colour = { 195, 225, 255, 255 },
    bg = { 0, 0, 0, 185 },
    layer = 55,
  })

  hud.text("xihq_vana_0c_footer", {
    x = -math.floor(420 * ui_scale),
    y = -math.floor(54 * ui_scale),
    text = ("last=%s  double=%s  dispatch=%d  duplicate=%d"):format(
      state.last_action,
      state.double_tap,
      state.dispatch_count,
      state.duplicate_count
    ),
    size = 0.65,
    colour = { 175, 195, 210, 230 },
    bg = { 0, 0, 0, 170 },
    layer = 55,
  })
end

function M.set_side(side)
  if side == nil or side == "none" then
    state.side = "none"
  else
    state.side = side
  end
  M.refresh()
end

function M.set_set(set)
  set = tonumber(set)
  if not set or set < 1 or set > 8 then
    return false
  end

  state.set = math.floor(set)
  state.last_action = "set " .. tostring(state.set)
  M.refresh()
  return true
end

function M.cycle_set()
  state.set = state.set % 8 + 1
  state.last_action = "next set " .. tostring(state.set)
  M.refresh()
end

function M.mark_double(side)
  state.double_tap = side
  state.last_action = "double " .. side
  state.proof_count = state.proof_count + 1
  M.refresh()
end

function M.clear_double()
  state.double_tap = "none"
end

function M.record_dispatch(binding, ok, error_text)
  if ok then
    state.dispatch_count = state.dispatch_count + 1
    state.last_action = binding.kind .. ":" .. tostring(binding.id or "")
    state.last_error = nil
  else
    state.last_error = error_text or "dispatch failed"
  end
  M.refresh()
end

function M.record_duplicate()
  state.duplicate_count = state.duplicate_count + 1
  state.last_error = "blocked event ignored"
  M.refresh()
end

function M.binding_for(side, button)
  return binding_for(side, button)
end

function M.get_set()
  return state.set
end

function M.get_side()
  return state.side
end

function M.toggle_hud()
  state.hud_visible = not state.hud_visible
  M.refresh()
end

function M.clear()
  remove_hud()
end

function M.init()
  ensure_profile()
  M.refresh()
end

return M

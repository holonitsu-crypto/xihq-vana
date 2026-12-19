-- Phase 0C controller router.
--
-- Ownership model:
--   * blocked events are ignored
--   * trigger presses establish the visible side
--   * face/d-pad presses are claimed only while an eligible crossbar mask exists
--   * RB plus a selector button performs direct set selection
--   * a plain RB tap advances the set only if no direct selector was used
--   * Start plus Back is reserved only for recovery when both are held
--   * no action is dispatched twice for one physical press
--
-- Trigger order:
--   LT -> RT => lt_rt
--   RT -> LT => rt_lt
--
-- Double-tap:
--   Double LT and double RT are detected in the configured window.
--   The gesture is recorded visually but deliberately does not dispatch a
--   delayed action, because delayed action execution would require automation.

local M = {}

local crossbar
local recovery

local state = {
  initialized = false,
  previous_lt = false,
  previous_rt = false,
  previous_rb = false,
  rb_down_seen = false,
  previous_start = false,
  previous_back = false,
  first_trigger = nil,
  trigger_order = "none",
  last_tap = {
    lt = nil,
    rt = nil,
  },
  direct_set_used = false,
  recovery_pair_seen = false,
  handled_press = {},
  last_frame = 0,
}

local BUTTONS = {
  up = true,
  right = true,
  down = true,
  left = true,
  y = true,
  b = true,
  a = true,
  x = true,
}

local DIRECT_SETS = {
  y = 1,
  b = 2,
  a = 3,
  x = 4,
  up = 5,
  right = 6,
  down = 7,
  left = 8,
}

local function now_ms()
  return math.floor(clock() * 1000)
end

local function threshold()
  local value = tonumber(settings.get("trigger_threshold")) or 50
  return math.max(1, math.min(99, value)) / 100
end

local function trigger_active(value, held)
  if held then
    return true
  end
  return type(value) == "number" and value >= threshold()
end

local function pad_state()
  local pad = input.pad()
  if type(pad) ~= "table" then
    return {
      connected = false,
      buttons = {},
      lt = 0,
      rt = 0,
    }
  end
  pad.buttons = pad.buttons or {}
  return pad
end

local function action_side(pad)
  local lt = pad.buttons.lt == true or trigger_active(pad.lt, false)
  local rt = pad.buttons.rt == true or trigger_active(pad.rt, false)

  if lt and rt then
    return state.trigger_order == "lt_rt" and "lt_rt"
      or state.trigger_order == "rt_lt" and "rt_lt"
      or "lt_rt"
  elseif lt then
    return "left"
  elseif rt then
    return "right"
  end

  return nil
end

local function claimable_slot(button)
  return BUTTONS[button] == true
end

local function binding_for(side, button)
  return crossbar.binding_for(side, button)
end

local function dispatch_slot(side, button)
  local binding = binding_for(side, button)
  if not binding then
    return false
  end

  local ok, err = pcall(function()
    local supported, reason = require("actions").dispatch(binding)
    if not supported then
      error(reason or "unsupported binding")
    end
  end)

  crossbar.record_dispatch(binding, ok, ok and nil or tostring(err))
  return ok
end

local function detect_trigger_order(button, down, pad)
  if not down then
    return
  end

  if button ~= "lt" and button ~= "rt" then
    return
  end

  local lt = pad.buttons.lt == true or trigger_active(pad.lt, false)
  local rt = pad.buttons.rt == true or trigger_active(pad.rt, false)

  if button == "lt" and rt then
    state.first_trigger = state.first_trigger or "rt"
    state.trigger_order = state.first_trigger == "rt" and "rt_lt" or "lt_rt"
  elseif button == "rt" and lt then
    state.first_trigger = state.first_trigger or "lt"
    state.trigger_order = state.first_trigger == "lt" and "lt_rt" or "rt_lt"
  elseif button == "lt" then
    state.first_trigger = "lt"
  elseif button == "rt" then
    state.first_trigger = "rt"
  end

  if lt and rt then
    crossbar.set_side(state.trigger_order)
  elseif lt then
    crossbar.set_side("left")
  elseif rt then
    crossbar.set_side("right")
  end
end

local function detect_double_tap(button, down)
  if not down then
    return false
  end

  if button ~= "lt" and button ~= "rt" then
    return false
  end

  local current = now_ms()
  local window = tonumber(settings.get("double_tap_ms")) or 300
  local previous = state.last_tap[button]

  state.last_tap[button] = current

  if previous and current - previous <= window then
    crossbar.mark_double(button == "lt" and "LT" or "RT")
    state.last_tap[button] = nil
    return true
  end

  return false
end

local function start_back_recovery(pad)
  local start = pad.buttons.start == true
  local back = pad.buttons.back == true

  if start and back then
    if not state.recovery_pair_seen then
      recovery.begin()
      state.recovery_pair_seen = true
    end

    if recovery.update() then
      crossbar.set_side("none")
      state.first_trigger = nil
      state.trigger_order = "none"
      state.direct_set_used = false
      state.last_tap.lt = nil
      state.last_tap.rt = nil
      crossbar.refresh()
    end

    return true
  end

  state.recovery_pair_seen = false
  recovery.end_hold()
  return false
end

local function direct_set(button, pad)
  local rb_held = pad.buttons.rb == true or state.rb_down_seen
  if not rb_held or not DIRECT_SETS[button] then
    return false
  end

  crossbar.set_set(DIRECT_SETS[button])
  state.direct_set_used = true
  return true
end

local function handle_rb(button, down, pad)
  if button ~= "rb" then
    return false
  end

  if down then
    state.rb_down_seen = true
    state.direct_set_used = false
    crossbar.set_side("none")
    return true
  end

  if not state.direct_set_used then
    crossbar.cycle_set()
  end

  state.direct_set_used = false
  state.rb_down_seen = false
  return true
end

local function handle_slot(button, down, pad)
  if not claimable_slot(button) then
    return false
  end

  if direct_set(button, pad) then
    return true
  end

  local side = action_side(pad)
  if not side then
    return false
  end

  if down then
    if detect_double_tap(button, false) then
      return true
    end

    dispatch_slot(side, button)
  end

  return true
end

local function handle_trigger(button, down, pad)
  if button ~= "lt" and button ~= "rt" then
    return false
  end

  detect_trigger_order(button, down, pad)
  local double = detect_double_tap(button, down)

  if double then
    -- The second trigger press is consumed as the double-tap proof gesture.
    -- No delayed action is dispatched.
    return true
  end

  return true
end

local function handle_start_back(button, down, pad)
  if button ~= "start" and button ~= "back" then
    return false
  end

  if start_back_recovery(pad) then
    return true
  end

  -- Do not claim ordinary Start or Back independently in Phase 0C.
  -- Enemy Info and HUD Toggles ownership remains outside this proof.
  return false
end

function M.init(crossbar_module, recovery_module)
  crossbar = crossbar_module
  recovery = recovery_module
  state.initialized = true

  input.on_pad(function(event)
    if not state.initialized then
      return nil
    end

    local pad = pad_state()
    local button = event.button
    local down = event.down == true

    if event.blocked then
      if down then
        crossbar.record_duplicate()
      end
      return nil
    end

    if start_back_recovery(pad) then
      return true
    end

    if recovery.is_suspended() then
      if button == "start" or button == "back" then
        return true
      end
      return nil
    end

    if handle_start_back(button, down, pad) then
      return true
    end

    if handle_rb(button, down, pad) then
      return true
    end

    if handle_trigger(button, down, pad) then
      return true
    end

    if handle_slot(button, down, pad) then
      return true
    end

    return nil
  end)

  events.on("frame", function()
    local pad = pad_state()

    if start_back_recovery(pad) then
      crossbar.refresh()
    end

    local lt = pad.buttons.lt == true or trigger_active(pad.lt, false)
    local rt = pad.buttons.rt == true or trigger_active(pad.rt, false)

    if not lt and not rt then
      if crossbar.get_side() ~= "none" then
        crossbar.set_side("none")
      end
      state.first_trigger = nil
      state.trigger_order = "none"
    end

    local rb = pad.buttons.rb == true
    if not recovery.is_suspended() then
      if rb and not state.previous_rb and not state.rb_down_seen then
        state.rb_down_seen = true
        state.direct_set_used = false
      elseif not rb and state.previous_rb and state.rb_down_seen then
        if not state.direct_set_used then
          crossbar.cycle_set()
        end
        state.direct_set_used = false
        state.rb_down_seen = false
      end
      if rb then
        for button in pairs(DIRECT_SETS) do
          local held = pad.buttons[button] == true
          if held and not state["prev_" .. button] then
            direct_set(button, pad)
          end
          state["prev_" .. button] = held
        end
      end
    end
    state.previous_lt = lt
    state.previous_rt = rt
    state.previous_rb = rb
    state.previous_start = pad.buttons.start == true
    state.previous_back = pad.buttons.back == true
    state.last_frame = now_ms()
  end)
end

function M.status()
  return {
    enabled = settings.get("enabled") ~= false,
    set = crossbar.get_set(),
    side = crossbar.get_side(),
    owner = "xihq-vana-phase-0c",
    suspended = recovery.is_suspended(),
  }
end

function M.reset()
  state.initialized = false
  state.first_trigger = nil
  state.trigger_order = "none"
  state.last_tap.lt = nil
  state.last_tap.rt = nil
  state.direct_set_used = false
  state.recovery_pair_seen = false
end

return M

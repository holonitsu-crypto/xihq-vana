-- XIHQ Vana — Phase 0B passive integration probe
--
-- Probe1 rules:
--   * no gameplay ownership
--   * no input capture
--   * no actions, automation, packets, native UI writes, or settings writes
--   * no mod loading/unloading
--   * no command execution
--   * no migration access
--   * no bundle or visual replacement
--
-- The only controller hook below observes pad events. It never returns true,
-- so it does not claim or block input.

local WINDOW = "xihq_vana_probe"
local REFRESH_SECONDS = 1.0
local MAX_CONTROLLER_EVENTS = 256

local state = {
  started_at = clock(),
  last_refresh = 0,
  refresh_count = 0,
  controller_events = 0,
  controller_down = 0,
  controller_up = 0,
  controller_repeated = 0,
  controller_blocked = 0,
  controller_last = "none",
  controller_connected = false,
  controller_seen = false,
  controller_buttons = {},
  last_error = nil,
  opened_once = false,
}

local loaded_mods = {}
local installed_mods = {}
local command_owners = {}
local provider_names = {}

local function safe_string(value, fallback)
  if value == nil then
    return fallback or "unknown"
  end
  return tostring(value)
end

local function safe_bool(value, yes, no)
  if value then
    return yes or "yes"
  end
  return no or "no"
end

local function safe_call(fn, ...)
  local ok, a, b, c, d = pcall(fn, ...)
  if ok then
    return true, a, b, c, d
  end
  state.last_error = tostring(a)
  return false, nil, nil, nil, nil
end

local function trim(text, max_length)
  text = safe_string(text, "")
  max_length = max_length or 100
  if #text <= max_length then
    return text
  end
  return text:sub(1, max_length - 3) .. "..."
end

local function list_contains(list, wanted)
  for _, value in ipairs(list or {}) do
    if value == wanted then
      return true
    end
  end
  return false
end

local function loaded_by_id(id)
  local mod = loaded_mods[id]
  if mod then
    return mod
  end

  for candidate_id, candidate in pairs(loaded_mods) do
    if string.lower(candidate_id) == string.lower(id) then
      return candidate
    end
  end

  return nil
end

local function installed_by_id(id)
  local mod = installed_mods[id]
  if mod then
    return mod
  end

  for candidate_id, candidate in pairs(installed_mods) do
    if string.lower(candidate_id) == string.lower(id) then
      return candidate
    end
  end

  return nil
end

local function refresh_mod_snapshot()
  loaded_mods = {}
  installed_mods = {}
  command_owners = {}
  provider_names = {}

  local loaded_ok, loaded = safe_call(mods.list)
  if loaded_ok then
    for _, mod in ipairs(loaded or {}) do
      if mod.id then
        loaded_mods[mod.id] = mod
        for _, provided in ipairs(mod.provides or {}) do
          provider_names[provided] = provider_names[provided] or {}
          table.insert(provider_names[provided], mod.id)
        end
      end
    end
  end

  local installed_ok, installed = safe_call(mods.installed)
  if installed_ok then
    for _, mod in ipairs(installed or {}) do
      if mod.id then
        installed_mods[mod.id] = mod
        for _, command in ipairs(mod.commands or {}) do
          command_owners[command] = command_owners[command] or {}
          table.insert(command_owners[command], mod.id)
        end
      end
    end
  end
end

local function provider_status(mod_id)
  local loaded = loaded_by_id(mod_id)
  if not loaded then
    local installed = installed_by_id(mod_id)
    if installed then
      return installed.loaded and "loaded" or "installed/not loaded"
    end
    return "not found"
  end

  local provides = loaded.provides or {}
  if #provides == 0 then
    return "loaded; no published services"
  end

  return "loaded; provides " .. trim(table.concat(provides, ", "), 80)
end

local function command_status(command)
  local owners = command_owners[command] or {}
  if #owners == 0 then
    return "not declared"
  end
  return table.concat(owners, ", ")
end

local function controller_snapshot()
  local ok, pad = safe_call(input.pad)
  if not ok or type(pad) ~= "table" then
    state.controller_connected = false
    return
  end

  state.controller_connected = pad.connected == true
  if state.controller_connected then
    state.controller_seen = true
  end
end

local function ui_mode()
  -- ui.native.config(id) takes a numeric game-config id, not a name;
  -- the Modern/Classic flag is game.info().modern_ui.
  local ok, info = safe_call(game.info)
  if not ok or type(info) ~= "table" then
    return "VERIFY"
  end

  if info.modern_ui == true then
    return "MODERN"
  end

  if info.modern_ui == false then
    return "CLASSIC"
  end

  return "VERIFY"
end

local function native_window_status()
  local ok, windows = safe_call(ui.native.windows)
  if not ok or type(windows) ~= "table" then
    return "VERIFY"
  end

  if #windows == 0 then
    return "none"
  end

  return trim(table.concat(windows, ", "), 120)
end

local function client_status()
  -- The documented passive mod API does not expose the installed client
  -- release string. Do not infer it from a mod or from the APK.
  return "not exposed; VERIFY"
end

local function mod_status(mod_id)
  local loaded = loaded_by_id(mod_id)
  local installed = installed_by_id(mod_id)

  if loaded then
    return "loaded"
  end

  if installed then
    if installed.enabled then
      return "enabled/not loaded"
    end
    return "installed/off"
  end

  return "not found"
end


local function normalized_identity(value)
  return (safe_string(value, ""):lower():gsub("[^a-z0-9]+", ""))
end

local function identity_tokens_match(value, tokens)
  local normalized = normalized_identity(value)
  if not tokens or #tokens == 0 then return false end
  for _, token in ipairs(tokens) do
    if not normalized:find(normalized_identity(token), 1, true) then return false end
  end
  return true
end

local function candidate_identity_match(candidate, wanted_id, tokens)
  if safe_string(candidate.id, ""):lower() == wanted_id:lower() then
    return "exact id"
  end
  if identity_tokens_match(candidate.id, tokens) then
    return "id tokens"
  end
  if identity_tokens_match(candidate.name, tokens) then
    return "name tokens"
  end
  return nil
end

local function find_mod(collection, wanted_id, tokens)
  -- exact id first
  for _, candidate in pairs(collection) do
    if candidate_identity_match(candidate, wanted_id, {}) == "exact id" then
      return candidate, "exact id"
    end
  end
  for _, candidate in pairs(collection) do
    local method = candidate_identity_match(candidate, wanted_id, tokens)
    if method then return candidate, method end
  end
  return nil, nil
end

local function named_mod_status(label, id, tokens)
  local loaded, loaded_method = find_mod(loaded_mods, id, tokens)
  if loaded then
    return "loaded (" .. safe_string(loaded.id, id) .. ", " .. loaded_method .. ")"
  end
  local installed, installed_method = find_mod(installed_mods, id, tokens)
  if installed then
    local state_text = installed.enabled and "enabled/not loaded" or "installed/off"
    return state_text .. " (" .. safe_string(installed.id, id) .. ", " .. installed_method .. ")"
  end
  return "not found"
end

local function status_text()
  local elapsed = clock() - state.started_at
  local event_rate = 0
  if elapsed > 0 then
    event_rate = state.controller_events / elapsed
  end

  return {
    header = "XIHQ VANA — SOURCE INTEGRATION PROBE",
    mode = "UI mode: " .. ui_mode(),
    controller = "Controller: " .. safe_bool(state.controller_connected, "CONNECTED", "NOT CONNECTED"),
    client = "Installed client: " .. client_status(),

    player_bars = "Player Bars       " .. mod_status("player-bars-xiv"),
    party_list = "Party List        " .. named_mod_status("Party List", "party-list-xiv", {"party", "list"}),
    target_bar = "Target Bar        " .. mod_status("target-bar-xiv"),
    enemy_info = "Enemy Info        " .. mod_status("xiv-enemy-info"),
    cast_bar = "Cast Bar          " .. named_mod_status("Cast Bar", "cast-bar-xiv", {"cast", "bar"}),
    config = "Config            " .. mod_status("xiv-config"),
    skillchain = "Skillchain        " .. mod_status("xiv-skillchain"),
    aggro = "Aggro             " .. named_mod_status("Aggro", "aggro-xiv", {"aggro"}),
    spell_groups = "Spell Groups      " .. named_mod_status("Spell Groups", "spell-groups", {"spell", "group"}),

    start_conflict = "Start             STATIC: Enemy Info; runtime " ..
      (state.controller_seen and "observed passively" or "VERIFY"),
    back_conflict = "Back              STATIC: HUD Toggles; runtime " ..
      (state.controller_seen and "observed passively" or "VERIFY"),
    modifiers = "LT / RT           PASSIVE; no ownership claimed",
    shoulders = "LB / RB           PASSIVE; no ownership claimed",
    dpad = "D-pad             PASSIVE; no ownership claimed",

    buffs = "buffs             " .. command_status("buffs"),
    core = "Core ownership:   PASSIVE",
    recovery = "Recovery:         AVAILABLE",

    native_windows = "Native windows:   " .. native_window_status(),
    counters = ("Observed pad events: %d  down:%d up:%d repeat:%d blocked:%d rate:%.2f/s"):format(
      state.controller_events,
      state.controller_down,
      state.controller_up,
      state.controller_repeated,
      state.controller_blocked,
      event_rate
    ),
    last = "Last pad event:   " .. state.controller_last,
    error = state.last_error and ("Last probe error: " .. trim(state.last_error, 100)) or
      "Last probe error: none",
  }
end

local function define_window()
  ui.window(WINDOW, {
    title = "XIHQ Vana — Passive Probe",
    width = 620,
    help = "Passive diagnostics only. This window never owns gameplay input.",
    elements = {
      { type = "text", id = "header", text = "XIHQ VANA — SOURCE INTEGRATION PROBE" },
      { type = "text", id = "mode", text = "UI mode: VERIFY" },
      { type = "text", id = "controller", text = "Controller: VERIFY" },
      { type = "text", id = "client", text = "Installed client: VERIFY" },
      { type = "separator" },

      { type = "text", id = "player_bars", text = "Player Bars       --" },
      { type = "text", id = "party_list", text = "Party List        --" },
      { type = "text", id = "target_bar", text = "Target Bar        --" },
      { type = "text", id = "enemy_info", text = "Enemy Info        --" },
      { type = "text", id = "cast_bar", text = "Cast Bar          --" },
      { type = "text", id = "config", text = "Config            --" },
      { type = "text", id = "skillchain", text = "Skillchain        --" },
      { type = "text", id = "aggro", text = "Aggro             --" },
      { type = "text", id = "spell_groups", text = "Spell Groups      --" },
      { type = "separator" },

      { type = "text", id = "start_conflict", text = "Start             --" },
      { type = "text", id = "back_conflict", text = "Back              --" },
      { type = "text", id = "modifiers", text = "LT / RT           --" },
      { type = "text", id = "shoulders", text = "LB / RB           --" },
      { type = "text", id = "dpad", text = "D-pad             --" },
      { type = "separator" },

      { type = "text", id = "buffs", text = "buffs             --" },
      { type = "text", id = "core", text = "Core ownership:   PASSIVE" },
      { type = "text", id = "recovery", text = "Recovery:         AVAILABLE" },
      { type = "text", id = "native_windows", text = "Native windows:   VERIFY" },
      { type = "text", id = "counters", text = "Observed pad events: 0" },
      { type = "text", id = "last", text = "Last pad event:   none" },
      { type = "text", id = "error", text = "Last probe error: none", dim = true },

      {
        type = "buttons",
        id = "buttons",
        items = { "Refresh", "Close" },
      },
    },
  })
end

local function refresh_window()
  refresh_mod_snapshot()
  controller_snapshot()

  local text = status_text()
  state.refresh_count = state.refresh_count + 1
  state.last_refresh = clock()

  if not ui.is_open(WINDOW) then
    return
  end

  for id, value in pairs(text) do
    ui.update(WINDOW, id, { text = value })
  end
end

define_window()

ui.on(WINDOW, function(_, event)
  if event.kind == "press" and event.id == "buttons" then
    if event.index == 1 then
      refresh_window()
    elseif event.index == 2 then
      ui.close(WINDOW)
    end
  end
end)

commands.register("xihqprobe", function()
  state.opened_once = true
  refresh_window()
  ui.open(WINDOW)
end)

input.on_pad(function(event)
  -- Passive observation only. Never return true.
  if state.controller_events < MAX_CONTROLLER_EVENTS then
    state.controller_events = state.controller_events + 1
  end

  if event.down then
    state.controller_down = state.controller_down + 1
  else
    state.controller_up = state.controller_up + 1
  end

  if event.repeated then
    state.controller_repeated = state.controller_repeated + 1
  end

  if event.blocked then
    state.controller_blocked = state.controller_blocked + 1
  end

  local button = safe_string(event.button, "?")
  state.controller_last = button ..
    (event.down and ":down" or ":up") ..
    (event.repeated and ":repeat" or "") ..
    (event.blocked and ":blocked" or "")

  state.controller_buttons[button] = (state.controller_buttons[button] or 0) + 1

  return nil
end)

events.on("load", function()
  refresh_mod_snapshot()
  controller_snapshot()
end)

events.on("login", function()
  refresh_mod_snapshot()
  controller_snapshot()
end)

events.on("settings_changed", function()
  if ui.is_open(WINDOW) then
    refresh_window()
  end
end)

timer.every(REFRESH_SECONDS, function()
  if ui.is_open(WINDOW) then
    refresh_window()
  else
    -- Keep no continuous diagnostic work while the dashboard is closed.
    -- Controller event observation remains registered but does not draw,
    -- enumerate mods, or call native UI functions.
    controller_snapshot()
  end
end)

print("xihq-vana passive probe loaded; use /xihqprobe to open the dashboard.")

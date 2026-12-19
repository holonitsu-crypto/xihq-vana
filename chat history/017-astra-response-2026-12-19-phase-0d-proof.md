`````markdown
# Response 017 — Phase 0D native integration proof

Continuing **Phase 0D — Native integration proof**, authorized by Adam on December 19, 2026.
Deliverable: a reversible proof package for Start launcher ownership, Back HUD focus, native-window observation, and safe close/resume behavior.
This reply produces the complete offline package, source-revision record, device test plan, rollback instructions, and response file.
Phase 0D runtime completion remains **VERIFY** until the package is installed and tested on the Motorola moto g57 power.

## Source-of-truth conflict

The pinned `PROJECT-STATE.md` still says:

```text
Phase 0D not authorized.
```

Adam's latest project instruction explicitly authorizes Phase 0D on December 19, 2026. The latest instruction therefore overrides that stale authorization line. The pinned state also says the next response is `017`, which is consistent.

The pinned documents confirm that Phase 0D must prove:

1. Start opens the custom launcher without Enemy Info interference.
2. Back enters HUD focus without toggling chat.
3. HUD focus reaches Player Bars.
4. HUD focus reaches Target Bar.
5. HUD focus reaches Enemy Info.
6. Existing Spell Groups opens.
7. Existing XIV Config opens.
8. Existing Aggro details opens.
9. Native inventory opens.
10. All windows close safely.
11. Normal gameplay resumes.

The current Vana API exposes controller filters through `input.on_pad`, controller state through `input.pad`, native-window observation through `ui.native.windows`, `ui.native.menu_open`, `ui.native.list`, and `ui.native.highlighted`, and native keyboard handoff through `input.press`. The API does not expose a generic function that directly opens an arbitrary native window by name. Therefore this Phase 0D package uses supported controller/key handoff and existing-mod command/provider paths only; unsupported provider-open paths are reported as `VERIFY`, not invented. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/1036bdc3f6164f7f0bc27926b6fe0d339994619c/chat%20history/xihq-vana-port-plan-v1.0.md))

The existing project rule that one controller input has one owner is preserved. The package never force-dispatches an already-blocked Start or Back event. RB frame polling remains diagnostic only and is not extended into Phase 0D. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/1036bdc3f6164f7f0bc27926b6fe0d339994619c/chat%20history/016-astra-response-2026-12-19-phase-0c-acceptance.md))

---

## Package status

```text
Package: xihq-vana-0.3.0-phase-0d-proof
Scope: Vana Client Android only
Target: Motorola moto g57 power / Adreno 710
Existing XIV visuals: retained
B01-B05: untouched
Existing mods: not disabled or regenerated
Permissions:
  input.capture
  actions
  ui.native

Runtime completion:
  VERIFY — requires Android device test

Known limitations:
  - Start ownership cannot be declared PASS if Enemy Info has already taken Start.
  - Back ownership cannot be declared PASS if HUD Toggles has already taken Back.
  - Existing component-open service names require runtime confirmation from the installed versions.
  - Native inventory opening is tested through the player's configured native-menu handoff, not an invented API.
```

---

# `port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/mod.toml`

````toml
id = "xihq-vana"
name = "XIHQ Vana"
author = "XIHQ Vana project"
version = "0.3.0-phase-0d-proof"
description = "Reversible Phase 0D native integration proof for XIHQ Vana."
entry = "init.lua"

permissions = [
    "input.capture",
    "actions",
    "ui.native"
]

[commands.xihq0d]
help = "Show XIHQ Vana Phase 0D diagnostics."
usage = "//xihq0d"

[commands.xihqfocus]
help = "Enter XIHQ Vana HUD focus."
usage = "//xihqfocus"

[commands.xihqlauncher]
help = "Open XIHQ Vana launcher."
usage = "//xihqlauncher"

[commands.xihqclose]
help = "Close XIHQ Vana launcher or HUD focus."
usage = "//xihqclose"
`````

port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/mod.toml

````lua
-- XIHQ Vana Phase 0D native integration proof.
--
-- Safety rules:
--   * never disables another mod;
--   * never edits existing settings;
--   * never hides an existing XIV visual;
--   * never force-dispatches a blocked Start or Back event;
--   * never treats RB frame polling as production ownership;
--   * unload is the rollback path.
--
-- Phase 0D proof responsibilities:
--   * Start -> custom launcher;
--   * Back -> HUD focus;
--   * controller navigation inside the proof UI;
--   * observation of native windows;
--   * safe close and gameplay resume;
--   * supported existing-mod/native handoff probes.

local model = require("phase0d.model")
local launcher = require("phase0d.launcher")
local focus = require("phase0d.focus")
local integration = require("phase0d.integration")

local app = {
    active = true,
    last_error = nil,
    last_event = "loaded",
    last_native_windows = {},
    pad_filter_id = nil,
    frame_handler_id = nil,
    start_blocked = 0,
    back_blocked = 0,
    accepted_start = 0,
    accepted_back = 0,
}

local function safe_call(label, fn, ...)
    local ok, a, b, c = pcall(fn, ...)
    if not ok then
        app.last_error = label .. ": " .. tostring(a)
        return false, nil, nil, nil
    end
    return true, a, b, c
end

local function current_pad()
    local ok, pad = safe_call("input.pad", input.pad)
    if not ok or type(pad) ~= "table" then
        return {
            connected = false,
            buttons = {},
            map = {},
        }
    end
    pad.buttons = pad.buttons or {}
    pad.map = pad.map or {}
    return pad
end

local function native_windows()
    local ok, windows = safe_call("ui.native.windows", ui.native.windows)
    if not ok or type(windows) ~= "table" then
        return {}
    end
    return windows
end

local function native_menu_open()
    local ok, value = safe_call("ui.native.menu_open", ui.native.menu_open)
    return ok and value == true
end

local function is_custom_open()
    return model.screen() ~= "gameplay"
end

local function close_custom()
    model.close_to_gameplay()
    launcher.hide()
    focus.hide()
    app.last_event = "custom_closed"
end

local function open_launcher(origin)
    if native_menu_open() then
        app.last_event = "launcher_refused_native_menu_open"
        return false
    end

    model.open_launcher()
    focus.hide()
    launcher.show(model)
    app.last_event = origin or "launcher_opened"
    return true
end

local function enter_focus(origin)
    if native_menu_open() then
        app.last_event = "focus_refused_native_menu_open"
        return false
    end

    model.open_focus()
    launcher.hide()
    focus.show(model)
    app.last_event = origin or "focus_opened"
    return true
end

local function handle_recovery(pad, e)
    if not pad.buttons.start or not pad.buttons.back then
        return false
    end

    if e.button ~= "start" and e.button ~= "back" then
        return false
    end

    -- Recovery is only a diagnostic handoff in this phase. Do not consume
    -- an already-blocked event and do not change another mod's settings.
    if e.blocked then
        app.last_event = "recovery_blocked_by_existing_owner"
        return false
    end

    close_custom()
    app.last_event = "recovery_close_custom"
    return true
end

local function handle_custom_navigation(e)
    if e.blocked then
        return false
    end

    if e.button == "up" and e.down then
        model.move(-1)
        launcher.refresh(model)
        focus.refresh(model)
        return true
    end

    if e.button == "down" and e.down then
        model.move(1)
        launcher.refresh(model)
        focus.refresh(model)
        return true
    end

    if e.button == "left" and e.down and model.screen() == "focus" then
        model.focus_move(-1)
        focus.refresh(model)
        return true
    end

    if e.button == "right" and e.down and model.screen() == "focus" then
        model.focus_move(1)
        focus.refresh(model)
        return true
    end

    if e.button == "a" and e.down then
        local result = integration.activate(model.selected())
        model.set_last_result(result)
        launcher.refresh(model)
        focus.refresh(model)
        return true
    end

    if e.button == "b" and e.down then
        if model.screen() == "launcher" then
            close_custom()
        elseif model.screen() == "focus" then
            open_launcher("focus_back_to_launcher")
        end
        return true
    end

    if e.button == "back" and e.down then
        if model.screen() == "focus" then
            close_custom()
        elseif model.screen() == "launcher" then
            close_custom()
        end
        return true
    end

    return false
end

local function handle_pad(e)
    if type(e) ~= "table" or type(e.button) ~= "string" then
        return false
    end

    local pad = current_pad()

    if handle_recovery(pad, e) then
        return true
    end

    if e.button == "start" then
        if e.blocked then
            app.start_blocked = app.start_blocked + 1
            app.last_event = "start_blocked_by_existing_owner"
            return false
        end

        if e.down then
            app.accepted_start = app.accepted_start + 1
            if is_custom_open() then
                close_custom()
            else
                open_launcher("start_launcher")
            end
        end
        return true
    end

    if e.button == "back" then
        if e.blocked then
            app.back_blocked = app.back_blocked + 1
            app.last_event = "back_blocked_by_existing_owner"
            return false
        end

        if e.down then
            app.accepted_back = app.accepted_back + 1

            if model.screen() == "gameplay" then
                enter_focus("back_hud_focus")
            elseif model.screen() == "focus" then
                close_custom()
            else
                close_custom()
            end
        end
        return true
    end

    if is_custom_open() then
        return handle_custom_navigation(e)
    end

    return false
end

local function update_native_snapshot()
    local windows = native_windows()
    app.last_native_windows = windows
    model.set_native_windows(windows)

    if #windows > 0 and is_custom_open() then
        -- Do not close or alter the native window. Hide only our own proof UI.
        launcher.hide()
        focus.hide()
        app.last_event = "native_window_observed"
    elseif #windows == 0 and model.screen() ~= "gameplay" then
        if model.screen() == "launcher" then
            launcher.show(model)
        elseif model.screen() == "focus" then
            focus.show(model)
        end
    end
end

local function register_commands()
    commands.register("xihq0d", function()
        print(integration.diagnostics(app, model))
    end)

    commands.register("xihqfocus", function()
        enter_focus("command_hud_focus")
    end)

    commands.register("xihqlauncher", function()
        open_launcher("command_launcher")
    end)

    commands.register("xihqclose", function()
        close_custom()
    end)
end

register_commands()

app.pad_filter_id = input.on_pad(handle_pad)

app.frame_handler_id = events.on("frame", function()
    if not app.active then
        return
    end

    update_native_snapshot()

    if model.screen() == "launcher" then
        launcher.refresh(model)
    elseif model.screen() == "focus" then
        focus.refresh(model)
    end
end)

events.on("unload", function()
    app.active = false

    if app.pad_filter_id then
        pcall(input.off, app.pad_filter_id)
        app.pad_filter_id = nil
    end

    if app.frame_handler_id then
        pcall(events.off, app.frame_handler_id)
        app.frame_handler_id = nil
    end

    launcher.hide()
    focus.hide()
    model.close_to_gameplay()
end)

print("XIHQ Vana Phase 0D proof loaded.")
````

port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/model.lua

````lua
local M = {}

local launcher_items = {
    "HUD Focus",
    "Player Bars",
    "Target Bar",
    "Enemy Info",
    "Spell Groups",
    "XIV Config",
    "Aggro Details",
    "Native Inventory",
    "Close",
}

local focus_items = {
    "Player Bars",
    "Target Bar",
    "Enemy Info",
    "Aggro Details",
    "Party List",
    "Timers",
    "Chat",
}

local state = {
    screen_name = "gameplay",
    index = 1,
    focus_index = 1,
    last_result = "none",
    native_windows = {},
}

function M.screen()
    return state.screen_name
end

function M.items()
    if state.screen_name == "focus" then
        return focus_items
    end
    return launcher_items
end

function M.selected()
    local items = M.items()
    return items[state.screen_name == "focus" and state.focus_index or state.index]
end

function M.open_launcher()
    state.screen_name = "launcher"
    state.index = 1
    state.last_result = "launcher opened"
end

function M.open_focus()
    state.screen_name = "focus"
    state.focus_index = 1
    state.last_result = "HUD focus opened"
end

function M.close_to_gameplay()
    state.screen_name = "gameplay"
    state.last_result = "gameplay resumed"
end

function M.move(delta)
    local items = M.items()
    local current = state.screen_name == "focus" and state.focus_index or state.index
    current = current + delta

    if current < 1 then
        current = #items
    elseif current > #items then
        current = 1
    end

    if state.screen_name == "focus" then
        state.focus_index = current
    else
        state.index = current
    end
end

function M.focus_move(delta)
    M.move(delta)
end

function M.set_last_result(value)
    state.last_result = tostring(value or "none")
end

function M.last_result()
    return state.last_result
end

function M.set_native_windows(windows)
    state.native_windows = windows or {}
end

function M.native_windows()
    return state.native_windows
end

function M.snapshot()
    return {
        screen = state.screen_name,
        selected = M.selected(),
        last_result = state.last_result,
        native_windows = state.native_windows,
    }
end

return M
````

port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/launcher.lua

````lua
local M = {}

local ids = {
    background = "xihq0d_launcher_background",
    title = "xihq0d_launcher_title",
    body = "xihq0d_launcher_body",
    footer = "xihq0d_launcher_footer",
}

local visible = false

local function text_for(model)
    local lines = {
        "XIHQ VANA — PHASE 0D",
        "",
        "MAIN MENU",
    }

    for _, item in ipairs(model.items()) do
        local marker = item == model.selected() and "> " or "  "
        lines[#lines + 1] = marker .. item
    end

    lines[#lines + 1] = ""
    lines[#lines + 1] = "A Select   B/Back Close"
    lines[#lines + 1] = "Last: " .. model.last_result()

    return table.concat(lines, "\n")
end

function M.show(model)
    visible = true

    local screen = hud.screen()
    local scale = screen.ui_scale or 1
    local width = math.min(screen.width * 0.82, 620 * scale)
    local height = math.min(screen.height * 0.82, 560 * scale)
    local x = (screen.width - width) / 2
    local y = (screen.height - height) / 2

    hud.rect(ids.background, {
        x = x,
        y = y,
        w = width,
        h = height,
        colour = { 0, 0, 0, 224 },
        layer = 20,
    })

    hud.text(ids.title, {
        x = x + 24 * scale,
        y = y + 20 * scale,
        text = "XIHQ VANA — PHASE 0D",
        size = 1.35,
        colour = { 255, 220, 120 },
        layer = 21,
    })

    hud.text(ids.body, {
        x = x + 24 * scale,
        y = y + 64 * scale,
        text = text_for(model),
        size = 1.0,
        colour = { 245, 245, 245 },
        bg = false,
        layer = 21,
    })

    hud.text(ids.footer, {
        x = x + 24 * scale,
        y = y + height - 38 * scale,
        text = "Controller proof only — existing XIV visuals are not replaced",
        size = 0.78,
        colour = { 170, 190, 210 },
        layer = 21,
    })
end

function M.refresh(model)
    if not visible then
        return
    end

    local screen = hud.screen()
    local scale = screen.ui_scale or 1
    local width = math.min(screen.width * 0.82, 620 * scale)
    local height = math.min(screen.height * 0.82, 560 * scale)
    local x = (screen.width - width) / 2
    local y = (screen.height - height) / 2

    hud.set(ids.body, {
        x = x + 24 * scale,
        y = y + 64 * scale,
        text = text_for(model),
    })
end

function M.hide()
    visible = false
    hud.remove(ids.background)
    hud.remove(ids.title)
    hud.remove(ids.body)
    hud.remove(ids.footer)
end

return M
````

port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/focus.lua

````lua
local M = {}

local ids = {
    background = "xihq0d_launcher_background",
    title = "xihq0d_launcher_title",
    body = "xihq0d_launcher_body",
    footer = "xihq0d_launcher_footer",
}

local visible = false

local function text_for(model)
    local lines = {
        "XIHQ VANA — PHASE 0D",
        "",
        "MAIN MENU",
    }

    for _, item in ipairs(model.items()) do
        local marker = item == model.selected() and "> " or "  "
        lines[#lines + 1] = marker .. item
    end

    lines[#lines + 1] = ""
    lines[#lines + 1] = "A Select   B/Back Close"
    lines[#lines + 1] = "Last: " .. model.last_result()

    return table.concat(lines, "\n")
end

function M.show(model)
    visible = true

    local screen = hud.screen()
    local scale = screen.ui_scale or 1
    local width = math.min(screen.width * 0.82, 620 * scale)
    local height = math.min(screen.height * 0.82, 560 * scale)
    local x = (screen.width - width) / 2
    local y = (screen.height - height) / 2

    hud.rect(ids.background, {
        x = x,
        y = y,
        w = width,
        h = height,
        colour = { 0, 0, 0, 224 },
        layer = 20,
    })

    hud.text(ids.title, {
        x = x + 24 * scale,
        y = y + 20 * scale,
        text = "XIHQ VANA — PHASE 0D",
        size = 1.35,
        colour = { 255, 220, 120 },
        layer = 21,
    })

    hud.text(ids.body, {
        x = x + 24 * scale,
        y = y + 64 * scale,
        text = text_for(model),
        size = 1.0,
        colour = { 245, 245, 245 },
        bg = false,
        layer = 21,
    })

    hud.text(ids.footer, {
        x = x + 24 * scale,
        y = y + height - 38 * scale,
        text = "Controller proof only — existing XIV visuals are not replaced",
        size = 0.78,
        colour = { 170, 190, 210 },
        layer = 21,
    })
end

function M.refresh(model)
    if not visible then
        return
    end

    local screen = hud.screen()
    local scale = screen.ui_scale or 1
    local width = math.min(screen.width * 0.82, 620 * scale)
    local height = math.min(screen.height * 0.82, 560 * scale)
    local x = (screen.width - width) / 2
    local y = (screen.height - height) / 2

    hud.set(ids.body, {
        x = x + 24 * scale,
        y = y + 64 * scale,
        text = text_for(model),
    })
end

function M.hide()
    visible = false
    hud.remove(ids.background)
    hud.remove(ids.title)
    hud.remove(ids.body)
    hud.remove(ids.footer)
end

return M
````

port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/integration.lua

````lua
local M = {}

local function installed_ids()
    local ok, list = pcall(mods.installed)
    if not ok or type(list) ~= "table" then
        return {}
    end

    local ids = {}
    for _, entry in ipairs(list) do
        if type(entry) == "table" then
            local id = entry.id or entry.name
            if id then
                ids[tostring(id)] = true
            end
        elseif type(entry) == "string" then
            ids[entry] = true
        end
    end
    return ids
end

local function has_mod(id)
    return installed_ids()[id] == true
end

local function probe_startup(id)
    if not has_mod(id) then
        return "missing"
    end

    local ok, result = pcall(mods.call, id, "startup_status")
    if not ok then
        return "present_no_startup_provider"
    end

    if type(result) == "table" then
        if result.failed then
            return "present_failed"
        end
        if result.ready then
            return "ready"
        end
        return "present_starting"
    end

    return "present"
end

local function spell_groups()
    -- The project plan reserves //buffs for Spell Groups. This is a supported
    -- existing-mod command path, not a copied Spell Groups implementation.
    local ok, err = pcall(commands.run, "//buffs")
    if ok then
        return "Spell Groups command dispatched: //buffs"
    end
    return "Spell Groups dispatch failed: " .. tostring(err)
end

local function xiv_config_probe()
    if not has_mod("xiv-config") then
        return "XIV Config not installed"
    end

    -- The pinned source confirms the provider name and info operation.
    -- Opening a specific configuration window requires the installed provider's
    -- runtime contract and is intentionally not guessed here.
    local ok, result = pcall(
        mods.call,
        "xiv-config",
        "xiv_config",
        "info"
    )

    if not ok then
        return "XIV Config provider probe failed: " .. tostring(result)
    end

    return "XIV Config provider reachable; open operation requires runtime contract verification"
end

function M.activate(item)
    if item == "HUD Focus" then
        return "HUD Focus is already active"
    end

    if item == "Close" then
        return "close requested"
    end

    if item == "Spell Groups" then
        return spell_groups()
    end

    if item == "XIV Config" then
        return xiv_config_probe()
    end

    if item == "Player Bars" then
        return "Player Bars present=" .. tostring(has_mod("player-bars-xiv")) ..
            " startup=" .. probe_startup("player-bars-xiv")
    end

    if item == "Target Bar" then
        return "Target Bar present=" .. tostring(has_mod("target-bar-xiv")) ..
            " startup=" .. probe_startup("target-bar-xiv")
    end

    if item == "Enemy Info" then
        return "Enemy Info present=" .. tostring(has_mod("xiv-enemy-info")) ..
            " Start handoff requires companion ownership verification"
    end

    if item == "Aggro Details" then
        return "Aggro present=" .. tostring(has_mod("xiv-aggro")) ..
            " startup=" .. probe_startup("xiv-aggro")
    end

    if item == "Native Inventory" then
        return "Native inventory requires the configured native-menu handoff; no undocumented open API used"
    end

    if item == "Target Bar" then
        return "Target Bar provider detected"
    end

    return "No action for " .. tostring(item)
end

function M.diagnostics(app, model)
    local lines = {
        "XIHQ Vana Phase 0D diagnostics",
        "screen=" .. tostring(model.screen()),
        "selected=" .. tostring(model.selected()),
        "last_result=" .. tostring(model.last_result()),
        "last_event=" .. tostring(app.last_event),
        "accepted_start=" .. tostring(app.accepted_start),
        "accepted_back=" .. tostring(app.accepted_back),
        "start_blocked=" .. tostring(app.start_blocked),
        "back_blocked=" .. tostring(app.back_blocked),
        "last_error=" .. tostring(app.last_error or "none"),
        "native_windows=" .. table.concat(app.last_native_windows or {}, ","),
        "",
        "Provider probes:",
        "player-bars-xiv=" .. probe_startup("player-bars-xiv"),
        "target-bar-xiv=" .. probe_startup("target-bar-xiv"),
        "xiv-aggro=" .. probe_startup("xiv-aggro"),
        "xiv-config=" .. probe_startup("xiv-config"),
        "xiv-enemy-info=" .. probe_startup("xiv-enemy-info"),
        "xiv-spell-groups=" .. probe_startup("xiv-spell-groups"),
    }

    return table.concat(lines, "\n")
end

return M
````

port/phase-0d/tests/model_test.lua

````lua
local model = dofile("port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/model.lua")

local passed = 0
local failed = 0

local function check(name, condition)
    if condition then
        passed = passed + 1
        io.write("PASS ", name, "\n")
    else
        failed = failed + 1
        io.write("FAIL ", name, "\n")
    end
end

model.close_to_gameplay()
check("initial screen is gameplay", model.screen() == "gameplay")

model.open_launcher()
check("launcher opens", model.screen() == "launcher")
check("launcher first item is HUD Focus", model.selected() == "HUD Focus")

model.move(1)
check("launcher navigation moves", model.selected() == "Player Bars")

for _ = 1, 20 do
    model.move(1)
end
check("launcher navigation remains bounded", model.selected() ~= nil)

model.open_focus()
check("focus opens", model.screen() == "focus")
check("focus first item is Player Bars", model.selected() == "Player Bars")

model.move(1)
check("focus navigation moves", model.selected() == "Target Bar")

model.set_last_result("test result")
check("last result is retained", model.last_result() == "test result")

model.set_native_windows({ "items" })
check("native window snapshot is retained", model.native_windows()[1] == "items")

model.close_to_gameplay()
check("close returns to gameplay", model.screen() == "gameplay")

io.write(string.format("%d passed, %d failed\n", passed, failed))

if failed > 0 then
    os.exit(1)
end
````

port/phase-0d/tests/run-model-tests.sh

````sh
#!/usr/bin/env sh
set -eu

if command -v luac >/dev/null 2>&1; then
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/init.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/model.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/launcher.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/focus.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/integration.lua
    echo "PASS Lua syntax validation"
else
    echo "VERIFY luac unavailable; syntax validation not run"
fi

if command -v lua >/dev/null 2>&1; then
    lua port/phase-0d/tests/model_test.lua
else
    echo "VERIFY lua unavailable; model tests not run"
fi
````

port/phase-0d/README.md

````markdown
# XIHQ Vana Phase 0D Native Integration Proof

Package:

```text
xihq-vana-0.3.0-phase-0d-proof
```

This package is a reversible proof harness for:

- Start launcher ownership;
- Back HUD-focus ownership;
- controller navigation;
- native-window observation;
- supported existing-mod probes;
- safe close and gameplay resume.

It does not replace existing XIV visual mods.

It does not regenerate B01-B05 bundles.

It does not disable Enemy Info, HUD Toggles, Pad Bars, Spell Groups, XIV Config, Aggro, Player Bars, Target Bar, or any other existing mod.

## Permissions

```text
input.capture
actions
ui.native
```

## Important ownership rule

The package returns `false` for already-blocked Start and Back events. This is deliberate. A blocked event means another loaded filter already claimed the physical button. Force-consuming it would violate the one-input/one-owner rule and would not prove safe ownership.

The diagnostic counters expose this state:

```text
start_blocked
back_blocked
accepted_start
accepted_back
```

## Commands

```text
//xihq0d
//xihqlauncher
//xihqfocus
//xihqclose
```

The device test is controller-first and requires minimal typing. The only recommended command is `//xihq0d` after the physical tests, if diagnostics need to be recorded.
````

port/phase-0d/INSTALL.md

````markdown
# Phase 0D Installation

## Safety

Do not:

- uninstall an existing mod;
- disable an existing XIV mod;
- change existing shortcuts;
- change existing settings;
- replace the APK;
- regenerate bundles;
- edit Lua files on Android;
- alter B01-B05;
- change Pad Bars RB behavior;
- change Enemy Info Start behavior;
- change HUD Toggles Back behavior.

## Install

1. Build or copy the directory:

   ```text
   port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/
   ```

   into the Vana Client mods directory as the mod folder for `xihq-vana`.

2. Enable only the new `XIHQ Vana` package.

3. Leave every existing XIV mod and its current settings unchanged.

4. Enter the world with the physical controller connected.

5. Do not change the APK or Vana Client release.

## Rollback

Disable only `XIHQ Vana`.

Do not uninstall or change any existing XIV mod.

On unload, the package:

- removes its controller filter;
- removes its frame handler;
- removes its own HUD elements;
- returns to gameplay state;
- does not change native window state;
- does not change existing mod settings.
````

port/phase-0d/TEST-PLAN.md

````markdown
# Phase 0D Device Test Plan

Date:

```text
2026-12-19
```

Target:

```text
Device: Motorola moto g57 power
GPU: Adreno 710
Vana Client: newest installed release
Server: CatsEyeXI
UI: Modern primary; Classic Lite fallback only if already in use
Controller: physical gamepad
Existing package revision: record the built commit
```

## Test safety

Do not:

- uninstall any existing mod;
- disable any existing XIV mod;
- change existing shortcuts;
- change existing settings;
- replace the APK;
- regenerate bundles;
- edit Lua on Android;
- use `//buffs` manually before the Spell Groups test;
- change Enemy Info settings;
- change HUD Toggles settings;
- change Pad Bars settings.

If the proof behaves incorrectly, disable only `XIHQ Vana`.

## Test 0 — baseline

Record:

```text
Existing visuals unchanged: YES / NO
Existing shortcuts unchanged: YES / NO
Existing FPS:
Existing Lua errors:
Current native menu behavior:
```

## Test 1 — package load

1. Enable `XIHQ Vana`.
2. Enter the world.
3. Confirm the package loads without a Lua error.
4. Confirm existing XIV visuals remain unchanged.
5. Confirm the existing crossbar remains visible and unchanged.
6. Confirm FPS remains at the existing baseline.

Expected:

```text
PASS if XIHQ Vana loads and existing visuals remain unchanged.
FAIL if any existing visual, shortcut, setting, or package changes.
```

## Test 2 — Start launcher without Enemy Info interference

Precondition:

```text
No native menu open.
No chat line open.
Character is in the world.
```

1. Press Start once.
2. Observe whether the XIHQ launcher opens.
3. Observe whether Enemy Info also opens or toggles.
4. Press Start once again.
5. Observe whether the XIHQ launcher closes safely.

Record:

```text
XIHQ launcher opened: YES / NO
Enemy Info opened or toggled: YES / NO
Second Start closed XIHQ launcher: YES / NO
Native window list:
```

Acceptance:

```text
PASS only if XIHQ opens and Enemy Info does not also react.
VERIFY if Start was reported as blocked.
FAIL if both owners react to one physical Start press.
```

## Test 3 — Launcher navigation

1. Press D-pad Down.
2. Press D-pad Up.
3. Confirm the highlighted row changes and remains bounded.
4. Press B.
5. Confirm the launcher closes.
6. Confirm normal gameplay resumes.

Acceptance:

```text
PASS if navigation is controller-only and gameplay resumes.
FAIL if a navigation press leaks into an unintended game action.
```

## Test 4 — Back HUD focus without chat toggle

Precondition:

```text
No native menu open.
Chat line closed.
Launcher closed.
```

1. Press Back once.
2. Confirm XIHQ HUD Focus opens.
3. Confirm chat does not hide, show, or open.
4. Press Back again.
5. Confirm HUD Focus closes.
6. Confirm gameplay resumes.

Record:

```text
HUD Focus opened: YES / NO
Chat changed state: YES / NO
Back was blocked: YES / NO
Gameplay resumed: YES / NO
```

Acceptance:

```text
PASS only if HUD Focus opens and chat does not toggle.
VERIFY if Back was reported as blocked.
FAIL if both HUD Toggles and XIHQ react to one physical Back press.
```

## Test 5 — HUD focus component reachability

Open HUD Focus with Back.

Move through these rows with D-pad Down:

```text
Player Bars
Target Bar
Enemy Info
Aggro Details
Party List
Timers
Chat
```

For each row:

1. Press A.
2. Record the result displayed by the proof.
3. Confirm the existing visual component remains present.
4. Confirm no visual replacement occurs.

Expected proof behavior:

```text
Player Bars:
  provider detected or runtime status reported.

Target Bar:
  provider detected or runtime status reported.

Enemy Info:
  existing package detected; Start ownership remains separately tested.

Aggro Details:
  provider/startup status reported.

Party List:
  existing package remains untouched.

Timers:
  existing package remains untouched.

Chat:
  existing chat remains untouched.
```

Acceptance:

```text
PASS for reachability if every row can be selected without a crash.
VERIFY for provider opening where the installed mod has no confirmed controller service.
```

## Test 6 — Spell Groups

1. Open the XIHQ launcher with Start.
2. Select `Spell Groups`.
3. Press A.
4. Confirm the existing Spell Groups command path is invoked.
5. Confirm the existing Spell Groups window opens or reports its own refusal.
6. Close the window using its normal close input.
7. Confirm the XIHQ launcher is not left holding input.

Acceptance:

```text
PASS if the existing Spell Groups path opens safely.
VERIFY if the command dispatches but the installed Spell Groups package does not open.
FAIL if a second Spell Groups implementation is rendered by XIHQ.
```

## Test 7 — XIV Config

1. Open the launcher.
2. Select `XIV Config`.
3. Press A.
4. Confirm that the existing `xiv-config` provider is detected.
5. Record whether the installed provider opens its own window.
6. Close the window normally.
7. Confirm gameplay resumes.

Acceptance:

```text
PASS if the existing configuration provider opens safely.
VERIFY if the provider is reachable but no supported open operation is exposed.
FAIL if XIHQ creates a duplicate general-purpose configuration UI.
```

## Test 8 — Aggro details

1. Open HUD Focus.
2. Select `Aggro Details`.
3. Press A.
4. Confirm the existing `xiv-aggro` package remains the visual owner.
5. Confirm no duplicate aggro renderer appears.
6. Close safely.

Acceptance:

```text
PASS if existing Aggro details are reached without duplication.
VERIFY if only startup/provider presence can be confirmed.
FAIL if XIHQ renders a competing Aggro list.
```

## Test 9 — Native inventory

1. Close XIHQ launcher and HUD Focus.
2. Open the native main menu using the controller's existing configured menu input.
3. Select native inventory using the native menu controls.
4. Confirm `ui.native.windows()` reports the native inventory/item window.
5. Confirm XIHQ proof UI does not cover or replace it.
6. Close native inventory normally.
7. Confirm normal gameplay resumes.

Acceptance:

```text
PASS if native inventory opens and closes using the existing native controls.
FAIL if XIHQ hides, replaces, or traps the native inventory.
```

No undocumented direct native-inventory open API is used.

## Test 10 — native-window observation

While each native window is open, run:

```text
//xihq0d
```

Record:

```text
items
menu
config
mod window
other observed names
```

Expected:

```text
The diagnostic output reports the native window names.
The XIHQ proof UI does not alter the native window.
```

## Test 11 — safe close and gameplay resume

1. Open the XIHQ launcher.
2. Open HUD Focus.
3. Open one existing component or native window.
4. Close the component/window normally.
5. Press Back or B as appropriate.
6. Walk a short distance.
7. Confirm controller movement and normal game input work.
8. Confirm no XIHQ HUD proof remains after closing.

Acceptance:

```text
PASS if gameplay resumes without a stuck input or stuck proof panel.
FAIL if any button remains captured after close.
```

## Test 12 — rollback

1. Disable only `XIHQ Vana`.
2. Confirm existing XIV visuals remain.
3. Confirm existing controller behavior resumes.
4. Confirm Enemy Info and HUD Toggles retain their previous behavior.
5. Confirm no APK replacement or settings reset occurred.

Acceptance:

```text
PASS if disabling only XIHQ restores the pre-test setup.
FAIL if rollback requires changing another mod or setting.
```

## Final evidence

Capture:

```text
Screenshot: Start launcher
Screenshot: HUD Focus
Screenshot: existing Player Bars visible
Screenshot: existing Target Bar visible
Screenshot: existing Enemy Info visible
Screenshot: Spell Groups result
Screenshot: XIV Config result
Screenshot: Aggro result
Screenshot: native inventory open
Screenshot: //xihq0d diagnostics
FPS:
Lua errors:
Rollback result:
```
````

port/phase-0d/KNOWN-LIMITATIONS.md

````markdown
# Phase 0D Known Limitations

## Start and Back ownership

Vana's controller filters form a chain. An earlier filter may claim a button while later filters still observe it as `blocked`. The XIHQ proof package refuses already-blocked Start and Back events instead of force-consuming them.

Therefore:

```text
blocked Start = ownership conflict VERIFY
blocked Back = ownership conflict VERIFY
```

The package does not assume load order is a valid ownership solution.

The project plan identifies:

```text
Start owner conflict: xiv-enemy-info
Back owner conflict: xiv-hud-toggles
```

The companion settings required for production ownership are documented by the project plan but are not changed automatically in this Phase 0D proof.

## Existing component opening

The pinned project source confirms that `xiv-config` provides an `xiv_config` provider and an `info` operation. The exact operation for opening a configuration window is not confirmed by the pinned source excerpt and is not invented here.

Spell Groups has a confirmed `//buffs` command path. The proof uses that existing command rather than copying Spell Groups functionality.

Player Bars, Target Bar, Enemy Info, and Aggro remain visual owners. XIHQ probes their presence/startup state but does not render replacements.

## Native inventory

The Vana API provides native-window observation and keyboard handoff, but no generic documented `open_window("items")` function. Native inventory is therefore tested through the existing native menu/controller path.

## RB

RB single-owner investigation remains a non-blocking Phase 0C VERIFY item. This package does not add an RB callback, does not force-dispatch blocked RB, and does not promote frame polling to production ownership.
````

port/phase-0d/SOURCE-REVISION.txt

````text
Project revision:
1036bdc3f6164f7f0bc27926b6fe0d339994619c

Vana Client source:
de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Existing XIV mod source:
e698ed5

Phase:
0D — native integration proof

Response:
017

Prepared:
2026-12-19

Source documents consulted:
START-HERE.md
PROJECT-STATE.md
chat history/SUMMARY.md
chat history/016-astra-response-2026-12-19-phase-0c-acceptance.md
chat history/xihq-vana-port-plan-v1.0.md
port/phase-0c/DEVICE-TEST-2026-12-19.md
port/phase-0c/minimal-crossbar/router.lua
port/phase-0c/minimal-crossbar/crossbar.lua
port/phase-0c/minimal-crossbar/TEST-PLAN.md

Pinned Vana API documents consulted:
docs/modding/reference/ui.native.md
docs/modding/reference/input.md
docs/modding/reference/actions.md
docs/modding/reference/hud.md
docs/modding/reference/mods.md
docs/modding/reference/commands.md
docs/modding/reference/events.md
docs/modding/reference/globals.md

No APK replacement performed.
No existing mod disabled.
No bundle regenerated.
No B01-B05 baseline modified.
````

port/phase-0d/CHANGELOG.md

````markdown
# Changelog

## 0.3.0-phase-0d-proof — 2026-12-19

Added:

- reversible Phase 0D proof package;
- Start launcher proof;
- Back HUD Focus proof;
- controller navigation;
- native-window observation;
- provider/startup diagnostics;
- Spell Groups `//buffs` handoff;
- XIV Config provider probe;
- safe unload cleanup;
- offline model tests;
- minimal-typing device test plan;
- explicit blocked-input ownership diagnostics.

Preserved:

- existing XIV visuals;
- existing mod collection;
- B01-B05 protected bundles;
- existing Pad Bars behavior;
- RB diagnostic-only ownership status;
- rollback by disabling only XIHQ Vana.

Not included:

- Phase 0E;
- production RB ownership;
- automatic companion-setting changes;
- full provider-specific window adapters;
- production macro migration;
- APK changes;
- bundle regeneration.
````

port/phase-0d/ROLLBACK.md

````markdown
# Phase 0D Rollback

## Normal rollback

1. Open the Vana mod manager.
2. Disable only:

   ```text
   XIHQ Vana
   ```

3. Do not uninstall or disable another mod.
4. Return to gameplay.
5. Confirm the prior XIV setup resumes.

## Expected cleanup

On unload, XIHQ Vana removes:

```text
input.on_pad filter
frame event handler
XIHQ launcher HUD elements
XIHQ HUD Focus HUD elements
internal proof state
```

It does not remove:

```text
existing XIV HUD elements
native windows
existing mod settings
existing controller bindings
B01-B05 bundles
APK files
```

## If input remains captured

1. Disable only XIHQ Vana.
2. Leave the Vana Client running for one frame if possible.
3. Re-enter the world.
4. Confirm normal controller input.
5. Record the event as a Phase 0D failure.

Do not reset settings or change another mod to recover.
````

port/phase-0d/OFFLINE-TEST-RESULTS.md

````markdown
# Phase 0D Offline Test Results

## Static review

Performed against the package contents:

```text
Package paths are explicit.
No placeholder ellipses are used.
No existing-mod disable operation is present.
No APK operation is present.
No bundle regeneration operation is present.
No B01-B05 file is referenced for modification.
Unload cleanup is present.
Blocked Start and Back events are not force-consumed.
```

## Tests requiring Lua

Run:

```sh
sh port/phase-0d/tests/run-model-tests.sh
```

Expected model results:

```text
PASS initial screen is gameplay
PASS launcher opens
PASS launcher first item is HUD Focus
PASS launcher navigation moves
PASS launcher navigation remains bounded
PASS focus opens
PASS focus first item is Player Bars
PASS focus navigation moves
PASS last result is retained
PASS native window snapshot is retained
PASS close returns to gameplay
11 passed, 0 failed
```

## Not tested in this chat

The following require the actual Vana Client Android runtime:

```text
mod.toml acceptance by the installed Vana release
HUD rendering
input.on_pad ownership order
Enemy Info Start interference
HUD Toggles Back interference
Spell Groups window opening
XIV Config provider behavior
Aggro details reachability
native inventory opening
actual Android performance
physical rollback
```

All of those remain `VERIFY` until device testing is completed.
````

chat history/017-astra-response-2026-12-19-phase-0d-proof.md

````markdown
# Response 017 — Phase 0D native integration proof

## Decision

Phase 0D is authorized by Adam's latest instruction on December 19, 2026.

The pinned `PROJECT-STATE.md` authorization line is stale because it still says Phase 0D is not authorized. The latest instruction overrides it.

## Deliverable

Produced a reversible `xihq-vana-0.3.0-phase-0d-proof` package containing:

- Start launcher proof;
- Back HUD Focus proof;
- controller navigation;
- native-window observation;
- existing-provider probes;
- Spell Groups command handoff;
- safe close and unload cleanup;
- offline model tests;
- device test plan;
- rollback instructions;
- source revision record;
- known limitations.

## Ownership safety

The package does not force-consume already-blocked Start or Back events.

Blocked events remain diagnostic ownership conflicts:

```text
start_blocked
back_blocked
```

RB frame polling was not extended into Phase 0D and remains diagnostic only.

## Runtime status

Not yet accepted.

The following require Adam's device test:

- Start launcher without Enemy Info interference;
- Back HUD Focus without chat toggle;
- Player Bars reachability;
- Target Bar reachability;
- Enemy Info reachability;
- Spell Groups opening;
- XIV Config opening;
- Aggro details opening;
- native inventory opening;
- safe close;
- gameplay resume;
- rollback.

## Offline status

Package-level model tests are supplied.

Android runtime, Vana mod loading, native UI behavior, provider operations, and physical controller ownership were not executable in this chat.
````

Status update

Project status changes

````text
Old:
Phase 0C accepted (016) with VERIFY: 2s recovery timing, RB single-owner.
Phase 0D not authorized.

New:
Phase 0C accepted (016) with VERIFY: 2s recovery timing, RB single-owner.
Phase 0D in progress (017): reversible native integration proof package produced; Android runtime verification pending.
Phase 0E and Phase 1+ remain not authorized.
````

Exact replacement text for START-HERE.md

Replace the existing Phase 0D status line with:

````markdown
4. 🔄 **Phase 0D — Native integration proof** — authorized by Adam 2026-12-19; response 017 produced `xihq-vana-0.3.0-phase-0d-proof`; Android device verification pending
   - Start launcher proof without force-consuming blocked Enemy Info events.
   - Back HUD Focus proof without force-consuming blocked HUD Toggles events.
   - HUD focus rows for Player Bars, Target Bar, Enemy Info, Aggro, Party List, Timers, and Chat.
   - Existing Spell Groups `//buffs` handoff.
   - Existing XIV Config provider probe.
   - Native window observation and native inventory device test.
   - Safe close, gameplay resume, rollback.
````

Replace the stale Phase 0D summary near the end of START-HERE.md with:

````markdown
Phase 0D is in progress under `port/phase-0d/`. Response 017 produced the reversible native integration proof package and offline model tests. Android runtime verification remains pending. Do not begin Phase 0E or any later phase.
````

Exact replacement text for PROJECT-STATE.md

Replace the current phase section with:

````markdown
## Current phase

Phase 0D in progress (017): reversible native integration proof package produced; Android runtime verification pending. Phase 0C remains accepted with VERIFY: 2s recovery timing and RB single-owner.
````

Replace the next-task section with:

````markdown
## Next task

Run the Phase 0D device test plan in `port/phase-0d/TEST-PLAN.md` on the Motorola moto g57 power using the newest installed Vana Client release.

Record:
- Start ownership and Enemy Info interference;
- Back ownership and chat toggling;
- HUD focus reachability;
- Spell Groups;
- XIV Config;
- Aggro details;
- native inventory;
- safe close;
- gameplay resume;
- rollback.

Do not begin Phase 0E or later phases.
````

Replace the response-number line with:

````markdown
Next AI response number: **018**.
````

Files produced

````text
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/mod.toml
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/init.lua
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/model.lua
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/launcher.lua
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/focus.lua
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/integration.lua
port/phase-0d/tests/model_test.lua
port/phase-0d/tests/run-model-tests.sh
port/phase-0d/README.md
port/phase-0d/INSTALL.md
port/phase-0d/TEST-PLAN.md
port/phase-0d/KNOWN-LIMITATIONS.md
port/phase-0d/SOURCE-REVISION.txt
port/phase-0d/CHANGELOG.md
port/phase-0d/ROLLBACK.md
port/phase-0d/OFFLINE-TEST-RESULTS.md
chat history/017-astra-response-2026-12-19-phase-0d-proof.md
````

What I need from you

Run the device tests only.

1. Build/copy the package at:

````text
port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/
````

2. Enable only XIHQ Vana; do not disable or change any existing mod.

3. On the Motorola moto g57 power, test:

````text
Start launcher
Back HUD Focus
Player Bars
Target Bar
Enemy Info
Spell Groups
XIV Config
Aggro Details
Native Inventory
Safe close
Gameplay resume
Rollback
````

4. If diagnostics are needed, type:

````text
//xihq0d
````

5. Send the recorded results and screenshots.

No other design decision is blocking this phase.

Next step

Phase 0D acceptance review after the device evidence confirms safe Start ownership, safe Back ownership, required component/native reachability, safe close, gameplay resume, and independent rollback.

Phase 0E remains locked until Phase 0D is accepted.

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

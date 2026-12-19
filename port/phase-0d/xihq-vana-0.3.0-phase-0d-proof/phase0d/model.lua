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

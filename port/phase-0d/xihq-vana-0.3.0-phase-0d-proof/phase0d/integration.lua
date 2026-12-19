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

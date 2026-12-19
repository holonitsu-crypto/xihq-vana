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

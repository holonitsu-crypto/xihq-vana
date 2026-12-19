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

-- XIHQ Vana — Phase 0C minimal crossbar proof
--
-- Safety rules:
--   * Separate reversible mod.
--   * No existing mod files are changed.
--   * No automation permission.
--   * No Pad Bars runner reuse.
--   * No settings migration.
--   * No APK modification.
--   * Blocked input is never executed.
--   * Double-tap is observed and displayed, but does not dispatch a delayed action.
--
-- Phase 0C only. Do not add native handoff, launcher, HUD focus, targeting
-- integration, settings migration, or Phase 0D functionality here.

local crossbar = require("crossbar")
local router = require("router")
local recovery = require("recovery")

crossbar.init()
recovery.init()
router.init(crossbar, recovery)

commands.register("xihqcrossbar", function()
  crossbar.toggle_hud()
end)

commands.register("xihqcrossbar_status", function()
  local status = router.status()
  chat.add(("XIHQ Phase 0C: %s; set=%d; side=%s; owner=%s; suspended=%s"):format(
    status.enabled and "enabled" or "disabled",
    status.set,
    status.side,
    status.owner,
    status.suspended and "yes" or "no"
  ))
end)

events.on("load", function()
  crossbar.refresh()
end)

events.on("login", function()
  crossbar.refresh()
end)

events.on("unload", function()
  recovery.reset()
  router.reset()
  crossbar.clear()
end)

print("xihq-vana Phase 0C minimal crossbar proof loaded.")

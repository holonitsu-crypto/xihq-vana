-- Phase 0C emergency recovery.
--
-- Recovery is intentionally local to this proof mod:
--   * suspend action dispatch
--   * clear trigger/chord state
--   * clear HUD selection
--   * return stick ownership if this mod ever takes it
--
-- It does not disable or unload another mod.
-- It does not close native windows.
-- It does not change existing settings or shortcuts.

local M = {}

local state = {
  initialized = false,
  suspended = false,
  started_at = nil,
  holding = false,
  hold_seconds = 2,
}

function M.init()
  state.initialized = true
  state.hold_seconds = settings.get("recovery_seconds") or 2
end

function M.begin()
  if state.holding then
    return
  end

  state.holding = true
  state.started_at = clock()
end

function M.end_hold()
  state.holding = false
  state.started_at = nil
end

function M.update()
  if not state.holding or not state.started_at then
    return false
  end

  local elapsed = clock() - state.started_at
  if elapsed < state.hold_seconds then
    return false
  end

  state.suspended = not state.suspended
  state.holding = false
  state.started_at = nil
  return true
end

function M.is_suspended()
  return state.suspended
end

function M.resume()
  state.suspended = false
  state.holding = false
  state.started_at = nil
end

function M.reset()
  state.suspended = false
  state.holding = false
  state.started_at = nil
end

function M.status()
  return {
    suspended = state.suspended,
    holding = state.holding,
  }
end

return M

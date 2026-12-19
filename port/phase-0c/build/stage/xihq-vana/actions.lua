-- Phase 0C supported action dispatcher.
--
-- Only direct player-requested actions are accepted:
--   spell
--   ability
--   weaponskill
--   item
--   attack
--   target
--
-- No arbitrary commands, waits, multiline macros, automation, packet actions,
-- or embedded code are accepted.

local M = {}

local function valid_integer(value)
  return type(value) == "number" and value % 1 == 0 and value >= 0
end

local function target_or_nil(binding)
  if type(binding.target) == "string" and binding.target ~= "" then
    return binding.target
  end
  if valid_integer(binding.target) then
    return binding.target
  end
  return nil
end

function M.is_supported(binding)
  if type(binding) ~= "table" then
    return false
  end

  if binding.kind == "spell" then
    return valid_integer(binding.id)
  elseif binding.kind == "ability" then
    return valid_integer(binding.id)
  elseif binding.kind == "weaponskill" then
    return valid_integer(binding.id)
  elseif binding.kind == "item" then
    return valid_integer(binding.id)
  elseif binding.kind == "attack" then
    return true
  elseif binding.kind == "target" then
    return valid_integer(binding.id)
  end

  return false
end

function M.dispatch(binding)
  if not M.is_supported(binding) then
    return false, "unsupported binding"
  end

  local target = target_or_nil(binding)

  if binding.kind == "spell" then
    actions.cast(binding.id, target)
    return true, nil
  end

  if binding.kind == "ability" then
    actions.ability(binding.id, target)
    return true, nil
  end

  if binding.kind == "weaponskill" then
    actions.weaponskill(binding.id, target)
    return true, nil
  end

  if binding.kind == "item" then
    actions.use_item(binding.id, target)
    return true, nil
  end

  if binding.kind == "attack" then
    actions.attack(target)
    return true, nil
  end

  if binding.kind == "target" then
    actions.target(binding.id)
    return true, nil
  end

  return false, "unreachable binding"
end

return M

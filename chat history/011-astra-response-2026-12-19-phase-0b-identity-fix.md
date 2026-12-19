# Response 011 — Phase 0B continuation: device-observation analysis and identity-lookup fix

## Continuing

Continuing **Phase 0B — Passive integration probe**, specifically the post-device-test analysis and probe correction.

Deliverable: identify whether the successful probe run met the Phase 0B acceptance boundary, correct the inaccurate installed/loaded-mod identity reporting, and prepare a targeted reversible retest.

This reply does **not** begin Phase 0C. Phase 0B remains in progress until the identity-fix revision is installed and retested on the Android device.

## Source-of-truth and conflict handling

The supplied verified current state overrides stale fetched copies where they conflict. The pinned `PROJECT-STATE.md` still contains older Phase 0A/probe-pending wording, so its stale status lines must be replaced as specified below.

The passive probe uses documented `mods.list()` and `mods.installed()` fields. The API documents `id`, `name`, `enabled`, `loaded`, and command metadata for installed mods, and `id`, `name`, `provides`, timing, memory, and error fields for loaded mods. Therefore, the correction below uses the documented human-readable `name` field as a fallback when the expected static ID does not match the runtime ID. ([raw.githubusercontent.com](https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1bda5281aa517f2bc3fcc7e24f96da3c668/docs/modding/reference/mods.md))

## Phase 0B analysis

### Results from the successful 2026-12-19 device run

| Requirement | Result | Decision |
|---|---|---|
| Probe package built | PASS | Retain |
| Offline validator | PASS | Retain |
| Lua syntax validation | PASS | Retain |
| Correct archive root | PASS | Retain |
| Zero requested permissions | PASS | Retain |
| Dashboard opens | PASS after `define_window()` fix | Retain |
| Dashboard closes | PASS | Retain |
| Existing XIV visuals preserved | PASS | Retain |
| Existing shortcuts preserved | PASS | Retain |
| Controller observed passively | PASS: 54 events, 0 blocked | Retain |
| Controller input consumed | No | Retain |
| UI mode reporting | PASS after replacing `ui.native.config("modern_ui")` with `game.info().modern_ui` | Retain |
| Native-window reporting | PASS: `config`, `settings`, `mod window` | Retain |
| FPS/performance observation | PASS: 60 FPS during test | Retain |
| Last probe error | PASS: none after UI-mode fix | Retain |
| `buffs` ownership reporting | PASS: `xiv-rdm-buffs`, `xiv-spell-groups` | Retain |
| Party List/Cast Bar/Aggro/Spell Groups identity rows | INACCURATE for some runtime IDs | Fix required |
| Existing mod reload after reinstall | Device behavior recorded: toggle OFF/ON is required | Document |
| Phase 0C authorization | Not granted | Do not start |

### Root cause

The probe assumed that several static identifiers from the audit were identical to the runtime IDs returned by Vana Client:

```lua
"party-list-xiv"
"cast-bar-xiv"
"aggro-xiv"
"spell-groups"
```

The runtime dashboard showed those rows as `not found`, while Party List was visibly enabled in the Mods list. This establishes that the dashboard's exact-ID lookup was insufficient; it does not establish that the mods were absent.

The probe must therefore:

1. Prefer exact case-insensitive ID matching.
2. Fall back to a case-insensitive normalized name/token match using the documented `name` field.
3. Report the actual matched runtime ID.
4. Continue to report `not found` only when neither exact ID nor name/token matching finds a candidate.
5. Remain passive and make no mod-loading, unloading, settings, binding, or input-ownership changes.

### Acceptance decision

**Phase 0B is not finally closed yet.**

The original probe1 run satisfies the safety and passive-observation requirements, but the inaccurate identity rows are a probe defect that must be corrected and checked once on-device.

Current decision:

```text
PHASE_0B_BASELINE_ACCEPTED_WITH_FIX_REQUIRED
PHASE_0B_FINAL_ACCEPTANCE_PENDING_TARGETED_IDENTITY_RETEST
PHASE_0C_NOT_STARTED
```

No existing mod should be disabled, uninstalled, reset, rebound, or replaced. The identity fix is limited to probe display logic.

---

# Produced file: `port/phase-0b/probe1/init.lua.patch`

Apply this patch from the repository root:

````diff
diff --git a/port/phase-0b/probe1/init.lua b/port/phase-0b/probe1/init.lua
index 0000000..0000000 100644
--- a/port/phase-0b/probe1/init.lua
+++ b/port/phase-0b/probe1/init.lua
@@ -32,6 +32,7 @@ local state = {
   opened_once = false,
 }
 local loaded_mods = {}
 local installed_mods = {}
+local identity_matches = {}
 local command_owners = {}
 local provider_names = {}
 
@@ -104,11 +105,12 @@ local function installed_by_id(id)
 
 local function refresh_mod_snapshot()
   loaded_mods = {}
   installed_mods = {}
+  identity_matches = {}
   command_owners = {}
   provider_names = {}
   local loaded_ok, loaded = safe_call(mods.list)
@@ -151,6 +153,81 @@ local function provider_status(mod_id)
   return "loaded; provides " .. trim(table.concat(provides, ", "), 80)
 end
+
+local function normalized_identity(value)
+  value = safe_string(value, "")
+  value = string.lower(value)
+  return value:gsub("[^a-z0-9]+", "")
+end
+
+local function identity_tokens_match(value, tokens)
+  local normalized = normalized_identity(value)
+  for _, token in ipairs(tokens or {}) do
+    if not normalized:find(normalized_identity(token), 1, true) then
+      return false
+    end
+  end
+  return #tokens > 0
+end
+
+local function candidate_identity_match(candidate, spec)
+  if not candidate then
+    return false
+  end
+
+  local candidate_id = safe_string(candidate.id, "")
+  local wanted_id = safe_string(spec.id, "")
+
+  if wanted_id ~= "" and string.lower(candidate_id) == string.lower(wanted_id) then
+    return true, "exact id"
+  end
+
+  if identity_tokens_match(candidate_id, spec.tokens) then
+    return true, "id tokens"
+  end
+
+  if identity_tokens_match(candidate.name, spec.tokens) then
+    return true, "name tokens"
+  end
+
+  return false
+end
+
+local function find_mod(spec)
+  local exact_loaded = loaded_by_id(spec.id)
+  if exact_loaded then
+    identity_matches[spec.label] = {
+      id = exact_loaded.id,
+      name = exact_loaded.name,
+      method = "exact id",
+    }
+    return exact_loaded, true
+  end
+
+  local exact_installed = installed_by_id(spec.id)
+  if exact_installed then
+    identity_matches[spec.label] = {
+      id = exact_installed.id,
+      name = exact_installed.name,
+      method = "exact id",
+    }
+    return exact_installed, false
+  end
+
+  for _, candidate in pairs(loaded_mods) do
+    local matched, method = candidate_identity_match(candidate, spec)
+    if matched then
+      identity_matches[spec.label] = {
+        id = candidate.id,
+        name = candidate.name,
+        method = method,
+      }
+      return candidate, true
+    end
+  end
+
+  for _, candidate in pairs(installed_mods) do
+    local matched, method = candidate_identity_match(candidate, spec)
+    if matched then
+      identity_matches[spec.label] = {
+        id = candidate.id,
+        name = candidate.name,
+        method = method,
+      }
+      return candidate, candidate.loaded == true
+    end
+  end
+
+  return nil, false
+end
+
+local function mod_identity_status(spec)
+  local candidate, loaded = find_mod(spec)
+  if not candidate then
+    return "not found"
+  end
+
+  local match = identity_matches[spec.label]
+  local runtime_id = safe_string(candidate.id, "unknown-id")
+  local suffix = ""
+
+  if match and match.method ~= "exact id" then
+    suffix = " [" .. match.method .. "]"
+  end
+
+  if loaded then
+    return "loaded (" .. runtime_id .. ")" .. suffix
+  end
+
+  if candidate.enabled then
+    return "enabled/not loaded (" .. runtime_id .. ")" .. suffix
+  end
+
+  return "installed/off (" .. runtime_id .. ")" .. suffix
+end
+
 local function command_status(command)
   local owners = command_owners[command] or {}
   if #owners == 0 then
@@ -206,6 +293,17 @@ local function client_status()
   return "not exposed; VERIFY"
 end
 local function mod_status(mod_id)
+  return mod_identity_status({
+    label = mod_id,
+    id = mod_id,
+    tokens = {},
+  })
+end
+
+local function named_mod_status(label, id, tokens)
+  return mod_identity_status({
+    label = label,
+    id = id,
+    tokens = tokens,
+  })
+end
+
+local function legacy_mod_status(mod_id)
   local loaded = loaded_by_id(mod_id)
   local installed = installed_by_id(mod_id)
 
@@ -234,14 +332,14 @@ local function status_text()
     mode = "UI mode: " .. ui_mode(),
     controller = "Controller: " .. safe_bool(state.controller_connected, "CONNECTED", "NOT CONNECTED"),
     client = "Installed client: " .. client_status(),
     player_bars = "Player Bars       " .. mod_status("player-bars-xiv"),
-    party_list = "Party List        " .. mod_status("party-list-xiv"),
+    party_list = "Party List        " .. named_mod_status("Party List", "party-list-xiv", {"party", "list"}),
     target_bar = "Target Bar        " .. mod_status("target-bar-xiv"),
     enemy_info = "Enemy Info        " .. mod_status("xiv-enemy-info"),
-    cast_bar = "Cast Bar          " .. mod_status("cast-bar-xiv"),
+    cast_bar = "Cast Bar          " .. named_mod_status("Cast Bar", "cast-bar-xiv", {"cast", "bar"}),
     config = "Config            " .. mod_status("xiv-config"),
     skillchain = "Skillchain        " .. mod_status("xiv-skillchain"),
-    aggro = "Aggro             " .. mod_status("aggro-xiv"),
-    spell_groups = "Spell Groups      " .. mod_status("spell-groups"),
+    aggro = "Aggro             " .. named_mod_status("Aggro", "aggro-xiv", {"aggro"}),
+    spell_groups = "Spell Groups      " .. named_mod_status("Spell Groups", "spell-groups", {"spell", "group"}),
     start_conflict = "Start             STATIC: Enemy Info; runtime " ..
       (state.controller_seen and "observed passively" or "VERIFY"),

<!-- Extraction note: Astra ignored one-markdown format; first block verbatim, remaining files extracted from page download + separate test download, committed under port/phase-0b/. -->

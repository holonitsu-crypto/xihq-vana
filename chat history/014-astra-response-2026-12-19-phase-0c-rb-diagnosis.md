# Response 014 — Phase 0C RB diagnosis and targeted retest

## 1. Step / deliverable / output

- **Step:** Continue authorized Phase 0C only; diagnose the unverified RB paths without entering Phase 0D.
- **Deliverable:** Source-based RB ownership diagnosis, minimal reversible router correction, acceptance decision, and device retest procedure.
- **Output:** RB direct-set/cycling is not accepted yet. The primary failure is an ownership conflict with Pad Bars, not an RB mapping mistake.
- **Fetch status:** All nine pinned project documents fetched. Pinned Pad Bars source and manifest fetched successfully. The Vana source-tree/API fetch failed through the available browser fetcher, but this did not block the diagnosis because the project documents and exact Pad Bars source were available.

## 2. Findings, exact cause, and patch

### Confirmed source facts

1. Pad Bars consumes all four modifiers, including `rb`, and returns `true` for modifier events before XIHQ can process them. Its source explicitly treats shoulder/trigger buttons as belonging to Pad Bars while the mod is enabled. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua))
2. XIHQ's router exits immediately for `event.blocked`, so a blocked RB press cannot perform direct selection or begin the plain-RB cycle. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/7f10e292a273610cc00cdd071d407255dd3efe09/port/phase-0c/minimal-crossbar/router.lua))
3. The project plan already identifies this as a critical ownership conflict: Pad Bars owns RB, while XIHQ requires RB for set selection. The plan also states that standalone Pad Bars must not run alongside an active XIHQ crossbar; Pad Bars presentation/data may be reused, but its input capture and gameplay dispatch must be replaced. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/7f10e292a273610cc00cdd071d407255dd3efe09/chat%20history/xihq-vana-port-plan-v1.0.md))
4. The current router additionally relies on `pad.buttons.rb` during selector handling. Because Vana dispatches callbacks in a defined order while the current snapshot may already contain modifier information, the robust direct-set test must accept either the current snapshot or an RB-down edge already observed by the router. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/7f10e292a273610cc00cdd071d407255dd3efe09/chat%20history/xihq-vana-port-plan-v1.0.md))

### Diagnosis

- **RB+button direct set:** likely blocked by Pad Bars before XIHQ receives an unblocked RB event. A second possible issue is callback timing: the selector callback may see RB in the snapshot before the RB callback has updated router state.
- **Plain RB cycling:** same ownership problem. `handle_rb()` is correct for an unblocked press/release pair, but it cannot run if Pad Bars owns the RB event.
- **Actual slot dispatch:** already unverified independently. It must not be accepted from the current `dispatch=0` evidence because the tested slots may have been empty or the event may have been blocked.
- **Start+Back recovery:** still unverified. The previous nil-`buttons` crash was fixed locally, but recovery has not been proven on-device.
- **Rollback:** still unverified.
- **No visual regression:** currently supported by the retest screenshots and remains PASS for the tested load state.

### Minimal router correction

Apply this exact diff to:

`port/phase-0c/minimal-crossbar/router.lua`

```diff
@@
   previous_rb = false,
+  rb_down_seen = false,
@@
 local function direct_set(button, pad)
-  if not pad.buttons.rb or not DIRECT_SETS[button] then
+  local rb_held = pad.buttons.rb == true or state.rb_down_seen
+  if not rb_held or not DIRECT_SETS[button] then
     return false
   end
   crossbar.set_set(DIRECT_SETS[button])
   state.direct_set_used = true
   return true
 end
@@
   if down then
+    state.rb_down_seen = true
     state.direct_set_used = false
     crossbar.set_side("none")
     return true
   end
@@
   state.direct_set_used = false
+  state.rb_down_seen = false
   return true
 end
@@
     if event.blocked then
       if down then
         crossbar.record_duplicate()
       end
       return nil
     end
@@
     state.previous_rb = pad.buttons.rb == true
+    if not state.previous_rb and not (pad.buttons.rb == true) then
+      state.rb_down_seen = false
+    end
@@
   state.direct_set_used = false
+  state.rb_down_seen = false
   state.recovery_pair_seen = false
 end
```

### Required correction to the proposed diff

The frame cleanup portion above must not clear `rb_down_seen` merely because the frame snapshot has no RB value; that would erase state before a delayed selector callback on some controllers. Use this final exact replacement instead:

```diff
@@
-    state.previous_rb = pad.buttons.rb == true
-    if not state.previous_rb and not (pad.buttons.rb == true) then
-      state.rb_down_seen = false
-    end
+    state.previous_rb = pad.buttons.rb == true
@@
 function M.reset()
@@
   state.direct_set_used = false
+  state.rb_down_seen = false
   state.recovery_pair_seen = false
 end
```

The final intended behavior is:

- RB-down records `rb_down_seen=true`.
- RB+selector uses `pad.buttons.rb` **or** `rb_down_seen`.
- RB release cycles only when no selector was accepted.
- RB release then clears `rb_down_seen`.
- A blocked RB event remains unclaimed and is never dispatched by XIHQ.

This patch fixes the callback-order edge case only. It cannot override Pad Bars ownership. If Pad Bars blocks RB first, the router must continue to refuse dispatch; bypassing `event.blocked` would violate the one-input/one-owner rule and could cause duplicate actions.

### Patch validation

Offline validation to run after applying the diff:

```text
python3 port/phase-0c/tests/test_lua_syntax.py
python3 port/phase-0c/tests/test_crossbar_model.py
```

Expected result:

```text
Lua syntax: PASS
Crossbar model: PASS
```

The existing response-013 offline result was Lua syntax PASS and seven model tests PASS after correcting the RB-cycle expectation. No new execution was possible from this chat, so the patch is **VERIFY**, not claimed as executed.

### Package status

I could not commit, run Android packaging, install, or produce a new zip from this chat. No bundle regeneration was performed. B01–B05 and all existing XIV visuals remain protected. The exact source change above is the complete proposed router patch; no existing mod, APK, shortcut, setting, or bundle is modified.

## 3. Acceptance decision and device retest

### Phase 0C decision

`PHASE_0C: PARTIAL / NOT ACCEPTED`

Accepted:

```text
PASS:
- package load after local crash fix
- LT/RT single-side visual state
- LT->RT and RT->LT visual state
- RIGHT visual state
- double LT and double RT proof recording
- no Lua error during the supplied retest
- no observed visual change to the existing collection
- 60 FPS during the supplied retest
```

Still `VERIFY`:

```text
- RB + Y/B/A/X direct set
- RB + Up/Right/Down/Left direct set
- plain RB cycling
- actual non-empty slot dispatch
- blocked RB ownership behavior
- Start + Back recovery and SUSPENDED state
- rollback after disabling only XIHQ Vana
```

### Targeted retest A — establish whether Pad Bars owns RB

Do not change existing shortcuts, APK files, bundles, B01–B05, or unrelated mods.

1. Install the locally rebuilt package containing the router patch.
2. Keep the existing setup unchanged.
3. Enable XIHQ Vana according to the existing Phase 0C test procedure.
4. Perform one RB tap and record:
   - whether the HUD set changes;
   - whether `duplicate` increases;
   - whether any Pad Bars bar activates;
   - whether any native action fires.
5. Hold RB and press Y, then release Y and RB.
6. Repeat with A.
7. Record whether the XIHQ set changes or whether the event is blocked.

Interpretation:

```text
RB event blocked / Pad Bars activates:
    Pad Bars remains the owner.
    RB direct set and RB cycling are correctly NOT accepted.
    Integration ownership must be resolved before these behaviors can pass.

RB event reaches XIHQ unblocked but direct set fails:
    Apply the rb_down_seen patch and repeat.

RB event reaches XIHQ and direct set succeeds:
    Continue with the complete selector matrix below.
```

The Pad Bars source makes the blocked-event result the expected outcome when Pad Bars is enabled, because it consumes modifier events and requests `input.capture`. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua))

### Targeted retest B — only if the controller owner is XIHQ

Use this only in a test state where Pad Bars is not actively capturing controller input; do not alter the user's working setup unless that test state is already available.

Direct selection:

```text
RB + Y       -> set 1
RB + B       -> set 2
RB + A       -> set 3
RB + X       -> set 4
RB + Up      -> set 5
RB + Right   -> set 6
RB + Down    -> set 7
RB + Left    -> set 8
```

For each:

```text
1. Hold RB.
2. Press selector.
3. Release selector.
4. Release RB.
5. Confirm the requested set.
6. Confirm RB release does not advance the set.
```

Plain cycle:

```text
RB tap 1 -> set 2
RB tap 2 -> set 3
RB tap 3 -> set 4
RB tap 4 -> set 5
RB tap 5 -> set 6
RB tap 6 -> set 7
RB tap 7 -> set 8
RB tap 8 -> set 1
```

The expected direct-selection and cycling semantics are defined in the Phase 0C test plan. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/7f10e292a273610cc00cdd071d407255dd3efe09/port/phase-0c/minimal-crossbar/TEST-PLAN.md))

Slot dispatch:

```text
1. Populate or select one known non-empty proof binding.
2. Hold LT.
3. Press the known slot once.
4. Confirm exactly one dispatch.
5. Repeat with RT.
6. Repeat with LT+RT and RT+LT.
7. Confirm dispatch_count increments once per physical press.
8. Confirm duplicate_count does not increase for an unblocked press.
```

Recovery:

```text
1. Hold Start + Back for two seconds.
2. Confirm SUSPENDED.
3. Press LT, RT, one face button, and one D-pad direction.
4. Confirm no proof dispatch occurs.
5. Disable/reload only XIHQ Vana.
6. Confirm the existing setup resumes.
7. Confirm no stuck trigger or set state remains.
```

Rollback and recovery are explicitly required by the existing test plan and remain unverified. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/7f10e292a273610cc00cdd071d407255dd3efe09/port/phase-0c/minimal-crossbar/TEST-PLAN.md))

## 4. Self-check and status update

### Four-point self-check

1. **Scope:** Phase 0C only; Phase 0D and later phases were not started.
2. **Ownership:** Pad Bars remains the confirmed RB owner when enabled; no blocked event was bypassed.
3. **Protection:** No existing mod, visual, shortcut, setting, APK, bundle, or B01–B05 baseline was changed.
4. **Evidence:** Supplied screenshots are recorded as partial PASS only; RB, dispatch, recovery, and rollback remain VERIFY.

### Status update — exact replacements

Replace the stale `START-HERE.md` Phase 0/current-status text with:

```text
2. 🔄 Phase 0C — Minimal crossbar proof — authorized and in progress 2026-12-19
   - Response 013 proof package built: `xihq-vana-0.2.0-alpha1.zip`.
   - Offline Lua syntax validation PASS.
   - Offline crossbar model tests: 7 passed after correcting the RB-cycle expectation.
   - First device install crash fixed locally in `router.lua`:197 by correcting two
     `start_back_recovery` calls; local correction commit `fdc75b6`.
   - Retest proves load, SET1 LT_RT, RT_LT, RIGHT, double LT, double RT,
     dispatch=0, duplicate=0, READY, FPS 60, no Lua error, and unchanged visuals.
   - RB direct-set, plain RB cycling, actual slot dispatch, Start+Back recovery,
     and rollback remain VERIFY.
   - RB diagnosis identifies Pad Bars modifier capture as the primary ownership
     conflict. Do not bypass blocked events and do not accept RB behavior until
     ownership is isolated and retested.
   - Phase 0D and later phases remain not authorized.
```

Replace the stale `PROJECT-STATE.md` current phase/status section with:

```text
## Current phase

Phase 0C — Minimal crossbar proof (🔄 in progress, authorized 2026-12-19).
Phase 0A is complete and Phase 0B was accepted in response 012. Phase 0D and
later phases remain unauthorized.

## Current status

- ✅ Phase 0A source audit complete.
- ✅ Phase 0B passive integration probe accepted 2026-12-19 in response 012.
- 🔄 Phase 0C minimal crossbar proof started in response 013.
- ✅ Response-013 offline Lua syntax validation passed.
- ✅ Response-013 offline crossbar model tests passed: 7 tests.
- ✅ Local router crash fix recorded as commit `fdc75b6`; the incorrect
  `start_back_recovery` argument calls were corrected.
- ✅ Device retest proved load, LT/RT ordered states, RIGHT state, double-trigger
  proof recording, READY state, 60 FPS, no Lua error, and unchanged visuals.
- VERIFY: RB direct-set, plain RB cycling, actual slot dispatch, Start+Back
  recovery/SUSPENDED, and rollback.
- Source diagnosis: pinned Pad Bars captures modifier events, including RB,
  and its handler ignores already-blocked events. The XIHQ router also refuses
  blocked events. No blocked-event bypass is permitted.
- Next response number: 015 only after the response-014 retest evidence is
  available.
```

### Files produced

```text
In-chat deliverable:
- Response 014 — this diagnosis, exact router patch, validation commands,
  acceptance decision, and device retest procedure.

Repository file to create when committing:
- chat history/014-astra-response-2026-12-19-phase-0c-rb-diagnosis.md

Repository source change proposed:
- port/phase-0c/minimal-crossbar/router.lua
```

### What I need from you

A targeted device result for **Retest A** is sufficient:

```text
RB blocked by Pad Bars: yes/no
RB tap changed set: yes/no
RB+Y direct set: yes/no
RB+ A direct set: yes/no
duplicate counter after RB tests:
Pad Bars bar activated: yes/no
```

No source tree, controller model, Vana version, CatsEyeXI permission, or old plan is needed.

### Next step

Run Retest A without changing the working setup. If Pad Bars blocks RB, record that as the confirmed ownership conflict and leave RB behaviors unaccepted. If RB reaches XIHQ unblocked, apply the `rb_down_seen` patch, rerun the direct-set/cycle matrix, then test slot dispatch, Start+Back recovery, and rollback.

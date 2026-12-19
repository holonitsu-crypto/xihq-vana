# Phase 0D Device Test Plan

Date:

```text
2026-12-19
```

Target:

```text
Device: Motorola moto g57 power
GPU: Adreno 710
Vana Client: newest installed release
Server: CatsEyeXI
UI: Modern primary; Classic Lite fallback only if already in use
Controller: physical gamepad
Existing package revision: record the built commit
```

## Test safety

Do not:

- uninstall any existing mod;
- disable any existing XIV mod;
- change existing shortcuts;
- change existing settings;
- replace the APK;
- regenerate bundles;
- edit Lua on Android;
- use `//buffs` manually before the Spell Groups test;
- change Enemy Info settings;
- change HUD Toggles settings;
- change Pad Bars settings.

If the proof behaves incorrectly, disable only `XIHQ Vana`.

## Test 0 — baseline

Record:

```text
Existing visuals unchanged: YES / NO
Existing shortcuts unchanged: YES / NO
Existing FPS:
Existing Lua errors:
Current native menu behavior:
```

## Test 1 — package load

1. Enable `XIHQ Vana`.
2. Enter the world.
3. Confirm the package loads without a Lua error.
4. Confirm existing XIV visuals remain unchanged.
5. Confirm the existing crossbar remains visible and unchanged.
6. Confirm FPS remains at the existing baseline.

Expected:

```text
PASS if XIHQ Vana loads and existing visuals remain unchanged.
FAIL if any existing visual, shortcut, setting, or package changes.
```

## Test 2 — Start launcher without Enemy Info interference

Precondition:

```text
No native menu open.
No chat line open.
Character is in the world.
```

1. Press Start once.
2. Observe whether the XIHQ launcher opens.
3. Observe whether Enemy Info also opens or toggles.
4. Press Start once again.
5. Observe whether the XIHQ launcher closes safely.

Record:

```text
XIHQ launcher opened: YES / NO
Enemy Info opened or toggled: YES / NO
Second Start closed XIHQ launcher: YES / NO
Native window list:
```

Acceptance:

```text
PASS only if XIHQ opens and Enemy Info does not also react.
VERIFY if Start was reported as blocked.
FAIL if both owners react to one physical Start press.
```

## Test 3 — Launcher navigation

1. Press D-pad Down.
2. Press D-pad Up.
3. Confirm the highlighted row changes and remains bounded.
4. Press B.
5. Confirm the launcher closes.
6. Confirm normal gameplay resumes.

Acceptance:

```text
PASS if navigation is controller-only and gameplay resumes.
FAIL if a navigation press leaks into an unintended game action.
```

## Test 4 — Back HUD focus without chat toggle

Precondition:

```text
No native menu open.
Chat line closed.
Launcher closed.
```

1. Press Back once.
2. Confirm XIHQ HUD Focus opens.
3. Confirm chat does not hide, show, or open.
4. Press Back again.
5. Confirm HUD Focus closes.
6. Confirm gameplay resumes.

Record:

```text
HUD Focus opened: YES / NO
Chat changed state: YES / NO
Back was blocked: YES / NO
Gameplay resumed: YES / NO
```

Acceptance:

```text
PASS only if HUD Focus opens and chat does not toggle.
VERIFY if Back was reported as blocked.
FAIL if both HUD Toggles and XIHQ react to one physical Back press.
```

## Test 5 — HUD focus component reachability

Open HUD Focus with Back.

Move through these rows with D-pad Down:

```text
Player Bars
Target Bar
Enemy Info
Aggro Details
Party List
Timers
Chat
```

For each row:

1. Press A.
2. Record the result displayed by the proof.
3. Confirm the existing visual component remains present.
4. Confirm no visual replacement occurs.

Expected proof behavior:

```text
Player Bars:
  provider detected or runtime status reported.

Target Bar:
  provider detected or runtime status reported.

Enemy Info:
  existing package detected; Start ownership remains separately tested.

Aggro Details:
  provider/startup status reported.

Party List:
  existing package remains untouched.

Timers:
  existing package remains untouched.

Chat:
  existing chat remains untouched.
```

Acceptance:

```text
PASS for reachability if every row can be selected without a crash.
VERIFY for provider opening where the installed mod has no confirmed controller service.
```

## Test 6 — Spell Groups

1. Open the XIHQ launcher with Start.
2. Select `Spell Groups`.
3. Press A.
4. Confirm the existing Spell Groups command path is invoked.
5. Confirm the existing Spell Groups window opens or reports its own refusal.
6. Close the window using its normal close input.
7. Confirm the XIHQ launcher is not left holding input.

Acceptance:

```text
PASS if the existing Spell Groups path opens safely.
VERIFY if the command dispatches but the installed Spell Groups package does not open.
FAIL if a second Spell Groups implementation is rendered by XIHQ.
```

## Test 7 — XIV Config

1. Open the launcher.
2. Select `XIV Config`.
3. Press A.
4. Confirm that the existing `xiv-config` provider is detected.
5. Record whether the installed provider opens its own window.
6. Close the window normally.
7. Confirm gameplay resumes.

Acceptance:

```text
PASS if the existing configuration provider opens safely.
VERIFY if the provider is reachable but no supported open operation is exposed.
FAIL if XIHQ creates a duplicate general-purpose configuration UI.
```

## Test 8 — Aggro details

1. Open HUD Focus.
2. Select `Aggro Details`.
3. Press A.
4. Confirm the existing `xiv-aggro` package remains the visual owner.
5. Confirm no duplicate aggro renderer appears.
6. Close safely.

Acceptance:

```text
PASS if existing Aggro details are reached without duplication.
VERIFY if only startup/provider presence can be confirmed.
FAIL if XIHQ renders a competing Aggro list.
```

## Test 9 — Native inventory

1. Close XIHQ launcher and HUD Focus.
2. Open the native main menu using the controller's existing configured menu input.
3. Select native inventory using the native menu controls.
4. Confirm `ui.native.windows()` reports the native inventory/item window.
5. Confirm XIHQ proof UI does not cover or replace it.
6. Close native inventory normally.
7. Confirm normal gameplay resumes.

Acceptance:

```text
PASS if native inventory opens and closes using the existing native controls.
FAIL if XIHQ hides, replaces, or traps the native inventory.
```

No undocumented direct native-inventory open API is used.

## Test 10 — native-window observation

While each native window is open, run:

```text
//xihq0d
```

Record:

```text
items
menu
config
mod window
other observed names
```

Expected:

```text
The diagnostic output reports the native window names.
The XIHQ proof UI does not alter the native window.
```

## Test 11 — safe close and gameplay resume

1. Open the XIHQ launcher.
2. Open HUD Focus.
3. Open one existing component or native window.
4. Close the component/window normally.
5. Press Back or B as appropriate.
6. Walk a short distance.
7. Confirm controller movement and normal game input work.
8. Confirm no XIHQ HUD proof remains after closing.

Acceptance:

```text
PASS if gameplay resumes without a stuck input or stuck proof panel.
FAIL if any button remains captured after close.
```

## Test 12 — rollback

1. Disable only `XIHQ Vana`.
2. Confirm existing XIV visuals remain.
3. Confirm existing controller behavior resumes.
4. Confirm Enemy Info and HUD Toggles retain their previous behavior.
5. Confirm no APK replacement or settings reset occurred.

Acceptance:

```text
PASS if disabling only XIHQ restores the pre-test setup.
FAIL if rollback requires changing another mod or setting.
```

## Final evidence

Capture:

```text
Screenshot: Start launcher
Screenshot: HUD Focus
Screenshot: existing Player Bars visible
Screenshot: existing Target Bar visible
Screenshot: existing Enemy Info visible
Screenshot: Spell Groups result
Screenshot: XIV Config result
Screenshot: Aggro result
Screenshot: native inventory open
Screenshot: //xihq0d diagnostics
FPS:
Lua errors:
Rollback result:
```

# Phase 0C Device Test Plan

## Test safety

Do not:

- uninstall any existing mod;
- disable any existing XIV mod;
- change existing shortcuts;
- change existing settings;
- replace the APK;
- regenerate bundles;
- edit source files on Android;
- execute `//buffs`;
- test native launcher or HUD focus behavior;
- proceed to Phase 0D.

If the proof behaves incorrectly, disable only `XIHQ Vana` and verify that the existing setup resumes.

## Test environment

Record:

```text
Date:
Device: Motorola moto g57 power
Vana Client: newest installed release
Server: CatsEyeXI
Zone:
Character:
UI mode:
Controller:
Existing FPS:
Phase 0C package revision:
```

## Test 1 — load and rollback

1. Install the Phase 0C package.
2. Enable only `XIHQ Vana`.
3. Confirm no existing XIV visual changed.
4. Confirm existing shortcuts remain unchanged.
5. Open the crossbar with `/xihqcrossbar` if needed.
6. Disable only `XIHQ Vana`.
7. Confirm normal existing gameplay resumes.

Expected:

```text
PASS if the package loads and rollback is independent.
FAIL if any existing mod, visual, shortcut, setting, or APK changes.
```

## Test 2 — single trigger ownership

1. Hold LT.
2. Press each of:

   ```text
   Up, Right, Down, Left, Y, B, A, X
   ```

3. Release LT.
4. Repeat with RT.

Record:

```text
LT slots:
RT slots:
Unexpected native actions:
Duplicate actions:
Blocked events:
```

Expected:

- one proof slot per physical press;
- no duplicate action;
- no action when the selected slot is empty;
- no dispatch for previously blocked events.

## Test 3 — ordered dual triggers

### LT then RT

1. Press and hold LT.
2. Press and hold RT.
3. Confirm the HUD reports `LT_RT`.
4. Press one slot.
5. Release RT.
6. Release LT.

### RT then LT

1. Press and hold RT.
2. Press and hold LT.
3. Confirm the HUD reports `RT_LT`.
4. Press one slot.
5. Release LT.
6. Release RT.

Expected:

- the first trigger establishes the order;
- the second trigger does not produce two actions;
- only one chord side is active;
- both trigger orders remain distinguishable.

## Test 4 — simultaneous transition

1. Press LT and RT as simultaneously as practical.
2. Repeat with LT + A.
3. Repeat with RT + A.
4. Repeat with LT + D-pad.
5. Repeat with RT + D-pad.

Expected:

- at most one action dispatch;
- no duplicate action;
- deterministic chord display;
- no input loop or stuck modifier.

Record any ambiguity as VERIFY.

## Test 5 — double-tap proof

1. Double-tap LT within 300 ms.
2. Double-tap RT within 300 ms.
3. Repeat with slower taps outside the configured window.

Expected:

- the HUD records `double LT` or `double RT` for valid gestures;
- no delayed action is dispatched;
- no duplicate action is produced;
- slow taps do not register as double taps.

## Test 6 — direct set selection

Use:

```text
RB + Y       set 1
RB + B       set 2
RB + A       set 3
RB + X       set 4
RB + Up      set 5
RB + Right   set 6
RB + Down    set 7
RB + Left    set 8
```

For each set:

1. Hold RB.
2. Press the selector.
3. Release the selector.
4. Release RB.
5. Confirm the displayed set.

Expected:

- the requested set is selected;
- RB release does not advance to another set.

## Test 7 — plain RB cycling

1. Tap RB without another button.
2. Repeat eight times.

Expected:

```text
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 1
```

## Test 8 — blocked-event safety

If another mod or the client marks an event blocked:

1. Repeat the same physical press.
2. Check the proof footer.

Expected:

- the proof records the blocked event;
- the proof does not dispatch an action for that event;
- the duplicate counter may increase as diagnostic evidence;
- the original owner remains responsible for the input.

## Test 9 — controller recovery

1. Hold Start + Back for two seconds.
2. Confirm the HUD reports `SUSPENDED`.
3. Press LT, RT, face buttons, and D-pad.
4. Confirm no proof action dispatch occurs.
5. Disable and reload only `XIHQ Vana`.
6. Confirm existing gameplay resumes.

Expected:

- proof dispatch is suspended;
- existing mods are not disabled;
- existing visuals and shortcuts remain available after rollback;
- no stuck trigger state remains.

## Test 10 — performance observation

Record:

```text
FPS before enabling:
FPS with proof enabled and HUD hidden:
FPS with proof enabled and HUD visible:
Lowest observed FPS:
Any visible stutter:
Any Lua error:
```

Acceptance target:

- approximately 60 FPS on the existing device;
- no persistent Lua error;
- no visible input trap;
- no duplicate action.

The Phase 0C target is an observation, not a final performance acceptance. Full comparative measurement belongs to Phase 0E.

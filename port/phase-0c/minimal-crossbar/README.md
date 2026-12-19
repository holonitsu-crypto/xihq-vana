# XIHQ Vana Phase 0C — Minimal Crossbar Proof

This is a reversible development package for Phase 0C only.

It proves:

- eight-button Pad Bars ordering;
- LT and RT sides;
- LT → RT ordered chord;
- RT → LT ordered chord;
- double-LT and double-RT gesture detection;
- eight-set direct selection;
- RB tap set cycling;
- RB release suppression after direct selection;
- minimal direct action dispatch;
- blocked-input rejection;
- Start + Back recovery suspension.

It does not implement:

- the final 48-slot production crossbar;
- full macro migration;
- Pad Bars editor integration;
- native launcher behavior;
- HUD focus;
- targeting integration;
- native handoff;
- Phase 0D;
- settings migration;
- APK modification;
- replacement of Pad Bars;
- replacement of any existing XIV mod.

## Supported action bindings

The proof accepts only these binding forms:

```lua
{ kind = "spell", id = 1, target = "<t>", label = "Cure" }
{ kind = "ability", id = 1, target = "<t>", label = "Ability" }
{ kind = "weaponskill", id = 1, target = "<t>", label = "WS" }
{ kind = "item", id = 1, target = "<me>", label = "Item" }
{ kind = "attack", target = "<t>", label = "Attack" }
{ kind = "target", id = 123456, label = "Target" }
```

Arbitrary commands, multiline macros, waits, embedded code, packet actions, and automation are rejected.

## Default physical ordering

```text
up, right, down, left, y, b, a, x
```

## Trigger behavior

```text
LT              left side
RT              right side
LT then RT      lt_rt chord side
RT then LT      rt_lt chord side
double LT       proof event only
double RT       proof event only
```

## Direct set selection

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

A plain RB tap advances to the next set.

Releasing RB after direct selection does not advance the set again.

## Recovery

Hold Start + Back for the configured recovery duration.

The proof then:

- suspends action dispatch;
- clears trigger state;
- clears double-tap state;
- clears the visible active side;
- leaves existing mods installed and enabled;
- does not modify the APK;
- does not close native windows;
- does not change shortcuts or settings.

## Important visual note

This proof uses Vana HUD primitives and native action icons. It does not copy, regenerate, or replace the existing Pad Bars embedded assets. Existing visuals remain protected.

Exact Pad Bars artwork reuse requires a later deliberate integration step after the functional ownership boundary is device-validated.

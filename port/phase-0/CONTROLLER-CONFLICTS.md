# XIHQ Vana — Controller conflicts

Date: 2026-12-18
Phase: 0A
Status: IN PROGRESS
XIV revision: e698ed5

## Static controller capture candidates

- pad-bars
- target-cycle-xiv
- xiv-enemy-info
- xiv-hud-toggles

Machine-readable evidence:

tests/regression/controller-inputs.json

## C01 — Enemy Info

Source: xiv-enemy-info/init.lua

Conditional Start/Menu/Options ownership when enemy information is
displayed. Tracks the corresponding release.

Future action: configurable legacy shortcut and integrated panel access.

## C02 — HUD Toggles

Source: xiv-hud-toggles/init.lua

Configurable controller chat shortcut. Checks blocked state, typing,
events and relevant menu configuration.

Future action: retain existing visibility management and centralize
shortcut ownership.

## C03 — Recovery chord

Start and Back are independently claimed by existing packages.

VERIFY Android delivery, native behaviors, simultaneous transitions
and staggered transitions.

## C04 and C05 — Pad Bars

Source: pad-bars/init.lua

The primary filter captures modifier buttons. A recognized held mask
can consume slot input even when no macro is dispatched.

Mixed shoulder/trigger slot combinations yield in the inspected path.

Duplicate masks do not select a macro owner.

## A03 — Picker ownership

Source: pad-bars/src/icon_picker.lua

The icon picker separately registers gamepad navigation.

The inspected picker callback has no explicit blocked-event guard.

It also registers held-button repeat handling through a frame callback.

Future action: exclusive modal context, release cleanup and neutral
handoff.

## C06 — Target Cycle

Source: target-cycle-xiv/init.lua

Restricts filtering to horizontal D-pad transitions and ignores held
shoulder or trigger modifiers.

Its engaged selection path can request attack switching.

Future action: separate ordinary selection from deliberate attack.

## A04 — Request confirmation

Protected-call success is not authoritative confirmation of gameplay
state or server acceptance.

## Remaining gates

- Exhaustively enumerate filters in loose and embedded Lua sources.
- Enumerate keyboard filters and bindings.
- Inspect complete pinned client input dispatch.
- Inspect protected native interaction contexts.
- Confirm controller delivery on Android in authorized later testing.
- Prove no duplicate dispatch.
- Prove release ownership and disconnect recovery.

No controller behavior is changed by this document.

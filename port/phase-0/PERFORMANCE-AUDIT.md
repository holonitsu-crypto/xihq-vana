# XIHQ Vana — Performance audit

Date: 2026-12-18
Phase: 0A
Status: STATIC REVIEW IN PROGRESS

## Targets

- Sustained gameplay: approximately 60 FPS.
- Preferred integration delta: at most 0.30 ms.
- Normal integration ceiling: at most 0.50 ms.
- Combat integration ceiling: at most 0.75 ms.
- Duplicate gameplay requests: zero.
- Duplicate visible renderers: zero.
- Unrecoverable gamepad traps: zero.

## Baseline model

A = stock Modern
B = existing preferred XIV configuration
C = integrated setup

Integration delta is C minus B in frame intervals.

Total addon delta is C minus A in frame intervals.

## Confirmed static work

### Pad Bars

Presentation signature construction includes controller state,
screen information, activation assignments and displayed bindings.

Review reconstruction, recast processing and idle signature work.

### Pad Bars icon picker

A frame callback implements held-input repeat.

The early return and active repeat paths must be measured separately.

### Suggestions

The native battle-menu implementation registers a 0.01-second timer.

Rule evaluation has a distinct approximately 0.5-second guard.

Do not classify its complete callback workload as 2 Hz.

### RDM Buffs

A recurring 0.5-second refresh is registered.

### Target Cycle

Hostile-action observation and input-driven candidate processing
must be included.

### XIV Config

Catalogue refresh and configuration-owner calls occur during
configuration workflows.

### XIV Skillchain

Candidate preparation, caching, rendering and detail refresh are
separate potential costs.

## Measurements

No Android measurements have been performed during this audit.

The reference screenshot showing 59 FPS is a single observation
and not an averaged benchmark.

## Added runtime cost

This audit introduces no Android runtime code, callbacks, timers,
controller filters, HUD objects or assets.

## Outstanding work

- Complete callback enumeration.
- Complete recurring timer enumeration.
- Detect embedded callbacks.
- Identify hidden observer work.
- Identify data warming and startup work.
- Separate configured periods from actual dispatch frequency.
- Establish per-mod measurement availability.
- Measure on the authorized test device in Phase 0E.

# Phase 0B identity-reporting correction — 2026-12-19
## Problem
The successful probe1 device test showed:
- Party List visibly ON in the Mods list but reported `not found`;- Cast Bar reported `not found`;- Aggro reported `not found`;- Spell Groups reported `not found`.
This was caused by assuming that static audit identifiers were identical to the runtime identifiers returned by `mods.list()` and `mods.installed()`.
## Correction
The probe now:
1. Tries exact case-insensitive ID matching first.2. Falls back to normalized ID-token matching.3. Falls back to normalized display-name-token matching.4. Displays the actual runtime ID in the dashboard.5. Labels fallback matches as `[id tokens]` or `[name tokens]`.6. Still reports `not found` when no candidate matches.7. Does not change mod loading, permissions, settings, bindings, controller ownership, or visuals.
## Scope
This is a diagnostic display correction only. It is not Phase 0C and does not implement:
- crossbars;- targeting;- HUD focus;- launcher behavior;- native handoff;- gameplay action dispatch;- controller capture.
## Package revision
```textxihq-vana-0.1.1-probe1.zip```
## Required validation
Offline:
```shpython3 port/phase-0b/tests/validate_probe1.pypython3 port/phase-0b/tests/validate_probe1_identity.pysh port/phase-0b/tools/package_probe1.sh```
Device:
1. Leave all existing XIV mods and settings unchanged.2. Install `xihq-vana-0.1.1-probe1.zip`.3. If the client does not reload an already-enabled mod, toggle only the probe OFF and ON using the normal Mods window.4. Do not disable or uninstall any existing XIV mod.5. Open `/xihqprobe`.6. Record the four affected rows:   - Party List;   - Cast Bar;   - Aggro;   - Spell Groups.7. Confirm whether each row reports the actual runtime ID or remains `not found`.8. Confirm:   - UI mode remains MODERN;   - controller remains CONNECTED;   - blocked events remain 0 during passive observation;   - last probe error remains none;   - FPS remains approximately 60;   - existing visuals and shortcuts remain unchanged.9. Close the dashboard and verify normal gameplay recovery.10. Remove or disable only the probe if rollback is required.
## Acceptance rule
The identity correction passes if:
- Party List resolves to a runtime entry despite its differing ID, or the device evidence confirms the row is not represented by the available API metadata;- no existing mod or visual changes;- no controller event is consumed;- no new probe error appears;- the dashboard still opens and closes;- rollback remains independent and reversible.

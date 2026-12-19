# Phase 0B probe1 device test — 2026-12-19

Device: Motorola moto g57 power, newest Vana Client, CatsEyeXI, West Sarutabaruta (I-10), character Nitsuwu RDM60/NIN10.

## Bug found and fixed before successful test
First install: `//xihqprobe` failed with `no window "xihq_vana_probe"` — init.lua defined define_window() but never called it. Fixed by calling define_window() before ui.on registration; validator + Lua syntax PASS; zip rebuilt and reinstalled over the old one.

## Observations (screenshot, dashboard open, FPS 60)
- Controller: CONNECTED. Observed pad events: 54 (down 27, up 27, repeat 0, blocked 0, rate 1.58/s). Last pad event: b:up. Passive observation works.
- UI mode: VERIFY (not resolved by probe). Installed client: not exposed; VERIFY.
- Loaded: Player Bars, Target Bar, Enemy Info.
- Installed/off: Config, Skillchain.
- Not found: Party List, Cast Bar, Aggro, Spell Groups — Party List was ON in the Mods list, so probe identity lookup likely mismatches installed IDs for these; needs investigation.
- Start: STATIC Enemy Info; Back: STATIC HUD Toggles; LT/RT, LB/RB, D-pad: PASSIVE, no ownership claimed.
- buffs command owners listed: xiv-rdm-buffs, xiv-spell-groups (both present; ownership not executed/tested).
- Core ownership: PASSIVE. Recovery: AVAILABLE.
- Native windows: config, settings, mod window.
- Last probe error: `bad argument #1: error converting Lua string to u16 (expected number or string coercible to number...)` — non-fatal; some API call passes a string where a number is expected. Needs source identification.
- Mods window: 43 Lua mods installed, 30 on; 2 DAT packs installed/on. Probe listed ON as xihq-vana 0.1.0-probe1, zero permissions.

## Fix 2: ui_mode API
`ui.native.config("modern_ui")` was wrong: that API takes a numeric config id (u16 error). Correct source is `game.info().modern_ui`. After fix + toggling mod OFF/ON to reload (reinstall alone does not reload an enabled mod): UI mode MODERN, last probe error none, controller CONNECTED, pad events flowing, FPS 60.

## Identity-fix retest (0.1.1-probe1)
All four previously "not found" rows now resolve loaded via id tokens, revealing actual runtime IDs:
- Party List: loaded (xiv-party-list, id tokens)
- Cast Bar: loaded (xiv-cast-bar, id tokens)
- Aggro: loaded (xiv-aggro, id tokens)
- Spell Groups: loaded (xiv-spell-groups, id tokens)
UI mode MODERN, controller CONNECTED, pad events 44 (down 22/up 22/repeat 0/blocked 1), FPS 60, last probe error none.

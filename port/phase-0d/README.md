# XIHQ Vana Phase 0D Native Integration Proof

Package:

```text
xihq-vana-0.3.0-phase-0d-proof
```

This package is a reversible proof harness for:

- Start launcher ownership;
- Back HUD-focus ownership;
- controller navigation;
- native-window observation;
- supported existing-mod probes;
- safe close and gameplay resume.

It does not replace existing XIV visual mods.

It does not regenerate B01-B05 bundles.

It does not disable Enemy Info, HUD Toggles, Pad Bars, Spell Groups, XIV Config, Aggro, Player Bars, Target Bar, or any other existing mod.

## Permissions

```text
input.capture
actions
ui.native
```

## Important ownership rule

The package returns `false` for already-blocked Start and Back events. This is deliberate. A blocked event means another loaded filter already claimed the physical button. Force-consuming it would violate the one-input/one-owner rule and would not prove safe ownership.

The diagnostic counters expose this state:

```text
start_blocked
back_blocked
accepted_start
accepted_back
```

## Commands

```text
//xihq0d
//xihqlauncher
//xihqfocus
//xihqclose
```

The device test is controller-first and requires minimal typing. The only recommended command is `//xihq0d` after the physical tests, if diagnostics need to be recorded.

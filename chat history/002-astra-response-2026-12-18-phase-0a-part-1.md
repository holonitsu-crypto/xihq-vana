# XIHQ Vana — Phase 0A response, Part 1

Date: 2026-12-18
Specification: Plan v1.0
Status: IN PROGRESS
Authorized scope: Phase 0 only

## Source revisions

- vana-xiv-mods: e698ed5
- vana-client: de46e1bda5281aa517f2bc3fcc7e24f96da3c668

## Documents reviewed

- START-HERE.md
- PROJECT-STATE.md
- chat history/xihq-vana-port-plan-v1.0.md
- chat history/001-astra-response-2026-12-18-preparation.md
- port/reference-screenshots/README.md
- Both existing reference screenshots

The chat-history directory and recursive repository listings were
inaccessible during this review. Additional unseen response files
cannot be excluded.

## Work completed in this installment

All expected 24 manifest headers were located and their versions and
requested permissions were recorded.

Selected controller and dependency execution paths were inspected
against the pinned XIV source.

Pinned Vana manifest and command-dispatch implementation paths were
inspected.

## Important findings

C01: Enemy Info conditionally captures Start and its release.

C02: HUD Toggles captures its configured chat button and corresponding
release, subject to gameplay and menu conditions.

C04/C05: Pad Bars can capture valid controller input without executing
a populated macro.

C06: Target Cycle can request attack switching while engaged.

C07: Spell Groups and RDM Buffs both register buffs. The native command
dispatcher chooses the first eligible loaded registration. The RDM
ordinary command path can enter multi-action casting.

C08: Repository Pad Bars identity derives as pad-bars; Config and some
consumers reference pad-bars-expanded.

C09: Suggestions requests skillchain/rules, while the XIV provider
derives xiv-skillchain.

C12: Config executes its embedded src.catalog through the M18 loader.

C14: Staggered startup must not be treated as immediate provider failure.

## Additional findings

A01: The pinned host forces a declared Boolean on setting true when
loading a mod.

A02: Data ownership is associated with manifest identity.

A03: The Pad Bars icon picker has an independent gamepad filter and
frame-based repeat handling.

A04: Successful protected Lua calls do not establish confirmed
gameplay outcomes.

A05: Suggestions registers a fast native-menu timer separately from
its slower rule evaluation guard.

A06: Icon-picker repeat handling includes a registered frame callback.

## Visual preservation

The current screenshots show the preferred crossbar above the player
gauges. Preserve this arrangement rather than applying a conceptual
layout diagram as a mandatory replacement.

## Files

See port/phase-0/AUDIT-PROGRESS.md for evidence coverage and remaining
deliverables.

The source collector is:

port/phase-0/tools/audit.py

Its regression fixtures are under:

port/phase-0/tests/regression/

## Validation status

The collector was supplied but has not been executed.

No offline test results are claimed.

No Android tests have been performed.

No runtime Lua implementation or installable archive was produced.

## Next task

Continue Phase 0A with exhaustive Lua, bundle, manifest, dependency,
asset and packaging enumeration.

Do not begin Phase 0B until the static audit is complete.

Do not change the working Android installation.

Do not progress beyond Phase 0 without Adam's authorization.

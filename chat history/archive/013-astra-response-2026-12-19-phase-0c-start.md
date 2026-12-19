# Response 013 — Phase 0C start and minimal crossbar proof

## Continuing

Continuing Phase 0C — Minimal crossbar proof, newly authorized by Adam on 2026-12-19.

Deliverable:

- reversible crossbar proof;
- ordered dual triggers;
- double-tap proof;
- direct set selection;
- minimal supported action dispatch;
- controller recovery;
- blocked-event and duplicate-execution protection;
- offline tests;
- package script;
- device test plan.

Phase 0D and later phases remain unauthorized.

## Scope decisions

The proof is a separate `xihq-vana` mod and does not alter existing XIV mods, visuals, shortcuts, settings, APK files, bundles, or B01–B05 embedded baselines.

The proof does not use the existing Pad Bars automation/deferred macro path. It accepts only direct supported action bindings and uses no automation permission.

Double-tap is recorded as a proof gesture without delayed action dispatch. This is deliberate: delayed actions from a timer would require automation and could produce duplicate or stale gameplay actions.

The proof HUD uses Vana HUD primitives and native action icons. Existing Pad Bars artwork is not regenerated or replaced. Exact artwork ownership remains a follow-up VERIFY item.

## Validation supplied

Offline validation files:

- `port/phase-0c/tests/test_crossbar_model.py`
- `port/phase-0c/tests/test_lua_syntax.py`
- `port/phase-0c/tools/package_phase0c.sh`

Runtime Android validation is not executable from this chat and remains required.

## Explicit exclusions

This response does not implement:

- Phase 0D native handoff;
- launcher behavior;
- HUD focus;
- target cycle integration;
- native inventory access;
- Spell Groups or XIV Config handoff;
- settings migration;
- production macro migration;
- APK modification;
- existing-mod replacement;
- bundle regeneration.

<!-- Extraction: Astra ignored one-markdown format; page PDF fallback saved first, code blocks downloaded individually and committed under port/phase-0c/. Crossbar correction block applied locally. -->

# XIHQ Vana — Project State

Last updated: 2026-12-18

## Current phase
Phase 0A — Complete source and dependency audit (🔄 in progress, started 2026-12-18). Only Phase 0 is authorized. Do not progress beyond Phase 0 without Adam's authorization.

## Specification
Plan v1.0 — `chat history/xihq-vana-port-plan-v1.0.md`
(Old plan versions are outdated and not needed; do not ask for them.)

## Target
- Scope: Vana Client only
- Android
- Motorola moto g57 power
- Adreno 710
- CatsEyeXI — permission already obtained; do not ask staff again or gate work on approval
- Vana Client: newest release (confirmed 2026-12-18; do not ask for exact version again)
- Modern UI primary
- Classic Lite fallback
- Physical gamepad only (exact controller model not required; do not request it)

## Source references
- vana-xiv-mods: e698ed5 (`erburnhot4-commits/vana-xiv-mods`)
- vana-client: de46e1bda5281aa517f2bc3fcc7e24f96da3c668 (`arusiasotto/vana-client`)

## Repository layout
- `chat history/` — plan and numbered AI response markdown files (001, 002, ... in chronological order); future response .md files go here too
- `port/` — port work, including `port/reference-screenshots/`
- `other mods/` — other mods

## Current status
- 🔄 Phase 0A source audit in progress — Part 2 prepared 2026-12-18.
- All 24 expected manifests located; version and permission regression baseline recorded.
- Selected controller filters and provider dependencies reproduced against pinned source.
- Pinned Vana command dispatch confirms first eligible loaded owner for duplicate mod commands.
- Pad Bars historical identity discrepancy and Skillchain provider identity discrepancy reproduced statically.
- Additional audit findings A01–A15 recorded.
- Initial offline collector executed successfully on 2026-12-18.
- Exact XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
- Existing report: `port/phase-0/phase-0a-e698ed5-report/`.
- Mechanical inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates and 125 embedded module candidates.
- Corrected requested `ui.native` count: 11.
- Five M18 bundle differences B01–B05 investigated; preserve effective embedded behavior pending deliberate reconciliation.
- Extended offline validator and regression tests supplied but not yet executed.
- Exhaustive effective-source, asset, settings, dependency, controller, native ownership, migration and performance review remains incomplete.
- Latest response: `chat history/004-astra-response-2026-12-18-phase-0a-part-2.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe not yet built; first milestone `xihq-vana-0.1.0-probe1.zip`.
- No Android validation yet.

## Still needed from Adam
- Later: saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any

## Next task
Complete Phase 0A Part 2 validation using `port/phase-0/PART-2-VALIDATION.md`, `port/phase-0/tools/verify_part2.py` and `port/phase-0/tests/regression/test_verify_part2.py`.

Review the generated results, including B01–B05, effective source hashes, loader lists, asset integrity, manifest comparisons and Lua 5.4 syntax.

Continue Phase 0A with exhaustive effective-module, dependency, command, controller, pointer, keyboard, native ownership, storage, migration and recurring-work review.

Do not automatically regenerate divergent M18 bundles from loose sources.

Do not mark extended offline validation complete without executed results.

Do not begin Phase 0B until Phase 0A is complete.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.

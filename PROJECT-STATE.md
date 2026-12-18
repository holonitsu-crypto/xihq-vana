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
- Specification reviewed by GPT-6.3 Astra Thinking on 2026-12-18 (`chat history/001-astra-response-2026-12-18-preparation.md`)
- Architecture and mod ownership established
- Reference screenshots of current setup provided 2026-12-18 (`port/reference-screenshots/`)
- Installed mods match the GitHub XIV collection (confirmed 2026-12-18)
- 🔄 Phase 0A source audit in progress — Part 1 prepared 2026-12-18.
- All 24 expected manifest headers located; version and permission regression baseline recorded.
- Selected controller filters and provider dependencies reproduced against pinned source.
- Pinned Vana command dispatch confirms first eligible loaded owner for duplicate mod commands.
- Pad Bars historical identity discrepancy and Skillchain provider identity discrepancy reproduced statically.
- Additional audit findings A01–A06 recorded.
- Offline static inventory collector supplied in `port/phase-0/tools/audit.py`; not yet executed.
- Exhaustive recursive tree, asset, embedded-module and remaining behavioral audit pending.
- Latest response: `chat history/002-astra-response-2026-12-18-phase-0a-part-1.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe not yet built; first milestone `xihq-vana-0.1.0-probe1.zip`
- No Android validation yet

## Still needed from Adam
- Later: saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any

## Next task
Continue Phase 0A Part 2: obtain and verify complete pinned source inventories, enumerate executable Lua and embedded modules, compare bundles with editable sources, parse settings schemas, inventory assets and validate packaging.

Complete the remaining dependency, command, controller, native ownership, migration and performance audit before starting Phase 0B.

Do not mark offline validation complete without actual execution results.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.

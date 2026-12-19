# XIHQ Vana — Project State

Last updated: 2026-12-19

## Current phase
Phase 0B — Passive integration probe (🔄 in progress, authorized 2026-12-19; Phase 0A complete). Only Phase 0 is authorized; do not start Phase 0C without Adam's authorization. Do not progress beyond Phase 0 without Adam's authorization.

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
- `chat history/` — plan, `SUMMARY.md`, and the newest numbered AI response .md intact (001, 002, ... chronological; next is 012); older responses move to `chat history/archive/` and are summarized in `SUMMARY.md` (regenerated from the archived originals each time, never summary-of-summary). An LLM may fetch `chat history/archive/...` for exact detail if needed.
- `port/` — port work, including `port/reference-screenshots/`
- `other mods/` — other mods

## Current status
- ✅ Phase 0A source audit complete — Parts 1, 2 and 2A done 2026-12-18; Part 3A done 2026-12-19; Part 3B + completion review 008 + final static reconciliation 009 done 2026-12-19: S01-S06 PASS, PHASE_0A_STATIC_ACCEPTED, R01-R15 runtime VERIFY retained; Phase 0A complete; Phase 0B in progress (authorized 2026-12-19; probe 0.1.1-probe1 built, offline-validated and device-tested; identity retest PASS 2026-12-19 — actual runtime IDs xiv-party-list, xiv-cast-bar, xiv-aggro, xiv-spell-groups; UI MODERN, FPS 60, no probe error).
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
- Extended offline validation executed PASS 2026-12-18: Part 2 validator (regression 24 tests OK, full run exit 0, Lua 5.4 syntax 355/355, 87 unresolved literal asset candidates for Part 3, only command collision `buffs`; report `port/phase-0/phase-0a-e698ed5-part2-report/`) and Part 2A supplementary verifier (exit 0, Lua syntax 355 passed, PNG failures 0, duplicate asset groups 612; report `port/phase-0/phase-0a-e698ed5-verification-01/`). Source-containing diffs withheld in both reports.
- Exhaustive effective-source, asset, settings, dependency, controller, native ownership, migration and performance review remains incomplete.
- Part 3A findings A16–A27; 87 asset occurrences categorized (52/34/1); verify_part3.py executed PASS (24 tests OK, exit 0, review queue 75), report `port/phase-0/phase-0a-e698ed5-part3-report/`.
- Latest response (newest, intact): `chat history/011-astra-response-2026-12-19-phase-0b-identity-fix.md`. Responses 001-010 archived, summarized in `chat history/SUMMARY.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe built: `xihq-vana-0.1.1-probe1.zip` (identity fallback from response 011; validator + identity regression PASS).
- Android device validation done 2026-12-19 (probe dashboard + identity retest PASS; see `port/phase-0b/DEVICE-TEST-2026-12-19.md`).

## Still needed from Adam
- Later: saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any

## Next task

**Phase 0B acceptance decision (response 012)** — analyze device-test/retest observations, decide Phase 0B acceptance; do not start Phase 0C without Adam's authorization. Next AI response number: **012**.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.

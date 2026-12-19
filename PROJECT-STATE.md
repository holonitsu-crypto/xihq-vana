# XIHQ Vana — Project State

Last updated: 2026-12-19

## Current phase

Phase 0C — Minimal crossbar proof (🔄 in progress, authorized by Adam 2026-12-19; Phase 0A complete, Phase 0B accepted 2026-12-19 in response 012; responses 013-015 processed). Only Phase 0 is authorized. Phase 0D is not authorized and must not start without Adam's explicit authorization.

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
- `chat history/` — plan, `SUMMARY.md`, and the newest numbered AI response .md intact (001, 002, ... chronological; newest is 015, next is 016); older responses move to `chat history/archive/` and are summarized in `SUMMARY.md` (regenerated from the archived originals each time, never summary-of-summary). An LLM may fetch `chat history/archive/...` for exact detail if needed.
- `port/` — port work, including `port/reference-screenshots/`
- `other mods/` — other mods

## Current status
- ✅ Phase 0A source audit complete — Parts 1, 2 and 2A done 2026-12-18; Part 3A, Part 3B, completion review, and final static reconciliation done 2026-12-19: S01-S06 PASS, `PHASE_0A_STATIC_ACCEPTED`, R01-R15 runtime VERIFY retained for appropriate later validation.
- ✅ Phase 0B passive integration probe accepted 2026-12-19 in response 012 — `xihq-vana-0.1.1-probe1.zip` built, offline-validated, installed, device-tested, and identity-retested. Actual runtime IDs: `xiv-party-list`, `xiv-cast-bar`, `xiv-aggro`, `xiv-spell-groups`; UI `MODERN`; controller `CONNECTED`; FPS `60`; last probe error `none`; existing visuals and shortcuts unchanged.
- Phase 0B device evidence recorded 44 passive pad events with 1 already-blocked event. The probe did not consume input. The source of that blocked event remains VERIFY for later controller integration work.
- Phase 0C minimal crossbar proof exists (`port/phase-0c/`, `xihq-vana-0.2.0-alpha1.zip`, responses 013-015) and is not yet accepted. Device evidence: load OK, LT_RT/RT_LT/RIGHT, double LT/RT, RB set changing with Pad Bars working, duplicate=0, Start+Back suspend worked, rollback (disabling mod) fine, FPS 60, no Lua errors. Local fix commit `123b30e` after response 015: Set 1 LT+A = ATTACK proof slot (dispatch was permanently 0, all proof slots empty) and Start+Back second hold resumes (suspend was one-way); Adam's retest of dispatch + suspend/resume pending. Phase 0D remains not authorized.
- ✅ Phase 0A source audit complete — Parts 1, 2 and 2A done 2026-12-18; Part 3A done 2026-12-19; Part 3B + completion review 008 + final static reconciliation 009 done 2026-12-19: S01-S06 PASS, PHASE_0A_STATIC_ACCEPTED, R01-R15 runtime VERIFY retained; Phase 0A complete; Phase 0B accepted 2026-12-19 in response 012 (probe 0.1.1-probe1 offline-validated, device-tested, identity retest PASS — actual runtime IDs xiv-party-list, xiv-cast-bar, xiv-aggro, xiv-spell-groups; UI MODERN, FPS 60, no probe error).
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
- Latest response (newest, intact): `chat history/015-astra-response-2026-12-19-phase-0c-targeted-retest.md`. Responses 001-014 archived, summarized in `chat history/SUMMARY.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe built: `xihq-vana-0.1.1-probe1.zip` (identity fallback from response 011; validator + identity regression PASS).
- Android device validation done 2026-12-19 (probe dashboard + identity retest PASS; see `port/phase-0b/DEVICE-TEST-2026-12-19.md`).

## Still needed from Adam
- Later: saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any

## Next task

**Phase 0C acceptance decision (response 016) after Adam's retest of the `123b30e` fix** (LT+A dispatch increments by exactly 1; Start+Back suspend then resume).

Do not begin Phase 0D without Adam's separate authorization. No additional Phase 0B device test is required unless a later regression or new evidence specifically invalidates the acceptance record.

Next AI response number: **016**.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.

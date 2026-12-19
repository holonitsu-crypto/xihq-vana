# XIHQ Vana — Phase 0A progress

Date: 2026-12-18
Status: IN PROGRESS
Part: 1

## Completed evidence collection

- Controlling project documents reviewed.
- Both existing reference screenshots inspected.
- All 24 expected manifest headers located.
- Version and permission baselines recorded.
- Pinned manifest default identity behavior inspected.
- Pinned command-dispatch ownership inspected.
- Selected controller handlers inspected.
- Config embedded catalogue execution path inspected.
- Historical Pad Bars identity mismatch reproduced.
- Skillchain provider identity mismatch reproduced.
- Initial scheduling findings recorded.
- Offline inventory collector supplied.

## Additional findings

A01: Loaded Boolean on settings can differ from manifest defaults.

A02: Storage namespace depends on manifest identity.

A03: Pad Bars icon picker has a separate gamepad filter.

A04: Protected-call success is not authoritative gameplay confirmation.

A05: Battle Suggestions callback frequency and rule frequency differ.

A06: Icon-picker repeat handling registers a frame callback.

## Access limitations

Project chat-history directory enumeration failed.

The project, XIV and client recursive source-tree listings were not
accessible during preparation of this installment.

Individual raw files were accessible.

The existence of additional response documents is not excluded.

## Remaining static deliverables

- Exhaustive manifest parsing and entry verification.
- Full executable Lua and embedded module registry.
- Complete controller and keyboard filter inventory.
- Pointer-interaction inventory.
- Complete provider and consumer registry.
- Complete command registry.
- HUD and native resource ownership.
- Asset inventory and integrity checks.
- Packaging and bundle synchronization audit.
- Persistent settings and migration schemas.
- Complete timer and per-frame work audit.
- Offline collector execution and regression results.
- Additional pinned Vana implementation verification.

## Gates

Phase 0A is not complete.

Phase 0B has not started.

No installable package exists.

No Android gameplay or configuration changes are requested.

Do not advance beyond Phase 0 without Adam's authorization.

## Offline validation executed 2026-12-18 (by Muse, per Adam)

- `python3 -m py_compile port/phase-0/tools/audit.py` — OK, no syntax errors.
- `python3 port/phase-0/tools/audit.py --self-test` — PASS: fixture and collector self-tests.
- Inventory run against a `--no-checkout` clone of erburnhot4-commits/vana-xiv-mods:
  `python3 port/phase-0/tools/audit.py --xiv vana-xiv-mods --out phase-0a-e698ed5-report`
  Exit 0. Generated report uploaded at `port/phase-0/phase-0a-e698ed5-report/`.
- Summary: revision e698ed53f7feb0cad7ebc08cda7871ea42eb88fd (pin e698ed5),
  4201 tracked objects, 24 manifests, 230 Lua files, 3937 asset candidates,
  125 embedded-module candidates, 4 capture folders (pad-bars, target-cycle-xiv,
  xiv-enemy-info, xiv-hud-toggles), mechanical_checks_passed true,
  semantic_audit_complete false, lua_executed false, android_tested false, no errors.
- Warnings: 5 bundle comparisons DIFFERENT (focus-target-xiv/_m18_01.lua:src.xiv;
  target-bar-xiv/_m18_10.lua:src.xiv, _m18_11.lua:src.combat, _m18_12.lua:src.status_png;
  xiv-party-list/_m18_02.lua:src.status_png).
- Note: collector counts ui.native permission in 11 manifests; Part 1 prose said 12. VERIFY in Part 2.
- Chat-history listing verified 2026-12-18: only plan v1.0, response 001, and README
  were present before response 002 was added. No unseen response files.

## Phase 0A Part 2 — 2026-12-18

Status: IN PROGRESS

### Completed

- Reconciled initial collector execution with stale project-state prose.
- Corrected ui.native requested-permission count from 12 to 11.
- Recorded full XIV commit e698ed53f7feb0cad7ebc08cda7871ea42eb88fd.
- Investigated all five reported bundle source differences.
- Established effective embedded source as the compatibility baseline
  for B01–B05.
- Inspected Focus, Target Bar and Party List loader paths.
- Inspected native fallback discrepancies.
- Identified Target Bar spell provenance and Threnody artwork differences.
- Identified Party List status artwork differences for 110 and 294.
- Recorded additional findings A07–A15.
- Prepared BUNDLE-DIVERGENCES.md.
- Prepared initial ASSET-AUDIT.md.
- Prepared initial PACKAGING-AUDIT.md.
- Prepared initial HUD-CONFLICTS.md.
- Prepared extended offline validator and regression tests.

### Execution status

Part 1 collector: PASS, previously executed.

Part 2 validator: NOT YET EXECUTED.

Lua 5.4 complete syntax pass: NOT YET EXECUTED.

Android runtime validation: NOT PERFORMED.

### Remaining

- Execute Part 2 validation.
- Review all generated result records.
- Complete effective-module dependency resolution.
- Complete manifest settings and saved-data schemas.
- Complete controller, keyboard and pointer inventories.
- Complete command and provider registries.
- Complete native visibility and skin ownership.
- Complete recurring timer and frame-work review.
- Verify packaging against pinned Android installer implementation.
- Finish all ten required Phase 0A audit documents.

### Restrictions

Do not automatically synchronize the five divergent bundles.

Do not change the existing Android installation.

Do not begin Phase 0B before Phase 0A is complete.

Latest response:

chat history/004-astra-response-2026-12-18-phase-0a-part-2.md

### Part 2 validation executed 2026-12-18 (by Muse, per Adam)

- py_compile verify_part2.py: OK. --self-test: PASS. Regression tests: 24 ran, OK.
- Full validator run with Lua 5.4.7 luac against pinned clone: exit 0,
  mechanical_checks_passed true, no errors/warnings.
- Lua syntax: 355 checks, 0 failures. PNG structure checks: 3667.
- Unresolved literal imports: 0. Unresolved literal asset candidates: 87 (review in Part 3).
- Command collisions reported: buffs only. Bundle differences: 5 (B01-B05 protected).
- Generated report (JSON only; source-containing diffs withheld pending review):
  `port/phase-0/phase-0a-e698ed5-part2-report/`.

## Phase 0A Part 2A — 2026-12-18

Status: IN PROGRESS.

The original offline collector execution recorded above is accepted
as completed mechanical inventory evidence.

The original collector does not establish semantic audit completion.

### Additional findings

A07: The correct ui.native requested-permission count is 11, not 12.

A08: All five reported differing M18 module bodies have identified
static startup dependency paths.

A09: Target Bar loose and embedded sources differ in applying-action
tracking and spell-dependent status artwork selection. Status 217
has embedded generic mapping 215431.

A10: Party List embedded status 110 maps to 215567, while loose
source maps to 214833. Status 294 has no embedded replacement and
maps to 229047 in loose source.

A11: The effective Target Bar combat module includes approximately
0.2-second timer-provider caching, a 0.25-second reconciliation
callback with up to eight target visits per invocation, and a
separate one-second cleanup callback.

A12: Original collector occurrence counts combine physical loose
and embedded source. They must not be interpreted as confirmed
runtime registration counts.

### New material

- BUNDLE-AUDIT.md
- ASSET-AUDIT.md
- PACKAGING-AUDIT.md
- OFFLINE-VALIDATION.md
- tools/verify_inventory.py
- tests/regression/bundle-divergence.json

### Validation

The supplementary verifier is supplied but has not been executed.

Full generated-report reading remains incomplete.

The complete semantic explanation of the Focus source discrepancy
remains VERIFY.

No original XIV source or installed companion has been modified.

No new Android runtime code exists.

### Next task

Continue Phase 0A Part 2B with supplementary verification results,
complete generated evidence review, effective source classification,
asset dependency analysis and pinned Android installer verification.

Do not automatically regenerate differing M18 bundles.

Do not begin Phase 0B.

### Part 2A supplementary verification executed 2026-12-18 (by Muse)

Response 005 is a parallel Part 2 variant; response 004 remains the primary
Part 2 record. Supplementary verifier self-test PASS; full run with Lua 5.4.7
exit 0, mechanical_checks_passed true, no errors/warnings, Lua syntax 355
checks passed, PNG structural failures 0, bundle differences 5, duplicate
asset groups 612. Report JSON in `port/phase-0/phase-0a-e698ed5-verification-01/`
(source-containing bundle-diffs withheld).

## 2026-12-19 — Phase 0A Part 3A

Response:

chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md

Status:

Phase 0A remains in progress.

Previous Parts 1, 2 and 2A remain completed with their executed
validation results accepted.

Part 3A supplied:

- PART-3-SEMANTIC-AUDIT.md
- ASSET-RECONCILIATION-PART3.md
- MIGRATION-SCHEMAS.md
- PART-3-VALIDATION.md
- tools/verify_part3.py
- tests/regression/part3-baseline.json

New findings: A16–A27.

The complete previous unresolved-assets report was categorized:

- 52 Pad Bars icon-map fragment candidates.
- 34 conditional status-background references.
- One Player Bars dynamic fill template.

The inspected source confirms the apostrophe-fragmentation mechanism,
conditional status-rendering fallback variants, Player Bars dynamic
fill domain and legacy Pad Bars data structures.

Player Bars also checks the historical pad-bars-expanded editing
provider.

The existing Pad Bars editor-opening command can issue synthetic Escape
requests against native Settings. Do not transplant this behavior into
the integrated launcher.

The inspected Vana settings presentation caps numeric choice generation
at 200 increments.

The new Part 3 verifier has been supplied but execution is not yet
recorded.

Remaining work:

- Execute and review the new Part 3 evidence collection.
- Complete effective-source and deferred-module reconciliation.
- Complete pointer-only, keyboard and native ownership classifications.
- Reconcile provider contracts and callbacks.
- Complete saved-data schemas for remaining packages.
- Inspect exact pinned Android installer implementation.
- Close Phase 0A only after the remaining evidence is reviewed.

B01–B05 remain protected.

No source regeneration, installation changes, runtime implementation
or Android testing occurred in this installment.

Phase 0B has not started.

## 2026-12-19 — Phase 0A Part 3B static review

- Reviewed the executed Part 3 evidence at `phase-0a-e698ed5-part3-report/`.
- Confirmed mechanical collection PASS with no errors.
- Reconciled the 125 embedded-module candidates against recognized M18 loaders and loose-source SHA-256 records.
- Preserved divergent embedded B01–B05 behavior; no bundles regenerated.
- Classified all deferred-work candidates without promoting conditional modules to unconditional startup.
- Confirmed all 87 unresolved asset occurrences have supported dispositions:
  - 52 `SCANNER_FRAGMENT_RESOLVED`.
  - 34 `GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK`.
  - 1 `DYNAMIC_FAMILY_COMPLETE`.
- Confirmed Player Bars dynamic family completeness: 600 fills and 4 tracks.
- Reviewed manifest numeric-choice limitations and preserved source values without clamping.
- Reviewed Pad Bars active-bar, snapshot, trigger-key and generated-slot preservation requirements.
- Preserved provider aliases `pad-bars-expanded`, `skillchain`, `xiv_config` and `busy`.
- Reconciled physical controller, keyboard, synthetic and pointer ownership rules without implementing a router.
- Mapped native visibility and skin ownership for future implementation.
- Classified frame and timer candidates without claiming runtime cost measurements.
- Reviewed pinned Vana installer source behavior:
  - Android Downloads discovery.
  - ZIP/7z/RAR recognition.
  - `mod.toml` and identity handling.
  - hidden/traversal filtering.
  - `.partial` staging.
  - `.source` provenance.
  - Lua replacement and rollback behavior.
- Exact future archive-root acceptance remains runtime VERIFY.
- Phase 0A remains open.
- Phase 0B has not started.

## 2026-12-19 — Phase 0A completion review, response 008

Status: HOLD_FOR_FINAL_STATIC_RECONCILIATION

Parts 1, 2, 2A, 3A and 3B remain completed.

Previously executed validation remains accepted. No previous collector
or validator rerun is requested.

Completion review:

- PHASE-0A-COMPLETION-REVIEW.md
- COMPLETION-008-VALIDATION.md
- tests/regression/phase-0a-completion-008.json
- tools/verify_completion_008.py

Additional findings A28–A44:

- Five identified controller-filter registration sites across four
  capture-requesting packages; Part 3A lexical count omitted two
  protected alias registrations.
- Pinned Vana filter dispatch continues delivering blocked events
  and initially blocks the release of an already-taken button.
- Private release-state cleanup requires separate consideration.
- Hotbars XIV uses binds.set and binds.unset.
- Suggestions also requests skillchain/weapon_skills,
  skillchain/facts and timers/effects_on.
- Party List dynamically requests target-bar-xiv/casts_for and cast.
- Notify busy-provider loop expanded.
- Config service operations and named-layout storage identified.
- Hotbars macro-library, keyboard and character state documented.
- Spell Groups ordering and pruning storage documented.
- HUD Toggles restoration snapshots documented.
- Buff Bar placement deltas documented.
- Party List status ordering and hiding preferences documented.
- Recurring-work occurrence reconciliation:
  14 non-shadowed frame candidates, 35 non-shadowed recurring timer
  candidates and 18 non-shadowed deferred-work candidates.
- Installer implementation confirms static recognition of root-level
  and containing-folder manifests.
- Future project archive policy: exactly one root-level manifest
  with explicit xihq-vana identity.
- UI Skin staged workload and Status Art ownership retained.

The original 75-row Part 3 review queue has been grouped into
14 setting rows, 59 provider rows, one installer row and one
manual effective-source review row.

Runtime-only questions are explicitly retained as R01–R15.

Remaining static work S01–S06:

1. Residual effective-source reachability.
2. Provider caller graph and outstanding bundled client services.
3. Complete pointer and keyboard interaction matrix.
4. Native-operation ownership and restoration mapping.
5. Remaining package-specific saved-data schemas.
6. Outstanding evidence review and supplemental validation.

The response 008 validator is supplied, not executed.

B01–B05 remain protected effective embedded baselines.

No automatic regeneration, runtime code, Android installation,
gameplay execution, migration writes or archive creation occurred.

Phase 0A remains open.

Phase 0B has not started and is not authorized by this review.

Latest response:
chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md

Next response: 009

## 2026-12-19 — Phase 0A final static reconciliation, response 009
Status: PHASE_0A_STATIC_ACCEPTED

Parts 1, 2, 2A, 3A and 3B remain completed. Completion review 008 remains accepted.
Final static reconciliation:
- S01 effective-source reachability: PASS_WITH_RUNTIME_ACTIVATION_VERIFY.- S02 provider caller graph: PASS_WITH_DYNAMIC_PROVIDER_VERIFY.- S03 pointer and keyboard interaction matrix: PASS_WITH_RUNTIME_HANDOFF_VERIFY.- S04 native visibility and skin mapping: PASS_WITH_NATIVE_RUNTIME_VERIFY.- S05 persistent-data formats: PASS_WITH_NO_MIGRATION_WRITTEN.- S06 evidence completion: PASS.
Protected baselines:
- B01–B05 remain protected embedded compatibility baselines.- No automatic bundle regeneration is allowed.- Historical generated reports remain immutable.
Runtime-only register:
- R01–R15 remain explicitly retained for later authorized runtime work.
No runtime code, Android installation, migration write, archive creation, bundle regeneration, shortcut change, settings change, saved-layout change or APK replacement occurred.
Phase 0B has not started and requires explicit authorization.

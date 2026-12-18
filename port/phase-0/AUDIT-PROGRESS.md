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

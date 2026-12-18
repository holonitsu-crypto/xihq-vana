# XIHQ Vana — Phase 0A offline validation

Date: 2026-12-18
Status: IN PROGRESS

## Existing collector

Program:

tools/audit.py

Previously recorded execution:

- Python compilation: PASS.
- Collector self-tests: PASS.
- Pinned inventory generation: PASS.
- Mechanical errors: zero.
- Bundle comparison warnings: five.
- Semantic audit complete: false.
- Lua executed: false.
- Android tested: false.

Existing evidence:

phase-0a-e698ed5-report/

Do not overwrite this directory.

## Supplementary verifier

Program:

tools/verify_inventory.py

Dependencies:

- Python 3.11 or newer.
- Git.
- Original generated collector report.
- Original regression fixtures.
- Local XIV Git clone containing the pinned revision.
- Optional Lua 5.4 compiler for syntax validation.

The original no-checkout Git clone is sufficient.

## Commands

From the xihq-vana repository root, with the XIV clone located
in a sibling directory:

    python3 -m py_compile port/phase-0/tools/verify_inventory.py

    python3 port/phase-0/tools/verify_inventory.py --self-test

    python3 port/phase-0/tools/verify_inventory.py \
      --xiv ../vana-xiv-mods \
      --report port/phase-0/phase-0a-e698ed5-report \
      --out port/phase-0/phase-0a-e698ed5-verification-01 \
      --luac luac5.4

If the Lua 5.4 compiler is unavailable, omit the --luac argument.

Do not substitute a different Lua compiler version.

An existing output directory is not overwritten.

For a repeat run use a new numbered output directory.

## Expected self-test output

    PASS: supplementary verifier self-tests

## Expected baseline

- Full revision matches the pinned commit.
- Original report count is 12.
- Tracked objects: 4201.
- Manifests: 24.
- Physical Lua files: 230.
- Asset candidates: 3937.
- Embedded module candidates: 125.
- Existing bundle differences: 5.
- ui.native requests: 11.
- input.capture requests: 4.
- Empty permission lists: 5.

Any new failures require investigation.

Do not alter the source packages merely to obtain a passing report.

## Exit codes

0: No supplementary mechanical errors detected.

1: One or more supplementary mechanical checks failed.

2: Execution, input, environment or report error.

An exit code of zero does not establish semantic audit completion,
runtime correctness, Android compatibility or release readiness.

## Generated files

- summary.json
- original-report-sha256.json
- package-inventory.json
- manifest-settings.json
- declared-commands.json
- bundle-comparisons.json
- bundle-differences.json
- status-map-differences.json
- asset-integrity.json
- duplicate-assets.json
- png-failures.json
- case-collisions.json
- classified-candidates.json
- lua-syntax.json
- bundle-diffs/

## Limitations

The M18 extraction follows the original collector's supported
long-bracket source representation.

Static extraction is not a complete Lua parser.

The source classification does not establish complete reachability.

Classification as a shadowed loose candidate does not prohibit a
separate direct file read or alternate loading path.

The status-map parser supports the inspected literal numeric tables.

Dynamic mappings require separate semantic inspection.

PNG validation checks structural integrity and CRCs, not full decoded
pixel correctness.

Lua compiler syntax checking does not execute mod code or validate
host-provided facilities.

## Android

No Android test is requested for this validation.

No mods should be installed, removed, disabled or modified.

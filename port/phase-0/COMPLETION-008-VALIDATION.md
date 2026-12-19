# Phase 0A completion-review validation — Response 008

Date: 2026-12-19
Status: SUPPLIED; NOT EXECUTED

## Purpose

Validate the additional completion-review baseline against the existing
Part 3 generated evidence and explicitly pinned upstream Git objects.

Do not rerun finished Part 1, Part 2, Part 2A or Part 3A validation.

## Requirements

- Python 3.11 or newer.
- Git.
- Existing xihq-vana repository.
- Existing vana-xiv-mods clone containing the pinned revision.
- Existing vana-client clone containing the pinned revision.
- Existing Part 3 generated report.

No Lua compiler is required.

No Android installation or device connection is required.

## Expected workspace

    workspace/
        xihq-vana/
        vana-xiv-mods/
        vana-client/

The upstream repositories may remain no-checkout clones.

## New files required

    xihq-vana/port/phase-0/tools/verify_completion_008.py
    xihq-vana/port/phase-0/tests/regression/phase-0a-completion-008.json

## Step 1 — Syntax and self-tests

From the workspace directory:

    python3 -B -c "from pathlib import Path; p=Path('xihq-vana/port/phase-0/tools/verify_completion_008.py'); compile(p.read_text(encoding='utf-8'),str(p),'exec')"

    python3 -B xihq-vana/port/phase-0/tools/verify_completion_008.py --self-test

The supplied test suite contains eighteen tests.

Expected:

- Python compilation succeeds.
- All tests pass.
- Exit code 0.

These are expected results, not previously executed results.

## Step 2 — Additional evidence review

From the workspace directory:

    python3 -B xihq-vana/port/phase-0/tools/verify_completion_008.py \
      --xiv vana-xiv-mods \
      --vana vana-client \
      --out phase-0a-e698ed5-completion-008-report

The output directory must not already exist.

The validator rejects an output directory inside a source repository.

The validator does not update prior reports.

## Step 3 — Expected evidence

The supplementary validator checks:

- Source pins.
- Existing Part 3 mechanical PASS.
- 24 manifests.
- 230 physical Lua files.
- 125 embedded candidates.
- 49 bundle containers.
- Five protected divergences.
- Two indirect embedded status modules.
- 87 asset dispositions.
- 75 original review rows.
- 59 provider review rows.
- Fourteen numeric setting review rows.
- Raw and non-shadowed recurring-work counts.
- Per-package recurring-work counts.
- Selected source markers for the new findings.

Expected non-shadowed occurrence counts:

- Frame callbacks: 14.
- Recurring timers: 35.
- Deferred work: 18.

These are source candidates, not runtime measurements.

## Step 4 — Generated files

The output directory contains:

    summary.json
    queue-groups.json
    recurring-reconciliation.json
    module-reconciliation.json
    source-markers.json
    supplementary-source-sites.json
    vana-skillchain-candidates.json

Review summary.json first.

A successful evidence check should report:

    supplementary_checks_passed: true
    errors: []
    semantic_audit_complete: false
    phase_0b_started: false
    lua_executed: false
    android_tested: false
    migration_written: false
    archive_created: false
    bundles_regenerated: false

The exact final source-site and client-candidate lists are not
predicted in advance.

## Step 5 — Manual review

Inspect:

1. Any additional gamepad candidate paths.
2. Any module with unconfirmed precedence.
3. All newly identified keyboard binding sites.
4. Previously unclassified service calls.
5. File-backed storage and storage aliases.
6. Native operations and their actual owners.
7. Pointer-only candidates and their alternatives.
8. Vana Skillchain-related source paths and service registrations.

A path containing the word skillchain is a candidate, not proof of
a loaded provider.

A zero-result filename search is not proof that the service is absent.

## Step 6 — Result handling

Exit code 0:

The supplementary mechanical checks passed.

Continue final static reconciliation.

Exit code 1:

A checked baseline or source expectation differs.

Preserve the output and inspect the named mismatch.

Do not edit a fixture solely to make the result pass.

Exit code 2:

A required input, Git object or report is unavailable or invalid.

Correct the input issue without modifying the installed Android
configuration.

## Step 7 — Optional repository evidence retention

After successful execution and review, the generated JSON files
may be copied into:

    port/phase-0/phase-0a-e698ed5-completion-008-report/

Do not overwrite a prior report directory.

Do not add upstream source bodies, source-containing diffs,
account data, credentials, private configuration or device backups.

## Acceptance limitation

Passing this validator does not authorize Phase 0B.

Phase 0A closure requires a separate recorded human-readable
semantic acceptance decision.

No device-side action is required.

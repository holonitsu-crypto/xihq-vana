# XIHQ Vana — Phase 0A Part 2 validation

Date: 2026-12-18
Status: EXECUTED 2026-12-18 — PASS (see AUDIT-PROGRESS.md)

## Purpose

Reconcile the complete existing mechanical report with the pinned XIV
source tree.

Record content hashes, embedded module comparisons, selected status
artwork mappings, manifest details, structural PNG checks, source
candidate references and Lua 5.4 syntax results.

This is not a runtime mod.

## Requirements

- Python 3.11 or newer.
- Git.
- Existing project repository.
- Existing pinned XIV Git repository.
- Lua 5.4 compiler for syntax validation.

The XIV repository may be a no-checkout clone.

## Expected directory layout

workspace/
    xihq-vana/
    vana-xiv-mods/

The generated result directory must be outside both the original
source repository and port/phase-0/.

## Commands

Run from the xihq-vana repository root.

Check Python syntax:

    python3 -m py_compile port/phase-0/tools/verify_part2.py

Run the built-in validator self-test:

    python3 port/phase-0/tools/verify_part2.py --self-test

Run the separate regression tests:

    python3 port/phase-0/tests/regression/test_verify_part2.py

Confirm the Git revision:

    git -C ../vana-xiv-mods rev-parse e698ed5

Expected revision:

    e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Confirm the Lua compiler:

    luac5.4 -v

Run the full static checks:

    python3 port/phase-0/tools/verify_part2.py \
        --xiv ../vana-xiv-mods \
        --out ../phase-0a-e698ed5-part2-report \
        --luac luac5.4

If no Lua compiler is available, the inventory checks can still run:

    python3 port/phase-0/tools/verify_part2.py \
        --xiv ../vana-xiv-mods \
        --out ../phase-0a-e698ed5-part2-report-no-luac

This second command does not establish Lua syntax acceptance.

## Expected baseline

- 4201 tracked objects.
- 24 manifests.
- 230 physical Lua files.
- 3937 asset candidates.
- 125 embedded module candidates.
- Five protected bundle discrepancies.
- 11 ui.native manifest requests.
- 10 actions manifest requests.
- Four input.capture manifest requests.
- One automation manifest request.
- One packets.read manifest request.
- Five manifests without requested permissions.

If the physical and extracted module baselines reconcile, the full
syntax run should attempt 355 compiler checks.

This is an expectation, not a previously executed result.

## Exit codes

0: Implemented mechanical checks completed without recorded errors.
1: Verification completed and recorded one or more errors.
2: Setup, input or execution failure.

Warnings and unresolved candidates require review even after exit 0.

## Generated output

- summary.json
- files.json
- owners.json
- assets.json
- remaining-files.json
- manifests.json
- embedded-modules.json
- loaders.json
- imports.json
- unresolved-imports.json
- literal-assets.json
- unresolved-assets.json
- status-assets.json
- alternative-target-artwork.json
- source-category-counts.json
- command-collisions.json
- lua-syntax.json
- path-collisions.json
- diffs/B01.diff
- diffs/B02.diff
- diffs/B03.diff
- diffs/B04.diff
- diffs/B05.diff

The diff files compare normalized loose sources to extracted embedded
sources. They are diagnostic evidence, not patches to apply.

Review public redistribution permissions before publishing complete
source diffs.

## Limitations

The validator uses the same embedded-source extraction convention as
the original collector.

Independent Lua-aware bundle parsing remains desirable.

The validator does not:

- Execute mod code.
- Simulate Vana.
- Establish actual Android installation identities.
- Guarantee complete dynamic import resolution.
- Guarantee complete dynamic asset resolution.
- Fully decode PNG pixels.
- Verify native settings persistence.
- Establish real frame cost.
- Establish server compatibility.
- Establish complete semantic audit coverage.

## Rollback

Delete only the newly generated verification output directory if it
is no longer needed.

Do not delete or modify the source repositories.

No Android rollback is necessary.

# Phase 0A Part 3 offline validation

Date: 2026-12-19
Status: SUPPLIED; NOT EXECUTED

## Program

tools/verify_part3.py

## Baseline

tests/regression/part3-baseline.json

## Requirements

- Python 3.11 or newer.
- Git.
- Existing xihq-vana repository.
- Existing XIV Git repository containing the pinned commit.
- Vana Git repository containing the pinned release commit for
  installer implementation discovery.

No Lua compiler is required for this installment.

Previous Lua syntax and PNG validation are accepted.

No Android device is required.

## Expected workspace

workspace/
    xihq-vana/
    vana-xiv-mods/
    vana-client/

The Git repositories may be no-checkout clones.

The output directory must not already exist.

Keep the generated output outside all three repositories.

## Step 1 — Run the built-in tests

From the workspace directory:

python3 -B xihq-vana/port/phase-0/tools/verify_part3.py --self-test

Expected:

- All supplied regression tests pass.
- Exit code 0.

The expected result is not an executed result.

Stop and retain the test output if any test fails.

## Step 2 — Full collection

From the workspace directory:

python3 -B xihq-vana/port/phase-0/tools/verify_part3.py \
  --xiv vana-xiv-mods \
  --vana vana-client \
  --out phase-0a-e698ed5-part3-report

Expected:

- 24 manifests.
- 230 physical Lua files.
- 125 embedded module candidates.
- 49 detected M18 bundle containers.
- 87 original unresolved asset occurrences.
- 52 Pad Bars fragment candidates.
- 34 status-background references.
- One Player Bars formatted image template.
- 600 expected Player Bars fill paths.
- Four expected Player Bars track paths.
- 41 distinct declared names.
- 42 declaration-owner relationships.
- One declared command collision.

Any divergence must be investigated rather than corrected by editing
the baseline automatically.

## Optional collection without a Vana checkout

If the Vana source repository is temporarily unavailable:

python3 -B xihq-vana/port/phase-0/tools/verify_part3.py \
  --xiv vana-xiv-mods \
  --out phase-0a-e698ed5-part3-report

The remaining XIV evidence can still be collected.

The installer status will remain:

VERIFY_VANA_REPOSITORY_NOT_SUPPLIED

This does not complete the packaging audit.

## Obtaining a read-only Vana source checkout when needed

From the workspace directory, only if vana-client does not already
exist:

git clone --no-checkout https://github.com/arusiasotto/vana-client.git vana-client

Check the required commit:

git -C vana-client cat-file -t de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Expected output:

commit

If the commit is not present:

git -C vana-client fetch origin de46e1bda5281aa517f2bc3fcc7e24f96da3c668

The audit reads Git objects at the exact revision.

Do not reset an existing working checkout.

Do not install or build the client.

## Output files

1. summary.json
2. module-resolution.json
3. source-candidates.json
4. asset-reconciliation.json
5. dynamic-player-art.json
6. manifest-settings-review.json
7. command-registry.json
8. provider-registry.json
9. recurring-work.json
10. input-review.json
11. native-review.json
12. storage-review.json
13. installer-locations.json
14. review-queue.json

## Exit codes

0:

Mechanical collection completed without a blocking discrepancy.

1:

One or more baseline checks failed or a supported asset disposition
could not be established.

2:

Invocation, input or repository failure.

Exit code 0 does not mean Phase 0A is complete.

## Required review

Review summary.json first.

Review each failed check before accepting the report.

In particular:

- Do not erase missing dynamic image paths.
- Do not replace apostrophes in filenames.
- Do not silently accept case mismatches.
- Do not regenerate embedded modules.
- Do not treat an unmatched provider as a proven runtime failure.
- Do not treat source candidates as measured frame costs.
- Do not treat an installer source location as a verified ZIP layout.

## Report preservation

After execution, preserve the complete new report under:

port/phase-0/phase-0a-e698ed5-part3-report/

Do not overwrite existing Part 1, Part 2 or Part 2A reports.

Do not add Lua source bodies or source-containing diffs.

Do not add private account data.

The verifier does not require existing player settings.

## Scope

This validator has no runtime hooks.

It adds:

- Zero gamepad filters.
- Zero frame callbacks.
- Zero game timers.
- Zero HUD objects.
- Zero native overrides.
- Zero action dispatches.
- Zero storage writes to installed mods.

No Android device test is authorized or required for this installment.

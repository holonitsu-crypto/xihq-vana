# XIHQ Vana — Asset audit

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: IN PROGRESS

## Source reference

erburnhot4-commits/vana-xiv-mods

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

## Existing mechanical inventory

Asset candidates: 3937

The existing collector classifies regular files outside the Lua, TOML,
Markdown and text-extension categories as asset candidates.

This is not confirmation that every candidate is a valid image or that
every candidate is required at runtime.

Existing inventory:

phase-0a-e698ed5-report/assets.json

## Protected presentation

Preserve:

- Existing Pad Mode artwork.
- Existing action-name geometry.
- Existing shadow presentation.
- Player Bars artwork.
- Target Bar artwork.
- Party List artwork.
- Existing status artwork.
- Existing UI Skin.
- Existing minimap presentation unless later replacement is justified.

Do not regenerate or redistribute protected presentation assets as part
of this source audit.

## Status artwork divergence

### Party List

The effective embedded status module and the corresponding loose source
contain different status mappings.

Status 110:

- Embedded: 215567.
- Loose: 214833.

Status 294:

- Embedded: no replacement mapping.
- Loose: 229047.

The generated inventory includes:

- xiv-party-list/img/status/215567.png
- xiv-party-list/img/status/214833.png
- xiv-party-list/img/status/229047.png

All three must remain available for source comparison.

Their existence does not establish the effective runtime mapping.

### Target Bar

The embedded status artwork module maps status 217 to 215431.

The loose alternative can use an originating spell to select elemental
Threnody artwork.

The alternative candidate IDs are:

- 621
- 1702
- 685
- 5025
- 576
- 431
- 3135
- 3136

VERIFY the complete corresponding asset inventory and content.

Preserve the bundled behavior until deliberately changed.

## Integrity checks

Required:

- Complete Git object reconciliation.
- Content SHA-256.
- Extension classification.
- Nonempty payload.
- Git LFS pointer detection.
- Case-folded path collision detection.
- Unicode normalization collision detection.
- PNG signature.
- PNG chunk boundaries.
- PNG chunk CRC.
- PNG image-header validity.
- PNG terminal chunk.
- PNG dimensions.
- Actual image decodability.
- Runtime asset-reference coverage.
- Generated asset reference coverage.
- Dynamic asset family coverage.
- Native fallback behavior.
- Memory and residency profiling where relevant.

The Part 2 validator performs a subset of these checks.

A structurally valid PNG is not automatically verified as visually
correct or fully decodable.

## Asset classification

An asset may be:

1. Directly referenced.
2. Dynamically referenced.
3. Referenced by a generated lookup.
4. Referenced only by a loose source.
5. Referenced only by an embedded source.
6. Used as a fallback.
7. Used by an editor.
8. Used during startup.
9. Present but not yet explained.

Do not delete category 9 without semantic investigation.

## Performance

Asset file size does not establish GPU texture memory usage.

Decoded image dimensions, texture format, resource lifetime, caching
and renderer behavior must be considered separately.

A four-channel eight-bit decoded size estimate is:

width * height * 4

This is an illustrative uncompressed estimate, not measured GPU memory.

Do not sum every image and report that number as actual runtime memory.

## Redistribution

Public availability does not establish redistribution permission.

Record source and attribution requirements before incorporating any
third-party artwork into a distributed development package.

## Current device impact

No visual changes.
No asset installation.
No new texture allocations.
No frame callbacks.
No timers.
No APK changes.

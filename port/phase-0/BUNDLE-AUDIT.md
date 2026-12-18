# XIHQ Vana — M18 bundle audit

Date: 2026-12-18
Phase: 0A
Part: 2A
Status: IN PROGRESS

## Source baseline

XIV repository:
erburnhot4-commits/vana-xiv-mods

Revision:
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

The original collector identified 230 physical Lua files and
125 embedded module candidates.

Five embedded module comparisons differ from their corresponding
loose-source candidates.

## Effective implementation rule

For the inspected M18 loaders, the entry point installs generated
source tables before resolving internal modules.

When an installed embedded module exists, its implementation takes
precedence over the corresponding ordinary module-loading fallback.

A loose-source modification alone does not demonstrate a runtime
implementation change.

A blanket regeneration from loose source is not permitted.

## Divergence register

| Package | Bundle | Module | Startup path |
|---|---|---|---|
| focus-target-xiv | _m18_01.lua | src.xiv | Direct |
| target-bar-xiv | _m18_10.lua | src.xiv | Direct |
| target-bar-xiv | _m18_11.lua | src.combat | Direct |
| target-bar-xiv | _m18_12.lua | src.status_png | Through src.xiv |
| xiv-party-list | _m18_02.lua | src.status_png | Through src.xiv |

## A08 — Effective M18 source divergence

The three affected entry loaders install the relevant bundles.

The five differing source bodies have identified static startup
dependency paths.

Successful Android execution remains VERIFY.

## A09 — Target Bar

The loose combat variant includes applying-action source tracking
that differs from the inspected embedded version.

The loose renderer supplies spell information to the status lookup.

The loose status lookup can select element-specific Threnody artwork.

The embedded lookup uses its status table without that additional
spell-dependent selection.

Status 217 has embedded mapping 215431.

Preserve the existing effective implementation.

Do not introduce the loose-source implementation as an incidental
consequence of rebuilding a companion.

## A10 — Party List

Confirmed mapping differences:

| Status | Embedded | Loose |
|---:|---:|---:|
| 110 | 215567 | 214833 |
| 294 | No replacement | 229047 |

The inspected embedded renderer provides native fallback when a
status replacement path is unavailable.

Preserve the original effective mapping and fallback.

## Focus and Last Target

The embedded src.xiv differs from the loose implementation.

Its startup resolution is identified.

The complete semantic explanation of the source difference remains
VERIFY pending exact offline diff inspection.

## Regeneration procedure

1. Preserve the original bundle.
2. Preserve the loose source.
3. Extract the embedded body.
4. Generate a unified diff.
5. Identify affected behavior and data.
6. Establish the intended baseline.
7. Make only explicitly required adaptations.
8. Regenerate the affected bundle.
9. Compare the generated embedded body with intended source.
10. Verify syntax and runtime loading.
11. Verify protected visuals.
12. Retain rollback material.

## Restrictions

- No automatic bundle repair.
- No automatic deletion of loose source.
- No automatic deletion of assets.
- No assumption that matching syntax establishes equal behavior.
- No assumption that direct imports identify every transitive module.
- No deployment of altered companions during this audit.

## Related evidence

- phase-0a-e698ed5-report/summary.json
- phase-0a-e698ed5-report/bundles.json
- phase-0a-e698ed5-report/imports.json
- tests/regression/bundle-divergence.json
- tools/verify_inventory.py

## Remaining work

- Generate complete unified diffs.
- Verify all bundle containers and module bodies.
- Reconcile all original loader import lists.
- Identify conditional imports.
- Verify startup failure paths.
- Validate Lua 5.4 syntax.
- Verify effective registration ownership.
- Confirm the behavior of an intentionally regenerated test fixture.
- Preserve unchanged companion implementations.

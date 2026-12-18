# XIHQ Vana — M18 bundle divergence register

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: OPEN — baseline protected

## Revision

Repository: erburnhot4-commits/vana-xiv-mods

Commit:

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Existing collector report:

phase-0a-e698ed5-report/bundles.json

Regression baseline:

tests/regression/bundle-divergences.json

## Purpose

The existing XIV collection contains generated modules whose effective
source differs from the corresponding loose source.

These differences must be recorded before editing or regenerating a
companion package.

Do not overwrite either source representation automatically.

## Existing mechanical evidence

Embedded module candidates: 125
Reported differences: 5

The existing collector compares normalized loose source with extracted
embedded source.

Mechanical candidates do not establish complete runtime execution.

## B01 — Focus shared renderer

Package: focus-target-xiv
Bundle: _m18_01.lua
Module: src.xiv
Loose source: src/xiv.lua

The embedded native visibility helper reveals the native component when
its active renderer is incomplete.

The loose helper includes approximately 0.5 seconds of stall tracking.

Preserve the embedded helper as the source baseline.

VERIFY the frequency with which the differing branch is reached by the
actual Focus rendering path.

## B02 — Target Bar shared renderer

Package: target-bar-xiv
Bundle: _m18_10.lua
Module: src.xiv
Loose source: src/xiv.lua

The embedded native fallback differs from the delayed loose fallback.

The embedded artwork call supplies the status identifier. The loose
artwork call additionally supplies a spell value.

Treat B02, B03 and B04 as a coordinated behavior group.

Preserve the effective embedded renderer.

## B03 — Target Bar combat observer

Package: target-bar-xiv
Bundle: _m18_11.lua
Module: src.combat
Loose source: src/combat.lua

The loose implementation maintains additional spell-source state and
provides spell provenance in effect rows.

The embedded implementation does not have the same state model.

Preserve the effective embedded combat module.

VERIFY any future change to memory retention, cleanup cost and consumer
contracts.

## B04 — Target Bar status artwork

Package: target-bar-xiv
Bundle: _m18_12.lua
Module: src.status_png
Loose source: src/status_png.lua

The embedded implementation maps status 217 to artwork 215431.

The loose implementation can instead derive elemental Threnody artwork
from the source spell.

The loose elemental candidate IDs are:

621
1702
685
5025
576
431
3135
3136

Preserve the effective embedded artwork selection.

Do not enable the alternative mapping without explicit visual review,
asset verification and coordinated provenance support.

## B05 — Party List status artwork

Package: xiv-party-list
Bundle: _m18_02.lua
Module: src.status_png
Loose source: src/status_png.lua

Confirmed differences:

| Status | Embedded | Loose |
|---:|---:|---:|
| 110 | 215567 | 214833 |
| 294 | No replacement | 229047 |

The existing asset inventory contains the three relevant Party List
PNG paths.

Preserve the embedded mappings for compatibility.

An absent replacement mapping can yield native fallback artwork.

## Rebuild policy

1. Preserve original loose and embedded sources.
2. Establish the approved effective baseline.
3. Apply the intended source change.
4. Regenerate only affected bundles.
5. Compare logical module content.
6. Validate syntax.
7. Verify runtime loader selection.
8. Verify startup and reload.
9. Compare visuals.
10. Verify rollback.

Never rebuild an originally divergent package from the loose tree
without a deliberate reconciliation decision.

## Remaining verification

- Reproduce all five differences using the Part 2 validator.
- Generate complete normalized unified diffs.
- Verify module table coverage.
- Verify chunk-list coverage.
- Verify effective runtime dependency closure.
- Verify asset contents.
- Verify all remaining generated module relationships.
- Verify actual loaded Android identities during passive diagnostics.

## Safety

No Android installation change is authorized.

No companion source change is authorized by this document.

No gameplay action, new callback or timer is introduced.

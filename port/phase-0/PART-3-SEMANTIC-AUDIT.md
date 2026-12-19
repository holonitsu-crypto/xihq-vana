# Phase 0A Part 3 — Semantic audit

Date: 2026-12-19
Installment: 3A
Status: IN PROGRESS
Specification: xihq-vana-port-plan-v1.0

## Revisions

Project evidence:

380c6cd510e27b34230cc6bb0e1321d87a72ed10

XIV:

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Vana:

de46e1bda5281aa517f2bc3fcc7e24f96da3c668

## Scope

Static semantic inspection and offline evidence collection only.

No Android installation changes.
No gameplay execution.
No controller capture.
No runtime probe.
No bundle regeneration.
No migration writes.

## Evidence hierarchy

1. Pinned executable source.
2. Pinned client implementation.
3. Pinned generated validation reports.
4. Existing project decisions.
5. Documentation, where consistent with implementation.
6. Runtime observations when later authorized.

A source candidate is not proof of runtime activation.

A successful syntax check is not proof of correct behavior.

A successful protected call is not proof of a successful game action.

## Existing validated baseline

- 24 manifests.
- 230 physical Lua files.
- 125 embedded module candidates.
- 49 reported bundle containers.
- 355 passed Lua syntax checks.
- 3937 asset candidates.
- 3667 passed PNG structural checks.
- 87 unresolved asset candidate occurrences.
- Five protected bundle divergences.
- 612 duplicate asset groups.

Previous executed validation is accepted.

## New findings

| ID | Finding |
|---|---|
| A16 | Apostrophes can fragment icon-map scanner results |
| A17 | Unknown-status background references are guarded in inspected renderers |
| A18 | Player Bars dynamic fill domain contains 600 possible images |
| A19 | Legacy trigger stores are lt and rt |
| A20 | Account bars and saved snapshots are separate datasets |
| A21 | Generated slot eligibility depends on unchanged content |
| A22 | Legacy Pad Bars editor may close native Settings |
| A23 | Player Bars consumes historical Pad Bars editing identity |
| A24 | Player Bars details have a command alternative to pointer activation |
| A25 | Gauge smoothing precedes drawing early-return |
| A26 | Native numeric settings choice construction has a 200-increment cap |
| A27 | Declared command registry is not proof of runtime registration |

## Effective source model

For each package identify:

- Repository folder.
- Manifest identity.
- Derived identity where applicable.
- Manifest entry.
- Physical modules.
- Bundle containers.
- Embedded module names.
- Ordered chunk installation.
- Startup import lists.
- Local literal require relationships.
- Dynamic require relationships.
- Deferred editor-only imports.
- Loose-source fallback candidates.
- Shadowed loose modules.
- Embedded versus loose differences.
- Unresolved or ambiguous relationships.

For inspected M18 modules, an installed embedded implementation takes
precedence over the ordinary module fallback.

An embedded candidate is not necessarily executed.

A loose file whose module is shadowed by an installed embedded source
must not contribute a second runtime callback to the performance model.

## Protected divergences

B01, B02, B03, B04 and B05 remain baseline differences.

No implementation may regenerate the current bundles automatically.

Store comparisons and hashes, not source-containing diffs, in the
public validation report.

## Semantic input model

Separate:

- Physical input transitions.
- Gamepad capture filters.
- Gamepad snapshots.
- Keyboard bindings.
- Synthetic keyboard requests.
- HUD pointer registrations.
- Pointer event handlers.
- Native window focus.
- Mod window focus.
- Ordinary game input.

One physical transition must have at most one gameplay owner.

A pointer registration is not sufficient evidence that an operation is
pointer-only.

## Current controller ownership findings

| Package | Current responsibility |
|---|---|
| pad-bars | Modifier and slot capture |
| pad-bars icon picker | Focused picker navigation |
| target-cycle-xiv | Target-cycle input |
| xiv-enemy-info | Conditional menu shortcut |
| xiv-hud-toggles | Chat shortcut |

Do not modify any installed shortcut.

Do not install the future central router during Phase 0A.

## Current keyboard findings

The original inventory did not report matches under its
keyboard_candidate category.

That is not evidence of no keyboard behavior.

Pad Bars contains synthetic Escape requests in its editor-opening path.

Input fields, named UI controls and keyboard-binding registration are
different categories.

The Part 3 collector inventories these separately.

## Current pointer findings

Player Bars details:

- HUD click route confirmed.
- Existing command route confirmed.
- Native mod-window controls confirmed.
- Android gamepad focus behavior VERIFY.

RDM Buffs individual selection:

- Existing pointer-only risk retained from the controlling plan.
- Complete alternate-route inspection pending.

Other HUD operations:

- Enumerate each pointer handler.
- Identify the operation reached.
- Check command, provider and focused-navigation alternatives.
- Mark pointer-only only after this comparison.

## Current command findings

Distinct declared names: 41.

Declaration-owner relationships: 42.

Only duplicate name: buffs.

Conflicting declarations:

- xiv-rdm-buffs
- xiv-spell-groups

Do not execute buffs to identify its current owner.

## Current provider findings

| Consumer | Requested identity | Contract |
|---|---|---|
| xiv-config | pad-bars-expanded | Historical catalogue identity |
| xiv-skillchain | pad-bars-expanded | editing |
| player-bars-xiv | pad-bars-expanded | editing |
| suggestions | skillchain | rules |
| xiv-enemy-info | target-bar-xiv | layout |
| player-bars-xiv | xiv-cast-bar | layout |

Additional Player Bars providers:

- startup_status
- busy
- layout

Provider requests and declarations do not establish loaded provider
identity.

The source folder pad-bars does not automatically satisfy a request
for pad-bars-expanded.

The source folder xiv-skillchain does not automatically satisfy a
request for skillchain.

Do not silently rewrite either identity.

## Native ownership findings

The existing focus owner remains responsible for its native fallback.

The shared status renderer's native icon representation is distinct
from ownership of a complete native HUD component.

The legacy Pad Bars editor contains a native Settings closing path.
Do not transplant this behavior into the integrated launcher.

Retain the existing UI Skin and Status Art owners.

Keep native interactive windows protected.

Complete visibility and skin ownership mapping remains VERIFY.

## Performance

Target sustained gameplay: approximately 60 FPS.

Preferred integration delta: at most 0.30 ms.
Normal integration ceiling: at most 0.50 ms.
Combat integration ceiling: at most 0.75 ms.

No duplicate actions.
No duplicate visible renderers.
No unrecoverable input traps.

The original collector reported 15 frame candidates, 47 recurring
timer candidates and 14 deferred-timer candidates.

These are lexical occurrences, not effective callback totals.

Player Bars:

- Frame drawing callback.
- Continuous smoothing in active drawing path.
- Presentation comparison.
- Geometry caching.
- Separate detail refresh at 0.25 seconds.

Do not add an independent Player Bars renderer or a duplicate refresh
loop.

The Part 3 offline audit contributes no runtime frame or timer work.

## Packaging

Pinned Android installation documentation confirms local archive
installation.

Exact extraction, package-root discovery, directory naming and
replacement behavior remain subject to pinned implementation review.

Do not create a development archive until Phase 0A closes.

## Required outputs from Part 3 offline collection

- summary.json
- module-resolution.json
- source-candidates.json
- asset-reconciliation.json
- dynamic-player-art.json
- manifest-settings-review.json
- command-registry.json
- provider-registry.json
- recurring-work.json
- input-review.json
- native-review.json
- storage-review.json
- installer-locations.json
- review-queue.json

The offline collector must not output embedded Lua bodies or
source-containing diffs.

## Exit conditions

Phase 0A remains open until:

1. Effective module resolution is reconciled for all 24 packages.
2. Every unresolved asset occurrence has a supported disposition.
3. All generated asset domains required for acceptance are checked.
4. All recurring callbacks are reviewed without source duplication.
5. Provider requests and declarations are reconciled.
6. Keyboard and pointer operations have semantic ownership labels.
7. Native visibility and skin ownership are mapped.
8. SAVED-DATA and migration schemas are reviewed for all packages.
9. The pinned Android installer implementation is inspected.
10. Outstanding offline evidence is reviewed.
11. Remaining runtime-only questions are explicitly separated.

Phase 0B has not started.

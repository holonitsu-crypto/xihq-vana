# XIHQ Vana — Phase 0A Part 3 — Semantic source and dependency audit

**Continuing:** Step 1 — 🔄 Phase 0A — Complete source and dependency audit, Part 3.  
**Deliverable:** Effective-module resolution, asset reconciliation, storage and migration schemas, input ownership, dependencies, recurring work and packaging verification.  
**This reply:** Response 006 — Part 3A, source-confirmed findings, migration specification, and a new offline semantic audit program with regression tests.  
**Status:** Phase 0A remains in progress. Phase 0B has not started.

Date: 2026-12-19  
Repository: `holonitsu-crypto/xihq-vana`  
Specification: Plan v1.0  
Authorized scope: Phase 0 only  
Target: Vana Client Android  
Response number: 006

---

# 1. Project-state reconciliation

## 1.1 Confirmed current state

The pinned project state is current.

The following revisions are retained:

| Repository | Revision |
|---|---|
| xihq-vana | `380c6cd510e27b34230cc6bb0e1321d87a72ed10` |
| vana-xiv-mods | `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` |
| vana-client | `de46e1bda5281aa517f2bc3fcc7e24f96da3c668` |

The pinned `PROJECT-STATE.md` agrees with the supplied verified current state.

There is no stale-state conflict to resolve.

| Step | Status |
|---|---|
| Preparation | ✅ Complete |
| Phase 0A Part 1 | ✅ Complete |
| Phase 0A Part 2 | ✅ Complete |
| Phase 0A Part 2A | ✅ Complete |
| Phase 0A Part 3 | 🔄 In progress |
| Phase 0B | ⏳ Not started |
| Phase 0C | ⏳ Not started |
| Phase 0D | ⏳ Not started |
| Phase 0E | ⏳ Not started |
| Phases 1–7 | 🔒 Not authorized |

The previous offline validation results are accepted as completed evidence.

I am not requesting that you repeat any previous validator.

## 1.2 Existing validated baseline

| Measurement | Accepted result |
|---|---:|
| Tracked objects | 4,201 |
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Bundle containers reported by Part 2A | 49 |
| Lua syntax checks passed | 355 |
| Asset candidates | 3,937 |
| PNG structural checks passed | 3,667 |
| Unresolved literal imports | 0 |
| Unresolved literal asset candidates | 87 |
| Duplicate asset groups | 612 |
| Protected bundle differences | 5 |
| Declared command collisions | 1 |
| Part 2 regression tests passed | 24 |

The five bundle divergences B01–B05 remain protected.

No existing bundle is regenerated.

## 1.3 Access and validation limitations

I successfully retrieved the pinned project entry document, project state, plan, response summary, response 005, the named audit documents and the supplied direct report links.

I also inspected selected pinned XIV Lua implementations, the pinned Vana Lua host implementation, and Android installation documentation.

The following limitations remain:

- The pinned plan contains 5,302 lines. I inspected its relevant sections, including the Phase 0A acceptance requirements, but did not complete a line-by-line reading of all 5,302 lines.
- Response 005 contains 3,904 lines. I did not complete a line-by-line reading of the entire response.
- Some lengthy audit documents and generated reports were returned in partial views rather than exhaustively inspected.
- The complete 611-line `unresolved-assets.json` was retrieved and reviewed.
- The complete 126-line declared-command report was retrieved.
- The screenshot README was retrieved; the two original screenshot images were not independently re-inspected in this installment.
- The pinned Vana recursive Git tree request failed. The exact failed request was:

  https://api.github.com/repos/arusiasotto/vana-client/git/trees/de46e1bda5281aa517f2bc3fcc7e24f96da3c668?recursive=1

- I could not establish the exact Android archive extraction implementation from the successfully retrieved client source files.
- The existing history listing supplied by Adam is accepted. Directory enumeration is not a blocker.

I cannot directly commit to GitHub, execute the supplied Python program, build verified archives or perform Android runtime testing from this chat.

Consequently, this is a substantial Part 3 installment, not a claim that the entire semantic audit has passed. The remaining work is identified explicitly at the end.

---

# 2. Executive findings

The most important result of this installment is that **87 unresolved asset candidates do not establish 87 missing artwork files**.

The complete unresolved report separates into three distinct categories.

| Category | Candidate occurrences | Initial disposition |
|---|---:|---|
| Pad Bars icon-map suffixes | 52 | Probable scanner fragmentation; reconstruct full strings |
| Shared status-background references | 34 | Conditional fallback references |
| Player Bars formatted fill path | 1 | Dynamically generated path |
| **Total** | **87** | **All occurrences categorized** |

The distinction matters.

Automatically introducing 87 replacement assets would be incorrect and could change the existing visuals.

Additional important findings:

1. Pad Bars stores its six legacy sides using a mixture of shoulder labels and historical trigger keys.
2. Its saved snapshots are separate from the active job bars.
3. Its generated-slot marker must be preserved as data, not treated as permanent authorization to overwrite a slot.
4. Pad Bars' editor command contains a native-window closing behavior that must not be inherited by the integrated launcher.
5. Player Bars also references the historical `pad-bars-expanded` identity.
6. The Player Bars detail window already exposes a non-pointer command route.
7. Player Bars uses a bounded 600-member dynamic fill-image family.
8. Player Bars has continuous smoothing work even when visible reconstruction is skipped.
9. The shared status renderer contains a native-icon fallback after the optional background-art branch.
10. The Vana settings presentation implementation can enumerate fewer numeric choices than a manifest's declared mathematical range.
11. The declared-command registry contains 41 distinct command names, with `buffs` remaining the sole declared collision.
12. The Android installation documentation confirms local archive installation, but exact ZIP root acceptance still requires implementation verification.

These results are recorded below as A16–A27.

---

# 3. Evidence register

The following pinned sources support the new findings.

## 3.1 Project evidence

**P01 — Entry point**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/START-HERE.md

**P02 — Current project state**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/PROJECT-STATE.md

**P03 — Controlling specification**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/chat%20history/xihq-vana-port-plan-v1.0.md

**P04 — Archived-response summary**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/chat%20history/SUMMARY.md

**P05 — Latest intact previous response**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/chat%20history/005-astra-response-2026-12-18-phase-0a-part-2a.md

**P06 — Complete unresolved asset report**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/port/phase-0/phase-0a-e698ed5-part2-report/unresolved-assets.json

**P07 — Declared commands**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/port/phase-0/phase-0a-e698ed5-verification-01/declared-commands.json

**P08 — Manifest settings**

https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/380c6cd510e27b34230cc6bb0e1321d87a72ed10/port/phase-0/phase-0a-e698ed5-verification-01/manifest-settings.json

## 3.2 XIV implementation evidence

**X01 — Pad Bars entry**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua

**X02 — Pad Bars icon mapping**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/src/icon_map.lua

**X03 — Pad Bars profile model**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/src/profiles.lua

**X04 — Pad Bars profile UI and persistence**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/src/profile_ui.lua

**X05 — Player Bars implementation**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/player-bars-xiv/init.lua

**X06 — Effective Focus and Last Target shared renderer**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/_m18_01.lua

**X07 — Enemy Info shared renderer**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-enemy-info/src/xiv.lua

**X08 — Effective Parser shared renderer**

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-parser/_m18_02.lua

## 3.3 Vana implementation evidence

**V01 — Pinned Lua host and settings presentation**

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/mod.rs

**V02 — Pinned Android installation documentation**

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/docs/installing-android.md

**V03 — Pinned client implementation**

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/mod.rs

---

# 4. New findings A16–A27

## A16 — The Pad Bars asset scanner fragmented apostrophe-containing paths

**Status:** Source-confirmed mechanism; full 52-occurrence validation pending.

The unresolved report contains 52 entries originating from:

`pad-bars/src/icon_map.lua`

One example is:

`pad-bars/s_snack.png`

The actual source at the corresponding location contains a complete double-quoted image path with an apostrophe inside the filename.

The apostrophe is a legitimate character inside that Lua string.

A scanner treating either quote character as an interchangeable terminator can incorrectly separate the filename into fragments.

This explains the shape of the reported candidates.

Examples include:

- `s_snack.png`
- `s_paeon.png`
- `s_tour.png`
- `_thrust.png`
- `s_Bite.png`
- `s_voice.png`
- `s_minuet.png`
- `s_eye.png`

### Decision

Do not add missing files with those suffix-only names.

Read full Lua string tokens, recover the exact original path, and check the pinned Git tree case-sensitively.

Preserve apostrophes and capitalization.

Evidence: P06, X02.

---

## A17 — The unknown-status background is guarded fallback artwork

**Status:** Source-confirmed in inspected renderer variants; remaining copies covered by offline checks.

The unresolved asset report contains 34 references to:

`img/debuff_icons/icon_bg.png`

These occur in nine package folders.

The inspected status-rendering implementations follow this general sequence:

1. Determine the preferred status artwork.
2. Use it if present.
3. For an unknown status, check whether the alternate background exists.
4. Use the background and question-mark treatment only if available.
5. Otherwise request the native status-icon representation.

This is materially different from an unconditional image load.

### Decision

Classify these as conditional fallback candidates, not automatically as mandatory missing assets.

Do not introduce a common replacement background.

Do not assume the inspected fallback guarantees correct native artwork for every possible status ID.

Evidence: P06, X06, X07, X08.

---

## A18 — Player Bars uses a dynamic family of fill images

**Status:** Source-confirmed path-generation domain; physical family completeness pending.

Source:

`player-bars-xiv/init.lua`

The unresolved format string is constructed from:

| Dimension | Values |
|---|---|
| Style | normal, compact |
| Gauge | hp, mp, tp |
| Percentage | 001–100 |

Maximum dynamic family:

`2 × 3 × 100 = 600`

The renderer does not request a zero-percent fill image in the inspected drawing path.

It also selects different gauge layouts for MP-less characters.

There are four corresponding track combinations:

| Style | Gauges |
|---|---|
| normal | 2 |
| normal | 3 |
| compact | 2 |
| compact | 3 |

### Decision

Validate all 600 possible fill paths and four track paths.

Do not create a literal filename containing `%s` or `%03d`.

Evidence: P06, X05.

---

## A19 — Legacy Pad Bars storage keys are not identical to display labels

**Status:** Source-confirmed.

The mapping is:

| Visible legacy set | Stored side |
|---|---|
| L1 | `l1` |
| R1 | `r1` |
| L2 | `lt` |
| R2 | `rt` |
| L1+R1 | `l1r1` |
| L2+R2 | `l2r2` |

The legacy data represents six sides containing eight positions each.

The stored job entry is selected using the resolved main-job identity.

### Decision

Never rename `lt` to `l2` or `rt` to `r2` in the original data.

Also, do not confuse the original six sides with the planned eight XIHQ job sets.

Evidence: X01, X03.

---

## A20 — Active bindings and saved snapshots are separate datasets

**Status:** Source-confirmed.

The two principal account-level structures are:

- Active bars under `bars`.
- Saved profiles under `pbe_snapshots`.

Saved snapshots are organized by job and snapshot identifier.

The profile UI treats snapshot identifiers as string keys representing numbers.

A snapshot contains its name and copied bar data.

### Decision

Migration must preserve both datasets.

Saved snapshots are not automatically additional active XIHQ sets.

Do not flatten snapshots into the active binding table.

Do not renumber snapshot identifiers.

Evidence: X03, X04.

---

## A21 — Generated-slot metadata is content-sensitive

**Status:** Source-confirmed.

The generation implementation distinguishes occupied manual slots from generated slots whose stored content still matches their generation marker.

The existing editor clears the generation marker after a manual save.

Slot refresh behavior must therefore not be inferred simply from the existence of `pbe_generated`.

### Decision

Import and preserve the marker as legacy metadata.

Do not enable automatic regeneration during migration.

If a later compatibility feature deliberately supports regeneration, require an explicit unchanged-content check and a preview.

Evidence: X01, X03.

---

## A22 — The Pad Bars editor command can close native Settings

**Status:** Source-confirmed.

The ordinary Pad Bars editor-opening command checks native window names.

For the inspected Settings-window case, it can issue Escape input repeatedly, subject to a bounded retry loop.

Its implementation uses:

- Up to six attempts.
- A 0.15-second delay between attempts.

This is a native-window interaction dependency.

It is not merely a request to draw a Lua editor.

### Decision

Do not implement the integrated launcher by blindly dispatching the existing Pad Bars editor command.

A future editor adapter must respect native focus and must not automatically close protected windows.

The passive probe must never invoke this workflow.

Evidence: X01.

---

## A23 — Player Bars has an additional historical Pad Bars dependency

**Status:** Source-confirmed.

The Player Bars details workflow checks:

| Provider identity | Service |
|---|---|
| `pad-bars-expanded` | `editing` |

This extends the previously identified C08 compatibility issue.

The dependency is important because the details window uses the editor state as a busy check.

A protected call that fails to find the expected legacy identity does not establish that no editor is open.

### Decision

Add Player Bars to the historical-identity consumer registry.

The future compatibility design must preserve editor-busy behavior without creating a second editor owner.

Evidence: X05.

---

## A24 — Player Bars details are not exclusively pointer-operated

**Status:** Source-confirmed.

The current Player Bars implementation provides:

- A pointer-operated HUD grip.
- A details command route.
- A detail window with refresh and close controls.
- A busy provider.
- A layout provider.

The existence of a click handler must not automatically be classified as pointer-only functionality.

### Decision

The navigation audit must classify each operation, not merely each module.

Player Bars details are an existing non-pointer integration opportunity.

Actual gamepad navigation, focus and return behavior remain VERIFY on Android.

Evidence: X05.

---

## A25 — Player Bars continues smoothing before its drawing early-return

**Status:** Source-confirmed.

The renderer calculates current gauge smoothing and quantized presentation information before deciding whether drawing can be skipped.

The inspected implementation registers a frame callback and a separate detail-refresh timer with an interval of 0.25 seconds.

Consequently:

- The detail-refresh registration represents a nominal four callbacks per second.
- The frame callback is not free when drawing commands are skipped.
- Existing presentation caching should be retained.

### Decision

The future core must not create a parallel Player Bars polling renderer.

Use the existing presentation owner and its layout information where available.

Evidence: X05.

---

## A26 — Native settings choice enumeration may not cover the full declared range

**Status:** Source-confirmed presentation behavior; Android interaction consequences VERIFY.

The inspected pinned Vana host builds numeric settings choices using the declared minimum, maximum and increment.

The generated numeric sequence is capped at 200 increments, producing at most 201 choices in that path.

For example, one existing manifest setting declares:

- Minimum: -1200
- Maximum: 1200
- Step: 4

That mathematical range contains 601 positions.

For the inspected numeric-choice construction path, the enumerated choices would run from -1200 through -400.

This is a potential mismatch between the manifest's declared range and what that particular settings presentation can enumerate.

This does not establish that every Vana settings editor has the same limitation. It also does not establish that stored values outside the enumerated choices are invalid.

### Decision

Do not clamp imported settings to the host's displayed enumeration.

Preserve valid original geometry values.

Inventory every manifest numeric setting whose full range requires more than 201 choices.

Verify the relevant Android editor paths later.

Evidence: P08, V01, especially the numeric choice construction around lines 4207–4249.

---

## A27 — The declared registry is not the complete runtime command registry

**Status:** Declared-command inventory confirmed.

The existing generated report contains:

- 41 distinct declared names.
- 42 declaration-owner relationships.
- One duplicated name: `buffs`.

A declaration is not proof that its handler registered successfully at runtime.

Dynamic registrations and suspended modules require separate treatment.

### Decision

Maintain separate:

1. Declared command registry.
2. Static executable registration inventory.
3. Runtime observed command registry, later.
4. Ambiguous-command migration review queue.

Do not resolve the `buffs` conflict by executing it.

Evidence: P07 and the previous command conflict audit.

---

# 5. Repository files

The following files constitute the new Part 3A deliverable.

All new files are additive.

No existing collector, report, regression fixture, mod or gameplay implementation is replaced.

---

## port/phase-0/PART-3-SEMANTIC-AUDIT.md

```markdown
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
```

---

## port/phase-0/ASSET-RECONCILIATION-PART3.md

```markdown
# Asset reconciliation — Phase 0A Part 3

Date: 2026-12-19
Status: CLASSIFIED; OFFLINE RECONCILIATION PENDING

## Input report

phase-0a-e698ed5-part2-report/unresolved-assets.json

Expected occurrences: 87.

## Classification

| Group | Occurrences |
|---|---:|
| PAD_ICON_FRAGMENT | 52 |
| STATUS_BACKGROUND | 34 |
| PLAYER_FILL_TEMPLATE | 1 |
| Total | 87 |

Each input occurrence retains its original path, line and candidate.

Do not deduplicate the input before reconciliation.

## Group 1 — Pad Bars icon fragments

Location:

pad-bars/src/icon_map.lua

Known unresolved suffix forms:

- s_snack.png
- s_paeon.png
- s_tour.png
- _thrust.png
- s_egress.png
- s_ingress.png
- s_Bite.png
- s_Coil.png
- s_Den.png
- s_Sting.png
- s_voice.png
- s_scythe.png
- s_slice.png
- s_ballad.png
- s_minne.png
- s_Ire.png
- s_Tail.png
- s_minuet.png
- s_paean.png
- s_length.png
- s_path.png
- s_eye.png

The inspected source demonstrates that an apostrophe inside a
double-quoted path can produce a suffix-only scanner candidate.

Required resolution:

1. Locate the original physical source line.
2. Tokenize the Lua string using its actual opening delimiter.
3. Recover the complete image path.
4. Require a unique matching image token.
5. Compare the exact full path with the pinned Git tree.
6. Record case-only mismatches separately.
7. Record true missing paths separately.

Accepted disposition for recovered and existing paths:

SCANNER_FRAGMENT_RESOLVED

Do not alter the icon map.

Do not replace apostrophes.

Do not shorten or normalize filenames.

## Group 2 — Conditional status background

Path:

img/debuff_icons/icon_bg.png

### Occurrence counts

| Folder | Embedded | Loose | Total |
|---|---:|---:|---:|
| focus-target-xiv | 2 | 2 | 4 |
| player-bars-xiv | 2 | 2 | 4 |
| xiv-aggro | 2 | 2 | 4 |
| xiv-cast-bar | 2 | 2 | 4 |
| xiv-enemy-info | 0 | 2 | 2 |
| xiv-exp-bar | 2 | 2 | 4 |
| xiv-notify | 2 | 2 | 4 |
| xiv-parser | 2 | 2 | 4 |
| xiv-skillchain | 2 | 2 | 4 |
| Total | 16 | 18 | 34 |

Nine folders and 17 source representations are involved.

A repeated background literal can represent both:

- An existence check.
- A conditional image request.

The inspected variants contain a native-status-icon fallback.

Required resolution:

1. Locate the corresponding effective or loose renderer.
2. Confirm the background existence guard.
3. Confirm its conditional image call.
4. Confirm a native status-icon fallback branch.
5. Record whether the exact background file exists locally.
6. Retain effective and shadowed source distinctions.

The absence of optional background art must not trigger automatic
asset creation or cross-package copying.

Accepted static disposition:

GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK

This disposition does not claim Android rendering success.

## Group 3 — Player Bars dynamic fills

Location:

player-bars-xiv/init.lua

Template:

img/m5_fills/%s_%s_%03d.png

Expansion domain:

styles = normal, compact

gauges = hp, mp, tp

percent = 1 through 100 inclusive

Expected fill members: 600.

Zero-percent behavior:

No fill-image request in the inspected drawing branch.

Additional track images:

- img/m5_normal_2.png
- img/m5_normal_3.png
- img/m5_compact_2.png
- img/m5_compact_3.png

Expected track members: 4.

The offline audit must compare all 604 complete paths with the pinned
Git tree.

Accepted template disposition:

DYNAMIC_FAMILY_COMPLETE

Missing members must be reported individually.

## Duplicates

The existing supplementary report records 612 duplicate asset groups.

Identical content is not sufficient justification for removal.

Package-local paths, distribution rights, embedded references,
renderer caching and independent package operation must be considered.

No asset deduplication is authorized during Phase 0A.

## Existing structural validation

The previous PNG structural validation is accepted.

This audit does not repeat that validation.

Successful PNG structure validation does not establish GPU decoding,
rendering correctness, transparency fidelity or Android memory usage.

## Protected presentation

Preserve:

- Pad Bars action artwork.
- Current action-name positioning.
- Current shadow treatment.
- Existing player gauges.
- Existing target artwork.
- Existing party presentation.
- Existing Status Art.
- Existing UI Skin.
- Existing minimap presentation.

No image files are produced or modified by this audit.

## Runtime questions

VERIFY:

- Actual Android case-sensitive resolution.
- Native fallback appearance for unrecognized statuses.
- Pixel decoding and texture behavior.
- Existing renderer preference when optional artwork is absent.
- Actual loaded package identities.
```

---

## port/phase-0/MIGRATION-SCHEMAS.md

```markdown
# XIHQ Vana — Migration schemas

Date: 2026-12-19
Phase: 0A Part 3A
Status: PARTIAL SOURCE SCHEMA; NO MIGRATION AUTHORIZED

## Purpose

Record the legacy data that must survive future integration.

This document defines preservation requirements.

It does not authorize modifying account data, installed settings,
existing mod files or Android storage.

## 1. General migration rules

1. Preserve original source data unchanged.
2. Preserve original package identity separately from target identity.
3. Distinguish configured values from manifest defaults.
4. Preserve unknown fields.
5. Preserve order where order affects behavior.
6. Preserve exact command and macro text.
7. Preserve capitalization and punctuation.
8. Preserve empty, absent and populated values as distinct states.
9. Do not execute imported commands.
10. Do not generate replacement bindings automatically.
11. Require a reversible migration preview.
12. Reject overwriting changed data after preview.
13. Keep incompatible records in a review queue.
14. Do not use the original storage namespace for the new core.
15. Do not assume access to another package's private storage.

## 2. Identity model

The following identities must remain separate:

- Source repository folder.
- Declared manifest identity.
- Folder-derived identity.
- Observed installed identity.
- Observed loaded identity.
- Legacy requested provider identity.
- Future destination identity.

Known compatibility cases:

| Folder | Historical request |
|---|---|
| pad-bars | pad-bars-expanded |
| xiv-skillchain | skillchain |

The new core identity is xihq-vana.

Runtime identity confirmation remains VERIFY.

## 3. Pad Bars active bindings

Source:

pad-bars/init.lua

Account-level logical path:

storage.account.bars[job][side][button]

This is a logical Lua storage path.

It is not a claim about an Android filesystem location.

### 3.1 Job

The inspected implementation resolves the current main job through
the client resource interface.

Retain the exact source job key.

Do not substitute numeric identifiers without a verified mapping.

### 3.2 Legacy side keys

| Side | Display |
|---|---|
| l1 | L1 |
| r1 | R1 |
| lt | L2 |
| rt | R2 |
| l1r1 | L1+R1 |
| l2r2 | L2+R2 |

The legacy stores lt and rt are intentional.

Do not rewrite them in the source data.

### 3.3 Button keys

Ordered positions:

1. up
2. right
3. down
4. left
5. y
6. b
7. a
8. x

Six legacy sides and eight buttons provide 48 legacy positions per job.

The existence of 48 legacy positions does not establish the final
mapping to an XIHQ logical layer.

### 3.4 Slot fields

| Field | Observed role | Preservation |
|---|---|---|
| name | User-facing slot name | Exact |
| lines | Ordered macro content | Exact |
| icon_style | Display selection | Exact |
| pbe_icon | Explicit icon metadata | Deep copy |
| pbe_generated | Legacy generation provenance | Exact |
| Other fields | Unknown or version-specific metadata | Deep copy |

Observed icon_style values:

- auto
- native
- text

Do not discard unknown icon-style values.

The original editor limits must not be used to truncate imported data.

### 3.5 Occupancy

The existing profile model considers a slot occupied when its lines
table exists and is nonempty.

A malformed or partially populated slot requires preservation and
review rather than deletion.

### 3.6 Generation marker

A generated slot may be refreshable in the legacy model only when its
stored marker agrees with its current content signature.

Manual editing clears generation provenance in the inspected editor.

Importing a generated slot does not authorize future automatic
regeneration.

### 3.7 Empty slots and absent sides

Preserve distinctions among:

- Absent job.
- Absent side.
- Empty side table.
- Absent button.
- Empty slot table.
- Slot with empty lines.
- Slot with populated lines.
- Slot with unknown fields.

Do not fill empty positions automatically.

## 4. Pad Bars saved snapshots

Source:

pad-bars/src/profile_ui.lua
pad-bars/src/profiles.lua

Logical storage:

storage.account.pbe_snapshots[job][snapshot_id]

Observed snapshot fields:

| Field | Role |
|---|---|
| name | Snapshot label |
| bars | Copied legacy job bars |

Snapshot identifiers are stored as numeric-looking strings.

Preserve original keys exactly.

The existing implementation sorts these keys numerically for
presentation.

Do not convert identifiers to array positions.

Do not compact gaps.

Do not use a snapshot as a new active job set without an approved
mapping.

### 4.1 Snapshot preservation

Preserve:

- All jobs.
- All snapshot identifiers.
- All labels.
- All recognized sides and buttons.
- All unknown side and job fields.
- All nested slot metadata.

### 4.2 Snapshot behavior

The inspected profile implementation provides preview before
application.

It guards against changed jobs and concurrent edits.

Future migration must offer equivalent protections.

No existing snapshot may be deleted during import.

## 5. Pad Bars settings

The following activation-mask setting keys are confirmed:

- l1_mask
- r1_mask
- l2_mask
- r2_mask
- l1r1_mask
- l2r2_mask

The keys describe configurable behavior and must not be confused with
the six persistent store names.

The following presentation behavior must also be preserved:

- Existing display scale and placement.
- Existing icon choice.
- Existing label behavior.
- Existing shadow selection.
- Existing controller slot order.

The source manifest settings inventory remains authoritative for each
declared key and default.

Actual configured values remain VERIFY until an approved backup or
supported observation is available.

## 6. Commands and macro review

Any imported line containing a potentially ambiguous command requires
review.

The following names are explicitly protected:

- /buffs
- //buffs

Preserve original arguments.

Do not infer whether the intended owner was Spell Groups or RDM Buffs.

Preserve legacy command spelling.

Do not silently rewrite imported lines.

Do not test imported lines through execution.

Keep multi-line sequences as ordered source data.

Deferred macro behavior and automation requirements must not be
inherited by ordinary crossbar actions.

## 7. XIV Config layouts

Status: PARTIAL / VERIFY

Preservation requirements:

- Original owner identity.
- Original catalogue identity.
- Original layout coordinates.
- Original scale.
- Original enabled and visibility values.
- Original per-component settings.
- Original saved layouts.
- Unknown metadata.

A manifest default is not proof of the user's configured layout.

Historical pad-bars-expanded references require explicit compatibility
treatment.

Do not rename catalogue entries in the original installation.

Exact saved-layout table and serialization schema remain VERIFY.

## 8. Numeric setting ranges

The inspected pinned Vana host limits numeric choice generation to
200 increments in one settings presentation path.

Manifest ranges can contain more than 201 possible positions.

Consequently:

- Do not infer legal stored values from visible choices alone.
- Do not silently select the first displayed choice for an imported
  value outside that enumeration.
- Preserve values valid under the original owner schema.
- Report presentation incompatibilities separately.

## 9. Other packages

| Package | Preservation classification |
|---|---|
| focus-target-xiv | Geometry, visibility and component settings |
| hotbars-xiv | Existing bindings and settings; schema VERIFY |
| pad-bars | Active bars and snapshots documented above |
| pending-actions-xiv | Settings and persistent state VERIFY |
| player-bars-xiv | Gauge layout, style and visibility settings |
| suggestions | Rules, configuration and persistent state VERIFY |
| target-bar-xiv | Layout and display settings |
| target-cycle-xiv | Selection configuration; exact schema VERIFY |
| timers | Timer configuration and persistent state VERIFY |
| xiv-aggro | Display and geometry settings |
| xiv-buff-bar | Filtering, priority and display data VERIFY |
| xiv-cast-bar | Layout and visibility settings |
| xiv-config | Saved layouts and catalogue identities VERIFY |
| xiv-enemy-info | Shortcut and presentation settings |
| xiv-exp-bar | Display and geometry settings |
| xiv-hud-toggles | Shortcut and native visibility settings |
| xiv-notify | Notification and layout settings |
| xiv-parser | Parser preferences and saved state VERIFY |
| xiv-party-list | Party and alliance presentation settings |
| xiv-rdm-buffs | Selection and specialist settings VERIFY |
| xiv-skillchain | Display and service-related settings |
| xiv-spell-groups | Group configuration and custom data VERIFY |
| xiv-status-art | Artwork and presentation configuration |
| xiv-ui-skin | Existing skin configuration |

This table is a preservation checklist, not a claim that the individual
schemas have all been reverse-mapped.

## 10. Future migration review record

The following is an offline project review format.

It is not a Vana storage format or proposed runtime save file.

Required properties:

- schema_version
- source_identity
- source_revision
- source_scope
- source_locator
- destination
- disposition
- reasons
- executable

Allowed dispositions:

- PRESERVE
- REVIEW
- UNSUPPORTED
- CONFLICT
- UNMAPPED

The executable property must always be false for migration review
records.

No runtime importer is authorized in Phase 0A.

## 11. Future rollback acceptance

Before any future migration writes are authorized:

1. Establish an approved source backup.
2. Record content identity.
3. Parse without executing data.
4. Produce a preview.
5. Account for every original record.
6. Preserve unknown information.
7. Detect changes since preview.
8. Write only into an approved isolated destination.
9. Re-read and compare the destination.
10. Demonstrate independent restoration.
11. Retain the original unchanged.

No source-side rollback operation is needed for this static audit.
```

---

## port/phase-0/tests/regression/part3-baseline.json

```json
{
  "schema_version": 1,
  "phase": "0A",
  "part": "3A",
  "xiv_revision": "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd",
  "vana_revision": "de46e1bda5281aa517f2bc3fcc7e24f96da3c668",
  "manifest_count": 24,
  "physical_lua": 230,
  "embedded_candidates": 125,
  "bundle_containers": 49,
  "protected_bundle_differences": 5,
  "asset_occurrences": 87,
  "asset_groups": {
    "PAD_ICON_FRAGMENT": 52,
    "STATUS_BACKGROUND": 34,
    "PLAYER_FILL_TEMPLATE": 1
  },
  "status_background_packages": {
    "focus-target-xiv": 4,
    "player-bars-xiv": 4,
    "xiv-aggro": 4,
    "xiv-cast-bar": 4,
    "xiv-enemy-info": 2,
    "xiv-exp-bar": 4,
    "xiv-notify": 4,
    "xiv-parser": 4,
    "xiv-skillchain": 4
  },
  "player_art": {
    "styles": [
      "normal",
      "compact"
    ],
    "gauges": [
      "hp",
      "mp",
      "tp"
    ],
    "percent_min": 1,
    "percent_max": 100,
    "fill_count": 600,
    "track_count": 4
  },
  "declared_command_names": 41,
  "declaration_owner_relationships": 42,
  "declared_collisions": {
    "buffs": [
      "xiv-rdm-buffs",
      "xiv-spell-groups"
    ]
  },
  "legacy_pad_sides": [
    "l1",
    "r1",
    "lt",
    "rt",
    "l1r1",
    "l2r2"
  ],
  "legacy_pad_buttons": [
    "up",
    "right",
    "down",
    "left",
    "y",
    "b",
    "a",
    "x"
  ],
  "activation_settings": [
    "l1_mask",
    "r1_mask",
    "l2_mask",
    "r2_mask",
    "l1r1_mask",
    "l2r2_mask"
  ],
  "legacy_slot_fields": [
    "name",
    "lines",
    "icon_style",
    "pbe_icon",
    "pbe_generated"
  ],
  "known_provider_identity_risks": [
    {
      "consumer": "xiv-config",
      "requested": "pad-bars-expanded",
      "repository_candidate": "pad-bars"
    },
    {
      "consumer": "xiv-skillchain",
      "requested": "pad-bars-expanded",
      "repository_candidate": "pad-bars"
    },
    {
      "consumer": "player-bars-xiv",
      "requested": "pad-bars-expanded",
      "repository_candidate": "pad-bars"
    },
    {
      "consumer": "suggestions",
      "requested": "skillchain",
      "repository_candidate": "xiv-skillchain"
    }
  ],
  "numeric_choice_increment_limit": 200,
  "protected_divergences": [
    "B01",
    "B02",
    "B03",
    "B04",
    "B05"
  ],
  "runtime_changes_permitted": false,
  "automatic_bundle_regeneration": false,
  "migration_writes_permitted": false,
  "phase_0b_started": false
}
```

---

# 6. Offline semantic audit program

## 6.1 Purpose

The following program is a new Part 3 verifier.

It does not replace:

- `audit.py`
- `verify_part2.py`
- `verify_inventory.py`

It does not rerun Lua syntax or PNG structural validation.

Its purpose is to reconcile the existing findings against pinned Git objects and collect additional semantic-review evidence.

It features:

- Quote-aware Lua lexical scanning.
- Lua long-bracket string recognition.
- Comment exclusion.
- Embedded source extraction.
- Ordered M18 chunk recognition.
- Static import inventory.
- Shadowed loose-module identification.
- Asset reconciliation.
- Dynamic image-family verification.
- Numeric settings-range review.
- Declared and executable command separation.
- Provider registration and request inventory.
- Input candidate classification.
- Frame, timer and deferred-work inventory.
- Storage access inventory.
- Native and skin access inventory.
- Optional pinned Vana installer-source location discovery.
- Built-in regression tests.
- No Lua execution.
- No source-containing report bodies.
- No overwriting an existing output directory.

It is deliberately conservative.

For example, a literal import inside an uncalled function is not classified as proven runtime execution merely because it is visible in the source.

---

## port/phase-0/tools/verify_part3.py

```python
#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A Part 3A offline semantic evidence collector.

Requirements:
    Python 3.11+
    Git
    Local XIV repository containing the pinned revision
    Existing Phase 0A reports

Optional:
    Local Vana repository containing the pinned revision

This program:
    - Reads pinned Git objects.
    - Never executes Lua.
    - Never writes into source repositories.
    - Never regenerates bundles.
    - Never reads installed Android data.
    - Never builds a mod package.
    - Never emits Lua source bodies or source-containing diffs.

Exit codes:
    0: Mechanical collection completed without blocking errors.
    1: Baseline mismatch or unresolved mechanical evidence.
    2: Invocation, repository or input failure.

Exit code 0 is NOT a declaration that Phase 0A is complete.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import subprocess
import sys
import tomllib
import unittest
from dataclasses import dataclass
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]

FIXTURE = ROOT / "tests" / "regression" / "part3-baseline.json"

PART2 = ROOT / "phase-0a-e698ed5-part2-report"

PART2A = ROOT / "phase-0a-e698ed5-verification-01"

XIV_PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

VANA_PIN = "de46e1bda5281aa517f2bc3fcc7e24f96da3c668"

BACKGROUND = "img/debuff_icons/icon_bg.png"

FILL_TEMPLATE = "img/m5_fills/%s_%s_%03d.png"

PAD_MAP = "pad-bars/src/icon_map.lua"

LONG_OPEN = re.compile(r"\[(=*)\[")

IDENTIFIER = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")

NUMBER = re.compile(
    r"(?:0[xX][0-9A-Fa-f]+|"
    r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)"
    r"(?:[eE][+-]?[0-9]+)?)"
)

M18_FILE = re.compile(r"(?:^|/)_m18_\d+\.lua$")


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    line: int


def sha256(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(directory, name, value):
    path = directory / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(
            value,
            stream,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            allow_nan=False
        )
        stream.write("\n")


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False
    )

    if result.returncode != 0:
        message = result.stderr.decode("utf-8", "replace").strip()
        raise RuntimeError(message or "Git command failed")

    return result.stdout


def require_revision(repo, pin):
    actual = git(
        repo,
        "rev-parse",
        "--verify",
        pin + "^{commit}"
    ).decode("ascii").strip()

    if actual != pin:
        raise RuntimeError(
            f"Revision mismatch: expected {pin}; obtained {actual}"
        )


def tree_paths(repo, pin):
    data = git(repo, "ls-tree", "-r", "-z", "--name-only", pin)
    return {
        item.decode("utf-8", "strict")
        for item in data.split(b"\0")
        if item
    }


def blob(repo, pin, path):
    return git(repo, "show", pin + ":" + path)


def text_blob(repo, pin, path):
    return blob(repo, pin, path).decode("utf-8-sig", "strict")


def is_inside(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def check_output_location(output, repositories):
    output = output.resolve()

    if output.exists():
        raise ValueError(
            "Output directory already exists; choose a new directory"
        )

    for repo in repositories:
        if repo is None:
            continue

        repo = repo.resolve()

        if is_inside(output, repo):
            raise ValueError(
                f"Output directory must be outside {repo}"
            )

    if not output.parent.is_dir():
        raise ValueError("Output parent directory does not exist")

    return output


def long_bracket(source, start):
    match = LONG_OPEN.match(source, start)

    if not match:
        return None

    end_marker = "]" + match.group(1) + "]"
    end = source.find(end_marker, match.end())

    if end < 0:
        raise ValueError("Unterminated Lua long-bracket token")

    value = source[match.end():end]

    if value.startswith("\r\n"):
        value = value[2:]
    elif value.startswith("\n") or value.startswith("\r"):
        value = value[1:]

    return end + len(end_marker), value


def tokenize(source):
    tokens = []
    index = 0
    line = 1
    length = len(source)

    while index < length:
        char = source[index]

        if char.isspace():
            if char == "\n":
                line += 1

            index += 1
            continue

        if source.startswith("--", index):
            start = index
            index += 2

            bracket = long_bracket(source, index)

            if bracket is not None:
                index, _ = bracket
                line += source[start:index].count("\n")
            else:
                end = source.find("\n", index)
                index = length if end < 0 else end

            continue

        if char in ("'", '"'):
            delimiter = char
            start_line = line
            index += 1
            value = []
            closed = False

            while index < length:
                current = source[index]

                if current == delimiter:
                    index += 1
                    closed = True
                    break

                if current == "\\":
                    if index + 1 >= length:
                        raise ValueError("Unterminated Lua escape")

                    following = source[index + 1]

                    if following in ("'", '"', "\\"):
                        value.append(following)
                    elif following == "\n":
                        value.append("\n")
                        line += 1
                    else:
                        value.append("\\")
                        value.append(following)

                    index += 2
                    continue

                if current == "\n":
                    line += 1

                value.append(current)
                index += 1

            if not closed:
                raise ValueError("Unterminated Lua quoted token")

            tokens.append(Token("string", "".join(value), start_line))
            continue

        if char == "[":
            bracket = long_bracket(source, index)

            if bracket is not None:
                end, value = bracket
                tokens.append(Token("long", value, line))
                line += source[index:end].count("\n")
                index = end
                continue

        match = IDENTIFIER.match(source, index)

        if match:
            tokens.append(Token("id", match.group(), line))
            index = match.end()
            continue

        match = NUMBER.match(source, index)

        if match:
            tokens.append(Token("number", match.group(), line))
            index = match.end()
            continue

        tokens.append(Token("symbol", char, line))
        index += 1

    return tokens


def extract_embedded(source):
    tokens = tokenize(source)
    result = {}

    for index in range(len(tokens) - 4):
        current = tokens[index:index + 5]

        if (
            current[0].value == "["
            and current[1].kind == "string"
            and current[2].value == "]"
            and current[3].value == "="
            and current[4].kind == "long"
        ):
            key = current[1].value

            if key in result:
                raise ValueError(f"Duplicate embedded module: {key}")

            result[key] = current[4].value

    return result


def literal_table(tokens, variable):
    for index in range(len(tokens) - 2):
        if (
            tokens[index].kind == "id"
            and tokens[index].value == variable
            and tokens[index + 1].value == "="
            and tokens[index + 2].value == "{"
        ):
            values = []
            depth = 1
            cursor = index + 3

            while cursor < len(tokens):
                token = tokens[cursor]

                if token.kind == "symbol" and token.value == "{":
                    depth += 1

                if token.kind == "symbol" and token.value == "}":
                    depth -= 1

                    if depth == 0:
                        return values

                if depth == 1 and token.kind == "string":
                    values.append(token.value)

                cursor += 1

    return []


def token_value(tokens, index):
    if 0 <= index < len(tokens):
        return tokens[index].value

    return None


def literal_argument(tokens, index):
    if 0 <= index < len(tokens):
        token = tokens[index]

        if token.kind == "string":
            return token.value

    return None


def dotted_name(tokens, index):
    if index >= len(tokens) or tokens[index].kind != "id":
        return None, index

    parts = [tokens[index].value]
    cursor = index + 1

    while cursor + 1 < len(tokens):
        if (
            tokens[cursor].value in (".", ":")
            and tokens[cursor + 1].kind == "id"
        ):
            parts.append(tokens[cursor + 1].value)
            cursor += 2
        else:
            break

    return ".".join(parts), cursor


def calls(tokens):
    for index, token in enumerate(tokens):
        if token.kind != "id":
            continue

        if index > 0 and tokens[index - 1].value in (".", ":"):
            continue

        name, cursor = dotted_name(tokens, index)

        if not name:
            continue

        if token_value(tokens, cursor) == "(":
            yield name, cursor + 1, token.line

        elif (
            name in ("require", "native_require")
            and cursor < len(tokens)
            and tokens[cursor].kind == "string"
        ):
            yield name, cursor, token.line


def source_record(path, source_class, line, category, **extra):
    return {
        "path": path,
        "source_class": source_class,
        "line": line,
        "category": category,
        **extra
    }


def scan_source(path, source_class, source):
    tokens = tokenize(source)
    records = []

    for name, first, line in calls(tokens):
        arg1 = literal_argument(tokens, first)

        arg2 = None

        if token_value(tokens, first + 1) == ",":
            arg2 = literal_argument(tokens, first + 2)

        def add(category, **extra):
            records.append(
                source_record(
                    path,
                    source_class,
                    line,
                    category,
                    **extra
                )
            )

        if name in ("require", "native_require"):
            add(
                "literal_import" if arg1 else "dynamic_import",
                module=arg1
            )

        if name == "mods.provide":
            add("provider", service=arg1)

        if name in ("mods.call", "X.call"):
            add(
                "consumer",
                requested_provider=arg1,
                service=arg2,
                wrapper=name
            )

        if name == "pcall":
            target, cursor = dotted_name(tokens, first)

            if token_value(tokens, cursor) == ",":
                first_arg = literal_argument(tokens, cursor + 1)
                second_arg = None

                if token_value(tokens, cursor + 2) == ",":
                    second_arg = literal_argument(tokens, cursor + 3)

                if target == "mods.call":
                    add(
                        "consumer",
                        requested_provider=first_arg,
                        service=second_arg,
                        wrapper="pcall"
                    )

                if target in ("require", "native_require"):
                    add(
                        "literal_import" if first_arg else "dynamic_import",
                        module=first_arg
                    )

                if target and target.startswith("ui.native."):
                    add(
                        "native_call",
                        operation=target,
                        protected_call=True
                    )

                if target and target.startswith("ui.skin."):
                    add(
                        "skin_call",
                        operation=target,
                        protected_call=True
                    )

        if name == "commands.register":
            add(
                "command_registration",
                command=arg1,
                dynamic=arg1 is None
            )

        if name == "events.on":
            if arg1 == "frame":
                add("frame_callback")
            else:
                add("event_registration", event=arg1)

        if name == "timer.every":
            interval = None

            if first < len(tokens) and tokens[first].kind == "number":
                try:
                    number = float(tokens[first].value)

                    if math.isfinite(number) and number > 0:
                        interval = number
                except ValueError:
                    pass

            add(
                "recurring_timer",
                interval_seconds=interval,
                nominal_hz=(
                    round(1.0 / interval, 6)
                    if interval is not None else None
                )
            )

        if name in ("timer.after", "timer.defer", "sleep"):
            add("deferred_work", operation=name)

        if name == "input.on_pad":
            add("gamepad_filter")

        if name == "input.pad":
            add("gamepad_snapshot")

        if name in (
            "input.on_key",
            "input.on_keyboard",
            "input.bind",
            "input.bind_key"
        ):
            add("keyboard_binding_candidate", operation=name)

        if name == "input.press":
            add("synthetic_key", key=arg1)

        if name in ("hud.on", "input.on_mouse"):
            add("pointer_registration", operation=name)

        if name.endswith(".grip"):
            add("hud_grip_candidate", operation=name)

        if name == "ui.on":
            add("window_handler", window=arg1)

        if name == "ui.window":
            add("window_registration", window=arg1)

        if name.startswith("ui.native."):
            add("native_call", operation=name)

        if name.startswith("ui.skin."):
            add("skin_call", operation=name)

        if name.startswith("settings."):
            add("settings_access", operation=name, key=arg1)

        if name == "storage.save":
            add("storage_save")

        if name.startswith("actions."):
            add("action_candidate", operation=name)

    for index, token in enumerate(tokens):
        if token.kind == "string" and token.value in (
            "click",
            "drag",
            "hover",
            "wheel",
            "right_click",
            "double_click"
        ):
            records.append(
                source_record(
                    path,
                    source_class,
                    token.line,
                    "pointer_event_candidate",
                    event=token.value
                )
            )

        if token.kind != "id" or token.value != "storage":
            continue

        if index > 0 and tokens[index - 1].value in (".", ":"):
            continue

        name, _ = dotted_name(tokens, index)

        if name and name != "storage.save":
            records.append(
                source_record(
                    path,
                    source_class,
                    token.line,
                    "storage_access",
                    expression=name
                )
            )

    return records


def classify_asset(row):
    if row["path"] == PAD_MAP:
        return "PAD_ICON_FRAGMENT"

    if row["literal"] == BACKGROUND:
        return "STATUS_BACKGROUND"

    if (
        row["path"] == "player-bars-xiv/init.lua"
        and row["literal"] == FILL_TEMPLATE
    ):
        return "PLAYER_FILL_TEMPLATE"

    return "UNKNOWN"


def full_image_tokens(source, line):
    return [
        token.value
        for token in tokenize(source)
        if token.line == line
        and token.kind == "string"
        and token.value.lower().endswith(".png")
    ]


def check_path(path, paths, folded):
    if path in paths:
        return "EXACT"

    if path.casefold() in folded:
        return "CASE_MISMATCH"

    return "MISSING"


def recover_pad_fragment(row, source, paths, folded):
    candidates = [
        value
        for value in full_image_tokens(source, row["line"])
        if value.endswith(row["literal"])
        and "/" in value
        and value != row["literal"]
    ]

    if len(candidates) != 1:
        return {
            "disposition": "VERIFY_FRAGMENT",
            "matching_tokens": len(candidates)
        }

    full_path = "pad-bars/" + candidates[0]

    state = check_path(full_path, paths, folded)

    return {
        "disposition": (
            "SCANNER_FRAGMENT_RESOLVED"
            if state == "EXACT" else "VERIFY_RECOVERED_PATH"
        ),
        "recovered_path": full_path,
        "path_state": state
    }


def background_behavior(source):
    tokens = tokenize(source)

    guard = False
    image = False
    native = False
    status_function = False

    for index, token in enumerate(tokens):
        if token.value == "status" and index >= 2:
            if tokens[index - 1].value in (":", "."):
                status_function = True

        if token.kind == "string" and token.value == BACKGROUND:
            preceding = [
                item.value
                for item in tokens[max(0, index - 12):index]
            ]

            if "exists" in preceding:
                guard = True

            if "image" in preceding:
                image = True

        if token.kind == "string" and token.value == "status":
            preceding = [
                item.value
                for item in tokens[max(0, index - 30):index]
            ]

            if (
                "kind" in preceding
                and "icon" in preceding
                and "else" in preceding
            ):
                native = True

    return {
        "status_renderer_candidate": status_function,
        "existence_guard_candidate": guard,
        "conditional_image_candidate": image,
        "native_fallback_candidate": native,
        "matching_pattern": (
            status_function and guard and image and native
        )
    }


def dynamic_player_art(paths):
    fills = [
        f"player-bars-xiv/img/m5_fills/{style}_{kind}_{pct:03d}.png"
        for style in ("normal", "compact")
        for kind in ("hp", "mp", "tp")
        for pct in range(1, 101)
    ]

    tracks = [
        f"player-bars-xiv/img/m5_{style}_{count}.png"
        for style in ("normal", "compact")
        for count in (2, 3)
    ]

    missing_fills = [path for path in fills if path not in paths]
    missing_tracks = [path for path in tracks if path not in paths]

    return {
        "expected_fills": len(fills),
        "expected_tracks": len(tracks),
        "present_fills": len(fills) - len(missing_fills),
        "present_tracks": len(tracks) - len(missing_tracks),
        "missing_fills": missing_fills,
        "missing_tracks": missing_tracks,
        "complete": not missing_fills and not missing_tracks
    }


def settings_review(settings):
    rows = []

    for package, declarations in sorted(settings.items()):
        if not isinstance(declarations, dict):
            continue

        for key, spec in sorted(declarations.items()):
            if not isinstance(spec, dict):
                continue

            kind = spec.get("type")

            row = {
                "package": package,
                "key": key,
                "type": kind,
                "default_present": "default" in spec,
                "declared_default": spec.get("default"),
                "review": []
            }

            if kind in ("int", "number"):
                low = spec.get("min", 0)
                high = spec.get("max", 100)

                numeric_bounds = (
                    type(low) in (int, float)
                    and type(high) in (int, float)
                )

                if numeric_bounds:
                    default_step = (
                        1 if kind == "int" else (high - low) / 20
                    )

                    step = spec.get("step", default_step)

                    if (
                        type(step) in (int, float)
                        and math.isfinite(float(step))
                        and step > 0
                        and high >= low
                    ):
                        increments = math.floor((high - low) / step)

                        row.update({
                            "minimum": low,
                            "maximum": high,
                            "step": step,
                            "mathematical_choices": increments + 1,
                            "host_choice_count": min(increments, 200) + 1,
                            "host_last_choice": (
                                low + min(increments, 200) * step
                            )
                        })

                        if increments > 200:
                            row["review"].append(
                                "HOST_NUMERIC_CHOICE_LIMIT"
                            )
                    else:
                        row["review"].append(
                            "VERIFY_NUMERIC_DECLARATION"
                        )
                else:
                    row["review"].append(
                        "VERIFY_NUMERIC_BOUNDS"
                    )

            if kind == "key":
                row["review"].append("KEY_SETTING")

            rows.append(row)

    return rows


def load_sources(repo, paths):
    sources = {}
    physical = {}
    embedded = {}
    manifest_data = {}
    containers = {}
    errors = []

    for path in sorted(paths):
        if path.endswith("/mod.toml"):
            try:
                manifest_data[path] = tomllib.loads(
                    text_blob(repo, XIV_PIN, path)
                )
            except (ValueError, UnicodeError) as exc:
                errors.append({
                    "path": path,
                    "error": type(exc).__name__
                })

        if not path.lower().endswith(".lua"):
            continue

        source = text_blob(repo, XIV_PIN, path)

        physical[path] = source
        sources[path] = source

        if not M18_FILE.search(path):
            continue

        try:
            modules = extract_embedded(source)
        except ValueError as exc:
            errors.append({
                "path": path,
                "error": str(exc)
            })
            continue

        containers[path] = sorted(modules)

        for name, body in modules.items():
            virtual_path = path + "::" + name
            embedded[virtual_path] = body
            sources[virtual_path] = body

    return (
        sources,
        physical,
        embedded,
        manifest_data,
        containers,
        errors
    )


def manifest_fields(data):
    if isinstance(data.get("mod"), dict):
        return data["mod"]

    return data


def normalized_hash(source):
    value = source.replace("\r\n", "\n").replace("\r", "\n")
    return sha256(value.strip("\n"))


def resolve_modules(physical, embedded, manifests, containers):
    packages = []
    source_classes = {}
    queue = []

    for path in physical:
        source_classes[path] = (
            "BUNDLE_CONTAINER"
            if path in containers
            else "PHYSICAL_CANDIDATE"
        )

    for path in embedded:
        source_classes[path] = "EMBEDDED_UNCONFIRMED"

    for manifest_path, data in sorted(manifests.items()):
        folder = str(PurePosixPath(manifest_path).parent)
        metadata = manifest_fields(data)

        declared = metadata.get("id")

        derived = (
            declared
            if isinstance(declared, str) and declared.strip()
            else PurePosixPath(folder).name
        )

        entry_name = metadata.get("entry") or "init.lua"

        if not isinstance(entry_name, str):
            entry_name = "init.lua"
            queue.append({
                "category": "VERIFY_MANIFEST_ENTRY",
                "package": folder
            })

        entry = folder + "/" + entry_name
        entry_source = physical.get(entry)

        package = {
            "folder": folder,
            "declared_id": declared,
            "repository_derived_id": derived,
            "entry": entry,
            "entry_present": entry_source is not None,
            "runtime_identity_confirmed": False,
            "chunk_order": [],
            "startup_imports": [],
            "embedded_modules": [],
            "physical_modules": []
        }

        if entry_source is None:
            queue.append({
                "category": "MISSING_ENTRY",
                "path": entry
            })
            packages.append(package)
            continue

        source_classes[entry] = "MANIFEST_ENTRY"

        tokens = tokenize(entry_source)
        chunks = literal_table(tokens, "chunks")
        imports = literal_table(tokens, "imports")

        package["chunk_order"] = chunks
        package["startup_imports"] = imports

        names = {token.value for token in tokens if token.kind == "id"}

        recognized_loader = (
            "module_sources" in names
            and "native_require" in names
            and "install" in names
            and bool(chunks)
        )

        package["recognized_m18_loader"] = recognized_loader

        installed = {}

        for chunk in chunks:
            filename = chunk if chunk.endswith(".lua") else chunk + ".lua"
            container = folder + "/" + filename

            if container not in containers:
                queue.append({
                    "category": "UNRESOLVED_CHUNK",
                    "package": folder,
                    "chunk": chunk
                })
                continue

            for module in containers[container]:
                virtual = container + "::" + module

                if module in installed:
                    queue.append({
                        "category": "REPEATED_EMBEDDED_NAME",
                        "package": folder,
                        "module": module
                    })

                installed[module] = virtual

        for name, virtual in sorted(installed.items()):
            loose = folder + "/" + name.replace(".", "/") + ".lua"
            loose_source = physical.get(loose)
            body = embedded[virtual]

            record = {
                "module": name,
                "virtual_path": virtual,
                "loose_path": loose,
                "loose_present": loose_source is not None,
                "embedded_sha256": sha256(body),
                "startup_import_candidate": name in imports,
                "recognized_precedence": recognized_loader,
                "runtime_execution_confirmed": False
            }

            if loose_source is not None:
                record["loose_sha256"] = sha256(loose_source)
                record["normalized_equal"] = (
                    normalized_hash(body) ==
                    normalized_hash(loose_source)
                )

            if recognized_loader:
                source_classes[virtual] = (
                    "EMBEDDED_STARTUP_CANDIDATE"
                    if name in imports
                    else "EMBEDDED_INSTALLED_CANDIDATE"
                )

                if loose_source is not None:
                    source_classes[loose] = "SHADOWED_LOOSE_CANDIDATE"

            package["embedded_modules"].append(record)

        for module in imports:
            if module not in installed:
                loose = folder + "/" + module.replace(".", "/") + ".lua"

                if loose not in physical:
                    queue.append({
                        "category": "UNRESOLVED_STARTUP_IMPORT",
                        "package": folder,
                        "module": module
                    })

        for path in sorted(physical):
            if path.startswith(folder + "/"):
                package["physical_modules"].append(path)

        packages.append(package)

    for virtual, source_class in source_classes.items():
        if source_class == "EMBEDDED_UNCONFIRMED":
            queue.append({
                "category": "VERIFY_EMBEDDED_INSTALLATION",
                "path": virtual
            })

    return packages, source_classes, queue


def reconcile_assets(rows, sources, paths):
    folded = {path.casefold() for path in paths}
    dynamic = dynamic_player_art(paths)
    output = []
    status_cache = {}

    for number, row in enumerate(rows, start=1):
        group = classify_asset(row)

        record = {
            "occurrence": number,
            "group": group,
            "original": row
        }

        source = sources.get(row["path"])

        if source is None:
            record["disposition"] = "VERIFY_SOURCE_NOT_FOUND"

        elif group == "PAD_ICON_FRAGMENT":
            record.update(
                recover_pad_fragment(row, source, paths, folded)
            )

        elif group == "STATUS_BACKGROUND":
            path = row["path"]

            if path not in status_cache:
                status_cache[path] = background_behavior(source)

            behavior = status_cache[path]
            record["behavior"] = behavior

            record["path_state"] = check_path(
                row["candidate"],
                paths,
                folded
            )

            actual_lines = [
                token.line
                for token in tokenize(source)
                if token.kind == "string"
                and token.value == BACKGROUND
            ]

            record["matching_literal_lines"] = actual_lines

            record["disposition"] = (
                "GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK"
                if behavior["matching_pattern"]
                and row["line"] in actual_lines
                else "VERIFY_BACKGROUND_BRANCH"
            )

        elif group == "PLAYER_FILL_TEMPLATE":
            actual = full_image_tokens(source, row["line"])

            record["template_present"] = FILL_TEMPLATE in actual
            record["disposition"] = (
                "DYNAMIC_FAMILY_COMPLETE"
                if dynamic["complete"] and FILL_TEMPLATE in actual
                else "VERIFY_DYNAMIC_FAMILY"
            )

        else:
            record["disposition"] = "VERIFY_UNKNOWN_GROUP"

        output.append(record)

    return output, dynamic


def filter_categories(records, categories):
    return [
        record
        for record in records
        if record["category"] in categories
    ]


def provider_registry(records, packages):
    providers = []
    consumers = []
    declared = collections.defaultdict(set)

    folders = {
        item["folder"]: item["repository_derived_id"]
        for item in packages
    }

    for record in records:
        if record["category"] != "provider":
            continue

        owner_folder = record["path"].split("/", 1)[0]
        owner = folders.get(owner_folder, owner_folder)
        service = record.get("service")

        providers.append({
            **record,
            "repository_owner": owner
        })

        if (
            service
            and record["source_class"] not in (
                "SHADOWED_LOOSE_CANDIDATE",
                "BUNDLE_CONTAINER",
                "EMBEDDED_UNCONFIRMED"
            )
        ):
            declared[owner].add(service)

    for record in records:
        if record["category"] != "consumer":
            continue

        identity = record.get("requested_provider")
        service = record.get("service")

        if not identity or not service:
            status = "DYNAMIC_OR_UNKNOWN"
        elif service in declared.get(identity, set()):
            status = "STATIC_SERVICE_CANDIDATE"
        else:
            status = "NO_EXACT_STATIC_MATCH_VERIFY"

        consumers.append({
            **record,
            "resolution": status
        })

    return {
        "providers": providers,
        "consumers": consumers,
        "runtime_providers_confirmed": False
    }


def command_registry(records, declared):
    collisions = {
        name: sorted(owners)
        for name, owners in declared.items()
        if len(owners) > 1
    }

    static = filter_categories(
        records,
        {"command_registration"}
    )

    return {
        "distinct_declared_names": len(declared),
        "declaration_owner_relationships": sum(
            len(owners) for owners in declared.values()
        ),
        "declared": declared,
        "declared_collisions": collisions,
        "registration_candidates": static,
        "runtime_owner_confirmed": False,
        "commands_executed": False
    }


def installer_locations(repo):
    if repo is None:
        return {
            "status": "VERIFY_VANA_REPOSITORY_NOT_SUPPLIED",
            "revision": VANA_PIN,
            "candidates": []
        }

    require_revision(repo, VANA_PIN)

    paths = tree_paths(repo, VANA_PIN)

    patterns = {
        "archive_reader": re.compile(
            r"\bZipArchive\b|\bzip::|SevenZ|unrar",
            re.IGNORECASE
        ),
        "manifest": re.compile(
            r"mod\.toml",
            re.IGNORECASE
        ),
        "local_installer": re.compile(
            r"install[_a-z]*mod|mod[_a-z]*install|"
            r"install[_a-z]*archive|archive[_a-z]*install",
            re.IGNORECASE
        ),
        "archive_extension": re.compile(
            r'["\'](?:zip|7z|rar)["\']',
            re.IGNORECASE
        ),
        "download_location": re.compile(
            r"emulated/0/Download|downloads_dir|download_dir",
            re.IGNORECASE
        )
    }

    candidates = []

    for path in sorted(paths):
        if PurePosixPath(path).suffix.lower() not in {
            ".rs", ".kt", ".java"
        }:
            continue

        try:
            source = text_blob(repo, VANA_PIN, path)
        except UnicodeError:
            continue

        hits = collections.defaultdict(list)

        for number, line in enumerate(source.splitlines(), start=1):
            for category, pattern in patterns.items():
                if pattern.search(line):
                    hits[category].append(number)

        if not hits:
            continue

        if (
            "local_installer" in hits
            or "download_location" in hits
            or (
                "archive_reader" in hits
                and "manifest" in hits
            )
            or (
                "archive_extension" in hits
                and "manifest" in hits
            )
            or (
                "archive_reader" in hits
                and "mod" in path.lower()
            )
        ):
            candidates.append({
                "path": path,
                "sha256": sha256(source),
                "matching_line_numbers": dict(hits)
            })

    return {
        "status": (
            "SOURCE_LOCATIONS_FOUND_REVIEW_REQUIRED"
            if candidates
            else "VERIFY_INSTALLER_NOT_LOCATED"
        ),
        "revision": VANA_PIN,
        "candidates": candidates,
        "archive_layout_confirmed": False
    }


def run(args):
    fixture = load_json(FIXTURE)

    if fixture["xiv_revision"] != XIV_PIN:
        raise ValueError("Fixture XIV revision mismatch")

    if fixture["vana_revision"] != VANA_PIN:
        raise ValueError("Fixture Vana revision mismatch")

    xiv = args.xiv.resolve()
    vana = args.vana.resolve() if args.vana else None
    project = ROOT.parents[1]

    output = check_output_location(
        args.out,
        [project, xiv, vana]
    )

    require_revision(xiv, XIV_PIN)
    paths = tree_paths(xiv, XIV_PIN)

    unresolved = load_json(PART2 / "unresolved-assets.json")
    previous = load_json(PART2 / "summary.json")
    supplementary = load_json(PART2A / "summary.json")
    settings = load_json(PART2A / "manifest-settings.json")
    declared = load_json(PART2A / "declared-commands.json")

    errors = []
    queue = []

    def check(condition, label, actual=None):
        if not condition:
            errors.append({
                "check": label,
                "actual": actual
            })

    check(
        previous.get("mechanical_checks_passed") is True,
        "PART2_PREVIOUS_MECHANICAL_RESULT"
    )

    check(
        previous.get("lua_syntax_failures") == 0,
        "PART2_PREVIOUS_SYNTAX_RESULT"
    )

    check(
        previous.get("bundle_differences")
        == fixture["protected_bundle_differences"],
        "PART2_PROTECTED_DIVERGENCES"
    )

    check(
        supplementary.get("bundle_differences")
        == fixture["protected_bundle_differences"],
        "PART2A_PROTECTED_DIVERGENCES"
    )

    check(
        len(unresolved) == fixture["asset_occurrences"],
        "UNRESOLVED_OCCURRENCE_COUNT",
        len(unresolved)
    )

    groups = collections.Counter(
        classify_asset(row) for row in unresolved
    )

    check(
        dict(groups) == fixture["asset_groups"],
        "ASSET_GROUP_COUNTS",
        dict(groups)
    )

    status_packages = collections.Counter(
        row["path"].split("/", 1)[0]
        for row in unresolved
        if classify_asset(row) == "STATUS_BACKGROUND"
    )

    check(
        dict(status_packages)
        == fixture["status_background_packages"],
        "STATUS_BACKGROUND_PACKAGE_COUNTS",
        dict(status_packages)
    )

    (
        sources,
        physical,
        embedded,
        manifests,
        containers,
        extraction_errors
    ) = load_sources(xiv, paths)

    errors.extend(extraction_errors)

    check(
        len(physical) == fixture["physical_lua"],
        "PHYSICAL_LUA_COUNT",
        len(physical)
    )

    check(
        len(manifests) == fixture["manifest_count"],
        "MANIFEST_COUNT",
        len(manifests)
    )

    check(
        len(embedded) == fixture["embedded_candidates"],
        "EMBEDDED_MODULE_COUNT",
        len(embedded)
    )

    check(
        len(containers) == fixture["bundle_containers"],
        "BUNDLE_CONTAINER_COUNT",
        len(containers)
    )

    packages, source_classes, module_queue = resolve_modules(
        physical,
        embedded,
        manifests,
        containers
    )

    queue.extend(module_queue)

    records = []

    for path in sorted(sources):
        source_class = source_classes.get(
            path,
            "UNCLASSIFIED_SOURCE"
        )

        if source_class == "BUNDLE_CONTAINER":
            continue

        try:
            records.extend(
                scan_source(path, source_class, sources[path])
            )
        except ValueError as exc:
            errors.append({
                "path": path,
                "error": str(exc)
            })

    assets, dynamic = reconcile_assets(
        unresolved,
        sources,
        paths
    )

    asset_dispositions = collections.Counter(
        row["disposition"] for row in assets
    )

    for row in assets:
        if row["disposition"].startswith("VERIFY"):
            queue.append({
                "category": "ASSET_REVIEW",
                "occurrence": row["occurrence"],
                "disposition": row["disposition"]
            })

    check(
        dynamic["expected_fills"] == 600,
        "DYNAMIC_FILL_DOMAIN"
    )

    check(
        dynamic["expected_tracks"] == 4,
        "DYNAMIC_TRACK_DOMAIN"
    )

    check(
        dynamic["complete"],
        "DYNAMIC_PLAYER_ART_COMPLETENESS",
        {
            "missing_fills": len(dynamic["missing_fills"]),
            "missing_tracks": len(dynamic["missing_tracks"])
        }
    )

    unresolved_assets = sum(
        count
        for name, count in asset_dispositions.items()
        if name.startswith("VERIFY")
    )

    check(
        unresolved_assets == 0,
        "ASSET_DISPOSITIONS_REQUIRING_REVIEW",
        unresolved_assets
    )

    settings_rows = settings_review(settings)

    commands = command_registry(records, declared)

    check(
        commands["distinct_declared_names"]
        == fixture["declared_command_names"],
        "DECLARED_COMMAND_NAMES",
        commands["distinct_declared_names"]
    )

    check(
        commands["declaration_owner_relationships"]
        == fixture["declaration_owner_relationships"],
        "DECLARATION_RELATIONSHIPS",
        commands["declaration_owner_relationships"]
    )

    check(
        commands["declared_collisions"]
        == fixture["declared_collisions"],
        "DECLARED_COLLISIONS",
        commands["declared_collisions"]
    )

    providers = provider_registry(records, packages)

    recurring = filter_categories(
        records,
        {
            "frame_callback",
            "recurring_timer",
            "deferred_work"
        }
    )

    input_rows = filter_categories(
        records,
        {
            "gamepad_filter",
            "gamepad_snapshot",
            "keyboard_binding_candidate",
            "synthetic_key",
            "pointer_registration",
            "pointer_event_candidate",
            "hud_grip_candidate",
            "window_handler",
            "window_registration"
        }
    )

    native = filter_categories(
        records,
        {
            "native_call",
            "skin_call"
        }
    )

    storage = filter_categories(
        records,
        {
            "storage_access",
            "storage_save",
            "settings_access"
        }
    )

    installer = installer_locations(vana)

    for row in settings_rows:
        if row["review"]:
            queue.append({
                "category": "SETTING_REVIEW",
                "package": row["package"],
                "key": row["key"],
                "reasons": row["review"]
            })

    for row in providers["consumers"]:
        if row["resolution"] != "STATIC_SERVICE_CANDIDATE":
            queue.append({
                "category": "PROVIDER_REVIEW",
                "path": row["path"],
                "line": row["line"],
                "provider": row.get("requested_provider"),
                "service": row.get("service"),
                "resolution": row["resolution"]
            })

    queue.append({
        "category": "ANDROID_INSTALLER_REVIEW",
        "status": installer["status"]
    })

    queue.append({
        "category": "MANUAL_EFFECTIVE_SOURCE_REVIEW",
        "status": "REQUIRED"
    })

    counts_by_class = collections.Counter(
        source_classes.values()
    )

    counts_by_category = collections.Counter(
        record["category"] for record in records
    )

    summary = {
        "schema_version": 1,
        "phase": "0A",
        "part": "3A",
        "xiv_revision": XIV_PIN,
        "vana_revision": VANA_PIN,
        "manifest_count": len(manifests),
        "physical_lua": len(physical),
        "embedded_candidates": len(embedded),
        "bundle_containers": len(containers),
        "source_class_counts": dict(counts_by_class),
        "source_candidate_counts": dict(counts_by_category),
        "asset_occurrences": len(assets),
        "asset_groups": dict(groups),
        "asset_dispositions": dict(asset_dispositions),
        "asset_verify_count": unresolved_assets,
        "dynamic_player_art_complete": dynamic["complete"],
        "settings_count": len(settings_rows),
        "numeric_limit_candidates": sum(
            "HOST_NUMERIC_CHOICE_LIMIT" in row["review"]
            for row in settings_rows
        ),
        "declared_command_names": commands[
            "distinct_declared_names"
        ],
        "declared_collisions": commands[
            "declared_collisions"
        ],
        "provider_candidates": len(providers["providers"]),
        "consumer_candidates": len(providers["consumers"]),
        "installer_status": installer["status"],
        "review_queue_count": len(queue),
        "errors": errors,
        "mechanical_collection_passed": not errors,
        "semantic_audit_complete": False,
        "effective_runtime_execution_confirmed": False,
        "lua_executed": False,
        "android_tested": False,
        "source_diffs_emitted": False,
        "bundles_regenerated": False,
        "migration_written": False,
        "archive_created": False,
        "phase_0b_started": False
    }

    reports = {
        "summary.json": summary,
        "module-resolution.json": {
            "packages": packages,
            "source_classes": source_classes,
            "runtime_execution_confirmed": False
        },
        "source-candidates.json": records,
        "asset-reconciliation.json": assets,
        "dynamic-player-art.json": dynamic,
        "manifest-settings-review.json": settings_rows,
        "command-registry.json": commands,
        "provider-registry.json": providers,
        "recurring-work.json": recurring,
        "input-review.json": input_rows,
        "native-review.json": native,
        "storage-review.json": storage,
        "installer-locations.json": installer,
        "review-queue.json": queue
    }

    output.mkdir()

    for name, value in reports.items():
        write_json(output, name, value)

    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"Reports written: {output}")

    return 0 if not errors else 1


class Part3Tests(unittest.TestCase):

    def test_apostrophe_inside_double_quote(self):
        source = (
            'local path = "img/actions/example/owner'
            "'"
            's_icon.png"'
        )

        self.assertEqual(
            full_image_tokens(source, 1),
            ["img/actions/example/owner's_icon.png"]
        )

    def test_double_quote_inside_single_quote(self):
        source = """local value = 'a"b.png'"""

        self.assertEqual(
            full_image_tokens(source, 1),
            ['a"b.png']
        )

    def test_ignore_line_comment(self):
        source = '-- commands.register("bad", function() end)\n'

        self.assertEqual(scan_source("x", "test", source), [])

    def test_ignore_long_comment(self):
        source = (
            '--[=[\n'
            'timer.every(0.1, callback)\n'
            ']=]\n'
        )

        self.assertEqual(scan_source("x", "test", source), [])

    def test_long_string(self):
        tokens = tokenize("return [==[\nabc\n]==]")

        self.assertEqual(tokens[-1].kind, "long")
        self.assertEqual(tokens[-1].value, "abc\n")

    def test_embedded_module(self):
        source = (
            'return {["src.example"]=[=[\n'
            'return 1\n'
            ']=]}'
        )

        self.assertEqual(
            extract_embedded(source),
            {"src.example": "return 1\n"}
        )

    def test_duplicate_embedded_module_rejected(self):
        source = (
            'return {["a"]=[[one]],["a"]=[[two]]}'
        )

        with self.assertRaises(ValueError):
            extract_embedded(source)

    def test_literal_chunk_order(self):
        source = 'local chunks={"_m18_01","_m18_00"}'

        self.assertEqual(
            literal_table(tokenize(source), "chunks"),
            ["_m18_01", "_m18_00"]
        )

    def test_pad_fragment_resolution(self):
        source = """local value = "img/example/owner's_icon.png" """

        row = {
            "line": 1,
            "literal": "s_icon.png"
        }

        paths = {"pad-bars/img/example/owner's_icon.png"}

        result = recover_pad_fragment(
            row,
            source,
            paths,
            {item.casefold() for item in paths}
        )

        self.assertEqual(
            result["disposition"],
            "SCANNER_FRAGMENT_RESOLVED"
        )

    def test_case_sensitive_path(self):
        self.assertEqual(
            check_path("A.png", {"a.png"}, {"a.png"}),
            "CASE_MISMATCH"
        )

    def test_dynamic_fill_count(self):
        result = dynamic_player_art(set())

        self.assertEqual(result["expected_fills"], 600)
        self.assertEqual(result["expected_tracks"], 4)
        self.assertEqual(len(result["missing_fills"]), 600)

    def test_dynamic_fill_zero_excluded(self):
        result = dynamic_player_art(set())

        self.assertFalse(
            any(
                path.endswith("_000.png")
                for path in result["missing_fills"]
            )
        )

    def test_complete_dynamic_family(self):
        empty = dynamic_player_art(set())

        paths = set(
            empty["missing_fills"] + empty["missing_tracks"]
        )

        self.assertTrue(dynamic_player_art(paths)["complete"])

    def test_settings_limit(self):
        settings = {
            "example": {
                "offset": {
                    "type": "int",
                    "min": -1200,
                    "max": 1200,
                    "step": 4
                }
            }
        }

        row = settings_review(settings)[0]

        self.assertEqual(row["mathematical_choices"], 601)
        self.assertEqual(row["host_choice_count"], 201)
        self.assertEqual(row["host_last_choice"], -400)

    def test_settings_no_limit(self):
        settings = {
            "example": {
                "scale": {
                    "type": "int",
                    "min": 50,
                    "max": 200,
                    "step": 1
                }
            }
        }

        self.assertEqual(settings_review(settings)[0]["review"], [])

    def test_provider_call(self):
        source = "pcall(mods.call,'legacy','editing')"

        rows = scan_source("x", "test", source)

        consumers = filter_categories(rows, {"consumer"})

        self.assertEqual(len(consumers), 1)
        self.assertEqual(
            consumers[0]["requested_provider"],
            "legacy"
        )
        self.assertEqual(consumers[0]["service"], "editing")

    def test_dynamic_command(self):
        rows = scan_source(
            "x",
            "test",
            "commands.register(name, callback)"
        )

        self.assertTrue(rows[0]["dynamic"])

    def test_frame_timer_separation(self):
        rows = scan_source(
            "x",
            "test",
            "events.on('frame', draw);timer.every(0.25, refresh)"
        )

        self.assertEqual(rows[0]["category"], "frame_callback")
        self.assertEqual(rows[1]["category"], "recurring_timer")
        self.assertEqual(rows[1]["nominal_hz"], 4.0)

    def test_synthetic_keyboard(self):
        rows = scan_source(
            "x",
            "test",
            'input.press("escape")'
        )

        self.assertEqual(rows[0]["category"], "synthetic_key")
        self.assertEqual(rows[0]["key"], "escape")

    def test_storage_inventory(self):
        rows = scan_source(
            "x",
            "test",
            "local x=storage.account.bars;storage.save()"
        )

        categories = {item["category"] for item in rows}

        self.assertEqual(
            categories,
            {"storage_access", "storage_save"}
        )

    def test_command_collision(self):
        declared = {
            "buffs": ["xiv-rdm-buffs", "xiv-spell-groups"],
            "xpb": ["player-bars-xiv"]
        }

        result = command_registry([], declared)

        self.assertEqual(result["distinct_declared_names"], 2)
        self.assertEqual(
            result["declaration_owner_relationships"],
            3
        )
        self.assertIn("buffs", result["declared_collisions"])

    def test_embedded_precedence(self):
        physical = {
            "example/init.lua": (
                'local module_sources={};'
                'local native_require=require;'
                'local function install() end;'
                'local chunks={"_m18_00"};'
                'local imports={"src.model"}'
            ),
            "example/_m18_00.lua": "",
            "example/src/model.lua": "return 1"
        }

        embedded = {
            "example/_m18_00.lua::src.model": "return 2"
        }

        manifests = {
            "example/mod.toml": {"name": "Example"}
        }

        containers = {
            "example/_m18_00.lua": ["src.model"]
        }

        packages, classes, queue = resolve_modules(
            physical,
            embedded,
            manifests,
            containers
        )

        self.assertEqual(
            classes["example/src/model.lua"],
            "SHADOWED_LOOSE_CANDIDATE"
        )

        self.assertEqual(
            classes["example/_m18_00.lua::src.model"],
            "EMBEDDED_STARTUP_CANDIDATE"
        )

        self.assertFalse(
            packages[0]["embedded_modules"][0]["normalized_equal"]
        )

        self.assertEqual(queue, [])

    def test_background_guard_pattern(self):
        source = """
        function R:status()
          if X.exists("img/debuff_icons/icon_bg.png") then
            self:image(id, "img/debuff_icons/icon_bg.png")
          else
            self:put("icon", id, {kind="status"})
          end
        end
        """

        self.assertTrue(
            background_behavior(source)["matching_pattern"]
        )

    def test_unprotected_background_not_accepted(self):
        source = """
        function R:status()
          self:image(id, "img/debuff_icons/icon_bg.png")
        end
        """

        self.assertFalse(
            background_behavior(source)["matching_pattern"]
        )


def main():
    parser = argparse.ArgumentParser(
        description="XIHQ Vana Phase 0A Part 3A semantic collection"
    )

    parser.add_argument(
        "--self-test",
        action="store_true"
    )

    parser.add_argument(
        "--xiv",
        type=Path
    )

    parser.add_argument(
        "--vana",
        type=Path
    )

    parser.add_argument(
        "--out",
        type=Path
    )

    args = parser.parse_args()

    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            Part3Tests
        )

        result = unittest.TextTestRunner(
            verbosity=2
        ).run(suite)

        return 0 if result.wasSuccessful() else 1

    if args.xiv is None or args.out is None:
        parser.error("--xiv and --out are required for collection")

    try:
        return run(args)
    except (
        OSError,
        ValueError,
        RuntimeError,
        KeyError,
        TypeError,
        UnicodeError
    ) as exc:
        print(
            f"Part 3 collection failed: {exc}",
            file=sys.stderr
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

# 7. Interpretation of the new collector

## 7.1 What it can establish

Given the pinned source repositories and existing reports, the program can establish mechanically:

- Whether the 87 original occurrences match the expected groups.
- Whether apostrophe-containing icon paths can be recovered from the original source lines.
- Whether recovered artwork exists with matching capitalization.
- Whether the complete Player Bars image family exists.
- Whether the inspected structural fallback patterns occur in the remaining status renderers.
- Which bundle modules are installed by recognized loaders.
- Which loose modules have corresponding embedded implementations.
- Which direct provider and command registrations are visible.
- Which numeric settings are subject to the identified presentation-range issue.
- Which source locations contain installer-related implementation candidates.

## 7.2 What it cannot establish

The program is a lexical and structural evidence collector, not a complete Lua interpreter or control-flow analyzer.

It does not prove:

- That every registered callback actually fires.
- That every candidate import executes.
- That every installed embedded module executes.
- That a wrapper always reaches the expected function.
- That a service has the expected return schema.
- That a pointer operation lacks every alternate route.
- That a numeric range issue is visible in every Android UI path.
- That the installed mod ID matches the repository folder.
- That the Android installer accepts any particular ZIP layout.

The status-background check verifies structural indicators rather than formally proving control-flow dominance. The corresponding code paths must remain part of the source review.

Its output must be interpreted accordingly.

## 7.3 Source-line handling

The new collector preserves the previous report's original line references.

For embedded modules, the collector removes the initial newline of Lua long-bracket strings when present.

If the previous scanner and this extractor use different embedded-line conventions, that candidate will remain `VERIFY` rather than being silently accepted at an adjacent line.

That is intentional.

The program must not move a reported candidate to a nearby matching expression without recording the distinction.

---

## port/phase-0/PART-3-VALIDATION.md

```markdown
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
```

---

# 8. Command registry reconciliation

The following is the complete declared-command grouping from the existing Part 2A report.

This is not a replacement for the generated command report.

It provides a human-readable ownership reference.

## 8.1 Spell Groups

| Command | Declared owner |
|---|---|
| bar | xiv-spell-groups |
| barra | xiv-spell-groups |
| barstatus | xiv-spell-groups |
| boost | xiv-spell-groups |
| buffs | xiv-spell-groups |
| carol | xiv-spell-groups |
| custom1 | xiv-spell-groups |
| custom2 | xiv-spell-groups |
| custom3 | xiv-spell-groups |
| debuffs | xiv-spell-groups |
| en | xiv-spell-groups |
| etude | xiv-spell-groups |
| gain | xiv-spell-groups |
| indi | xiv-spell-groups |
| mazurka | xiv-spell-groups |
| ninbuff | xiv-spell-groups |
| roll | xiv-spell-groups |
| rune | xiv-spell-groups |
| spikes | xiv-spell-groups |
| storm | xiv-spell-groups |
| summon | xiv-spell-groups |
| tele | xiv-spell-groups |
| trust | xiv-spell-groups |

## 8.2 Other declarations

| Command | Declared owner |
|---|---|
| buffs | xiv-rdm-buffs |
| ei | xiv-enemy-info |
| hbx | hotbars-xiv |
| padbars | pad-bars |
| tcx | target-cycle-xiv |
| xa | xiv-aggro |
| xbb | xiv-buff-bar |
| xcb | xiv-cast-bar |
| xdp | xiv-parser |
| xft | focus-target-xiv |
| xht | xiv-hud-toggles |
| xn | xiv-notify |
| xpb | player-bars-xiv |
| xpl | xiv-party-list |
| xsc | xiv-skillchain |
| xskin | xiv-ui-skin |
| xtb | target-bar-xiv |
| xui | xiv-config |
| xxp | xiv-exp-bar |

## 8.3 Collision decision

Retain the existing decision:

| Owner | Intended future command |
|---|---|
| Spell Groups | `buffs` |
| Adapted RDM Buffs | `rdmbuffs` |

Do not change either existing package now.

All legacy `buffs` lines must remain reviewable as ambiguous data.

The new collector separately inventories static executable registrations, including nonliteral registration names.

---

# 9. Effective module audit — current implementation decisions

## 9.1 M18 execution precedence

The inspected Player Bars entry confirms that its startup process installs embedded source tables before its internal module-loading path resolves the package's modules.

Important behaviors include:

- Initialization of startup status.
- Ordered installation of two generated source chunks.
- A staggered startup path.
- Installation into an internal module-source table.
- An internal module cache.
- Cycle protection.
- Fallback to ordinary loading only when the embedded module is absent.
- Explicit startup imports.

The inspected Player Bars startup list contains:

| Module | Classification |
|---|---|
| `src.config_schema` | Startup import |
| `src.hud_config` | Startup import |
| `src.hud_drag` | Startup import |
| `src.vitals` | Startup import |
| `src.xiv` | Startup import |

This confirms the need to model at least three distinct states:

1. Physical source available.
2. Embedded source installed.
3. Module requested or executed.

Those states must not be collapsed into a single Boolean.

## 9.2 Deferred loading

Pad Bars also demonstrates why static presence does not establish startup execution.

The initial inspected dependencies include:

- `src.actions`
- `src.runner`
- `src.art`

Editor-related dependencies include modules requested when particular editing functions are used.

For example, the saved-set interface is loaded through the profile UI module.

A deferred editor dependency must not be charged as continuous gameplay work without evidence that its registered callbacks remain active.

## 9.3 Protected baseline rule

The following remain prohibited during this audit:

- Regenerating the M18 files from current loose modules.
- Replacing all shared renderers with one common loose copy.
- Removing the embedded modules because equivalent filenames exist.
- Treating the existing five differences as accidental build errors.
- Resolving source discrepancies by selecting whichever implementation appears newer.

Any later reconciliation requires a deliberate module-by-module compatibility decision.

---

# 10. Controller, pointer and native ownership

## 10.1 Current static ownership

| Operation | Existing owner | Current treatment |
|---|---|---|
| Start/Menu enemy-information shortcut | Enemy Info | Preserve |
| Back/chat shortcut | HUD Toggles | Preserve |
| Pad Bars modifier capture | Pad Bars | Preserve |
| Pad Bars action-button capture | Pad Bars | Preserve |
| Pad Bars icon picker | Picker filter | Preserve |
| Target cycling | Target Cycle | Preserve |
| Player Bars detail grip | Player Bars | Preserve |
| Player Bars detail command | Player Bars | Preserve |
| Native Settings | Vana | Protect |
| Native interactive windows | Vana | Protect |
| Existing skin | UI Skin | Preserve |
| Existing status presentation | Status Art and existing renderers | Preserve |

These are existing relationships, not new runtime routing rules.

## 10.2 Important ownership distinction

There are four different questions for an interactive feature:

1. Which component creates it?
2. Which component accepts its input?
3. Which component performs the requested operation?
4. Which component restores focus when it closes?

A future launcher can request an existing window without becoming the owner of its internal controls.

That is preferable to implementing duplicate detail windows.

Player Bars is now a concrete example:

- Existing presentation owner: Player Bars.
- Existing detail window: Player Bars.
- Existing pointer route: its HUD grip.
- Existing command route: `xpb details`.
- Existing busy-state provider: Player Bars.
- Historical editor-busy dependency: `pad-bars-expanded`.

The last dependency must be addressed before relying on the existing behavior as a clean integration route.

## 10.3 Synthetic-key risk

The existing `padbars` command is not a neutral standalone editor-open operation.

It can interact with native Settings through synthetic Escape requests.

That means the following proposed future shortcut is rejected:

`Integrated launcher → blindly execute existing padbars command`

Instead, the eventual authorized editor integration needs an explicitly reviewed open operation that does not interfere with protected native windows.

No such operation is implemented in Phase 0A.

---

# 11. Performance review

## 11.1 Accepted budget

| Quantity | Target |
|---|---:|
| Sustained gameplay | Approximately 60 FPS |
| Frame interval at 60 FPS | 16.667 ms |
| Preferred integration delta | ≤0.30 ms |
| Normal integration ceiling | ≤0.50 ms |
| Combat integration ceiling | ≤0.75 ms |
| Duplicate gameplay actions | 0 |
| Duplicate visible renderers | 0 |
| Unrecoverable controller traps | 0 |

The budgets apply to eventual integration overhead over the existing preferred XIV configuration.

## 11.2 Current candidate evidence

The existing original collector recorded:

| Candidate category | Occurrences |
|---|---:|
| Frame candidates | 15 |
| Recurring timer candidates | 47 |
| Deferred timers | 14 |
| Gamepad filters | 7 |
| Gamepad snapshots | 4 |
| HUD candidates | 271 |
| Pointer candidates | 368 |
| Provider consumers | 93 |
| Provider registrations | 65 |
| Settings candidates | 205 |
| Storage candidates | 345 |

Those counts must not be interpreted as simultaneously executing runtime workloads.

Reasons include:

- Loose versus embedded copies.
- Conditional registration.
- Lazy editor loading.
- Inactive configurations.
- Registration versus actual callback execution.
- Helpers that are defined but not called.

## 11.3 Player Bars findings

The Player Bars frame path is particularly useful for understanding the preferred integration model.

It already performs:

- Active-state evaluation.
- Player and vitals acquisition.
- Layout-dependent geometry calculation.
- Cast-bar avoidance.
- MP-less presentation selection.
- Time-normalized gauge smoothing.
- Quantized fill selection.
- Presentation comparison.
- Conditional reconstruction.

A second implementation of these functions in the future core would create redundant work and risk changing the visual behavior.

The integrated core must consume existing published information wherever adequate.

It must not reproduce the Player Bars renderer.

## 11.4 Static cost of this deliverable

| Added runtime work | Quantity |
|---|---:|
| Frame callbacks | 0 |
| Recurring game timers | 0 |
| Deferred game callbacks | 0 |
| New input handlers | 0 |
| New HUD objects | 0 |
| New action calls | 0 |
| New native visibility changes | 0 |
| Android storage writes | 0 |

All new work runs outside Vana.

No runtime performance measurement is claimed.

---

# 12. Packaging audit — current disposition

## 12.1 Confirmed

The pinned Android installation documentation describes local installation through the Mods interface.

Its documented local archive formats include:

- ZIP
- 7z
- RAR

The documentation identifies the Android Downloads directory as a source for local archives.

The existing project continues to use ZIP as its intended distribution format.

## 12.2 Not yet confirmed

The following require inspection of the actual pinned installer implementation:

| Question | Status |
|---|---|
| Manifest discovery at archive root | VERIFY |
| Single enclosing package folder acceptance | VERIFY |
| Multiple package roots | VERIFY |
| Derived package directory name | VERIFY |
| Existing-package update behavior | VERIFY |
| Explicit manifest identity handling during installation | VERIFY |
| Preservation of existing package settings during update | VERIFY |
| Archive size limits | VERIFY |
| File-entry limits | VERIFY |
| Supported compression options | VERIFY |
| Recovery behavior after failed extraction | VERIFY |

It would be premature to generate an accepted production ZIP layout before resolving these questions.

## 12.3 Installer-source discovery

The optional Vana input to `verify_part3.py` locates relevant implementation files and records:

- Pinned source path.
- SHA-256 source identity.
- Matching implementation line numbers.
- Categories indicating archive, manifest and installation behavior.

It does not copy the client source into the report.

The resulting `installer-locations.json` is intended to direct the next semantic review to the exact source files rather than relying on repository tree enumeration.

## 12.4 No package created

No:

- `mod.toml` for a new runtime mod.
- `init.lua` for a new runtime mod.
- Probe implementation.
- Router implementation.
- Launcher implementation.
- Gameplay implementation.
- APK modification.
- Installer ZIP.

This is intentional.

Creating the first runtime archive belongs to Phase 0B, which has not started.

---

# 13. Recommended repository updates

The existing audit documents contain historical material from earlier installments.

Do not overwrite their historical findings with shortened replacements.

The following additive audit-progress entry records this installment.

## port/phase-0/AUDIT-PROGRESS.md — append-only addition

```markdown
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
```

---

# 14. Offline validation and commit procedure

## 14.1 Save the new files

Create the following new files exactly as supplied:

- `port/phase-0/PART-3-SEMANTIC-AUDIT.md`
- `port/phase-0/ASSET-RECONCILIATION-PART3.md`
- `port/phase-0/MIGRATION-SCHEMAS.md`
- `port/phase-0/PART-3-VALIDATION.md`
- `port/phase-0/tools/verify_part3.py`
- `port/phase-0/tests/regression/part3-baseline.json`

Append the supplied historical entry to:

- `port/phase-0/AUDIT-PROGRESS.md`

Save this complete response under:

- `chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md`

Keep response 005 intact until its contents have been incorporated into a properly regenerated archive summary according to the existing project-history policy.

Do not replace the existing summary with a summary of a summary.

## 14.2 Execute the new self-tests

From the directory containing the repositories:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_part3.py --self-test
```

These are new Part 3 tests.

The previous 24-test regression result remains accepted and does not need to be repeated.

## 14.3 Execute the new collection

With the pinned XIV and Vana repositories available locally:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_part3.py \
  --xiv vana-xiv-mods \
  --vana vana-client \
  --out phase-0a-e698ed5-part3-report
```

If the Vana repository is not yet present, the complete checkout instructions are contained in `PART-3-VALIDATION.md`.

No complete working checkout is required.

The program reads the committed Git objects.

## 14.4 Preserve the report

After collection, and after confirming that the output contains only the intended report files:

```bash
cp -R phase-0a-e698ed5-part3-report \
  xihq-vana/port/phase-0/
```

The destination must not already exist.

Do not overwrite an earlier report with the same name.

If an output needs correction and a second run is required, retain the first report separately and use a distinct directory name.

## 14.5 Review

The most important generated files are:

1. `summary.json`
2. `asset-reconciliation.json`
3. `dynamic-player-art.json`
4. `module-resolution.json`
5. `installer-locations.json`
6. `review-queue.json`

The remaining generated reports are also needed for the comprehensive semantic review.

Do not mark the validator PASS merely because files were generated.

Check its exit code and the `errors` array.

## 14.6 Suggested commit message

```text
Phase 0A Part 3A: reconcile asset candidates and document legacy migration schemas
```

---

# 15. Acceptance matrix

The following matrix uses the controlling plan's Phase 0A requirements.

| # | Requirement | Current disposition |
|---:|---|---|
| 1 | Enumerate every manifest | ✅ Existing validation |
| 2 | Enumerate executable Lua modules | 🔄 Physical inventory complete; effective execution pending |
| 3 | Identify generated bundles | ✅ Mechanical identification; protected differences retained |
| 4 | Identify gamepad filters | 🔄 Principal owners known; effective inventory pending |
| 5 | Identify keyboard bindings | 🔄 Additional synthetic-key behavior identified |
| 6 | Identify pointer-only controls | 🔄 Player Bars alternative confirmed; remaining review pending |
| 7 | Identify native visibility ownership | 🔄 Partial |
| 8 | Identify native skin ownership | 🔄 Partial |
| 9 | Identify duplicate commands | ✅ Declared collision identified; runtime order VERIFY |
| 10 | Identify service providers | 🔄 Additional Player Bars dependencies recorded |
| 11 | Identify missing service consumers | 🔄 Historical identities confirmed; exhaustive reconciliation pending |
| 12 | Identify execution permissions | ✅ Existing manifest baseline; active usage review pending |
| 13 | Identify per-frame callbacks | 🔄 Candidate inventory available |
| 14 | Identify recurring timers | 🔄 Candidate inventory available |
| 15 | Identify persistent saved-data formats | 🔄 Pad Bars active and snapshot structures documented |
| 16 | Identify actual client-loaded mod IDs | VERIFY — runtime observation required later |

Additional packaging and asset requirements:

| Requirement | Current disposition |
|---|---|
| Categorize 87 unresolved asset occurrences | ✅ Categorized |
| Confirm all recovered physical asset paths | 🔄 New verifier supplied |
| Confirm all generated Player Bars image paths | 🔄 New verifier supplied |
| Preserve protected B01–B05 baselines | ✅ Unchanged |
| Complete migration specification | 🔄 Partial |
| Verify exact Android installer behavior | 🔄 Pending pinned implementation review |
| Build passive probe | ⏳ Not started |

The distinction between source-audit completion and runtime-only verification is important.

Phase 0A can eventually close with explicitly recorded runtime-only questions, but it must not close while avoidable source-review work remains unfinished.

---

# 16. Remaining Part 3 work

This installment is designated Part 3A so that future responses do not confuse supplied code with executed validation.

The next installment should continue Part 3 rather than restarting the phase.

## 16.1 Part 3B — Effective execution and ownership closure

Use the new generated evidence to:

1. Reconcile the 125 embedded modules with their loaders.
2. Identify deferred modules and their actual activation conditions.
3. Separate effective sources from shadowed loose copies.
4. Review every gamepad filter registration.
5. Review keyboard bindings and synthetic input separately.
6. Map pointer operations to existing alternatives.
7. Reconcile provider contracts and aliases.
8. Map native visibility and skin operations.
9. Separate recurring timers from one-shot initialization.
10. Complete module-level saved-state schemas.

## 16.2 Packaging closure

Use the pinned Vana source locations to establish:

- Exact local archive discovery.
- Exact root layout rules.
- Mod identity derivation during installation.
- Settings preservation and replacement semantics.
- Archive restrictions.
- Upgrade and rollback implications.

This must be based on the pinned implementation rather than an assumed generic ZIP installer.

## 16.3 Asset closure

Review the new per-occurrence evidence.

The desired outcome is not an artificially forced zero.

The desired outcome is an accurate disposition for every occurrence:

- Scanner fragment resolved.
- Guarded optional fallback.
- Dynamic family complete.
- Case mismatch.
- Genuine missing artwork.
- Additional source review required.

Any genuine missing artwork must be evaluated against the effective rendering path before deciding whether it requires a future correction.

---

# Status update

## Steps whose status changed

| Item | Old | New |
|---|---|---|
| Phase 0A | 🔄 In progress | 🔄 In progress |
| Phase 0A Part 3 | ⏳ Next | 🔄 In progress |
| Part 3 asset occurrence classification | ⏳ Pending | ✅ Categorized |
| Part 3 migration schema | ⏳ Pending | 🔄 Partial |
| Part 3 offline semantic verifier | ⏳ Not supplied | 🔄 Supplied; execution pending |
| Phase 0B | ⏳ Not started | ⏳ Not started |
| Phases 1–7 | 🔒 Not authorized | 🔒 Not authorized |

Parts 1, 2 and 2A remain complete.

No previous validation result is invalidated.

## START-HERE.md — exact replacement text

Replace the existing last-updated line with:

```markdown
Last updated: 2026-12-19. Statuses: ✅ finished, 🔄 in progress, ⏳ not started, 🔒 not authorized yet.
```

Within the Phase 0A step, retain the completed historical Part 1, Part 2 and Part 2A lines.

Replace the latest-response and remaining-work lines with:

```markdown
   - Part 3A started 2026-12-19: new findings A16–A27; all 87 unresolved asset occurrences categorized as 52 Pad Bars icon-map fragment candidates, 34 conditional status-background references and one Player Bars dynamic fill template.
   - Part 3A supplied the new semantic audit, asset reconciliation document, partial migration schemas, offline verifier and regression baseline. New Part 3 validation execution is pending.
   - Latest response: `chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md`. Preserve response 005 intact until the existing archive-summary procedure has been completed.
   - Remaining (Part 3B next): execute and review Part 3 offline evidence, finish effective-module resolution, asset reconciliation, saved-data schemas, provider contracts, keyboard/pointer/controller ownership, native visibility and skin ownership, recurring-work review and exact pinned Android installer verification.
   - Do not start Phase 0B until Phase 0A is complete.
```

Replace the Phase 0A summary paragraph following the phase list with:

```markdown
Phase 0A is in progress. Parts 1, 2 and 2A are done and their offline validation has been executed PASS. Part 3A has categorized all 87 previously unresolved asset occurrences, documented new source findings A16–A27 and supplied a semantic evidence collector. Part 3 validation execution and remaining semantic review are pending. B01–B05 remain protected compatibility baselines; do not auto-regenerate bundles. No probe package, runtime gameplay implementation or Android validation exists yet.
```

Replace the next-task paragraph under Current status and next task with:

```markdown
Next task: **Phase 0A Part 3B** — review the new Part 3 offline collection, close effective-source and asset reconciliation, finish saved-data and migration schemas, reconcile provider and input ownership, complete native and recurring-work review, and inspect the exact pinned Android installer implementation. Preserve the existing installation and B01–B05. Do not begin Phase 0B until Phase 0A is complete.
```

Replace the response-number line with:

```markdown
The next AI response file is number **007**.
```

Add these new audit documents to the existing reading list:

```markdown
Part 3 material: `port/phase-0/PART-3-SEMANTIC-AUDIT.md`, `ASSET-RECONCILIATION-PART3.md`, `MIGRATION-SCHEMAS.md`, `PART-3-VALIDATION.md`, `tools/verify_part3.py`, `tests/regression/part3-baseline.json`, and the generated `phase-0a-e698ed5-part3-report/` when available.
```

## PROJECT-STATE.md — exact replacement text

Replace the last-updated line with:

```markdown
Last updated: 2026-12-19
```

Replace the first current-status line with:

```markdown
- 🔄 Phase 0A source audit in progress — Parts 1, 2 and 2A done 2026-12-18; Part 3A started 2026-12-19; Part 3B next.
```

Replace the existing exhaustive-review and latest-response lines with:

```markdown
- Part 3A recorded findings A16–A27 and categorized the 87 unresolved asset occurrences: 52 Pad Bars icon-map fragment candidates, 34 conditional status-background references and one Player Bars dynamic image template.
- Pad Bars active storage and saved snapshot schemas documented. Historical trigger keys lt/rt and generated-slot provenance must be preserved. Player Bars also requests pad-bars-expanded/editing.
- Part 3 semantic evidence program supplied: `port/phase-0/tools/verify_part3.py`; execution and result review pending.
- Remaining effective-source, asset, settings, saved-data, dependency, controller, keyboard, pointer, native ownership, performance and exact Android installer review is incomplete.
- Latest response: `chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md`. Keep response 005 intact until the archive summary has been regenerated according to the existing history policy.
```

Replace the Next task section with:

```markdown
## Next task

**Phase 0A Part 3B** — review the Part 3 offline evidence and close the remaining semantic audit: effective-module resolution, asset reconciliation, manifest settings and saved-data schemas, keyboard/controller/pointer operation ownership, command and provider contracts, native visibility and skin ownership, frame/timer workloads and pinned Android installer behavior.

Part 3A material:

- `port/phase-0/PART-3-SEMANTIC-AUDIT.md`
- `port/phase-0/ASSET-RECONCILIATION-PART3.md`
- `port/phase-0/MIGRATION-SCHEMAS.md`
- `port/phase-0/PART-3-VALIDATION.md`
- `port/phase-0/tools/verify_part3.py`
- `port/phase-0/tests/regression/part3-baseline.json`

Expected generated report:

`port/phase-0/phase-0a-e698ed5-part3-report/`

Next AI response number: **007**.

Preserve effective embedded B01–B05 behavior. Do not regenerate bundles automatically. Do not begin Phase 0B until Phase 0A is complete.
```

Update the next-response reference in the repository-layout description from 006 to 007.

Do not change the protected-setup section.

---

# Files produced

## New repository files

| # | Exact repository path |
|---|---|
| 1 | `chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md` |
| 2 | `port/phase-0/PART-3-SEMANTIC-AUDIT.md` |
| 3 | `port/phase-0/ASSET-RECONCILIATION-PART3.md` |
| 4 | `port/phase-0/MIGRATION-SCHEMAS.md` |
| 5 | `port/phase-0/PART-3-VALIDATION.md` |
| 6 | `port/phase-0/tools/verify_part3.py` |
| 7 | `port/phase-0/tests/regression/part3-baseline.json` |

## Existing documents with supplied updates

| # | Exact repository path | Update |
|---|---|---|
| 1 | `START-HERE.md` | Status and next-task replacement text |
| 2 | `PROJECT-STATE.md` | Status and next-task replacement text |
| 3 | `port/phase-0/AUDIT-PROGRESS.md` | Append-only historical entry |

## Expected generated files after offline execution

These files are not claimed to have been generated yet.

- `port/phase-0/phase-0a-e698ed5-part3-report/summary.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/module-resolution.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/source-candidates.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/asset-reconciliation.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/dynamic-player-art.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/manifest-settings-review.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/command-registry.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/provider-registry.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/recurring-work.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/input-review.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/native-review.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/storage-review.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/installer-locations.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/review-queue.json`

## Intentionally not produced

- Runtime mod.
- Runtime manifest.
- Android application package.
- Probe ZIP.
- Controller router.
- Gameplay action implementation.
- Modified XIV source.
- Regenerated M18 bundles.
- Replacement artwork.
- Migrated player configuration.

---

# What I need from you

Only the new Part 3 offline validation and resulting evidence.

After saving the supplied repository files, run:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_part3.py --self-test
```

If that passes, run:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_part3.py \
  --xiv vana-xiv-mods \
  --vana vana-client \
  --out phase-0a-e698ed5-part3-report
```

Preserve the resulting report directory in:

```text
port/phase-0/phase-0a-e698ed5-part3-report/
```

If either command fails, retain its exact output and any generated reports. Do not modify the previous reports or automatically adjust the expected baseline to make the new verifier pass.

No previous validation needs to be repeated.

No device tests are needed.

No screenshots, account settings, controller details, permission confirmations, mod removals, shortcut changes or APK changes are requested.

Leave the working Android setup exactly as it is.

---

# Next step

**Phase 0A Part 3B — Effective execution and semantic audit closure.**

Trigger: the new Part 3 validation evidence becomes available, or an exact validation failure is supplied for correction.

The next response is **007**.

Phase 0A remains open.

Phase 0B must not start yet.
````](streamdown:incomplete-link)

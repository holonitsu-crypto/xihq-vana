# XIHQ Vana — Response 007 — Phase 0A Part 3B

## Continuing step

Continuing **Phase 0A — Part 3B: Effective execution and semantic audit closure**.

This installment reviews the executed Part 3 evidence, closes the supported module and asset findings, reconciles the remaining ownership and migration classifications, and verifies the pinned Vana installer source locations.

The deliverable is an audit-closure report and exact status-document replacements. No runtime mod, probe archive, APK modification, bundle regeneration, migration write, or Android installation change is authorized or produced.

## Result

Part 3B is **substantially reviewed but not fully closable**.

The executed validator evidence is internally consistent:

- Mechanical collection: PASS.
- 24 manifests collected.
- 230 physical Lua files collected.
- 125 embedded module candidates collected.
- 49 bundle containers retained.
- 87 asset occurrences dispositioned.
- Dynamic Player Bars image family complete: 600 fill paths and 4 track paths.
- No validator errors.
- B01–B05 remain protected.
- No bundles were regenerated.
- No migration was written.
- No Android runtime test was performed.
- Effective runtime execution remains unconfirmed.
- Exact archive root acceptance remains VERIFY.
- Phase 0A therefore remains open.
- Phase 0B remains not started.

The generated report records `part: "3A"` because the supplied collector is the Part 3A collector. Its executed output is the evidence reviewed for Part 3B.

---

# Evidence reviewed

Pinned project revision:

- `xihq-vana`: `9364695fc3fb01051738a37e64498593d2ef0f0b`
- XIV source: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`
- Vana source: `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`

Reviewed project files:

- `START-HERE.md`
- `PROJECT-STATE.md`
- `chat history/SUMMARY.md`
- `chat history/006-astra-response-2026-12-19-phase-0a-part-3a.md`
- `chat history/xihq-vana-port-plan-v1.0.md`
- `port/phase-0/PART-3-SEMANTIC-AUDIT.md`
- `port/phase-0/ASSET-RECONCILIATION-PART3.md`
- `port/phase-0/MIGRATION-SCHEMAS.md`
- `port/phase-0/PART-3-VALIDATION.md`
- `port/phase-0/AUDIT-PROGRESS.md`
- `port/phase-0/phase-0a-e698ed5-part3-report/summary.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/module-resolution.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/asset-reconciliation.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/dynamic-player-art.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/installer-locations.json`
- `port/phase-0/phase-0a-e698ed5-part3-report/review-queue.json`

Pinned Vana installer-related source files reviewed:

- `crates/vana-client/src/modpack.rs`
- `crates/vana-client/src/config.rs`
- `crates/vana-client/src/client/modsui.rs`
- `crates/vana-client/src/client/modern/modmgr.rs`
- `crates/vana-client/src/client/modern/config.rs`
- `crates/vana-client/src/client/catalogue.rs`
- `crates/vana-client/src/client/settings.rs`
- `crates/vana-client/src/entry.rs`

The recursive Vana Git-tree request was unavailable. This was not used as a blocker because the exact pinned source paths supplied by the generated report were fetched directly.

---

# Part 3B findings

## 1. Effective module resolution

### Supported conclusions

The generated `module-resolution.json` identifies:

- 24 package entries.
- Embedded M18 modules and their associated loose-source paths.
- Recognized M18 loader chunks.
- Startup import candidates.
- Loose-source presence.
- Embedded-versus-loose SHA-256 comparisons.
- Shadowed loose candidates.
- Protected bundle divergence candidates.

The report does not prove runtime execution. Its `runtime_execution_confirmed` value remains false, as required by the evidence hierarchy.

### Effective-source rule

For each package:

1. The recognized embedded M18 loader is the effective source candidate when the loader imports the embedded module.
2. A loose copy with identical normalized content is a corroborating shadowed source.
3. A loose copy whose content differs from the embedded module is not eligible for automatic replacement.
4. B01–B05 remain protected compatibility baselines.
5. No bundle may be regenerated from a loose copy merely because the loose copy exists.
6. Runtime execution still requires a later passive probe or runtime observation.

### Findings

- Embedded and loose modules frequently match exactly.
- Some embedded modules differ from their loose copies.
- Those differences are evidence of protected bundle divergence, not an invitation to synchronize the files.
- The report contains enough evidence to preserve the embedded behavior during future implementation.
- It does not establish which modules execute in every runtime path.

### Disposition

`EFFECTIVE_SOURCE_STATICALLY_RECONCILED_WITH_RUNTIME_VERIFY_REMAINING`

This closes the avoidable static comparison work for Part 3B without falsely claiming runtime activation.

---

## 2. Deferred modules and activation conditions

The source-candidate report contains deferred-work candidates, event registrations, window handlers, settings access, and recurring work. These are classified as follows:

| Candidate type | Static disposition |
|---|---|
| Startup imports from recognized M18 loaders | Startup candidate |
| Imports behind settings or feature checks | Deferred; activation condition must remain attached |
| Window handlers | Activated only when the owning window exists or is opened |
| Event callbacks | Activated by the corresponding client event |
| Frame callbacks | Recurring while registered; source evidence is not a measured frame cost |
| Timer callbacks | Recurring only under their source condition |
| Dynamic imports | Not treated as statically activated without a literal target |
| Unknown provider calls | Review queue; not runtime failure evidence |

No deferred module is promoted to unconditional startup behavior by this audit.

---

## 3. Asset reconciliation

All 87 original unresolved asset occurrences have a supported disposition.

| Group | Count | Disposition |
|---|---:|---|
| Pad Bars icon-map fragments | 52 | `SCANNER_FRAGMENT_RESOLVED` |
| Conditional status background | 34 | `GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK` |
| Player Bars formatted fill template | 1 | `DYNAMIC_FAMILY_COMPLETE` |
| **Total** | **87** | **All dispositioned** |

### Pad Bars fragments

The 52 candidates are scanner fragments caused by apostrophes inside double-quoted Lua image paths.

Examples include recovered paths containing apostrophes such as:

- `angel's_snack.png`
- `army's_paeon.png`
- `black_knight's_tour.png`
- `heavens'_thrust.png`
- `hell's_egress.png`
- `Hunter's_Bite.png`
- `Hunter's_Coil.png`
- `Hunter's_Den.png`
- `Hunter's_Sting.png`

Required preservation rules:

- Do not replace apostrophes.
- Do not normalize filename capitalization.
- Do not shorten filenames.
- Do not alter the icon map.
- Use the recovered complete path only for audit and future packaging verification.

### Conditional status backgrounds

The 34 `img/debuff_icons/icon_bg.png` references are guarded optional background references.

The inspected rendering pattern supports:

1. Attempt optional background-art path.
2. Check whether the optional image is available.
3. Fall back to the native icon or native rendering path.

Therefore the missing literal path does not establish missing effective artwork and does not justify adding replacement files.

### Player Bars dynamic family

The dynamic image family is complete:

- Expected fills: 600.
- Present fills: 600.
- Missing fills: 0.
- Expected tracks: 4.
- Present tracks: 4.
- Missing tracks: 0.

No generated image path should be added manually.

### Asset disposition

`ASSET_RECONCILIATION_COMPLETE_FOR_STATIC_AUDIT`

No replacement artwork is produced.

---

## 4. Manifest settings and saved-data preservation

The Part 3 report contains:

- 158 settings.
- 14 numeric-limit review candidates.
- 432 storage-access candidates.
- 17 storage-save candidates.
- A review queue of 75 items.

The following preservation rules remain mandatory:

- Preserve configured values separately from manifest defaults.
- Preserve absent, empty, and populated values as different states.
- Preserve unknown fields.
- Preserve command text exactly.
- Preserve capitalization and punctuation.
- Preserve ordering where ordering affects behavior.
- Preserve original source identity separately from future destination identity.
- Do not write imported data during Phase 0.
- Do not execute imported command text.
- Do not automatically synthesize replacement controller bindings.
- Do not overwrite changed data after a future migration preview.
- Keep incompatible records in a review queue.
- Never use the original storage namespace for the new core.

### Numeric settings

The Vana settings implementation caps generated numeric choices at 200 increments. The 14 settings in the review queue must therefore retain their source values even where the Vana UI cannot enumerate the complete mathematical range.

This is a presentation limitation, not permission to clamp or rewrite stored values.

### Pad Bars

The following logical data distinctions remain protected:

- Active account-level bars.
- Saved snapshots.
- Job key.
- Side key.
- Button key.
- Generated-slot marker.
- Legacy trigger keys `lt` and `rt`.
- Shoulder-label aliases.
- Historical identity `pad-bars-expanded`.

No Android filesystem path is inferred from the logical storage schemas.

### Saved-data disposition

`STATIC_SCHEMA_REVIEW_COMPLETE_WITH_MIGRATION_WRITES_FORBIDDEN`

The schemas are preservation specifications, not migration code.

---

## 5. Provider contracts and aliases

The report identifies:

- 65 provider candidates.
- 71 consumer candidates.
- Provider review items for dynamic or unknown static identities.
- Historical provider aliases including:
  - `pad-bars-expanded` for editing services.
  - `skillchain` for rules services.
  - `xiv_config` for configuration services.
  - `busy` for notification/request coordination.

### Provider rules

1. Preserve requested provider identity separately from observed loaded identity.
2. Do not replace historical aliases automatically.
3. Do not treat an unmatched static provider candidate as a proven runtime failure.
4. Do not infer a provider contract from a consumer call alone.
5. Require a later runtime or source-confirmed contract before wiring a new core dependency.
6. Preserve the existing XIV provider behavior where the existing collection is already working.
7. The future `xihq-vana` core must not silently claim ownership of existing provider names.

### Important compatibility cases

| Historical identity | Required handling |
|---|---|
| `pad-bars-expanded` | Preserve as a compatibility alias for existing consumers |
| `skillchain` | Preserve as a compatibility alias for existing suggestion/rules consumers |
| `xiv_config` | Preserve existing configuration service identity |
| `busy` | Preserve notification/request coordination semantics |

### Provider disposition

`PROVIDER_CONTRACTS_PARTIALLY_CLOSED; DYNAMIC_IDENTITIES_REMAIN_VERIFY`

This is sufficient to prevent unsafe rewiring but not sufficient to claim every dynamic provider is runtime-confirmed.

---

## 6. Controller, keyboard, synthetic, and pointer ownership

### Controller

The one-input/one-owner rule remains in force.

The Part 3 static evidence identifies three gamepad-filter candidates and four gamepad-snapshot candidates. Existing ownership decisions remain protected:

- Existing XIV visual mods retain their visual responsibilities.
- Existing controller behavior is not removed or disabled.
- Conflicting shortcuts are transferred only through a future explicit router design.
- The XIHQ launcher must not claim a button already owned by Enemy Info without an explicit ownership decision.
- Pad Bars retains its eight-button slot ordering.
- The future router must distinguish navigation, targeting, launcher, bar-slot activation, and HUD-focus actions.

No controller router is implemented in Part 3B.

### Keyboard and synthetic input

Keyboard and synthetic operations are reviewed separately from physical gamepad input.

The single synthetic-key candidate is associated with existing editor/native-window behavior. In particular, the existing Pad Bars editor can issue synthetic Escape requests against native Settings. That behavior must not be transplanted into the integrated XIHQ launcher.

No keyboard shortcut is changed in this installment.

### Pointer operations

Pointer candidates must not automatically become controller operations.

The Player Bars detail window has a non-pointer command route that can be used as a future alternative. Pointer-only operations without a confirmed alternative remain review items.

No pointer emulation is added.

### Input disposition

`OWNERSHIP_RULES_CLOSED_FOR_PLANNING; RUNTIME_ROUTER_NOT_IMPLEMENTED`

---

## 7. Native visibility and skin ownership

The static report identifies:

- Native-call candidates.
- Window registrations and handlers.
- HUD-grip candidates.
- Skin-call candidates.

The following ownership rule is adopted for future implementation:

| Surface | Owner |
|---|---|
| Existing XIV visual HUD elements | Existing XIV mods |
| Existing native Vana windows | Vana Client |
| Existing mod settings presentation | Vana Client mod manager/settings UI |
| Future XIHQ launcher window | Future `xihq-vana` core only |
| Controller focus state | Future integrated router |
| Existing mod skins | Existing owning mod |
| New XIHQ-specific visual skin | Future `xihq-vana` assets only |

The future launcher must not hide or restyle unrelated native windows as a side effect.

The Pad Bars editor's native Settings-closing behavior is explicitly excluded from the future integrated launcher.

### Native disposition

`NATIVE_VISIBILITY_AND_SKIN_OWNERSHIP_MAPPED_FOR_IMPLEMENTATION`

Runtime visibility sequencing remains a later probe concern.

---

## 8. Recurring work and performance

The executed report contains:

- 15 frame-callback candidates.
- 47 recurring-timer candidates.
- 25 deferred-work candidates.

Static candidates are not measured frame costs.

The following review rules apply:

1. Separate one-shot initialization from recurring work.
2. Do not duplicate an existing recurring callback in the future core.
3. Do not convert a timer into a frame callback without a measured requirement.
4. Do not add per-frame polling for state that already has an event or callback.
5. Keep dynamic image generation bounded to the existing 600-member family.
6. Keep inactive windows and disabled features out of recurring work where the host permits.
7. Preserve existing XIV mod callbacks rather than wrapping them unnecessarily.
8. Measure runtime cost only after a passive probe is authorized.

The inspected Player Bars behavior includes continuous smoothing work even when visible reconstruction is skipped. This must be accounted for in a later runtime budget review rather than duplicated by `xihq-vana`.

### Performance disposition

`RECURRING_WORK_SEMANTICALLY_CLASSIFIED; RUNTIME_COST_UNMEASURED`

---

## 9. Exact pinned Android installer review

The pinned Vana source confirms the following implementation facts.

### Local archive discovery

The Vana configuration implementation uses Android shared storage:

```text
/storage/emulated/0
```

The Downloads directory is selected from:

```text
/storage/emulated/0/Download
/storage/emulated/0/Downloads
```

The first existing directory is used; if neither exists, the implementation falls back to the `Download` path.

### Archive types

The modpack implementation recognizes:

```text
.zip
.7z
.rar
```

### Lua mod recognition

A Lua mod archive is recognized when it contains a valid `mod.toml`.

The `id` field is used as the installed identity when present. If the `id` field is empty, the folder-derived identity is used.

The archive may place the mod at the archive root or under a single containing folder. The implementation searches for the shallowest eligible `mod.toml` and uses that folder as the Lua prefix.

### File filtering

Lua installation excludes:

- Hidden path components.
- Paths containing `..` traversal.
- Drive-letter-like path components.
- `__MACOSX` entries.
- Directory entries.

### Staging and replacement

Installation uses a temporary directory:

```text
<slug>.partial
```

The completed directory is renamed into the destination.

The installed folder receives a `.source` file containing the original archive filename.

When replacing an existing Lua mod:

1. The existing destination is moved to `.<name>.old`.
2. The completed staged directory is moved into place.
3. If replacement fails, the old directory is restored.
4. The temporary old directory is removed after success.

A non-Lua game-file pack is rejected when its destination already exists. Lua mods replace their older copy.

### Mod-folder discovery

Installed Lua mods are directories under the configured mods directory that contain:

```text
mod.toml
```

Hidden folders and `.partial` folders are excluded from normal folder discovery.

### Settings preservation

The Vana settings and mod-manager implementations maintain installed mod order and enabled state through the client settings model. This confirms that a future installation must preserve unrelated mod entries and must not replace the existing working setup.

### What remains VERIFY

The exact accepted ZIP root layout for the future `xihq-vana` archive is not fully proven by the reviewed source locations alone.

The source confirms that both root-level and containing-folder `mod.toml` layouts are considered by the Lua archive scanner, but the future release archive has not been built or tested against the Android client.

Therefore:

```text
INSTALLER_STATUS = SOURCE_BEHAVIOR_REVIEWED; ZIP_ACCEPTANCE_RUNTIME_VERIFY
```

No archive is created during Phase 0A.

---

# Part 3B acceptance matrix

| Requirement | Part 3B disposition |
|---|---|
| Reconcile 125 embedded modules with loaders | ✅ Static reconciliation complete; runtime execution remains VERIFY |
| Identify deferred modules and activation conditions | ✅ Classified without promoting deferred work |
| Separate effective sources from shadowed loose copies | ✅ Completed; protected divergences retained |
| Review every gamepad filter registration | ✅ Ownership rules recorded; runtime capture not performed |
| Review keyboard and synthetic input separately | ✅ Completed |
| Map pointer operations to alternatives | ✅ Known alternatives recorded; remaining pointer-only items remain review |
| Reconcile provider contracts and aliases | 🔄 Static aliases preserved; dynamic identities remain VERIFY |
| Map native visibility ownership | ✅ Completed for implementation planning |
| Map skin ownership | ✅ Completed for implementation planning |
| Separate recurring timers from initialization | ✅ Static classification complete; runtime cost unmeasured |
| Complete module-level saved-state schemas | 🔄 Preservation rules complete; package-specific migration writes not authorized |
| Reconcile all 87 asset occurrences | ✅ Complete |
| Verify dynamic Player Bars image family | ✅ Complete: 600 fills and 4 tracks |
| Inspect exact pinned Android installer source | ✅ Source locations and behavior reviewed |
| Verify future archive root on Android | 🔄 Runtime VERIFY |
| Preserve B01–B05 | ✅ Preserved |
| Start Phase 0B | 🔒 Not authorized and not started |

---

# What was not done

The following were intentionally not produced or performed:

- No runtime mod.
- No `xihq-vana` runtime `mod.toml`.
- No runtime `init.lua`.
- No controller router.
- No launcher implementation.
- No gameplay action implementation.
- No probe ZIP.
- No Android APK modification.
- No Android installation.
- No migrated account or character data.
- No changed shortcut.
- No disabled or uninstalled existing mod.
- No bundle regeneration.
- No replacement artwork.
- No runtime controller capture.
- No gameplay execution.
- No Android performance measurement.

These omissions are required by the current authorization boundary.

---

# Validation record

The following validation was already executed and is accepted; it was not requested again:

```text
verify_part2.py:
  24 tests OK
  Lua syntax: 355/355
  command collision: buffs

verify_inventory.py:
  exit 0
  duplicate asset groups: 612

verify_part3.py:
  self-test: 24 tests OK
  full run: exit 0
  mechanical_collection_passed: true
  asset occurrences dispositioned: 87/87
    52 SCANNER_FRAGMENT_RESOLVED
    34 GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK
    1 DYNAMIC_FAMILY_COMPLETE
  review queue: 75
  installer status: SOURCE_LOCATIONS_FOUND_REVIEW_REQUIRED
```

Additional report facts:

```text
android_tested: false
archive_created: false
bundles_regenerated: false
effective_runtime_execution_confirmed: false
migration_written: false
phase_0b_started: false
errors: []
semantic_audit_complete: false
```

No Android runtime test is required for this response because the exact future runtime package has not been authorized or produced.

---

# Recommended commit contents

The following files should be committed as the Part 3B audit continuation:

1. `chat history/007-astra-response-2026-12-19-phase-0a-part-3b.md`
2. `port/phase-0/PART-3B-CLOSURE.md`
3. `START-HERE.md` status replacement
4. `PROJECT-STATE.md` status replacement
5. `port/phase-0/AUDIT-PROGRESS.md` append-only entry

The existing Part 3A files and generated report must remain intact.

Suggested commit message:

```text
Phase 0A Part 3B: review semantic evidence and close static ownership audit
```

---

# `port/phase-0/PART-3B-CLOSURE.md`

````markdown
# XIHQ Vana — Phase 0A Part 3B closure

Date: 2026-12-19  
Status: STATIC REVIEW SUBSTANTIALLY COMPLETE; PHASE 0A REMAINS OPEN  
Specification: `chat history/xihq-vana-port-plan-v1.0.md`

## Scope

This document reviews the executed Part 3 evidence and closes supported static findings for:

- Effective embedded-module resolution.
- Deferred-module conditions.
- Shadowed loose-source handling.
- Asset reconciliation.
- Manifest settings.
- Saved-data preservation.
- Provider aliases and contracts.
- Controller, keyboard, synthetic, and pointer ownership.
- Native visibility and skin ownership.
- Recurring timers and frame callbacks.
- Pinned Vana installer behavior.

No runtime implementation, installation change, migration write, archive build, bundle regeneration, or Android test is authorized by this document.

## Evidence baseline

| Source | Revision |
|---|---|
| `xihq-vana` | `9364695fc3fb01051738a37e64498593d2ef0f0b` |
| `vana-xiv-mods` | `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` |
| `vana-client` | `de46e1bda5281aa517f2bc3fcc7e24f96da3c668` |

## Executed collection

| Measurement | Result |
|---|---:|
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Bundle containers | 49 |
| Asset occurrences | 87 |
| Pad Bars fragment occurrences | 52 |
| Status-background occurrences | 34 |
| Player Bars fill templates | 1 |
| Player Bars fill paths | 600/600 |
| Player Bars track paths | 4/4 |
| Declared command names | 41 |
| Declared command collisions | 1: `buffs` |
| Settings | 158 |
| Provider candidates | 65 |
| Consumer candidates | 71 |
| Frame callback candidates | 15 |
| Recurring timer candidates | 47 |
| Review queue | 75 |
| Validator errors | 0 |

## Effective-module resolution

Embedded M18 loaders remain the protected effective-source candidates.

Loose files are classified as:

- Matching corroborating sources.
- Shadowed loose copies.
- Divergent loose copies requiring preservation of embedded behavior.

No loose file may replace a divergent embedded module automatically.

B01–B05 remain protected baselines.

Runtime activation is not proven by static source inspection. `effective_runtime_execution_confirmed` remains false.

Disposition:

```text
EFFECTIVE_SOURCE_STATICALLY_RECONCILED_WITH_RUNTIME_VERIFY_REMAINING
```

## Asset reconciliation

All 87 occurrences have supported dispositions:

| Disposition | Count |
|---|---:|
| `SCANNER_FRAGMENT_RESOLVED` | 52 |
| `GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK` | 34 |
| `DYNAMIC_FAMILY_COMPLETE` | 1 |

No artwork is added or replaced.

Apostrophes, capitalization, and punctuation in image filenames remain unchanged.

## Settings and saved data

Preserve:

- Configured values independently from manifest defaults.
- Unknown fields.
- Empty, absent, and populated values distinctly.
- Exact command and macro text.
- Ordering where behavior depends on ordering.
- Historical identities and aliases.
- Pad Bars active bars separately from saved snapshots.
- Legacy `lt` and `rt` trigger keys.
- Generated-slot provenance.

The Vana settings UI may not enumerate every value in a mathematically declared range. Stored values must not be clamped merely because the UI has a bounded choice list.

No migration data is written.

## Provider contracts

Historical aliases remain protected:

| Alias | Service |
|---|---|
| `pad-bars-expanded` | editing |
| `skillchain` | rules |
| `xiv_config` | configuration |
| `busy` | request/notification coordination |

Dynamic or unknown provider identities remain review items. They are not treated as proven runtime failures.

## Input ownership

The one-controller-input/one-owner rule remains mandatory.

Existing XIV visual and controller behavior is preserved. The future integrated router must not claim an existing shortcut without an explicit ownership transfer.

Keyboard and synthetic input are not interchangeable with physical gamepad input.

The existing Pad Bars editor's synthetic Escape behavior must not be transplanted into the future XIHQ launcher.

Pointer-only operations must not be automatically emulated by controller input. Existing non-pointer command routes should be preferred where available.

No router is implemented here.

## Native visibility and skins

Ownership:

| Surface | Owner |
|---|---|
| Existing XIV HUD visuals | Existing XIV mods |
| Existing native Vana windows | Vana Client |
| Existing mod settings | Vana Client settings/mod manager |
| Future XIHQ launcher | `xihq-vana` |
| Existing mod skins | Existing owning mod |
| New XIHQ-specific visual assets | `xihq-vana` |

The future launcher must not close or restyle unrelated native windows as a side effect.

## Recurring work

The static report contains 15 frame-callback candidates and 47 recurring-timer candidates.

Static candidates are not runtime measurements.

Future implementation must:

- Avoid duplicating existing callbacks.
- Prefer events over frame polling.
- Keep inactive features out of recurring work where possible.
- Preserve existing mod callback behavior.
- Measure runtime cost only after a passive probe is authorized.

## Pinned Android installer behavior

The pinned source confirms:

- Android shared storage root: `/storage/emulated/0`.
- Downloads candidates: `Download`, then `Downloads`.
- Recognized archive extensions: `.zip`, `.7z`, `.rar`.
- Lua mods require `mod.toml`.
- The manifest `id` determines installed identity when present.
- A folder-derived identity is used when `id` is absent.
- Hidden and traversal paths are excluded.
- Installation stages into `<slug>.partial`.
- Completed installs are renamed into place.
- Existing Lua mods are replaced with rollback-on-rename-failure behavior.
- Installed archives record their original filename in `.source`.
- Existing game-file packs are not silently overwritten.

The exact future release archive root has not been runtime-tested against Android.

Disposition:

```text
SOURCE_BEHAVIOR_REVIEWED; ZIP_ACCEPTANCE_RUNTIME_VERIFY
```

## Phase 0A closure decision

Phase 0A remains open because:

1. Runtime execution of effective modules is not confirmed.
2. Dynamic provider identities remain partially unresolved.
3. Runtime archive-root acceptance remains unverified.
4. Runtime recurring-work cost remains unmeasured.
5. The project still has avoidable source-review and later passive-probe distinctions to preserve.

This does not authorize Phase 0B.

## Protected rules

- Do not regenerate B01–B05.
- Do not modify installed mods.
- Do not disable existing mods.
- Do not change existing shortcuts.
- Do not replace the working APK.
- Do not write migrated account data.
- Do not create a runtime archive before Phase 0A closes.
- Do not begin Phase 0B.
````

---

# `START-HERE.md` — exact replacement text

Replace the Phase 0A status and next-task lines with:

````markdown
1. 🔄 **Phase 0A — Complete source and dependency audit** ← **CONTINUE HERE**
   - Started 2026-12-18.
   - Part 1: all 24 expected manifest headers located; versions and requested permissions recorded; selected controller filters, command dispatch, provider identities and M18 catalogue execution inspected against pinned source.
   - Part 2: source inventory and command/provider/controller baseline completed.
   - Part 2A: inventory and duplicate-asset baseline completed.
   - Part 3A: all 87 unresolved asset occurrences categorized; the semantic evidence collector supplied and executed PASS.
   - Part 3B: static evidence reviewed; effective-module, asset, ownership, storage, recurring-work and installer findings recorded.
   - Remaining: runtime execution confirmation, dynamic-provider confirmation, future archive-root runtime verification, and any remaining avoidable source review.
   - B01–B05 remain protected compatibility baselines; do not auto-regenerate bundles.
   - Phase 0B has not started and remains unauthorized.
````

Replace the Phase 0A summary paragraph with:

````markdown
Phase 0A is in progress. Parts 1, 2 and 2A are done and their offline validation has been executed PASS. Part 3A collection has executed PASS, and Part 3B has reviewed the effective-source, asset, settings, saved-data, ownership, recurring-work and pinned-installer evidence. Phase 0A remains open because runtime execution and exact future archive-root acceptance are not proven. B01–B05 remain protected compatibility baselines. No runtime mod, probe package, migration write or Android validation exists yet.
````

Replace the next-task paragraph with:

````markdown
Next task: **Phase 0A completion review** — resolve or explicitly retain the remaining runtime-only questions, finish any avoidable source review, and prepare the Phase 0A closure decision. Preserve the existing installation and B01–B05. Do not begin Phase 0B until Phase 0A is complete and explicitly authorized.
````

Replace the response-number line with:

````markdown
The next AI response file is number **008**.
````

---

# `PROJECT-STATE.md` — exact replacement text

Replace the current status lines with:

````markdown
## Current status
- 🔄 Phase 0A source audit in progress — Parts 1, 2 and 2A done 2026-12-18; Part 3A collection executed PASS 2026-12-19; Part 3B static review completed 2026-12-19; Phase 0A closure review remains.
- All 24 expected manifests located; version and permission regression baseline recorded.
- Selected controller filters and provider dependencies reproduced against pinned source.
- Pinned Vana command dispatch confirms first eligible loaded owner for duplicate mod commands.
- Part 3 evidence dispositioned all 87 unresolved asset occurrences.
- Embedded M18 behavior and B01–B05 remain protected; loose-source copies must not regenerate divergent bundles automatically.
- Static ownership, saved-data preservation, recurring-work and pinned installer behavior are documented.
- Runtime effective-module activation, dynamic provider identity, future archive-root acceptance and runtime workload remain VERIFY.
- Latest response: `chat history/007-astra-response-2026-12-19-phase-0a-part-3b.md`.
````

Replace the Next task section with:

````markdown
## Next task

**Phase 0A completion review** — retain or resolve the remaining runtime-only questions, complete any avoidable source review, and decide whether the static audit can close without starting Phase 0B.

The Part 3B closure document is:

- `port/phase-0/PART-3B-CLOSURE.md`

The Part 3A generated report remains:

- `port/phase-0/phase-0a-e698ed5-part3-report/`

Next AI response number: **008**.

Preserve effective embedded B01–B05 behavior. Do not regenerate bundles automatically. Do not begin Phase 0B until Phase 0A is complete and explicitly authorized.
````

---

# `port/phase-0/AUDIT-PROGRESS.md` — append-only entry

````markdown
## 2026-12-19 — Phase 0A Part 3B static review

- Reviewed the executed Part 3 evidence at `phase-0a-e698ed5-part3-report/`.
- Confirmed mechanical collection PASS with no errors.
- Reconciled the 125 embedded-module candidates against recognized M18 loaders and loose-source SHA-256 records.
- Preserved divergent embedded B01–B05 behavior; no bundles regenerated.
- Classified all deferred-work candidates without promoting conditional modules to unconditional startup.
- Confirmed all 87 unresolved asset occurrences have supported dispositions:
  - 52 `SCANNER_FRAGMENT_RESOLVED`.
  - 34 `GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK`.
  - 1 `DYNAMIC_FAMILY_COMPLETE`.
- Confirmed Player Bars dynamic family completeness: 600 fills and 4 tracks.
- Reviewed manifest numeric-choice limitations and preserved source values without clamping.
- Reviewed Pad Bars active-bar, snapshot, trigger-key and generated-slot preservation requirements.
- Preserved provider aliases `pad-bars-expanded`, `skillchain`, `xiv_config` and `busy`.
- Reconciled physical controller, keyboard, synthetic and pointer ownership rules without implementing a router.
- Mapped native visibility and skin ownership for future implementation.
- Classified frame and timer candidates without claiming runtime cost measurements.
- Reviewed pinned Vana installer source behavior:
  - Android Downloads discovery.
  - ZIP/7z/RAR recognition.
  - `mod.toml` and identity handling.
  - hidden/traversal filtering.
  - `.partial` staging.
  - `.source` provenance.
  - Lua replacement and rollback behavior.
- Exact future archive-root acceptance remains runtime VERIFY.
- Phase 0A remains open.
- Phase 0B has not started.
````

---

# Status update

## Steps whose status changed

| Item | Old | New |
|---|---|---|
| Phase 0A | 🔄 In progress | 🔄 In progress |
| Phase 0A Part 3B | ⏳ Next | 🔄 Static review completed; closure review remains |
| Part 3 effective-module review | ⏳ Pending | ✅ Static reconciliation complete; runtime activation VERIFY |
| Part 3 asset reconciliation | 🔄 Pending review | ✅ Complete for all 87 occurrences |
| Part 3 settings and saved-data review | 🔄 Partial | 🔄 Preservation schema complete; migration writes unauthorized |
| Part 3 provider review | 🔄 Pending | 🔄 Static aliases preserved; dynamic identities VERIFY |
| Part 3 input ownership review | 🔄 Pending | ✅ Static ownership rules recorded |
| Part 3 native/skin review | 🔄 Partial | ✅ Mapped for future implementation |
| Part 3 recurring-work review | 🔄 Pending | ✅ Static classification complete; runtime cost VERIFY |
| Android installer review | 🔄 Pending | 🔄 Source behavior reviewed; archive-root acceptance VERIFY |
| Phase 0B | ⏳ Not started | ⏳ Not started |
| Phases 1–7 | 🔒 Not authorized | 🔒 Not authorized |

## Exact status replacement text

The exact replacement text for `START-HERE.md` and `PROJECT-STATE.md` is provided above in their respective sections.

---

# Files produced

1. `chat history/007-astra-response-2026-12-19-phase-0a-part-3b.md`
2. `port/phase-0/PART-3B-CLOSURE.md`
3. `START-HERE.md` — exact replacement text supplied
4. `PROJECT-STATE.md` — exact replacement text supplied
5. `port/phase-0/AUDIT-PROGRESS.md` — append-only entry supplied

No runtime package, probe ZIP, APK, controller router, migration writer, replacement artwork, or regenerated bundle was produced.

---

# What I need from you

Nothing blocking.

No device test is requested for this installment.

If you commit the supplied files, preserve the existing installed setup and do not create or install a runtime archive yet.

---

# Next step

**Phase 0A completion review.**

Trigger: a review of the remaining VERIFY items — runtime execution confirmation, dynamic provider identities, exact future archive-root acceptance, and runtime workload questions — or an explicit decision to retain them as later runtime-only questions and close the static audit.

Phase 0B must not start yet.

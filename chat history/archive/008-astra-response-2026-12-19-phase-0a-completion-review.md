# XIHQ Vana — Response 008 — Phase 0A completion review

**Continuing:** Phase 0A — Complete source and dependency audit, completion review.  
**Deliverable:** Static acceptance decision, remaining source reconciliation, and explicit runtime VERIFY register.  
**This response produces:** A completion-review document, additional source findings, a machine-readable acceptance baseline, an offline review validator, and project-status updates.  
**Authorization boundary:** Phase 0A only. Phase 0B is not started.

## 1. Executive decision

**Phase 0A remains open for a limited final static reconciliation.**

This is not a restart of the audit. Parts 1, 2, 2A, 3A and 3B remain completed, and their previously executed validation results remain accepted.

The completion review found additional source-level evidence that materially improves the audit. In particular:

- The three gamepad-filter candidates reported by Part 3A do not represent the complete controller ownership inventory.
- Vana's controller dispatch has important blocked-release semantics that affect future input recovery.
- Hotbars XIV has an actual keyboard binding implementation missed by the earlier lexical inventory.
- Several apparently dynamic provider requests have identifiable static targets.
- Battle Suggestions has additional Skillchain service dependencies beyond `rules`.
- XIV Config's named-layout storage format can be documented from source.
- Additional Hotbars XIV, Spell Groups, Buff Bar, HUD Toggles and Party List persistence formats can be documented.
- The recurring-work inventory can be reduced from raw occurrences to separate effective-source candidates and shadowed duplicates.
- The pinned installer implementation includes explicit examples for both root-level and containing-folder Lua archives.

These findings mean that simply declaring all outstanding questions runtime-only would have been incorrect.

Android runtime confirmation is **not** required to complete the static audit. However, complete review of the remaining source evidence, particularly the outstanding saved-data and interaction inventories, is still required.

No changes to the working installation are requested.

---

## 2. Evidence, revisions and access record

### 2.1 Controlling revisions

| Repository | Pinned revision |
|---|---|
| `holonitsu-crypto/xihq-vana` | `c160590a2c93d94d8bae216ed852d9e7081a753e` |
| `erburnhot4-commits/vana-xiv-mods` | `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` |
| `arusiasotto/vana-client` | `de46e1bda5281aa517f2bc3fcc7e24f96da3c668` |

Project revision and both upstream revisions remain unchanged.

### 2.2 Project-state freshness

The pinned `PROJECT-STATE.md` passed the requested freshness check:

- Part 1 done.
- Part 2 done.
- Part 2A done.
- Part 3A done.
- Part 3B static review done.
- Phase 0A completion review next.
- Latest intact response 007.
- Next response 008.

The supplied chat-history listing is accepted. Directory enumeration is not a blocker.

Archived responses 001–006 were not reread in full.

### 2.3 Internal documentation inconsistencies

The pinned `START-HERE.md` contains three outdated instructions alongside its correct current status:

1. A summary paragraph still describes Part 3B as pending.
2. The fourth reading-order entry still names response 005 as the newest intact response.
3. An audit-material introduction still refers to continuing Part 3B.

The pinned `PART-3-VALIDATION.md` also retains its historical supplied-but-not-executed header.

These are superseded by the current status section, pinned project state, response 007, executed reports and your verified current state.

The replacement text below corrects the current navigation instructions without rewriting historical validation evidence.

### 2.4 Evidence accessed

The eleven explicitly supplied pinned project URLs were accessible.

Additional project evidence accessed includes:

- `port/phase-0/MOD-INVENTORY.md`
- `port/phase-0/MOD-OWNERSHIP.md`
- `port/phase-0/CONTROLLER-CONFLICTS.md`
- `port/phase-0/COMMAND-CONFLICTS.md`
- `port/phase-0/MOD-DEPENDENCIES.md`
- `port/phase-0/PERFORMANCE-AUDIT.md`
- `port/phase-0/BUNDLE-DIVERGENCES.md`
- `port/phase-0/BUNDLE-AUDIT.md`
- `port/phase-0/PACKAGING-AUDIT.md`
- `port/phase-0/ASSET-AUDIT.md`
- `port/phase-0/HUD-CONFLICTS.md`
- `port/phase-0/PART-2-VALIDATION.md`
- `port/phase-0/OFFLINE-VALIDATION.md`
- `port/phase-0/ASSET-RECONCILIATION-PART3.md`
- `port/phase-0/PART-3-VALIDATION.md`
- `port/phase-0/SOURCE-REVISION.txt`
- `port/phase-0/tools/audit.py`
- `port/phase-0/tools/verify_part3.py`
- `port/phase-0/tests/regression/part3-baseline.json`
- `port/reference-screenshots/README.md`
- The earlier three generated report summaries.
- The Part 3 module-resolution, provider, recurring-work, input, storage and native reports.

I reviewed the complete Part 3 review queue, its summary, the complete recurring-work occurrence inventory, the applicable acceptance requirements, and the relevant pinned implementation paths described below.

**Reading limitation:** I did not obtain complete uninterrupted coverage of the entire 5,302-line plan, every historical audit document, every generated report record, or every executable upstream source file. Several large documents were available in sections rather than as fully reviewed files. I am not representing selective inspection as an exhaustive reread.

One attempted upstream path was inaccessible:

`arusiasotto/vana-client@de46e1bda5281aa517f2bc3fcc7e24f96da3c668:mods/skillchain/init.lua`

This does not establish that the client lacks a bundled Skillchain provider. Its actual source location and contract remain VERIFY.

I cannot commit to GitHub, execute Python or Lua, build an archive, attach a separately downloadable file, or test Android from this chat. The complete new files and exact document edits are supplied below.

---

## 3. Previously executed evidence — accepted without repetition

| Validation | Accepted result |
|---|---|
| Part 1 collector | PASS |
| Part 2 regression | 24 tests OK |
| Part 2 full validation | Exit 0 |
| Lua 5.4 syntax | 355/355 |
| PNG structural validation | 3,667 checks |
| Unresolved literal imports | 0 |
| Part 2A full validation | Exit 0 |
| Duplicate asset groups | 612 |
| Part 3A self-test | 24 tests OK |
| Part 3A full validation | Exit 0 |
| Part 3A mechanical collection | PASS |
| Asset occurrences dispositioned | 87/87 |
| Review queue | 75 |
| Existing installer collector result | `SOURCE_LOCATIONS_FOUND_REVIEW_REQUIRED` |
| Protected M18 divergences | 5 |

The new validator is an additional completion-review check. It does not rerun or replace the finished collectors.

---

# 4. Primary deliverable

## `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md`

````markdown
# XIHQ Vana — Phase 0A completion review

Date: 2026-12-19
Response: 008
Status: HOLD_FOR_FINAL_STATIC_RECONCILIATION
Specification: xihq-vana-port-plan-v1.0.md, section 21.2

## 1. Purpose

Determine whether the static source and dependency audit is complete
without confusing future runtime validation with static acceptance.

This review does not authorize runtime development, installation,
configuration changes, migration writes or archive generation.

## 2. Authoritative revisions

Project:

c160590a2c93d94d8bae216ed852d9e7081a753e

XIV:

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Vana:

de46e1bda5281aa517f2bc3fcc7e24f96da3c668

## 3. Evidence hierarchy

1. Pinned executable XIV source.
2. Pinned Vana implementation.
3. Generated reports from the pinned sources.
4. Recorded project decisions and regression baselines.
5. Documentation compatible with the pinned implementation.
6. Later authorized runtime observations.

A source candidate is not a runtime registration.

A manifest permission request is not a grant.

A loaded mod is not necessarily visible.

An invisible mod is not necessarily inactive.

A protected call returning successfully does not establish successful
gameplay execution.

## 4. Completed baseline

The following evidence is accepted from completed Parts 1–3B.

| Evidence | Result |
|---|---:|
| Tracked XIV objects | 4201 |
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Bundle containers | 49 |
| Lua syntax passes | 355 |
| Asset candidates | 3937 |
| PNG structural passes | 3667 |
| Duplicate asset groups | 612 |
| Protected divergent bundles | 5 |
| Declared settings | 158 |
| Numeric choice review candidates | 14 |
| Declared command names | 41 |
| Command-owner relationships | 42 |
| Declared command collisions | 1 |
| Provider candidates | 65 |
| Consumer candidates | 71 |
| Asset occurrences dispositioned | 87 |
| Generated review queue | 75 |

The only declared command collision remains buffs.

Existing generated reports must remain unchanged.

## 5. Additional findings

### A28 — Gamepad-filter lexical undercount

Part 3A reports three gamepad-filter occurrences:

- pad-bars/init.lua
- pad-bars/src/icon_picker.lua
- target-cycle-xiv/init.lua

These are not the complete semantic registration inventory.

Additional source-confirmed registration sites:

- xiv-enemy-info/init.lua
- xiv-hud-toggles/init.lua

Enemy Info obtains the input namespace through a protected lookup
and registers through a local alias.

HUD Toggles independently obtains the input namespace through a
protected lookup and registers through another alias.

The source inventory therefore contains at least five identified
registration sites across four capture-requesting packages.

| Package | Registration responsibility |
|---|---|
| pad-bars | Legacy modifier and slot handling |
| pad-bars | Deferred icon-picker navigation |
| target-cycle-xiv | Horizontal target cycling |
| xiv-enemy-info | Conditional Start/Menu/Options |
| xiv-hud-toggles | Configured chat shortcut |

This does not establish that all five are registered simultaneously
on Android.

The earlier collector's seven textual on_pad occurrences must not be
interpreted as seven independent filter registrations.

Disposition:

FIVE_IDENTIFIED_REGISTRATION_SITES_FOUR_PACKAGES

Runtime registration, grants and activation remain VERIFY.

### A29 — Vana delivers blocked events to later filters

Pinned Vana source:

crates/vana-client/src/client/lua/input.rs

Relevant implementation:

- filter_list
- pad_filter
- filters_of
- install

The host processes eligible mod filters in load order.

A consumed event remains visible to later filters with its blocked
state set.

A filter returning Boolean true requires input.capture to consume.

The host maintains a taken-button mask separately from each mod's
private state.

A button press taken by a filter remains masked from ordinary game
processing while held.

The host supplies the release of an already-taken button to the
filter chain as initially blocked.

The physical held-button snapshot is updated before individual
transition callbacks are dispatched.

Consequences:

1. Seeing an event does not establish ownership.
2. Returning true is not equivalent to exclusive callback delivery.
3. A later callback must not perform gameplay work on a blocked event.
4. Cleanup cannot depend exclusively on receiving an unblocked release.
5. Ownership state must distinguish dispatch from idempotent cleanup.
6. A controller snapshot is not evidence that the game also received
   the button.
7. Simultaneous changes must not be assumed to preserve physical
   within-frame press order.

The existing installation is unchanged.

### A30 — Existing shortcut-release bookkeeping hazard

Pinned sources:

- xiv-enemy-info/init.lua
- xiv-hud-toggles/init.lua
- Vana client Lua input.rs

Enemy Info and HUD Toggles maintain private state to associate a
consumed press with its release.

Their inspected filters return early for blocked events.

Vana initializes a taken button's release as blocked.

Therefore an early blocked-event return can bypass the private
release-cleanup branch.

The host still clears its own taken-button bit on release in the
inspected implementation.

This is distinct from proving a permanently stuck controller on
Android.

Classification:

STATIC_PRIVATE_RELEASE_STATE_HAZARD

Future integration must explicitly verify:

- Consumed down followed by blocked up.
- Lost focus while held.
- Mod suspension while held.
- Permission loss while held.
- Controller disconnect.
- Reconnection with buttons held.
- Window ownership changes before release.
- Neutral-state recovery.

Do not modify the existing shortcut handlers during Phase 0A.

### A31 — Hotbars XIV keyboard binding implementation

Pinned source:

hotbars-xiv/src/keys.lua

Effective embedded candidate:

hotbars-xiv/_m18_03.lua::src.keys

The Part 3 module-resolution report records normalized equality
between these copies.

The keyboard path uses binds.set and binds.unset.

It does not depend on the earlier collector's input.bind expression.

The owner is Hotbars XIV.

The effective bar implementation invokes the key-binding owner
through its rebinding path.

Default modifier structure:

| Bar | Default modifier |
|---|---|
| 1 | None |
| 2 | Ctrl |
| 3 | Alt |

Supported row families include the number row, function keys and
numeric keypad.

Stored per-slot combinations override inherited bar combinations.

Duplicate combinations inside this owner are recorded as conflicts,
with only the first encountered slot selected for binding.

This local behavior is separate from cross-package keyboard dispatch.

Pinned Vana input.rs additionally establishes that eligible keyboard
bind selection uses running-mod order.

Disposition:

KEYBOARD_OWNER_IDENTIFIED_HOTBARS_XIV

Existing keyboard bindings must be preserved even though ordinary
Android gameplay is gamepad-only.

No keyboard binding is added or removed.

### A32 — Additional Battle Suggestions service requests

Pinned source:

suggestions/facts.lua

The local protected-call wrapper receives the provider and service
as parameters.

Its inspected call sites establish:

| Requested provider | Service | Purpose |
|---|---|---|
| skillchain | weapon_skills | Weapon-skill property lookup |
| skillchain | facts | Current target and resonance information |
| timers | effects_on | Effects associated with a target |

The existing rules request in suggestions/init.lua remains relevant.

The XIV Skillchain entry inspected provides facts, rules and busy.

Its repository-derived identity is xiv-skillchain.

The inspected XIV Skillchain entry does not establish a compatible
weapon_skills service under the historical skillchain identity.

The Timers entry provides effects_on and returns an empty collection
while its duration data is not ready.

Consequences:

- The original C09 discrepancy is broader than rules alone.
- An empty effect list is not by itself proof that Timers is absent.
- A missing historical provider must not be silently replaced with
  xiv-skillchain.
- Compatibility requires identity and contract verification.
- No invented provider bridge is authorized.

The bundled Vana Skillchain implementation remains SOURCE_VERIFY
until its actual pinned source path and service declarations are
identified.

### A33 — Dynamic Party List cast services

Pinned source:

xiv-party-list/init.lua

The dynamic service wrapper targets target-bar-xiv.

Its identified methods are:

- casts_for
- cast

Pinned target-bar-xiv/init.lua provides both.

The Party List uses a batch lookup and supports an individual lookup
fallback.

The implementation distinguishes:

- A valid cast record.
- A valid no-cast response.
- An omitted or malformed batch entry.
- A failed protected call.
- A temporary retry restriction.

The inspected refresh interval is 0.015 seconds and retry interval
is 2 seconds.

These are source parameters, not measured Android rates.

The future integration must not introduce an independent duplicate
cast observer.

Disposition:

STATIC_PROVIDER_TARGET_AND_METHODS_MATCHED

Actual availability and transport cost remain runtime VERIFY.

### A34 — XIV Notify busy-provider expansion

Pinned source:

xiv-notify/_m18_01.lua::src.requests

Corroborating source:

xiv-notify/src/requests.lua

The dynamic busy-owner loop iterates:

- target-bar-xiv
- xiv-party-list
- xiv-enemy-info

A separate request addresses:

- pad-bars-expanded / editing

Target Bar and Party List have source-confirmed busy registrations.

The inspected Enemy Info entry exposes icon_units, row_extent and
bag_extent.

A matching Enemy Info busy declaration has not been established by
this review.

Do not infer a busy provider merely because the consumer requests it.

Status of Enemy Info busy:

STATIC_MATCH_NOT_ESTABLISHED

Existing notification behavior must remain unchanged.

### A35 — XIV Config catalogue and dynamic services

Pinned source:

xiv-config/init.lua

Effective catalogue:

xiv-config/_m18_00.lua::src.catalog

The catalogue contains fourteen entries.

| Catalogue request | Classification |
|---|---|
| xiv-observations | Optional external native controls |
| xiv-ranged-session | Optional external native controls |
| target-bar-xiv | Target |
| focus-target-xiv | Focus and last target |
| xiv-party-list | Party and alliance |
| xiv-enemy-info | Enemy references |
| xiv-notify | Notifications |
| player-bars-xiv | Player gauges |
| xiv-exp-bar | Experience |
| xiv-cast-bar | Cast and attack gauges |
| xiv-aggro | Hostile activity |
| xiv-parser | Parser |
| xiv-skillchain | Skillchain |
| pad-bars-expanded | Historical controller-bars identity |

The configuration wrapper calls the service xiv_config on the
selected owner.

The inspected workflow includes:

- info
- begin
- set
- preview
- defaults
- check
- commit
- cancel
- undo

For the optional native-only catalogue entries, the entry also
performs status and open requests.

The catalogue is not evidence that every listed owner currently
provides the required service.

Open, editing, preview, commit, cancellation and undo are not
passive observation operations.

No such operation is performed by the completion audit.

### A36 — Named-layout storage schema

Pinned source:

xiv-config/init.lua

Logical storage root:

storage.account.layouts

Named slots:

- Controller
- Compact
- Alternate
- Custom A
- Custom B

Each supported named layout is represented by a versioned record
with an owners table.

Logical shape:

    layouts[slot]
        version = 1
        owners[owner_id][field_key] = captured value

The snapshot collects available version-one owner values.

Unavailable owners are not automatically loaded.

An existing active edit prevents ordinary snapshot capture.

The restore workflow checks owner identity and field validity,
begins owner transactions, validates before committing, and attempts
reverse-order undo if a later commit fails.

A rollback conflict is possible.

Consequences:

- Preserve the exact named slot identity.
- Preserve owner IDs independently of display labels.
- Preserve unknown versions without conversion.
- Preserve unknown owner records and field data.
- Do not assume that captured owners represent every installed mod.
- Do not make unverified automatic identity substitutions.
- Never treat sequential owner commits as a guaranteed atomic write.

This resolves the earlier uncertainty about the logical named-layout
table.

Actual user-configured layouts and serialized Android data remain
VERIFY.

### A37 — Hotbars XIV persistent data

Pinned sources:

- hotbars-xiv/src/data.lua
- hotbars-xiv/src/keys.lua
- hotbars-xiv/_m18_04.lua::src.bar

The data and keys modules have normalized matching embedded copies
in the existing module-resolution report.

The owner uses macros.json for job-based macro records.

Logical relationships:

    main_job
        library[entry_id]
        main[bar_key][slot_key]
        sub[sub_job][bar_key][slot_key]

A slot may contain a macro or an entry reference.

A false value in a sub-job override can intentionally blank a
main-job slot.

Library entries can contain grouped entries.

Preserve:

- String bar and slot keys.
- Library identifiers.
- References and shared identity.
- Group ordering.
- Original macro lines.
- Optional action descriptors.
- Original action-line overrides.
- False overrides.
- Missing versus empty records.

The keyboard configuration uses:

    storage.account.keys

Identified fields:

- row
- bar1
- bar2
- bar3
- slots

Slot override keys combine bar and slot numbers with a period.

An empty string means explicitly unbound.

An absent slot override permits inheritance.

Character-specific data includes:

- hbx_shown
- hbx_last

The latter maintains remembered group selections using a main-job
and macro-reference key.

Hotbars XIV remains protected until binding preservation,
replacement validation and rollback have been demonstrated.

### A38 — Spell Groups persistent data

Pinned sources:

- xiv-spell-groups/sort.lua
- xiv-spell-groups/prune.lua
- xiv-spell-groups/window.lua

Logical scope:

storage.character.sg

The mode field supports:

- fixed
- auto
- manual

Manual ordering:

    sg.orders[group_command + "|" + job_key]

The value is an ordered collection of entry names.

Pruning:

    sg.off[group_command][entry_name]

A true value suppresses an entry.

Pruning is scoped to the character and group, not separately to
each job.

Preserve:

- Character scope.
- Group command spelling.
- Entry-name spelling.
- Ordering.
- Job-key representation.
- Unknown group records.
- Unknown fields.

The window's recurring follow interval is 0.05 seconds.

The callback returns early unless manual sorting is active, a row
is picked, a group exists and the relevant window is open.

It is not a continuous 20 Hz gameplay action.

### A39 — HUD Toggles restoration state

Pinned source:

xiv-hud-toggles/init.lua

The account contains a logical restoration record:

    storage.account.xht_chat[character_id]

Observed fields include:

- w1
- w2
- w1min
- w2min
- w1forced
- w2forced

An earlier unkeyed w1/w2 representation is also recognized.

The owner remembers original chat limits before applying its
configured cap.

Its restoration path distinguishes retained snapshots, live
characters and fallback character identity.

A forced minimum is restored conditionally to avoid overwriting
an independent later change.

Consequences:

- This data is restoration state, not ordinary disposable cache.
- Never import it into the new controller owner.
- Never delete it during migration cleanup.
- Do not transfer the chat shortcut by disabling the complete owner.

### A40 — Buff Bar placement representation

Pinned source:

xiv-buff-bar/src/bar.lua

The rendered base position uses configured offsets.

An additional account-level record stores drag deltas:

    storage.account.xbb.dx
    storage.account.xbb.dy

The effective position is base plus delta.

A drag delta is not an absolute coordinate.

The entry manages native buffs visibility and preserves native
fallback when the bar has failed.

A later controller layout editor must preserve offset and delta
semantics independently.

No position is changed.

### A41 — Party List status preferences

Pinned source:

xiv-party-list/init.lua

Identified account-level records:

- storage.account.status_order
- storage.account.status_hidden

The ordering representation contains ordered status identifiers.

The hidden lookup uses string representations of status identifiers.

These are owner-local records and must not be collapsed into a
global shared status-preference namespace.

The existing Party List owns its detail-window operations and
status preference updates.

### A42 — Effective recurring-work candidate reduction

Source:

phase-0a-e698ed5-part3-report/recurring-work.json

Raw occurrences:

| Category | Raw |
|---|---:|
| Frame callbacks | 15 |
| Recurring timers | 47 |
| Deferred work | 25 |

Shadowed loose occurrences:

| Category | Shadowed |
|---|---:|
| Frame callbacks | 1 |
| Recurring timers | 12 |
| Deferred work | 7 |

Remaining after excluding shadowed loose copies:

| Category | Non-shadowed candidates |
|---|---:|
| Frame callbacks | 14 |
| Recurring timers | 35 |
| Deferred work | 18 |

The subtraction removes duplicate source representations.

It does not prove active registration.

The standalone physical xiv-config/src/hud_config.lua timer remains
a reachability candidate rather than a confirmed active timer.

The inspected Config entry and its single embedded catalogue do
not establish that this standalone helper is loaded.

The Pad Bars icon-picker frame callback belongs to a lazily loaded
module.

The effective candidate inventory must retain activation conditions.

### A43 — Installer archive-root recognition

Pinned Vana source:

crates/vana-client/src/modpack.rs

Relevant source functions:

- pack_of
- pack_named
- lua_prefix
- lua_target
- lua_manifest
- folder_id
- lua_pack

The implementation searches eligible archive members for the
shallowest mod.toml.

The selected containing path becomes the Lua prefix.

The prefix is stripped when translating archive members to installed
relative paths.

The source includes a Lua archive test exercising a containing
folder manifest and a later root-level manifest.

This establishes static recognition of both arrangements.

It does not establish successful installation of a future concrete
release archive on Android.

Future packaging policy:

- Prefer exactly one root-level mod.toml.
- Use explicit identity xihq-vana.
- Keep the release filename separate from the installed identity.
- Place the default init.lua alongside the manifest when that entry
  is chosen.
- Reject duplicate manifests in the project packaging process.
- Include no unrelated parent directory.
- Include no existing XIV installation.
- Include no hidden repository material.
- Include no source-containing audit diffs.

The root-level arrangement is a project packaging decision, not a
claim that other supported arrangements are invalid.

No package is produced in Phase 0A.

### A44 — UI Skin staged workload and ownership

Pinned sources:

- xiv-ui-skin/init.lua
- xiv-status-art/init.lua

UI Skin owns its palette, frames and control sprites.

The inspected staging implementation processes a bounded task
batch and schedules additional work, with a recurring watchdog.

Status Art independently manages status sprite replacements.

Its choice of artwork directory depends on the configured fit mode.

The new core must not reset either owner's resources.

The existence of execution staging does not establish a measured
frame-cost ceiling.

## 6. Review queue reconciliation

Source:

phase-0a-e698ed5-part3-report/review-queue.json

The original queue consists of:

| Category | Rows |
|---|---:|
| SETTING_REVIEW | 14 |
| PROVIDER_REVIEW | 59 |
| ANDROID_INSTALLER_REVIEW | 1 |
| MANUAL_EFFECTIVE_SOURCE_REVIEW | 1 |
| Total | 75 |

### 6.1 Numeric setting rows

All fourteen rows describe the host's numeric-choice presentation
limit.

| Package | Keys |
|---|---|
| focus-target-xiv | last_x, last_y, offset_x, offset_y |
| pad-bars | offset_y |
| target-bar-xiv | place_x, place_y |
| xiv-buff-bar | offset_x, offset_y |
| xiv-cast-bar | offset_x |
| xiv-exp-bar | offset_y |
| xiv-parser | offset_x |
| xiv-party-list | offset_x, offset_y |

Disposition:

PRESERVE_CONFIGURED_VALUE_WITHOUT_CHOICE_LIST_CLAMP

These are not fourteen demonstrated corrupt settings.

### 6.2 Provider row groups

| Group | Rows | Disposition |
|---|---:|---|
| Shared XIV helper definitions and forwarding sites | 42 | Wrapper sites, not 42 independent missing providers |
| Historical Pad Bars editing requests | 9 | Static identity mismatch; installed service VERIFY |
| Suggestions rules request | 1 | Historical Skillchain identity |
| Suggestions facts wrapper | 1 | Additional call targets identified |
| XIV Config dynamic calls | 3 | Catalogue and service workflow identified |
| Notify busy forwarding | 2 | Three owners identified; Enemy Info match VERIFY |
| Party List dynamic cast wrapper | 1 | Target Bar methods identified |
| Total | 59 | Grouped without deleting evidence |

The shared-wrapper group contains both embedded and shadowed loose
copies.

The shared helper accepts a provider and method supplied by its
caller.

The helper definition itself is not an unresolved destination.

Its forwarding call must be reconciled with the concrete call sites.

The source-level classification of the 42 rows is retained separately
from final exhaustive caller reconciliation.

### 6.3 Historical Pad Bars requests

Raw review rows:

| Consumer location | Rows |
|---|---:|
| player-bars-xiv/init.lua | 1 |
| xiv-aggro/init.lua | 2 |
| xiv-config/init.lua | 1 |
| xiv-exp-bar/init.lua | 1 |
| xiv-notify embedded requests | 1 |
| xiv-notify loose requests | 1 |
| xiv-parser/init.lua | 1 |
| xiv-skillchain/init.lua | 1 |
| Total | 9 |

The two Notify copies are not independent runtime registrations.

The historical identity remains pad-bars-expanded.

The repository-derived Pad Bars identity remains pad-bars.

No automatic alias substitution is accepted.

### 6.4 Installer row

Disposition:

STATIC_ROOT_DISCOVERY_CONFIRMED_CONCRETE_ARCHIVE_RUNTIME_VERIFY

### 6.5 Manual source-review row

Disposition:

OPEN_FINAL_STATIC_RECONCILIATION

Do not overwrite the generated queue or mark it empty.

## 7. Recurring-work inventory by owner

The following table excludes shadowed loose copies.

F = frame callback candidates.
T = recurring timer candidates.
D = deferred work candidates.

| Owner | F | T | D | Timer periods in seconds |
|---|---:|---:|---:|---|
| focus-target-xiv | 1 | 1 | 0 | 0.25 |
| hotbars-xiv | 1 | 2 | 7 | 1, 0.05 |
| pad-bars | 2 | 0 | 7 | None reported |
| pending-actions-xiv | 1 | 0 | 0 | None reported |
| player-bars-xiv | 1 | 2 | 0 | 0.25, 0.25 |
| suggestions | 0 | 1 | 0 | 0.01 |
| target-bar-xiv | 1 | 4 | 0 | 0.25, 0.25, 1, 0.25 |
| target-cycle-xiv | 0 | 0 | 0 | Event/input work |
| timers | 0 | 2 | 0 | 0.25, 0.05 |
| xiv-aggro | 1 | 2 | 0 | 0.25, 0.1 |
| xiv-buff-bar | 0 | 1 | 0 | 0.5 |
| xiv-cast-bar | 1 | 1 | 0 | 0.25 |
| xiv-config | 0 | 2 | 0 | 0.25, 0.25 |
| xiv-enemy-info | 0 | 2 | 0 | 0.25, 0.033 |
| xiv-exp-bar | 1 | 2 | 0 | 0.25, 1 |
| xiv-hud-toggles | 0 | 0 | 0 | Event/input work |
| xiv-notify | 1 | 2 | 0 | 0.25, 0.25 |
| xiv-parser | 1 | 2 | 0 | 0.25, 0.25 |
| xiv-party-list | 1 | 4 | 2 | 0.25, 0.5, 0.5, 0.25 |
| xiv-rdm-buffs | 0 | 1 | 0 | 0.5 |
| xiv-skillchain | 1 | 2 | 0 | 0.25, 0.25 |
| xiv-spell-groups | 0 | 1 | 0 | 0.05 from FOLLOW |
| xiv-status-art | 0 | 0 | 0 | Startup/settings |
| xiv-ui-skin | 0 | 1 | 2 | 0.25 |
| Total | 14 | 35 | 18 | Static candidates only |

The Spell Groups period was resolved from its source constant.

The generated report retains its original null numeric interval.

The Config standalone helper remains conditional on establishing a
load path.

The Timers 0.05-second warmup timer cancels itself after the
associated duration and row warmup tasks complete.

The Suggestions 0.01-second registration is distinct from the slower
rule-evaluation guard.

The Hotbars recast timer has additional conditional throttling.

Enemy Info performs both ordinary reconciliation and a faster
target/layout-change check.

Do not interpret zero candidates as proof of zero runtime work.

No CPU or memory consumption is derived by multiplying these
occurrences by nominal frequency.

## 8. Effective module review

The generated source classification identifies:

| Source class | Count |
|---|---:|
| Manifest entries | 24 |
| Bundle containers | 49 |
| Embedded startup candidates | 123 |
| Other embedded installed candidates | 2 |
| Shadowed loose candidates | 125 |
| Other physical candidates | 32 |

The two embedded installed candidates not marked as direct startup
imports are:

- target-bar-xiv/_m18_12.lua::src.status_png
- xiv-party-list/_m18_02.lua::src.status_png

Both have previously identified transitive dependency paths through
their respective rendering implementations.

Do not classify them as unused merely because the Part 3 collector
does not mark them as direct startup imports.

The original 125 embedded candidates remain separate from the 230
physical Lua files.

Protected effective-source baselines:

| ID | Effective embedded module |
|---|---|
| B01 | focus-target-xiv/_m18_01.lua::src.xiv |
| B02 | target-bar-xiv/_m18_10.lua::src.xiv |
| B03 | target-bar-xiv/_m18_11.lua::src.combat |
| B04 | target-bar-xiv/_m18_12.lua::src.status_png |
| B05 | xiv-party-list/_m18_02.lua::src.status_png |

Preserve:

- B01 immediate incomplete-renderer native fallback.
- B02 embedded rendering and status lookup behavior.
- B03 existing combat observer and provenance behavior.
- B04 generic status 217 artwork mapping 215431.
- B05 status 110 mapping 215567.
- B05 absence of the loose status 294 replacement.

No automatic bundle regeneration.

No automatic loose-source synchronization.

## 9. Asset acceptance

The complete earlier unresolved-occurrence set has been categorized.

| Group | Count | Static acceptance |
|---|---:|---|
| Apostrophe scanner fragments | 52 | Accepted |
| Guarded status backgrounds | 34 | Accepted |
| Dynamic Player Bars template | 1 | Accepted |

Dynamic Player Bars family:

- 600 fill paths.
- 4 track paths.

The original 612 duplicate asset groups are retained.

No deletion or deduplication is authorized.

PNG structural verification does not prove complete pixel decoding,
GPU residency, visual parity or startup performance.

Do not turn these future resource checks into a request to rerun the
completed structural validator.

## 10. Static acceptance matrix

The controlling plan lists sixteen static audit requirements.

| No. | Requirement | Decision |
|---:|---|---|
| 1 | Enumerate manifests | PASS |
| 2 | Enumerate executable Lua modules | PASS inventory; final residual reachability review |
| 3 | Identify generated bundles | PASS |
| 4 | Identify gamepad filters | Five sites identified; exhaustive alias check retained |
| 5 | Identify keyboard bindings | Hotbars owner identified; complete alias search retained |
| 6 | Identify pointer-only controls | PARTIAL |
| 7 | Identify native visibility ownership | PARTIAL |
| 8 | Identify native skin ownership | PASS for identified owners |
| 9 | Identify duplicate commands | PASS declared registry |
| 10 | Identify inter-mod providers | PARTIAL caller reconciliation |
| 11 | Identify missing service consumers | PARTIAL |
| 12 | Identify execution permissions | PASS requested permissions |
| 13 | Identify per-frame callbacks | PASS occurrence reconciliation |
| 14 | Identify recurring timers | PASS occurrence reconciliation |
| 15 | Identify persistent saved-data formats | PARTIAL |
| 16 | Identify actual client-loaded IDs | Static identity model documented; runtime VERIFY |

The static audit must not report unconditional PASS while the
PARTIAL source items remain.

## 11. Remaining static work

### S01 — Effective-source reachability

Finish the disposition of the remaining ordinary physical modules
that are not manifest entries, bundle containers or shadowed sources.

Identify each as:

- Direct startup.
- Transitive startup.
- Deferred editor.
- Deferred feature.
- Conditional fallback.
- Unreferenced comparison source.
- Unresolved.

Specifically reconcile the standalone Config HUD helper and loose
tooltip candidates.

Do not count a physically present helper as active without an import
or other execution path.

### S02 — Provider caller graph

Complete the reviewed caller-to-service graph.

Include:

- Shared X.call helper callers.
- Suggestions facts and rules.
- Notify busy providers.
- Config catalogue owner services.
- Party List cast methods.
- Historical Pad Bars editing requests.
- Any bundled Skillchain implementation available at the pinned
  client revision.

Do not treat service names as interchangeable with provider IDs.

### S03 — Pointer and keyboard interaction matrix

For each non-shadowed handler establish:

- Owning package.
- Registration site.
- Activation condition.
- Resulting operation.
- Existing command alternative.
- Existing focused-window alternative.
- Existing provider alternative.
- Pointer-only status where no alternative exists.

Account separately for binds.set and binds.unset, synthetic Escape,
ordinary window text entry and physical gamepad input.

### S04 — Native visibility and skin call mapping

Complete the non-shadowed native call inventory with:

- Visibility target.
- Read or write classification.
- Owner.
- Activation condition.
- Native fallback.
- Restoration path where present.
- Potential overlapping owners.

Dynamic helper definitions must be linked to their callers.

Do not assume any reference to ui.native is a visibility override.

### S05 — Remaining persistent-data formats

Finish the per-package review using the non-shadowed storage
inventory, manifest settings, file-based persistence and aliases.

Pay particular attention to:

- Shared xiv_ui_v1 owner overrides.
- Pending Actions.
- Suggestions.
- Target Cycle.
- Timers.
- Parser.
- Remaining owner-specific persistent records.
- File-backed state not represented by the storage expression scan.

For an owner with no discrete persistent records, establish that
through source inspection rather than assuming it from an empty
collector category.

Complete schemas do not require access to Adam's actual saved values.

### S06 — Evidence completion

Review outstanding generated evidence and remaining applicable
controlling document sections.

Verify the final static baseline with the additional completion
validator.

Do not mark the audit closed solely because that program exits zero.

## 12. Runtime-only VERIFY register

These are explicitly retained for future authorized work.

They are not reasons to start Phase 0B prematurely.

| ID | Question | Earliest appropriate validation |
|---|---|---|
| R01 | Actual installed and loaded mod identities | Authorized passive observation |
| R02 | Actual granted permissions and suspended state | Authorized passive observation |
| R03 | Effective module activation and staggered readiness | Authorized passive observation where observable |
| R04 | Historical provider availability | Authorized passive observation where observable |
| R05 | Current buffs command ownership | Non-executing runtime evidence |
| R06 | Controller connection and transition delivery | Authorized passive observation |
| R07 | Simultaneous and staggered trigger delivery | Authorized controller validation |
| R08 | Focus, disconnect and blocked-release recovery | Authorized integration proof |
| R09 | Native-window focus and input handoff | Authorized native integration proof |
| R10 | Concrete future archive installation | Authorized package acceptance |
| R11 | Actual configured values and legacy user data | Approved backup or supported observation |
| R12 | Native fallback timing and artwork parity | Authorized visual comparison |
| R13 | Runtime callback, memory and thermal costs | Authorized performance comparison |
| R14 | Client and server action acceptance | Authorized gameplay proof |
| R15 | Classic Lite capability differences | Authorized fallback testing |

Do not assume that passive observation can expose every internal
module or command-registration detail.

Where supported diagnostics lack the required information, retain
VERIFY and document the limitation.

## 13. Performance acceptance boundary

Existing targets:

- Approximately 60 FPS sustained where stock permits.
- Preferred integration overhead at most 0.30 ms.
- Normal integration overhead at most 0.50 ms.
- Combat integration overhead at most 0.75 ms.
- Zero duplicate gameplay requests.
- Zero duplicate visible renderers.
- Zero unrecoverable controller traps.

The current completion review adds:

- Zero Android Lua callbacks.
- Zero Android timers.
- Zero controller filters.
- Zero native overrides.
- Zero HUD elements.
- Zero new textures.
- Zero migration writes.

The offline validator runs only on the development computer.

## 14. Closure decision

Current decision:

HOLD_FOR_FINAL_STATIC_RECONCILIATION

The remaining runtime-only items have been explicitly retained.

The installer root-discovery question is resolved at source level.

The remaining source-review items S01–S06 are not runtime-only.

Phase 0A can close when the remaining source evidence has been
reviewed, its findings are recorded, the ten required audit
deliverables are reconciled, and no avoidable static ambiguity is
silently represented as a runtime uncertainty.

The historic Part 3A report must retain its original values.

The final acceptance decision belongs in a separate completion
record.

## 15. Authorization

Phase 0A remains in progress.

Phase 0B has not started.

Phase 0B requires completed Phase 0A and Adam's explicit authorization.

No runtime manifest, probe, archive, migration writer, gameplay
router or installation change is authorized by this document.
````

---

# 5. Machine-readable acceptance baseline

## `port/phase-0/tests/regression/phase-0a-completion-008.json`

```json
{
  "schema_version": 1,
  "response": "008",
  "phase": "0A",
  "decision": "HOLD_FOR_FINAL_STATIC_RECONCILIATION",
  "project_revision": "c160590a2c93d94d8bae216ed852d9e7081a753e",
  "xiv_revision": "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd",
  "vana_revision": "de46e1bda5281aa517f2bc3fcc7e24f96da3c668",
  "manifests": 24,
  "physical_lua": 230,
  "embedded_candidates": 125,
  "bundle_containers": 49,
  "settings_count": 158,
  "numeric_limit_candidates": 14,
  "declared_command_names": 41,
  "declared_collisions": {
    "buffs": [
      "xiv-rdm-buffs",
      "xiv-spell-groups"
    ]
  },
  "protected_divergences": {
    "B01": "focus-target-xiv/_m18_01.lua::src.xiv",
    "B02": "target-bar-xiv/_m18_10.lua::src.xiv",
    "B03": "target-bar-xiv/_m18_11.lua::src.combat",
    "B04": "target-bar-xiv/_m18_12.lua::src.status_png",
    "B05": "xiv-party-list/_m18_02.lua::src.status_png"
  },
  "asset_occurrences": 87,
  "asset_dispositions": {
    "SCANNER_FRAGMENT_RESOLVED": 52,
    "GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK": 34,
    "DYNAMIC_FAMILY_COMPLETE": 1
  },
  "review_queue": {
    "SETTING_REVIEW": 14,
    "PROVIDER_REVIEW": 59,
    "ANDROID_INSTALLER_REVIEW": 1,
    "MANUAL_EFFECTIVE_SOURCE_REVIEW": 1
  },
  "provider_review_groups": {
    "SHARED_XIV_WRAPPER": 42,
    "PAD_EDITING": 9,
    "SKILLCHAIN_RULES": 1,
    "SUGGESTIONS_FACTS_WRAPPER": 1,
    "CONFIG_DYNAMIC": 3,
    "NOTIFY_BUSY": 2,
    "PARTY_CAST": 1
  },
  "numeric_settings": {
    "focus-target-xiv": [
      "last_x",
      "last_y",
      "offset_x",
      "offset_y"
    ],
    "pad-bars": [
      "offset_y"
    ],
    "target-bar-xiv": [
      "place_x",
      "place_y"
    ],
    "xiv-buff-bar": [
      "offset_x",
      "offset_y"
    ],
    "xiv-cast-bar": [
      "offset_x"
    ],
    "xiv-exp-bar": [
      "offset_y"
    ],
    "xiv-parser": [
      "offset_x"
    ],
    "xiv-party-list": [
      "offset_x",
      "offset_y"
    ]
  },
  "recurring_raw": {
    "frame_callback": 15,
    "recurring_timer": 47,
    "deferred_work": 25
  },
  "recurring_shadowed": {
    "frame_callback": 1,
    "recurring_timer": 12,
    "deferred_work": 7
  },
  "recurring_non_shadowed": {
    "frame_callback": 14,
    "recurring_timer": 35,
    "deferred_work": 18
  },
  "recurring_by_package": {
    "focus-target-xiv": [1, 1, 0],
    "hotbars-xiv": [1, 2, 7],
    "pad-bars": [2, 0, 7],
    "pending-actions-xiv": [1, 0, 0],
    "player-bars-xiv": [1, 2, 0],
    "suggestions": [0, 1, 0],
    "target-bar-xiv": [1, 4, 0],
    "target-cycle-xiv": [0, 0, 0],
    "timers": [0, 2, 0],
    "xiv-aggro": [1, 2, 0],
    "xiv-buff-bar": [0, 1, 0],
    "xiv-cast-bar": [1, 1, 0],
    "xiv-config": [0, 2, 0],
    "xiv-enemy-info": [0, 2, 0],
    "xiv-exp-bar": [1, 2, 0],
    "xiv-hud-toggles": [0, 0, 0],
    "xiv-notify": [1, 2, 0],
    "xiv-parser": [1, 2, 0],
    "xiv-party-list": [1, 4, 2],
    "xiv-rdm-buffs": [0, 1, 0],
    "xiv-skillchain": [1, 2, 0],
    "xiv-spell-groups": [0, 1, 0],
    "xiv-status-art": [0, 0, 0],
    "xiv-ui-skin": [0, 1, 2]
  },
  "capture_packages": [
    "pad-bars",
    "target-cycle-xiv",
    "xiv-enemy-info",
    "xiv-hud-toggles"
  ],
  "identified_registration_sites": [
    "pad-bars/init.lua",
    "pad-bars/src/icon_picker.lua",
    "target-cycle-xiv/init.lua",
    "xiv-enemy-info/init.lua",
    "xiv-hud-toggles/init.lua"
  ],
  "installer": {
    "root_level_manifest_recognized_statically": true,
    "containing_folder_manifest_recognized_statically": true,
    "future_project_root_policy": "ROOT_LEVEL_SINGLE_MANIFEST",
    "future_project_id": "xihq-vana",
    "concrete_android_archive_accepted": false
  },
  "remaining_static": [
    "S01",
    "S02",
    "S03",
    "S04",
    "S05",
    "S06"
  ],
  "runtime_verify": [
    "R01",
    "R02",
    "R03",
    "R04",
    "R05",
    "R06",
    "R07",
    "R08",
    "R09",
    "R10",
    "R11",
    "R12",
    "R13",
    "R14",
    "R15"
  ],
  "phase_0a_complete": false,
  "phase_0b_started": false,
  "runtime_code_added": false,
  "archive_created": false,
  "android_tested": false,
  "migration_written": false,
  "bundles_regenerated": false
}
```

---

# 6. Additional offline completion validator

This validator is deliberately narrower than `verify_part3.py`.

It checks the new review conclusions against the existing generated evidence, protects the five embedded divergences, checks the recurring-work arithmetic, and performs supplementary read-only source searches against pinned Git objects.

It does not execute Lua.

It does not install anything.

It does not output upstream Lua source bodies or diffs.

It does not change the previous reports.

## `port/phase-0/tools/verify_completion_008.py`

```python
#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A completion-review validator, response 008.

Requirements:
    Python 3.11+
    Git
    Existing Phase 0A Part 3 generated report
    Existing pinned XIV and Vana Git repositories

This program:
    - Reads existing generated evidence.
    - Reads Git objects at explicit revisions.
    - Does not execute Lua.
    - Does not extract or regenerate bundles.
    - Does not access Android.
    - Does not alter any source repository.
    - Does not emit upstream source bodies or diffs.
    - Does not create a mod or archive.
    - Does not declare Phase 0A complete.

Exit codes:
    0: Supplemental evidence checks passed.
    1: Evidence or regression mismatch.
    2: Invocation or input failure.
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

FIXTURE = (
    ROOT
    / "tests"
    / "regression"
    / "phase-0a-completion-008.json"
)

REPORT = ROOT / "phase-0a-e698ed5-part3-report"

XIV_PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"
VANA_PIN = "de46e1bda5281aa517f2bc3fcc7e24f96da3c668"

WORK_CATEGORIES = (
    "frame_callback",
    "recurring_timer",
    "deferred_work",
)

SHADOWED = "SHADOWED_LOOSE_CANDIDATE"

GAMEPAD_REGISTRATION = re.compile(
    r"\b(?:input|pin|pad_input)\s*\.\s*on_pad\s*\("
    r"|\bpcall\s*\(\s*(?:input|pin|pad_input)"
    r"\s*\.\s*on_pad\s*,"
)

KEYBOARD_REGISTRATION = re.compile(
    r"\bbinds\s*\.\s*(?:set|unset)\b"
    r"|\b(?:input|pin|pad_input)\s*\.\s*on_key\b"
)

STORAGE_PATTERN = re.compile(
    r"\bstorage\s*\.\s*(account|character)"
    r"(?:\s*\.\s*([A-Za-z_][A-Za-z0-9_]*))?"
)

FILE_PERSISTENCE = re.compile(
    r"\b(?:fs|deps)\s*\.\s*"
    r"(read|write|append|remove|rename)\b"
)

SERVICE_CALL = re.compile(
    r"\b(?:X\.call|mods\.call|call)"
    r"\s*\(\s*['\"]([^'\"]+)['\"]"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
)

SERVICE_PCALL = re.compile(
    r"\bpcall\s*\(\s*mods\.call"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
)

SERVICE_PROVIDER = re.compile(
    r"\bmods\s*\.\s*provide"
    r"\s*\(\s*['\"]([^'\"]+)['\"]"
)

NATIVE_OPERATION = re.compile(
    r"\bui\s*\.\s*(native|skin)\s*\."
    r"\s*([A-Za-z_][A-Za-z0-9_]*)"
)

POINTER_SITE = re.compile(
    r"\bhud\s*\.\s*on\b"
    r"|\binput\s*\.\s*on_mouse\b"
    r"|\bR\s*:\s*grip\b"
)

IMPORT_PATTERN = re.compile(
    r"\brequire\s*(?:\(\s*)?"
    r"['\"]([A-Za-z0-9_.-]+)['\"]"
)


class InputError(Exception):
    """Unavailable or structurally invalid evidence."""


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise InputError(f"Cannot read {path}: {exc}") from exc


def git(repo: Path, *args: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        reason = proc.stderr.decode(
            "utf-8", errors="replace"
        ).strip()
        raise InputError(
            f"Git operation failed in {repo}: {reason}"
        )
    return proc.stdout


def check_revision(repo: Path, pin: str) -> None:
    resolved = git(
        repo, "rev-parse", "--verify", f"{pin}^{{commit}}"
    ).decode("ascii").strip()

    if resolved != pin:
        raise InputError(
            f"Revision mismatch: expected {pin}, got {resolved}"
        )


def git_paths(repo: Path, pin: str) -> list[str]:
    raw = git(
        repo,
        "ls-tree",
        "-r",
        "-z",
        "--name-only",
        pin,
    )
    return [
        item.decode("utf-8")
        for item in raw.split(b"\0")
        if item
    ]


def git_text(repo: Path, pin: str, path: str) -> str:
    raw = git(repo, "show", f"{pin}:{path}")
    return raw.decode("utf-8-sig", errors="replace")


def counts_dict(counter, categories):
    return {
        key: int(counter.get(key, 0))
        for key in categories
    }


def check_equal(errors, label, actual, expected):
    if actual != expected:
        errors.append(
            {
                "check": label,
                "expected": expected,
                "actual": actual,
            }
        )


def provider_group(row):
    path = row.get("path", "")
    provider = row.get("provider")
    service = row.get("service")

    if (
        provider == "pad-bars-expanded"
        and service == "editing"
    ):
        return "PAD_EDITING"

    if provider == "skillchain" and service == "rules":
        return "SKILLCHAIN_RULES"

    if path == "suggestions/facts.lua":
        return "SUGGESTIONS_FACTS_WRAPPER"

    if path == "xiv-config/init.lua":
        return "CONFIG_DYNAMIC"

    if (
        path.startswith("xiv-notify/")
        and service == "busy"
    ):
        return "NOTIFY_BUSY"

    if (
        path == "xiv-party-list/init.lua"
        and provider == "target-bar-xiv"
    ):
        return "PARTY_CAST"

    if (
        path.endswith("::src.xiv")
        or path.endswith("/src/xiv.lua")
    ) and provider is None and service is None:
        return "SHARED_XIV_WRAPPER"

    return "UNCLASSIFIED"


def review_queue(rows):
    if not isinstance(rows, list):
        raise InputError("review-queue.json must be an array")

    categories = collections.Counter()
    groups = collections.Counter()
    numeric = collections.defaultdict(list)
    unclassified = []

    for row in rows:
        category = row["category"]
        categories[category] += 1

        if category == "SETTING_REVIEW":
            numeric[row["package"]].append(row["key"])

        if category == "PROVIDER_REVIEW":
            group = provider_group(row)
            groups[group] += 1
            if group == "UNCLASSIFIED":
                unclassified.append(row)

    return {
        "categories": dict(sorted(categories.items())),
        "provider_groups": dict(sorted(groups.items())),
        "numeric_settings": {
            name: sorted(keys)
            for name, keys in sorted(numeric.items())
        },
        "unclassified": unclassified,
    }


def recurring_inventory(rows, package_names):
    if not isinstance(rows, list):
        raise InputError("recurring-work.json must be an array")

    raw = collections.Counter()
    shadowed = collections.Counter()
    retained = collections.Counter()

    by_package = {
        name: collections.Counter()
        for name in package_names
    }

    unresolved_intervals = []
    retained_sites = []
    unknown_classes = []

    accepted_classes = {
        "MANIFEST_ENTRY",
        "PHYSICAL_CANDIDATE",
        "EMBEDDED_STARTUP_CANDIDATE",
        "EMBEDDED_INSTALLED_CANDIDATE",
        "SHADOWED_LOOSE_CANDIDATE",
        "BUNDLE_CONTAINER",
    }

    for row in rows:
        category = row["category"]

        if category not in WORK_CATEGORIES:
            raise InputError(
                f"Unexpected work category: {category}"
            )

        source_class = row["source_class"]
        package = row["path"].split("/", 1)[0]

        raw[category] += 1

        if source_class not in accepted_classes:
            unknown_classes.append(
                {
                    "path": row["path"],
                    "source_class": source_class,
                }
            )

        if source_class == SHADOWED:
            shadowed[category] += 1
            continue

        retained[category] += 1
        by_package.setdefault(
            package, collections.Counter()
        )[category] += 1

        site = {
            "package": package,
            "path": row["path"],
            "line": row["line"],
            "category": category,
            "source_class": source_class,
        }

        if category == "recurring_timer":
            interval = row.get("interval_seconds")
            site["reported_interval_seconds"] = interval

            if interval is None:
                unresolved_intervals.append(
                    {
                        "path": row["path"],
                        "line": row["line"],
                    }
                )

        retained_sites.append(site)

    return {
        "raw": counts_dict(raw, WORK_CATEGORIES),
        "shadowed": counts_dict(
            shadowed, WORK_CATEGORIES
        ),
        "non_shadowed": counts_dict(
            retained, WORK_CATEGORIES
        ),
        "by_package": {
            package: [
                int(counter.get(category, 0))
                for category in WORK_CATEGORIES
            ]
            for package, counter in sorted(
                by_package.items()
            )
        },
        "unresolved_intervals": unresolved_intervals,
        "unknown_classes": unknown_classes,
        "retained_sites": retained_sites,
    }


def module_inventory(report):
    packages = report.get("packages")
    if not isinstance(packages, list):
        raise InputError(
            "Missing module-resolution packages"
        )

    modules = []
    divergent = []
    indirect = []
    shadows = set()
    unconfirmed_precedence = []
    invalid_hashes = []

    for package in packages:
        for module in package.get("embedded_modules", []):
            name = module["virtual_path"]
            modules.append(name)

            if module.get("normalized_equal") is False:
                divergent.append(name)

            if module.get("startup_import_candidate") is False:
                indirect.append(name)

            if (
                module.get("recognized_precedence") is True
                and module.get("loose_present") is True
            ):
                shadows.add(module["loose_path"])
            else:
                unconfirmed_precedence.append(name)

            for field in (
                "embedded_sha256",
                "loose_sha256",
            ):
                value = module.get(field)
                if not isinstance(value, str) or not re.fullmatch(
                    r"[0-9a-f]{64}", value
                ):
                    invalid_hashes.append(
                        {"path": name, "field": field}
                    )

    return {
        "package_count": len(packages),
        "embedded_count": len(modules),
        "unique_embedded_count": len(set(modules)),
        "divergent": sorted(divergent),
        "indirect": sorted(indirect),
        "shadowed_loose_paths": sorted(shadows),
        "unconfirmed_precedence": sorted(
            unconfirmed_precedence
        ),
        "invalid_hashes": invalid_hashes,
    }


def check_summary(summary, fixture, errors):
    for field in (
        "xiv_revision",
        "vana_revision",
        "physical_lua",
        "embedded_candidates",
        "bundle_containers",
        "settings_count",
        "numeric_limit_candidates",
        "declared_command_names",
        "declared_collisions",
        "asset_occurrences",
        "asset_dispositions",
    ):
        check_equal(
            errors, field, summary.get(field), fixture[field]
        )

    check_equal(
        errors,
        "manifest_count",
        summary.get("manifest_count"),
        fixture["manifests"],
    )

    for field in (
        "android_tested",
        "archive_created",
        "bundles_regenerated",
        "effective_runtime_execution_confirmed",
        "lua_executed",
        "migration_written",
        "phase_0b_started",
        "semantic_audit_complete",
    ):
        check_equal(
            errors, field, summary.get(field), False
        )

    check_equal(
        errors,
        "mechanical_collection_passed",
        summary.get("mechanical_collection_passed"),
        True,
    )

    check_equal(
        errors,
        "dynamic_player_art_complete",
        summary.get("dynamic_player_art_complete"),
        True,
    )

    check_equal(
        errors,
        "asset_verify_count",
        summary.get("asset_verify_count"),
        0,
    )

    check_equal(
        errors,
        "review_queue_count",
        summary.get("review_queue_count"),
        sum(fixture["review_queue"].values()),
    )

    check_equal(
        errors,
        "errors",
        summary.get("errors"),
        [],
    )


def source_sites(text, path):
    records = []

    for number, raw_line in enumerate(
        text.splitlines(), start=1
    ):
        line = raw_line.strip()

        if not line or line.startswith("--"):
            continue

        def add(kind, **fields):
            records.append(
                {
                    "path": path,
                    "line": number,
                    "kind": kind,
                    **fields,
                }
            )

        if GAMEPAD_REGISTRATION.search(line):
            add("gamepad_registration_candidate")

        if KEYBOARD_REGISTRATION.search(line):
            add("keyboard_binding_candidate")

        if POINTER_SITE.search(line):
            add("pointer_registration_candidate")

        for match in STORAGE_PATTERN.finditer(line):
            add(
                "storage_root_candidate",
                scope=match.group(1),
                field=match.group(2),
            )

        for match in FILE_PERSISTENCE.finditer(line):
            add(
                "file_operation_candidate",
                operation=match.group(1),
            )

        for regex in (SERVICE_CALL, SERVICE_PCALL):
            for match in regex.finditer(line):
                add(
                    "literal_service_call_candidate",
                    provider=match.group(1),
                    service=match.group(2),
                )

        for match in SERVICE_PROVIDER.finditer(line):
            add(
                "service_registration_candidate",
                service=match.group(1),
            )

        for match in NATIVE_OPERATION.finditer(line):
            add(
                "native_operation_candidate",
                namespace=match.group(1),
                operation=match.group(2),
            )

        for match in IMPORT_PATTERN.finditer(line):
            add(
                "literal_import_candidate",
                module=match.group(1),
            )

    return records


def supplementary_xiv_scan(repo, pin, shadow_paths):
    paths = [
        path for path in git_paths(repo, pin)
        if path.endswith(".lua")
    ]

    records = []
    for path in sorted(paths):
        text = git_text(repo, pin, path)

        if path in shadow_paths:
            representation = "SHADOWED_LOOSE"
        elif re.search(r"/_m18_\d+\.lua$", path):
            representation = "BUNDLE_CONTAINER_TEXT"
        else:
            representation = "PHYSICAL_SOURCE"

        for record in source_sites(text, path):
            record["representation"] = representation
            records.append(record)

    return {
        "physical_lua_count": len(paths),
        "candidate_counts": dict(
            sorted(
                collections.Counter(
                    row["kind"] for row in records
                ).items()
            )
        ),
        "records": records,
        "limitations": [
            "Supplementary lexical search, not a Lua parser.",
            "Aliases outside recognized patterns remain reviewable.",
            "Bundle container text is not a second runtime instance.",
            "Reported source sites are not activation evidence.",
            "File operations include reads and possible non-save data.",
        ],
    }


def find_client_candidates(repo, pin):
    paths = git_paths(repo, pin)

    candidates = [
        path
        for path in paths
        if "skillchain" in path.lower()
        and path.lower().endswith(
            (".lua", ".toml", ".rs", ".json")
        )
    ]

    declarations = []

    for path in candidates:
        if not path.endswith(".lua"):
            continue

        text = git_text(repo, pin, path)

        for row in source_sites(text, path):
            if row["kind"] == "service_registration_candidate":
                declarations.append(row)

    return {
        "candidate_paths": sorted(candidates),
        "service_declaration_candidates": declarations,
        "runtime_availability_confirmed": False,
        "absence_proven": False,
    }


def required_source_check(
    repo, pin, path, patterns, errors
):
    text = git_text(repo, pin, path)
    result = {}

    for label, pattern in patterns.items():
        found = re.search(pattern, text, re.MULTILINE)
        result[label] = bool(found)

        if not found:
            errors.append(
                {
                    "check": "source_marker",
                    "path": path,
                    "marker": label,
                    "expected": True,
                    "actual": False,
                }
            )

    return result


def verify_source_markers(xiv, vana, errors):
    result = {}

    xiv_checks = {
        "xiv-enemy-info/init.lua": {
            "aliased_pad_registration":
                r"pcall\s*\(\s*pad_input\.on_pad\s*,",
            "blocked_guard":
                r"\be\.blocked\b",
        },
        "xiv-hud-toggles/init.lua": {
            "aliased_pad_registration":
                r"pcall\s*\(\s*pin\.on_pad\s*,",
            "chat_restoration":
                r"\bxht_chat\b",
        },
        "hotbars-xiv/src/keys.lua": {
            "binds_set":
                r"\bbinds\.set\b",
            "binds_unset":
                r"\bbinds\.unset\b",
        },
        "hotbars-xiv/src/data.lua": {
            "macros_file":
                r"""['"]macros\.json['"]""",
            "last_member":
                r"\bhbx_last\b",
        },
        "xiv-config/init.lua": {
            "named_layouts":
                r"storage\.account\.layouts",
            "owners":
                r"\bowners\s*=\s*plan\b",
        },
        "xiv-spell-groups/sort.lua": {
            "character_scope":
                r"storage\.character",
            "orders":
                r"\.orders\b",
        },
        "xiv-spell-groups/prune.lua": {
            "character_scope":
                r"storage\.character",
            "off_table":
                r"\.off\b",
        },
        "xiv-spell-groups/window.lua": {
            "follow_interval":
                r"\bFOLLOW\s*=\s*0\.05\b",
            "follow_timer":
                r"timer\.every\s*\(\s*FOLLOW\s*,",
        },
        "xiv-buff-bar/src/bar.lua": {
            "drag_delta":
                r"storage\.account\.xbb",
        },
        "xiv-party-list/init.lua": {
            "batch_cast":
                r"""cast_call\s*\(\s*['"]casts_for['"]""",
            "individual_cast":
                r"""cast_call\s*\(\s*['"]cast['"]""",
            "status_order":
                r"storage\.account\.status_order",
            "status_hidden":
                r"storage\.account\.status_hidden",
        },
        "suggestions/facts.lua": {
            "skillchain_weapon_skills":
                r"""call\s*\(\s*['"]skillchain['"]"""
                r"""\s*,\s*['"]weapon_skills['"]""",
            "skillchain_facts":
                r"""call\s*\(\s*['"]skillchain['"]"""
                r"""\s*,\s*['"]facts['"]""",
            "timer_effects":
                r"""call\s*\(\s*['"]timers['"]"""
                r"""\s*,\s*['"]effects_on['"]""",
        },
        "target-bar-xiv/init.lua": {
            "provides_cast":
                r"""mods\.provide\s*\(\s*['"]cast['"]""",
            "provides_casts_for":
                r"""mods\.provide\s*\(\s*['"]casts_for['"]""",
        },
        "timers/init.lua": {
            "provides_effects":
                r"""mods\.provide\s*\(\s*['"]effects_on['"]""",
        },
    }

    for path, patterns in xiv_checks.items():
        result["xiv:" + path] = required_source_check(
            xiv, XIV_PIN, path, patterns, errors
        )

    vana_checks = {
        "crates/vana-client/src/client/lua/input.rs": {
            "pad_filter":
                r"\bfn\s+pad_filter\s*\(",
            "filter_list":
                r"\bfn\s+filter_list\s*\(",
            "blocked_release":
                r"\bwas\s*&&\s*!down\b",
            "taken_mask":
                r"\bpad_taken\b",
        },
        "crates/vana-client/src/modpack.rs": {
            "lua_prefix":
                r"\bfn\s+lua_prefix\s*\(",
            "lua_target":
                r"\bfn\s+lua_target\s*\(",
            "lua_manifest":
                r"\bfn\s+lua_manifest\s*\(",
            "lua_pack":
                r"\bfn\s+lua_pack\s*\(",
            "archive_test":
                r"\bfn\s+lua_mod_archives\s*\(",
        },
    }

    for path, patterns in vana_checks.items():
        result["vana:" + path] = required_source_check(
            vana, VANA_PIN, path, patterns, errors
        )

    return result


def ensure_output_allowed(out, repositories):
    resolved = out.resolve()

    if out.exists():
        raise InputError(
            f"Output directory already exists: {out}"
        )

    for repo in repositories:
        repo = repo.resolve()
        if resolved == repo or repo in resolved.parents:
            raise InputError(
                f"Output must be outside repository: {repo}"
            )


def write_json(directory, name, value):
    path = directory / name
    path.write_text(
        json.dumps(
            value,
            indent=2,
            ensure_ascii=False,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )


def run(args):
    fixture = read_json(FIXTURE)

    if fixture["xiv_revision"] != XIV_PIN:
        raise InputError("Unexpected XIV fixture revision")

    if fixture["vana_revision"] != VANA_PIN:
        raise InputError("Unexpected Vana fixture revision")

    project_root = ROOT.parents[1]

    ensure_output_allowed(
        args.out,
        [project_root, args.xiv, args.vana],
    )

    check_revision(args.xiv, XIV_PIN)
    check_revision(args.vana, VANA_PIN)

    summary = read_json(REPORT / "summary.json")
    queue = review_queue(
        read_json(REPORT / "review-queue.json")
    )

    recurring = recurring_inventory(
        read_json(REPORT / "recurring-work.json"),
        fixture["recurring_by_package"],
    )

    modules = module_inventory(
        read_json(REPORT / "module-resolution.json")
    )

    errors = []
    check_summary(summary, fixture, errors)

    check_equal(
        errors,
        "review_queue_categories",
        queue["categories"],
        fixture["review_queue"],
    )

    check_equal(
        errors,
        "review_provider_groups",
        queue["provider_groups"],
        fixture["provider_review_groups"],
    )

    check_equal(
        errors,
        "review_numeric_settings",
        queue["numeric_settings"],
        {
            name: sorted(keys)
            for name, keys in fixture[
                "numeric_settings"
            ].items()
        },
    )

    check_equal(
        errors,
        "unclassified_provider_rows",
        queue["unclassified"],
        [],
    )

    for actual_name, fixture_name in (
        ("raw", "recurring_raw"),
        ("shadowed", "recurring_shadowed"),
        ("non_shadowed", "recurring_non_shadowed"),
        ("by_package", "recurring_by_package"),
    ):
        check_equal(
            errors,
            fixture_name,
            recurring[actual_name],
            fixture[fixture_name],
        )

    check_equal(
        errors,
        "recurring_unknown_classes",
        recurring["unknown_classes"],
        [],
    )

    check_equal(
        errors,
        "module_package_count",
        modules["package_count"],
        fixture["manifests"],
    )

    check_equal(
        errors,
        "module_embedded_count",
        modules["embedded_count"],
        fixture["embedded_candidates"],
    )

    check_equal(
        errors,
        "module_unique_embedded_count",
        modules["unique_embedded_count"],
        fixture["embedded_candidates"],
    )

    check_equal(
        errors,
        "protected_divergences",
        modules["divergent"],
        sorted(
            fixture["protected_divergences"].values()
        ),
    )

    check_equal(
        errors,
        "indirect_status_modules",
        modules["indirect"],
        sorted(
            [
                fixture["protected_divergences"]["B04"],
                fixture["protected_divergences"]["B05"],
            ]
        ),
    )

    check_equal(
        errors,
        "module_invalid_hashes",
        modules["invalid_hashes"],
        [],
    )

    markers = verify_source_markers(
        args.xiv, args.vana, errors
    )

    scan = supplementary_xiv_scan(
        args.xiv,
        XIV_PIN,
        set(modules["shadowed_loose_paths"]),
    )

    check_equal(
        errors,
        "physical_source_count",
        scan["physical_lua_count"],
        fixture["physical_lua"],
    )

    expected_sites = set(
        fixture["identified_registration_sites"]
    )

    observed_sites = {
        row["path"]
        for row in scan["records"]
        if row["kind"] == "gamepad_registration_candidate"
        and row["representation"] != "SHADOWED_LOOSE"
    }

    missing_sites = sorted(
        expected_sites - observed_sites
    )

    check_equal(
        errors,
        "missing_identified_gamepad_sites",
        missing_sites,
        [],
    )

    extra_sites = sorted(
        observed_sites - expected_sites
    )

    client_candidates = find_client_candidates(
        args.vana, VANA_PIN
    )

    result = {
        "schema_version": 1,
        "response": "008",
        "phase": "0A",
        "xiv_revision": XIV_PIN,
        "vana_revision": VANA_PIN,
        "supplementary_checks_passed": not errors,
        "errors": errors,
        "new_gamepad_candidate_paths": extra_sites,
        "unconfirmed_module_precedence": (
            modules["unconfirmed_precedence"]
        ),
        "review_queue_count": sum(
            queue["categories"].values()
        ),
        "remaining_static": fixture["remaining_static"],
        "runtime_verify": fixture["runtime_verify"],
        "semantic_audit_complete": False,
        "phase_0b_started": False,
        "lua_executed": False,
        "android_tested": False,
        "migration_written": False,
        "archive_created": False,
        "bundles_regenerated": False,
        "source_bodies_emitted": False,
        "source_diffs_emitted": False,
    }

    args.out.mkdir(parents=True, exist_ok=False)

    write_json(args.out, "summary.json", result)
    write_json(args.out, "queue-groups.json", queue)
    write_json(
        args.out, "recurring-reconciliation.json", recurring
    )
    write_json(
        args.out, "module-reconciliation.json", modules
    )
    write_json(args.out, "source-markers.json", markers)
    write_json(
        args.out, "supplementary-source-sites.json", scan
    )
    write_json(
        args.out,
        "vana-skillchain-candidates.json",
        client_candidates,
    )

    print(json.dumps(result, indent=2, sort_keys=True))

    if errors:
        print(
            "FAIL: supplemental evidence mismatch.",
            file=sys.stderr,
        )
        return 1

    print(
        "PASS: supplemental evidence checks only. "
        "Phase 0A semantic closure remains a manual decision."
    )
    return 0


class CompletionTests(unittest.TestCase):
    def test_pad_alias_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-parser/init.lua",
                    "provider": "pad-bars-expanded",
                    "service": "editing",
                }
            ),
            "PAD_EDITING",
        )

    def test_wrapper_embedded(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "focus-target-xiv/"
                            "_m18_01.lua::src.xiv",
                    "provider": None,
                    "service": None,
                }
            ),
            "SHARED_XIV_WRAPPER",
        )

    def test_wrapper_loose(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-enemy-info/src/xiv.lua",
                    "provider": None,
                    "service": None,
                }
            ),
            "SHARED_XIV_WRAPPER",
        )

    def test_unknown_is_not_silently_accepted(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "unknown/init.lua",
                    "provider": "unknown",
                    "service": "unknown",
                }
            ),
            "UNCLASSIFIED",
        )

    def test_suggestions_group(self):
        self.assertEqual(
            provider_group(
                {"path": "suggestions/facts.lua"}
            ),
            "SUGGESTIONS_FACTS_WRAPPER",
        )

    def test_notify_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-notify/src/requests.lua",
                    "service": "busy",
                }
            ),
            "NOTIFY_BUSY",
        )

    def test_party_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-party-list/init.lua",
                    "provider": "target-bar-xiv",
                    "service": None,
                }
            ),
            "PARTY_CAST",
        )

    def test_numeric_records_not_collapsed(self):
        result = review_queue(
            [
                {
                    "category": "SETTING_REVIEW",
                    "package": "example",
                    "key": "x",
                },
                {
                    "category": "SETTING_REVIEW",
                    "package": "example",
                    "key": "y",
                },
            ]
        )
        self.assertEqual(
            result["numeric_settings"],
            {"example": ["x", "y"]},
        )

    def test_shadowed_timer_removed(self):
        rows = [
            {
                "category": "recurring_timer",
                "path": "example/init.lua",
                "source_class": "MANIFEST_ENTRY",
                "interval_seconds": 0.25,
                "line": 1,
            },
            {
                "category": "recurring_timer",
                "path": "example/src/test.lua",
                "source_class": SHADOWED,
                "interval_seconds": 0.25,
                "line": 2,
            },
        ]
        result = recurring_inventory(rows, ["example"])

        self.assertEqual(
            result["raw"]["recurring_timer"], 2
        )
        self.assertEqual(
            result["shadowed"]["recurring_timer"], 1
        )
        self.assertEqual(
            result["non_shadowed"]["recurring_timer"], 1
        )

    def test_unknown_timer_period_preserved(self):
        result = recurring_inventory(
            [
                {
                    "category": "recurring_timer",
                    "path": "example/window.lua",
                    "source_class": "PHYSICAL_CANDIDATE",
                    "interval_seconds": None,
                    "line": 4,
                }
            ],
            ["example"],
        )
        self.assertEqual(
            len(result["unresolved_intervals"]), 1
        )

    def test_empty_package_retained(self):
        result = recurring_inventory([], ["example"])
        self.assertEqual(
            result["by_package"]["example"], [0, 0, 0]
        )

    def test_gamepad_alias_detection(self):
        text = (
            "pcall(pin.on_pad, function(e)\n"
            "pcall(pad_input.on_pad, function(e)\n"
            "input.on_pad(function(e)\n"
        )

        found = [
            row for row in source_sites(text, "fixture.lua")
            if row["kind"] == "gamepad_registration_candidate"
        ]
        self.assertEqual(len(found), 3)

    def test_keyboard_detection(self):
        text = (
            "pcall(binds.set, combo, handler)\n"
            "pcall(binds.unset, combo)\n"
        )
        found = [
            row for row in source_sites(text, "fixture.lua")
            if row["kind"] == "keyboard_binding_candidate"
        ]
        self.assertEqual(len(found), 2)

    def test_service_call_detection(self):
        text = (
            'local x = call("skillchain", "facts")\n'
            'local y = X.call("foo", "layout")\n'
            'local ok = pcall(mods.call, "bar", "busy")\n'
        )

        found = {
            (row["provider"], row["service"])
            for row in source_sites(text, "fixture.lua")
            if row["kind"] == "literal_service_call_candidate"
        }

        self.assertEqual(
            found,
            {
                ("skillchain", "facts"),
                ("foo", "layout"),
                ("bar", "busy"),
            },
        )

    def test_comments_ignored(self):
        found = source_sites(
            "-- input.on_pad(function(e)\n",
            "fixture.lua",
        )
        self.assertEqual(found, [])

    def test_storage_scopes(self):
        found = source_sites(
            "local a = storage.account.keys\n"
            "local b = storage.character.sg\n",
            "fixture.lua",
        )

        scopes = {
            (row["scope"], row["field"])
            for row in found
            if row["kind"] == "storage_root_candidate"
        }

        self.assertEqual(
            scopes,
            {
                ("account", "keys"),
                ("character", "sg"),
            },
        )

    def test_divergence_detection(self):
        obj = {
            "packages": [
                {
                    "embedded_modules": [
                        {
                            "virtual_path": "p/m.lua::src.a",
                            "loose_path": "p/src/a.lua",
                            "normalized_equal": False,
                            "recognized_precedence": True,
                            "loose_present": True,
                            "startup_import_candidate": False,
                            "embedded_sha256": "a" * 64,
                            "loose_sha256": "b" * 64,
                        }
                    ]
                }
            ]
        }

        result = module_inventory(obj)

        self.assertEqual(
            result["divergent"], ["p/m.lua::src.a"]
        )
        self.assertEqual(
            result["indirect"], ["p/m.lua::src.a"]
        )
        self.assertEqual(
            result["shadowed_loose_paths"], ["p/src/a.lua"]
        )

    def test_baseline_arithmetic(self):
        fixture = read_json(FIXTURE)

        self.assertEqual(
            sum(fixture["review_queue"].values()),
            75,
        )

        self.assertEqual(
            sum(fixture["provider_review_groups"].values()),
            59,
        )

        rows = list(
            fixture["recurring_by_package"].values()
        )

        self.assertEqual(len(rows), 24)

        totals = [
            sum(row[i] for row in rows)
            for i in range(3)
        ]

        expected = [
            fixture["recurring_non_shadowed"][category]
            for category in WORK_CATEGORIES
        ]

        self.assertEqual(totals, expected)

        for category in WORK_CATEGORIES:
            self.assertEqual(
                fixture["recurring_raw"][category],
                fixture["recurring_shadowed"][category]
                + fixture["recurring_non_shadowed"][category],
            )


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Phase 0A response 008 completion-review checks"
        )
    )

    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--xiv", type=Path)
    parser.add_argument("--vana", type=Path)
    parser.add_argument("--out", type=Path)

    args = parser.parse_args()

    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            CompletionTests
        )

        result = unittest.TextTestRunner(
            verbosity=2
        ).run(suite)

        return 0 if result.wasSuccessful() else 1

    if not args.xiv or not args.vana or not args.out:
        parser.error(
            "--xiv, --vana and --out are required "
            "unless --self-test is specified"
        )

    try:
        return run(args)
    except (
        InputError,
        OSError,
        KeyError,
        TypeError,
        ValueError,
        UnicodeError,
    ) as exc:
        print(
            f"INPUT ERROR: {exc}",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

### Validator limitations

The supplementary scan is intentionally identified as lexical.

It is useful for catching additional occurrences missed by earlier patterns, but it is not a complete Lua parser or a proof of runtime activation.

In particular:

- It cannot resolve arbitrary locally assigned function aliases.
- It does not establish that every string containing a matching expression executes.
- It does not perform dataflow analysis.
- It does not convert embedded strings into additional runtime registrations.
- It does not prove that a client repository candidate is shipped in the installed APK.
- It does not approve Phase 0A mechanically.

A successful result establishes consistency of the specifically checked evidence.

---

# 7. Offline validation instructions

## `port/phase-0/COMPLETION-008-VALIDATION.md`

````markdown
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
````

---

# 8. Important implications for the eventual port

These are audit conclusions, not authorization to implement the next phase.

## 8.1 The controller router must tolerate blocked releases

The most significant new implementation finding is A29–A30.

An eventual router cannot safely use a universal rule equivalent to:

    If the event is blocked, immediately return without doing anything.

That is appropriate for preventing new gameplay dispatch, but it is insufficient for every ownership-cleanup path.

The pinned Vana implementation can supply a release as blocked specifically because its corresponding press was already consumed.

The future design therefore needs to distinguish:

| Responsibility | Required behavior |
|---|---|
| New gameplay action | Never dispatch from a blocked event |
| Existing private ownership | Permit safe cleanup without executing gameplay |
| Held-input information | Do not confuse physical state with ownership |
| Lost controller | Clear stale private routing state |
| Reconnection | Establish a neutral state before accepting actions |
| Simultaneous triggers | Do not infer unavailable within-frame physical order |

This strengthens the existing single-owner requirement without changing any current shortcut.

## 8.2 Hotbars XIV cannot be treated as merely an extra renderer

The newly inspected persistence and keyboard paths show that removing or disabling Hotbars XIV without preservation would risk losing access to:

- Job-specific macro libraries.
- Shared macro references.
- Sub-job overrides.
- Explicitly blanked slots.
- Grouped actions.
- Last-selected group members.
- Keyboard slot overrides.
- Character-specific displayed-bar counts.

The previous architectural decision remains correct: exclusion from the intended final default profile is conditional on preservation and verified replacement.

No current removal is appropriate.

## 8.3 A historical provider identity is not automatically a compatible contract

The following cases must remain distinct:

| Requested identity | Requested services | Static conclusion |
|---|---|---|
| `pad-bars-expanded` | `editing` | Historical request; exact compatible provider not established |
| `skillchain` | `rules`, `facts`, `weapon_skills` | Multiple service dependencies; no automatic substitution |
| `target-bar-xiv` | `casts_for`, `cast` | Matching declarations identified |
| `timers` | `effects_on` | Matching declaration identified |
| `xiv-enemy-info` | `busy` | Consumer identified; matching declaration not established |

Additionally, `xiv_config` and `busy` are service names in the inspected workflows, not independent package identities.

This corrects the overly broad use of “alias” in previous prose.

## 8.4 Static installer recognition is now sufficiently established

The pinned Vana source provides stronger evidence than the earlier installer-location report alone.

Both root-level and containing-folder arrangements are recognized by the inspected archive implementation.

The future project convention is therefore:

    Exactly one root-level mod.toml.
    Explicit identity: xihq-vana.

This is a future packaging constraint only.

The concrete release archive remains untested and does not exist.

## 8.5 Existing recurring work remains the baseline

The raw candidate totals cannot be summed as a runtime workload.

| Category | Raw | Shadowed | Remaining source candidates |
|---|---:|---:|---:|
| Frame | 15 | 1 | 14 |
| Recurring timers | 47 | 12 | 35 |
| Deferred work | 25 | 7 | 18 |

Even the remaining source candidates include conditional, deferred and potentially unreachable modules.

The new project adds no runtime overhead in this installment.

---

# 9. Audit-progress addition

## `port/phase-0/AUDIT-PROGRESS.md`

Append the following section at the end of the existing document. Preserve all existing historical entries.

```markdown
## 2026-12-19 — Phase 0A completion review, response 008

Status: HOLD_FOR_FINAL_STATIC_RECONCILIATION

Parts 1, 2, 2A, 3A and 3B remain completed.

Previously executed validation remains accepted. No previous collector
or validator rerun is requested.

Completion review:

- PHASE-0A-COMPLETION-REVIEW.md
- COMPLETION-008-VALIDATION.md
- tests/regression/phase-0a-completion-008.json
- tools/verify_completion_008.py

Additional findings A28–A44:

- Five identified controller-filter registration sites across four
  capture-requesting packages; Part 3A lexical count omitted two
  protected alias registrations.
- Pinned Vana filter dispatch continues delivering blocked events
  and initially blocks the release of an already-taken button.
- Private release-state cleanup requires separate consideration.
- Hotbars XIV uses binds.set and binds.unset.
- Suggestions also requests skillchain/weapon_skills,
  skillchain/facts and timers/effects_on.
- Party List dynamically requests target-bar-xiv/casts_for and cast.
- Notify busy-provider loop expanded.
- Config service operations and named-layout storage identified.
- Hotbars macro-library, keyboard and character state documented.
- Spell Groups ordering and pruning storage documented.
- HUD Toggles restoration snapshots documented.
- Buff Bar placement deltas documented.
- Party List status ordering and hiding preferences documented.
- Recurring-work occurrence reconciliation:
  14 non-shadowed frame candidates, 35 non-shadowed recurring timer
  candidates and 18 non-shadowed deferred-work candidates.
- Installer implementation confirms static recognition of root-level
  and containing-folder manifests.
- Future project archive policy: exactly one root-level manifest
  with explicit xihq-vana identity.
- UI Skin staged workload and Status Art ownership retained.

The original 75-row Part 3 review queue has been grouped into
14 setting rows, 59 provider rows, one installer row and one
manual effective-source review row.

Runtime-only questions are explicitly retained as R01–R15.

Remaining static work S01–S06:

1. Residual effective-source reachability.
2. Provider caller graph and outstanding bundled client services.
3. Complete pointer and keyboard interaction matrix.
4. Native-operation ownership and restoration mapping.
5. Remaining package-specific saved-data schemas.
6. Outstanding evidence review and supplemental validation.

The response 008 validator is supplied, not executed.

B01–B05 remain protected effective embedded baselines.

No automatic regeneration, runtime code, Android installation,
gameplay execution, migration writes or archive creation occurred.

Phase 0A remains open.

Phase 0B has not started and is not authorized by this review.

Latest response:
chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md

Next response: 009
```

---

# 10. Commit and repository handling

Suggested commit message:

```text
Phase 0A: reconcile completion evidence and identify remaining static acceptance work
```

The new documents and validator are additive.

The only existing documents requiring edits in this installment are:

- `START-HERE.md`
- `PROJECT-STATE.md`
- `port/phase-0/AUDIT-PROGRESS.md`

Keep the existing validation reports immutable.

Do not overwrite `PART-3B-CLOSURE.md`. It is the historical decision from response 007.

Do not replace `MIGRATION-SCHEMAS.md` with the new completion review. The new document supplements its original preservation rules.

The eventual final reconciliation should integrate the accepted additions into the ten required living audit documents.

### Response-history handling

Save this entire response as:

`chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md`

Keep response 007 intact alongside response 008 for now.

The existing history policy requires regenerating `SUMMARY.md` from the archived original responses rather than summarizing an earlier summary. Because this installment did not reread those originals, it does not supply a replacement summary or instruct deletion of response 007.

This avoids creating an incomplete historical record.

---

# Status update

## Steps whose status changed

| Item | Old | New |
|---|---|---|
| Preparation | ✅ Finished | ✅ Finished |
| Phase 0A | 🔄 In progress | 🔄 In progress |
| Parts 1, 2, 2A | ✅ Finished | ✅ Finished |
| Part 3A | ✅ Finished | ✅ Finished |
| Part 3B static review | ✅ Finished | ✅ Finished |
| Phase 0A completion review | ⏳ Next | 🔄 Reviewed; limited static reconciliation remains |
| Runtime VERIFY classification | 🔄 Incomplete | ✅ Explicit register R01–R15 |
| Installer root discovery | 🔄 Source review | ✅ Static behavior established |
| Concrete archive acceptance | VERIFY | VERIFY — future package |
| Recurring source deduplication | 🔄 Pending | ✅ Candidate arithmetic reconciled |
| Hotbars keyboard identification | 🔄 Incomplete | ✅ Owner and binding format identified |
| XIV Config named-layout schema | 🔄 Partial | ✅ Logical source format identified |
| Complete saved-data audit | 🔄 Partial | 🔄 Additional formats documented |
| Supplemental completion validation | Not supplied | ⏳ Supplied, not executed |
| Phase 0B | ⏳ Not started | ⏳ Not started; explicit authorization required |
| Phases 1–7 | 🔒 Not authorized | 🔒 Not authorized |

## `START-HERE.md`

### Replacement 1 — Phase 0A step

Replace the entire Phase 0A numbered step, including its subordinate bullets, stopping immediately before numbered step 2, with:

```markdown
1. 🔄 **Phase 0A — Complete source and dependency audit** ← **CONTINUE HERE**
   - Started 2026-12-18.
   - Parts 1, 2 and 2A completed 2026-12-18; prior offline validation executed PASS.
   - Part 3A completed 2026-12-19; semantic evidence collection executed PASS.
   - Part 3B static review completed 2026-12-19.
   - Completion review 008 performed 2026-12-19: remaining limited static acceptance work S01–S06 recorded in `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md`.
   - Pinned XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
   - Pinned Vana revision: `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`.
   - Existing inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 125 embedded modules, 49 bundle containers and 3937 asset candidates.
   - All 87 asset occurrences dispositioned; Player Bars family complete at 600 fills and 4 tracks.
   - B01–B05 are protected embedded compatibility baselines. Do not automatically regenerate bundles from loose sources.
   - Additional findings A28–A44 include controller alias registrations, blocked-release behavior, Hotbars keyboard ownership, service contracts, saved-data formats and recurring-work reconciliation.
   - Response 008 supplementary validator supplied, not executed.
   - Latest response: `chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md`.
   - Remaining: finish S01–S06, reconcile the ten required static audit documents and issue final Phase 0A acceptance. Runtime-only items R01–R15 are explicitly retained for later authorized work.
   - Phase 0B has not started. Do not start it until Phase 0A is complete and Adam explicitly authorizes it.
```

### Replacement 2 — Outdated paragraph immediately after the numbered phase list

```markdown
Phase 0A is in progress. Parts 1, 2, 2A, 3A and 3B are completed. Response 008 performed the completion review and identified limited remaining static work S01–S06. Runtime questions R01–R15 are explicitly retained and do not require premature Android testing. Preserve effective B01–B05 embedded behavior. No probe archive, runtime gameplay implementation, migration writer or Android validation exists yet.
```

### Replacement 3 — Fourth reading-order entry

Replace the outdated entry naming response 005 as the newest intact response with:

```markdown
4. **Newest intact responses and completion evidence**
   - Read `chat history/007-astra-response-2026-12-19-phase-0a-part-3b.md`.
   - Read `chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md`.
   - Read `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md`.
   - Read `port/phase-0/COMPLETION-008-VALIDATION.md`.
   - Review `port/phase-0/tests/regression/phase-0a-completion-008.json` and `port/phase-0/tools/verify_completion_008.py`.
   - If present, review `port/phase-0/phase-0a-e698ed5-completion-008-report/` before continuing.
   - Keep the original Part 3 generated evidence intact.
```

### Replacement 4 — Chat-history listing

Change the existing response 007 listing to:

```markdown
- `007-astra-response-2026-12-19-phase-0a-part-3b.md` (intact)
- `008-astra-response-2026-12-19-phase-0a-completion-review.md` (newest, intact)
```

### Replacement 5 — Audit-material introduction

Replace the sentence introducing the Part 3 material as preparation for continuing Part 3B with:

```markdown
Phase 0A audit material (read before final static reconciliation): use `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md` as the current acceptance record, alongside `PART-3B-CLOSURE.md`, `PART-3-SEMANTIC-AUDIT.md`, `ASSET-RECONCILIATION-PART3.md`, `MIGRATION-SCHEMAS.md`, `PART-3-VALIDATION.md`, `tools/verify_part3.py`, `tests/regression/part3-baseline.json` and generated `phase-0a-e698ed5-part3-report/`. Previous executed validation remains accepted.
```

### Replacement 6 — Current status and next task

Replace the contents of `## Current status and next task`, stopping before `## Important links`, with:

```markdown
## Current status and next task

Phase 0A remains in progress. Parts 1, 2, 2A, 3A and 3B are complete. Previous executed offline validation remains accepted.

Response 008 completed the initial closure assessment. Static acceptance is held for remaining source work S01–S06 documented in `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md`.

The original Part 3 review queue is preserved. Its 75 rows consist of fourteen numeric setting reviews, 59 provider reviews, one installer review and one manual source-review entry.

The completion review identified five gamepad registration sites, additional Hotbars keyboard handling, new service relationships, additional storage formats, and non-shadowed recurring-work candidates of 14 frame callbacks, 35 recurring timers and 18 deferred operations.

The response 008 supplementary validator has been supplied but execution is not yet recorded.

Next task: **Phase 0A final static reconciliation and acceptance** — finish S01–S06, review any new response 008 evidence, reconcile the ten required audit documents, and issue the final acceptance decision. Retain R01–R15 as runtime-only VERIFY items.

Latest response: **008**.

Next AI response number: **009**.

Preserve the existing installation, visuals and effective B01–B05 behavior. Do not regenerate bundles automatically.

Phase 0B is not started. It requires Phase 0A completion and Adam's explicit authorization.

Saved bindings, layouts and configuration backups remain useful later, not current blockers.
```

## `PROJECT-STATE.md`

### Replacement 1 — Current phase

```markdown
## Current phase

Phase 0A — Complete source and dependency audit (🔄 in progress, started 2026-12-18). Parts 1, 2, 2A, 3A and 3B are completed. Response 008 performed the completion review. Final limited static reconciliation S01–S06 remains. Phase 0B has not started and requires separate explicit authorization after Phase 0A closes.
```

### Replacement 2 — Chat-history repository-layout bullet

```markdown
- `chat history/` — plan, `SUMMARY.md` covering archived responses 001–006, and intact responses 007 and 008. Latest response is 008; next is 009. Older responses move to `chat history/archive/` only with corresponding summary regeneration from the archived originals.
```

### Replacement 3 — Current status

Replace the complete `## Current status` section, stopping before `## Still needed from Adam`, with:

```markdown
## Current status

- 🔄 Phase 0A source audit remains in progress.
- ✅ Parts 1, 2 and 2A completed 2026-12-18.
- ✅ Part 3A completed 2026-12-19.
- ✅ Part 3B static review completed 2026-12-19.
- 🔄 Completion review 008 performed 2026-12-19; limited final static work S01–S06 remains.
- Exact XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
- Exact Vana revision: `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`.
- Existing mechanical inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 125 embedded candidates, 49 bundle containers and 3937 asset candidates.
- Corrected requested `ui.native` permission count: 11.
- Prior executed validation accepted: Part 2 regression 24 tests OK, Lua syntax 355/355, PNG structural checks 3667; Part 2A exit 0 and duplicate asset groups 612; Part 3A self-test 24 tests OK, full run exit 0 and mechanical_collection_passed true.
- All 87 original asset occurrences dispositioned: 52 scanner fragments, 34 conditional backgrounds and one dynamic family.
- Player Bars generated artwork family: 600 fills and 4 tracks.
- B01–B05 remain protected effective embedded compatibility baselines. No automatic bundle regeneration.
- Only declared command collision remains `buffs`; never execute it to test ownership.
- Additional findings A28–A44 recorded in `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md`.
- Five identified controller registration sites across four capture-requesting packages.
- Vana blocked-release semantics and private state-cleanup hazard documented.
- Hotbars XIV keyboard binding owner and additional saved-data formats identified.
- Non-shadowed static recurring-work candidates: 14 frame callbacks, 35 recurring timers and 18 deferred operations.
- Installer source confirms root-level and containing-folder manifest recognition. Future project packaging policy: a single root-level manifest and explicit xihq-vana identity.
- Remaining runtime-only VERIFY register: R01–R15.
- Response 008 supplementary validator supplied; execution not yet recorded.
- Latest response: `chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md`.
- Existing Part 3 evidence: `port/phase-0/phase-0a-e698ed5-part3-report/`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- No runtime mod, probe archive, migration write or Android validation yet.
```

### Replacement 4 — Next task

```markdown
## Next task

**Phase 0A final static reconciliation and acceptance.**

Use `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md` as the current review record.

Complete S01–S06: residual module reachability, provider caller graph, interaction ownership, native-operation mapping, remaining saved-data formats and outstanding evidence review.

Review the additional validator results when available. Do not rerun previously accepted Part 1, Part 2, Part 2A or Part 3A validation.

Issue a final static acceptance decision separately from the historical generated reports.

Retain R01–R15 as future runtime-only questions.

Next AI response number: **009**.

Preserve B01–B05 and the existing working installation.

Do not begin Phase 0B until Phase 0A is complete and Adam explicitly authorizes it.
```

---

# Files produced

| Repository path | Operation |
|---|---|
| `chat history/008-astra-response-2026-12-19-phase-0a-completion-review.md` | New — this complete response |
| `port/phase-0/PHASE-0A-COMPLETION-REVIEW.md` | New — complete review and acceptance decision |
| `port/phase-0/tests/regression/phase-0a-completion-008.json` | New — machine-readable regression baseline |
| `port/phase-0/tools/verify_completion_008.py` | New — supplemental offline evidence validator |
| `port/phase-0/COMPLETION-008-VALIDATION.md` | New — validation procedure |
| `port/phase-0/AUDIT-PROGRESS.md` | Append-only entry |
| `START-HERE.md` | Exact replacement sections |
| `PROJECT-STATE.md` | Exact replacement sections |

No existing validation report is replaced.

No runtime `mod.toml`, runtime Lua implementation, package-building script, APK, probe archive, controller router, migration writer or replacement artwork is produced.

---

# What I need from you

Only the **new response 008 offline validation**, which can be performed by the same repository-side workflow that executed the earlier validators.

After saving the supplied files, run from the workspace directory:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_completion_008.py --self-test
```

If successful:

```bash
python3 -B xihq-vana/port/phase-0/tools/verify_completion_008.py \
  --xiv vana-xiv-mods \
  --vana vana-client \
  --out phase-0a-e698ed5-completion-008-report
```

Retain the generated JSON evidence and any failure messages.

The earlier successful validation does not need to be repeated.

**No Android device test is requested.**

Do not change any installed mod, shortcut, existing binding, controller setting, saved layout or APK.

---

# Next step

**Phase 0A — Final static reconciliation and acceptance, response 009.**

Trigger: the additional response 008 evidence becomes available for review alongside the remaining pinned source evidence.

Finish S01–S06, reconcile the ten required audit documents, and issue the final static closure decision.

The runtime-only VERIFY register is already separated and must not force premature runtime development.

**Phase 0B remains not started and requires your explicit authorization after Phase 0A closes.**

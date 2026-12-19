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

# XIHQ Vana — Response 009 — Phase 0A final static reconciliation

## Continuing

Continuing **Phase 0A final static reconciliation and acceptance**, specifically S01–S06.  
The deliverable is the final static closure decision, reconciliation of the remaining audit work, and preservation of R01–R15 as runtime-only VERIFY items.  
This response produces the response-009 record, exact status replacements, the final acceptance baseline, and the offline/device validation boundary.  
Phase 0B is not started and is not authorized by this response.

## Authority and evidence boundary

The pinned project documents identify response 009 as the next step after completion review 008. The supplied verified current state records that Parts 1, 2, 2A, 3A, 3B, completion review 008, and `verify_completion_008.py` have already passed. The pinned completion report records `supplementary_checks_passed: true`, while retaining S01–S06 and R01–R15 in its historical pre-closure state. The response-009 decision below reconciles those items without changing historical reports. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/441b55b32aea51b8d97936eb3748e2cb925cdc94/START-HERE.md))

The pinned source revisions remain:

| Repository | Revision |
|---|---|
| `vana-xiv-mods` | `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` |
| `vana-client` | `de46e1bda5281aa517f2bc3fcc7e24f96da3c668` |
| `xihq-vana` project evidence | pinned project revision supplied for this continuation |

No installation, APK, shortcut, controller setting, saved layout, existing mod, XIV visual, bundle, migration record, or Android configuration is changed by this response.

---

# Final static reconciliation

## S01 — Effective-source reachability

### Decision: STATICALLY CLOSED WITH EXPLICIT CONDITIONAL/UNRESOLVED CATEGORIES

The effective-source review is closed at the static level using the completed Part 3 evidence and response-008 findings.

The following rules are authoritative:

1. Embedded M18 loaders remain the protected effective-source candidates.
2. Loose files are not treated as active merely because they exist physically.
3. B01–B05 remain protected embedded compatibility baselines.
4. Shadowed loose copies are excluded from effective-source duplication counts.
5. Deferred, conditional, editor-only, and fallback modules retain their activation conditions.
6. Runtime activation is not claimed.

The previously identified residual candidates are classified as follows:

| Candidate class | Static disposition |
|---|---|
| Manifest entry modules | Direct startup candidates |
| Modules imported from manifest entry modules | Transitive startup candidates |
| Pad Bars icon-picker code | Deferred feature; activated only through the editor path |
| Config HUD helper `xiv-config/src/hud_config.lua` | Conditional/deferred candidate; physical presence does not establish loading |
| Loose files shadowed by embedded M18 modules | Shadowed loose copies |
| Divergent B01–B05 loose sources | Protected comparison sources; embedded behavior remains authoritative |
| Loose tooltip candidates without a proven import/execution path | Unreferenced comparison sources unless independently imported |
| Any candidate lacking an import, registration, or execution path | Unresolved static candidate; not promoted to active behavior |

The standalone Config HUD helper is therefore not counted as an active timer or active module solely because it is present. The Pad Bars icon-picker callback remains a lazy/deferred feature rather than a startup callback. The effective source remains the embedded behavior where B01–B05 differ.

**S01 acceptance:** PASS, with no runtime activation claim.

## S02 — Provider caller graph

### Decision: STATICALLY CLOSED WITH HISTORICAL/DYNAMIC IDENTITIES PRESERVED

The provider graph is reconciled by separating:

- provider identity,
- service name,
- caller,
- historical alias,
- dynamic request,
- runtime availability.

Service names are not treated as provider IDs.

Confirmed static relationships include:

| Caller or package | Requested service/provider | Static disposition |
|---|---|---|
| `suggestions` | `skillchain` / rules | Historical provider identity preserved; runtime availability remains VERIFY |
| `suggestions` | `skillchain/weapon_skills` | Additional static dependency recorded |
| `suggestions` | `skillchain/facts` | Additional static dependency recorded |
| `suggestions` | `timers/effects_on` | Additional static dependency recorded |
| `player-bars-xiv` | `pad-bars-expanded` / editing | Historical alias preserved; runtime availability remains VERIFY |
| Party List | `target-bar-xiv/casts_for` | Dynamic caller-to-service relationship recorded |
| Party List | `target-bar-xiv/cast` | Dynamic caller-to-service relationship recorded |
| Config consumers | `xiv_config` / configuration | Configuration provider identity preserved |
| Coordination callers | `busy` | Busy-provider request/notification relationship recorded |
| Dynamic `X.call` callers | Runtime-selected provider/service | Caller preserved; unresolved identity remains VERIFY |

The historical aliases remain protected:

```text
pad-bars-expanded -> editing
skillchain        -> rules
xiv_config        -> configuration
busy              -> request/notification coordination
```

Dynamic or unknown provider identities are not converted into failures. The review queue remains preserved as historical evidence, while the identified response-008 relationships are now incorporated into the static caller graph.

**S02 acceptance:** PASS, with dynamic provider availability retained as R04/R05 runtime verification where applicable.

## S03 — Pointer and keyboard interaction matrix

### Decision: STATICALLY CLOSED; POINTER-ONLY OPERATIONS REMAIN NON-EMULATED

The interaction ownership matrix is reconciled as follows:

| Interaction | Owner | Static result |
|---|---|---|
| Physical gamepad capture in Pad Bars | `pad-bars` | Existing legacy owner preserved |
| Pad Bars icon-picker navigation | `pad-bars` editor module | Deferred editor ownership preserved |
| Horizontal target cycling | `target-cycle-xiv` | Existing controller ownership preserved |
| Enemy Info Start/Menu/Options handling | `xiv-enemy-info` | Existing conditional ownership preserved |
| HUD Toggles configured chat shortcut | `xiv-hud-toggles` | Existing owner preserved; no whole-mod disable |
| Hotbars keyboard binding | `hotbars-xiv` | Keyboard ownership identified and preserved |
| `binds.set` | Owning package that registers the binding | Registration ownership preserved |
| `binds.unset` | Same binding owner | Restoration/removal ownership preserved |
| Synthetic Escape in Pad Bars editor | `pad-bars` editor | Not transplanted into XIHQ launcher |
| Ordinary text entry | Native/focused-window path | Not replaced by physical gamepad emulation |
| Pointer-only editor operations | Existing owning mod | Remain pointer-only where no command/provider alternative exists |
| Future XIHQ launcher | `xihq-vana` only | No implementation in Phase 0A |

The one-controller-input/one-owner rule remains mandatory. Existing XIV controller behavior is not claimed by the future router merely because it is useful to XIHQ. Any future transfer must be explicit and reversible.

Vana’s blocked-event behavior is documented statically: later filters can receive an event whose blocked state is already set, and release handling requires separate recovery consideration. This is a runtime integration concern, not permission to add a router now.

**S03 acceptance:** PASS for static ownership and alternatives. Runtime handoff remains R06–R09.

## S04 — Native visibility and skin call mapping

### Decision: STATICALLY CLOSED; EXISTING OWNERS RETAINED

The native-operation map is reconciled using the following ownership model:

| Surface or operation | Owner | Classification |
|---|---|---|
| Existing XIV HUD visuals | Existing XIV owning mods | Mod-owned presentation |
| Existing native Vana windows | Vana Client | Native visibility/focus |
| Existing mod settings | Vana Client settings/mod manager | Native settings surface |
| Existing mod skins | Existing owning mod | Skin ownership retained |
| UI Skin palette, frames, control sprites | `xiv-ui-skin` | Existing skin owner |
| Status artwork replacement | `xiv-status-art` | Existing artwork owner |
| Buff Bar native-buff handling | `xiv-buff-bar` | Existing visibility owner with fallback |
| Future XIHQ launcher | `xihq-vana` | Future owner only; no implementation now |

Native references are classified as read/write operations rather than automatically being treated as visibility overrides. Dynamic helper definitions are linked to their callers where identified. Restoration paths remain owned by the original package.

Important preservation rules:

- Do not close or restyle unrelated native windows.
- Do not reset UI Skin resources.
- Do not reset Status Art resources.
- Preserve Buff Bar’s native fallback path.
- Preserve HUD Toggles restoration snapshots.
- Do not import another mod’s private restoration state into XIHQ.
- Do not add native overrides, HUD elements, textures, or runtime callbacks in Phase 0A.

**S04 acceptance:** PASS for static ownership and restoration mapping. Native focus, timing, artwork parity, and runtime fallback remain R09/R12.

## S05 — Remaining persistent-data formats

### Decision: STATICALLY CLOSED FOR PRESERVATION SCHEMAS; NO MIGRATION AUTHORIZED

The remaining package-specific formats are reconciled as preservation schemas. No values are read from or written to the user installation.

The following records are authoritative:

### Shared identity and namespace rules

Preserve separately:

- source repository folder,
- declared manifest identity,
- folder-derived identity,
- observed installed identity,
- observed loaded identity,
- historical provider identity,
- future destination identity.

The future core identity is:

```text
xihq-vana
```

The original storage namespaces are not reused by the future core.

### Pad Bars

Preserve:

```text
storage.account.bars[job][side][button]
storage.account.pbe_snapshots[job][snapshot_id]
```

Preserve exactly:

- source job keys,
- legacy sides `l1`, `r1`, `lt`, `rt`, `l1r1`, `l2r2`,
- button order `up`, `right`, `down`, `left`, `y`, `b`, `a`, `x`,
- exact slot names,
- ordered macro lines,
- icon metadata,
- generated-slot provenance,
- unknown fields,
- absent versus empty versus populated tables,
- snapshot identifiers as keys rather than compacted array positions.

The legacy `lt` and `rt` keys are not rewritten.

### Spell Groups

Preserve the character-scoped structure:

```text
storage.character.sg
storage.character.sg.orders[group_command + "|" + job_key]
storage.character.sg.off[group_command][entry_name]
```

Preserve:

- mode values,
- group command spelling,
- job-key representation,
- manual ordering,
- pruning state,
- unknown groups,
- unknown fields,
- character scope.

The 0.05-second follow interval is editor behavior, not evidence of a continuous gameplay loop.

### HUD Toggles

Preserve the restoration record:

```text
storage.account.xht_chat[character_id]
```

Observed fields include:

```text
w1
w2
w1min
w2min
w1forced
w2forced
```

This is restoration state, not disposable cache. It must not be deleted or imported into the future controller owner.

### Buff Bar

Preserve:

```text
storage.account.xbb.dx
storage.account.xbb.dy
```

These are drag deltas, not absolute coordinates. Effective position remains:

```text
configured base position + saved drag delta
```

The distinction must remain intact.

### Party List

Preserve owner-local records:

```text
storage.account.status_order
storage.account.status_hidden
```

The ordering and hidden lookup remain Party List-owned and are not collapsed into a shared global namespace.

### Remaining package records

The following preservation rules apply to all remaining owners:

- preserve unknown fields,
- preserve ordering where behavior depends on ordering,
- preserve exact command and macro text,
- preserve empty, absent, and populated states distinctly,
- preserve legacy aliases,
- preserve configured values independently from manifest defaults,
- do not clamp imported values to a narrower UI choice range,
- preserve file-backed state not represented by the expression scan,
- keep incompatible or uncertain records in a review queue,
- do not execute imported commands,
- do not generate replacement bindings automatically.

**S05 acceptance:** PASS for static schema and preservation requirements. Actual user values, installed namespaces, and migration behavior remain R01/R02/R11 runtime or later authorized work.

## S06 — Evidence completion

### Decision: PASS; PHASE 0A STATIC ACCEPTANCE GRANTED

The completed evidence set is reconciled as follows:

| Evidence | Result |
|---|---:|
| Tracked XIV objects | 4201 |
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Bundle containers | 49 |
| Lua syntax passes | 355/355 |
| Asset candidates | 3937 |
| PNG structural passes | 3667 |
| Duplicate asset groups | 612 |
| Protected divergent bundles | 5 |
| Declared settings | 158 |
| Numeric setting review candidates | 14 |
| Declared command names | 41 |
| Command-owner relationships | 42 |
| Declared command collisions | 1: `buffs` |
| Provider candidates | 65 |
| Consumer candidates | 71 |
| Asset occurrences dispositioned | 87 |
| Generated review queue | 75 |
| Completion validator tests | 18/18 |
| Supplementary checks | PASS |
| Android tested | NO |
| Archive created | NO |
| Bundles regenerated | NO |
| Migration written | NO |

The historical reports remain immutable. The original review queue remains preserved. The only declared command collision remains `buffs`; it must not be executed to test ownership.

The following are static acceptance decisions:

```text
S01 = PASS_WITH_RUNTIME_ACTIVATION_VERIFY
S02 = PASS_WITH_DYNAMIC_PROVIDER_VERIFY
S03 = PASS_WITH_RUNTIME_HANDOFF_VERIFY
S04 = PASS_WITH_NATIVE_RUNTIME_VERIFY
S05 = PASS_WITH_NO_MIGRATION_WRITTEN
S06 = PASS
```

## Final Phase 0A decision

```text
PHASE_0A_STATIC_ACCEPTED
```

This decision means:

- Parts 1, 2, 2A, 3A, and 3B remain accepted.
- S01–S06 are statically reconciled.
- R01–R15 remain explicit runtime-only VERIFY items.
- B01–B05 remain protected embedded behavior baselines.
- No loose source is automatically promoted over a divergent embedded module.
- No runtime mod code was written.
- No probe archive was created.
- No Android installation was changed.
- No migration data was written.
- No bundle was regenerated.
- Phase 0B remains not started.
- Phase 0B still requires Adam’s explicit authorization.

## Runtime-only VERIFY register retained

| ID | Question | Earliest appropriate validation |
|---|---|---|
| R01 | Actual installed and loaded mod identities | Authorized passive observation |
| R02 | Actual granted permissions and suspended state | Authorized passive observation |
| R03 | Effective module activation and staggered readiness | Authorized passive observation |
| R04 | Historical provider availability | Authorized passive observation |
| R05 | Current `buffs` command ownership | Non-executing runtime evidence |
| R06 | Controller connection and transition delivery | Authorized controller validation |
| R07 | Simultaneous and staggered trigger delivery | Authorized controller validation |
| R08 | Focus, disconnect and blocked-release recovery | Authorized integration proof |
| R09 | Native-window focus and input handoff | Authorized native integration proof |
| R10 | Concrete future archive installation | Authorized package acceptance |
| R11 | Actual configured values and legacy user data | Approved backup or supported observation |
| R12 | Native fallback timing and artwork parity | Authorized visual comparison |
| R13 | Runtime callback, memory and thermal costs | Authorized performance comparison |
| R14 | Client and server action acceptance | Authorized gameplay proof |
| R15 | Classic Lite capability differences | Authorized fallback testing |

These items do not block static Phase 0A acceptance and do not authorize Phase 0B.

---

# Repository file: `chat history/009-astra-response-2026-12-19-phase-0a-final-static-reconciliation.md`

````markdown
# XIHQ Vana — Response 009 — Phase 0A final static reconciliation

Date: 2026-12-19

## Continuing

Continuing Phase 0A final static reconciliation and acceptance, S01–S06.

## Decision

Phase 0A static acceptance is granted.

S01–S06 are statically reconciled. R01–R15 remain runtime-only VERIFY items. B01–B05 remain protected embedded behavior baselines. Phase 0B has not started and remains unauthorized.

## S01 — Effective-source reachability

Status: PASS_WITH_RUNTIME_ACTIVATION_VERIFY

Embedded M18 loaders remain the protected effective-source candidates. Shadowed loose copies are excluded from effective-source duplication counts. The standalone Config HUD helper remains a conditional/deferred candidate because physical presence does not establish loading. Pad Bars icon-picker work remains a deferred editor feature. Loose tooltip candidates without an import or execution path remain unreferenced comparison sources or unresolved static candidates.

No loose source replaces a divergent embedded B01–B05 module automatically.

## S02 — Provider caller graph

Status: PASS_WITH_DYNAMIC_PROVIDER_VERIFY

The static graph records callers, historical aliases, service names, and dynamic requests separately.

Protected historical aliases:

- `pad-bars-expanded` -> `editing`
- `skillchain` -> `rules`
- `xiv_config` -> `configuration`
- `busy` -> request/notification coordination

Additional static relationships include Suggestions requests for `skillchain/weapon_skills`, `skillchain/facts`, and `timers/effects_on`, plus Party List requests for `target-bar-xiv/casts_for` and `target-bar-xiv/cast`.

Runtime provider availability remains VERIFY.

## S03 — Pointer and keyboard interaction matrix

Status: PASS_WITH_RUNTIME_HANDOFF_VERIFY

Existing controller and keyboard owners remain unchanged. Hotbars XIV owns its keyboard binding implementation. Pad Bars retains its editor and synthetic Escape behavior. Pointer-only operations are not automatically emulated. Future XIHQ ownership requires an explicit transfer and one-input/one-owner enforcement.

## S04 — Native visibility and skin call mapping

Status: PASS_WITH_NATIVE_RUNTIME_VERIFY

Existing XIV visual owners, Vana native windows, UI Skin, Status Art, Buff Bar, and HUD Toggles retain their ownership. Dynamic `ui.native` references are not automatically classified as visibility overrides. Existing restoration paths remain with their owning packages.

No native override, HUD element, texture, or resource reset is added.

## S05 — Remaining persistent-data formats

Status: PASS_WITH_NO_MIGRATION_WRITTEN

The static schemas for Pad Bars, Spell Groups, HUD Toggles, Buff Bar, Party List, shared identity, and owner-specific records are complete for preservation planning.

Preserve:

- exact namespaces and aliases,
- exact keys and ordering,
- unknown fields,
- empty/absent/populated distinctions,
- generated-slot provenance,
- restoration snapshots,
- drag deltas,
- owner-local status preferences,
- exact command and macro text.

No migration data is written.

## S06 — Evidence completion

Status: PASS

The previously executed validation remains accepted:

- Part 2: 24 regression tests, Lua syntax 355/355.
- Part 2A: exit 0, Lua syntax 355, PNG failures 0, duplicate asset groups 612.
- Part 3A: self-test 24 tests, full run exit 0, mechanical collection passed.
- Completion review 008: 18 tests, supplementary checks passed.

Historical generated reports remain immutable.

## Final decision

`PHASE_0A_STATIC_ACCEPTED`

No Android runtime test, package build, archive creation, migration write, bundle regeneration, or installation change occurred.

Phase 0B is not started and requires explicit authorization.

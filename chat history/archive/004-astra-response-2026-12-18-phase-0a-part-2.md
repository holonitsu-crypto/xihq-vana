# XIHQ Vana — Phase 0A Part 2 — Bundle integrity and source verification

**Continuing:** Step 1 — 🔄 Phase 0A: Complete source and dependency audit.
**Deliverable:** Verified source inventories, dependencies, executable module paths, asset integrity, packaging constraints and regression evidence.
**This reply:** Reconciliation of the existing collector results, investigation of all five reported M18 discrepancies, new source findings, audit documents and an extended offline validator.
**Status:** 🔄 Phase 0A remains in progress. Phase 0B is not started.

Date: 2026-12-18  
Repository: `holonitsu-crypto/xihq-vana`  
Specification: Plan v1.0  
Authorized scope: Phase 0 only  
Installable package: None

---

# 1. Executive findings

The existing collector has already been executed successfully. Its results are available in the repository.

There is no reason to repeat Phase 0A Part 1 or request the information that blocked response 003.

The most important discovery in this installment is that **the five reported M18 differences are not merely formatting differences. They include actual differences in gameplay-related data processing, HUD fallback behavior and displayed artwork.**

In particular:

| Finding | Result |
|---|---|
| Existing collector execution | PASS — previously executed |
| Pinned full XIV commit | Identified |
| Tracked objects | 4,201 |
| Parsed manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Asset candidates | 3,937 |
| Reported bundle differences | 5 |
| `ui.native` permission count | 11, not 12 |
| Focus native fallback discrepancy | SOURCE confirmed |
| Target Bar native fallback discrepancy | SOURCE confirmed |
| Target Bar spell provenance discrepancy | SOURCE confirmed |
| Target Bar Threnody artwork discrepancy | SOURCE confirmed |
| Party List status artwork discrepancy | SOURCE confirmed |
| Complete semantic audit | Not finished |
| New validator execution | Not performed |
| Android validation | Not performed |

**Engineering decision:** Do not automatically regenerate the existing M18 bundles from the loose Lua files. That could introduce unintended behavior and visual changes before integration has even begun.

The effective bundled implementation must first be recorded as the compatibility baseline.

---

# 2. Mandatory reading and evidence coverage

## 2.1 Project documents

The following project documents were retrieved and reviewed:

| Document | Result |
|---|---|
| `START-HERE.md` | Read |
| `PROJECT-STATE.md` | Read |
| `chat history/xihq-vana-port-plan-v1.0.md` | Reviewed across overlapping sections |
| `chat history/001-astra-response-2026-12-18-preparation.md` | Read, including the previously inaccessible ending |
| `chat history/002-astra-response-2026-12-18-phase-0a-part-1.md` | Read |
| `chat history/003-astra-response-2026-12-18-phase-0a-intake-blocked.md` | Read |
| `chat history/README.md` | Read |
| `port/phase-0/AUDIT-PROGRESS.md` | Read |
| `port/phase-0/MOD-INVENTORY.md` | Read |
| `port/phase-0/MOD-OWNERSHIP.md` | Read |
| `port/phase-0/CONTROLLER-CONFLICTS.md` | Read |
| `port/phase-0/COMMAND-CONFLICTS.md` | Read |
| `port/phase-0/MOD-DEPENDENCIES.md` | Read |
| `port/phase-0/PERFORMANCE-AUDIT.md` | Read |
| `port/phase-0/SOURCE-REVISION.txt` | Read |
| `port/phase-0/tools/audit.py` | Read |
| `port/phase-0/tests/regression/mod-identities.json` | Read |
| `port/phase-0/tests/regression/controller-inputs.json` | Read |
| `port/reference-screenshots/README.md` | Read |
| `port/reference-screenshots/2026-12-18-current-setup-commands.jpg` | Inspected |
| `port/reference-screenshots/2026-12-18-current-setup-chat.jpg` | Inspected |

Both reference screenshots were accessible.

The preferred arrangement is preserved:

- Party presentation at upper left.
- Target presentation at upper center.
- Enemy information adjacent to the target.
- Minimap at upper right.
- Existing controller diamonds at lower center.
- Player gauges below the controller diamonds.
- Chat at lower left when visible.
- Buff maintenance at lower right.

No alternative layout is proposed.

## 2.2 Generated reports

Report directory:

`port/phase-0/phase-0a-e698ed5-report/`

| File | Accessibility and review |
|---|---|
| `summary.json` | Read in full |
| `tree.json` | Accessible; partial inspection |
| `assets.json` | Accessible; partial inspection and targeted lookups |
| `lua-files.json` | Accessible; partial inspection |
| `manifests.json` | Accessible; partial inspection |
| `bundles.json` | Accessible; targeted review of reported differences |
| `source-candidates.json` | Accessible; partial inspection |
| `command-registrations.json` | Accessible; partial inspection |
| `commands.json` | Accessible; partial inspection |
| `providers.json` | Accessible; partial inspection |
| `consumers.json` | Accessible; partial inspection |
| `imports.json` | Accessible; partial inspection |

The large generated reports include:

- `tree.json`: 29,409 reported lines.
- `assets.json`: 27,561 reported lines.
- `source-candidates.json`: 24,182 reported lines.
- `manifests.json`: 1,961 reported lines.
- `lua-files.json`: 1,612 reported lines.
- `imports.json`: 1,517 reported lines.
- `bundles.json`: 1,002 reported lines.

I cannot honestly certify that every individual record in these reports has been manually read and semantically verified in this installment.

Consequently, the exhaustive review requirement remains open. The new validator below is designed to process the reports mechanically in their entirety, but its execution and subsequent semantic review are still required.

## 2.3 Access failures

The following directory requests returned access errors:

https://github.com/holonitsu-crypto/xihq-vana/tree/main/chat%20history

https://api.github.com/repos/holonitsu-crypto/xihq-vana/git/trees/main?recursive=1

https://github.com/holonitsu-crypto/xihq-vana/tree/main/port/phase-0/tests/regression

The current `START-HERE.md` explicitly provides a verified chat-history listing and instructs continuation if enumeration fails.

I therefore use its verified sequence through response 003.

The next response number is **004**.

I have not treated directory access failures as evidence that additional files do not exist.

## 2.4 Execution capabilities

I cannot directly commit to GitHub, execute the supplied Python or Lua validation programs, build verified archives, or run Vana on the Android device from this conversation.

The files and commands below are provided for reproducible offline execution. Previously executed results are distinguished from new, unexecuted checks.

---

# 3. Project-state reconciliation

## 3.1 Collector execution discrepancy

Several existing files contain outdated statements.

| File | Existing statement | Current evidence |
|---|---|---|
| `PROJECT-STATE.md` | Collector not executed | Outdated |
| `START-HERE.md` status summary | Collector execution remaining | Outdated |
| `START-HERE.md` reading instructions | Collector executed | Correct |
| `AUDIT-PROGRESS.md` appended validation section | Collector executed | Correct |
| `SOURCE-REVISION.txt` | Offline tests false | Outdated for Part 1 |
| Response 002 | Collector not executed | Historically correct |
| Response 003 | Phase 0A pending | Superseded |

The primary evidence is:

`port/phase-0/phase-0a-e698ed5-report/summary.json`

Together with:

`port/phase-0/AUDIT-PROGRESS.md`

The appropriate interpretation is:

```text
Part 1 collector self-test:
    PASS — previously executed

Part 1 mechanical inventory:
    PASS — previously executed

Part 1 bundle comparisons:
    5 warnings

Complete semantic source audit:
    NOT COMPLETE

New Part 2 validator:
    NOT YET EXECUTED

Lua execution validation:
    NOT YET PERFORMED

Android validation:
    NOT YET PERFORMED
```

## 3.2 Permission-count discrepancy

`MOD-INVENTORY.md` reports 12 packages requesting `ui.native`.

The existing regression fixture and generated collector report establish a count of 11.

The 11 packages are:

| # | Folder |
|---:|---|
| 1 | `focus-target-xiv` |
| 2 | `hotbars-xiv` |
| 3 | `suggestions` |
| 4 | `target-bar-xiv` |
| 5 | `xiv-buff-bar` |
| 6 | `xiv-cast-bar` |
| 7 | `xiv-exp-bar` |
| 8 | `xiv-hud-toggles` |
| 9 | `xiv-party-list` |
| 10 | `xiv-status-art` |
| 11 | `xiv-ui-skin` |

Corrected totals:

| Requested permission | Packages |
|---|---:|
| `ui.native` | 11 |
| `actions` | 10 |
| `input.capture` | 4 |
| `automation` | 1 |
| `packets.read` | 1 |
| No requested permissions | 5 |

The five packages without requested permissions are:

- `player-bars-xiv`
- `timers`
- `xiv-config`
- `xiv-parser`
- `xiv-skillchain`

These are manifest requests, not Android grants.

A package having no explicit requested permissions is not proof that it performs no gameplay observation, rendering, storage or inter-mod communication.

---

# 4. Pinned source baseline

## 4.1 XIV collection

Repository:

https://github.com/erburnhot4-commits/vana-xiv-mods

Original short pin:

```text
e698ed5
```

Resolved full commit recorded by the existing collector:

```text
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd
```

The full commit should now be recorded in machine-readable audit metadata.

The original short pin remains valid as the human-readable reference.

## 4.2 Vana Client

Repository:

https://github.com/arusiasotto/vana-client

Pinned commit:

```text
de46e1bda5281aa517f2bc3fcc7e24f96da3c668
```

No branch-head substitution has been made.

## 4.3 Manifest implementation

Inspected source:

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1bda5281aa517f2bc3fcc7e24f96da3c668/crates/vana-client/src/client/lua/manifest.rs

The inspected implementation confirms:

- TOML manifests.
- Default entry filename `init.lua`.
- Default manifest API value 1.
- Default version `0.0.0` where omitted.
- Empty default requested-permission collection.
- Default lobby flag false.
- Declared settings and command descriptions are separate structures.
- Settings may include type, default, label, help, scope and numeric constraints.

The client implementation must remain authoritative over the preliminary illustrative repository layout in response 001.

Do not use `mod.json` as the package manifest.

---

# 5. Existing mechanical inventory assessment

## 5.1 Inventory totals

The existing collector reported:

```text
Tracked objects:             4201
Manifest files:                24
Physical Lua files:           230
Asset candidates:            3937
Embedded module candidates:   125
Mechanical errors:              0
Bundle comparison warnings:    5
```

The following accounting is useful:

```text
4201 - 230 - 3937 - 24 = 10
```

There are ten remaining tracked objects outside those three reported categories, assuming the categories are disjoint as implemented by the collector.

They are not automatically classified as unnecessary files.

The new validator inventories the remaining category explicitly.

## 5.2 Existing collector limitations

The existing `audit.py` is an appropriate initial inventory collector.

However, its output is intentionally not sufficient for declaring the semantic audit complete.

Important limitations include:

1. Pattern detection operates primarily on individual source lines.
2. Several categories detect references rather than actual registrations.
3. Loose and embedded modules are both scanned.
4. Duplicate or shadowed sources can inflate behavioral counts.
5. Initial import lists may contain module names that do not appear as literal `require` calls.
6. Computed provider names are not exhaustively resolved.
7. Computed commands are not exhaustively resolved.
8. Asset candidates are identified by exclusion.
9. Asset bytes are not comprehensively decoded or validated.
10. Bundle source equality does not prove successful runtime loading.
11. Manifest presence does not establish installation identity.
12. Candidate absence does not establish behavioral absence.
13. Runtime permission grants remain unknown.
14. The collector does not execute Lua.

One important example:

```text
gamepad_filter candidates: 7
verified handler records:   5
capture manifests:          4
```

These numbers describe different things.

Do not infer seven independent active controller filters without inspecting their definitions, references, registration conditions and execution paths.

## 5.3 Existing candidate counts

These are the mechanical candidate counts from the generated report:

| Category | Count |
|---|---:|
| Action references | 68 |
| Asset references | 2,828 |
| Command registration references | 20 |
| Deferred timer references | 14 |
| Dynamic Lua references | 46 |
| Frame references | 15 |
| Gamepad filter references | 7 |
| Gamepad snapshot references | 4 |
| HUD references | 271 |
| Inter-mod event references | 2 |
| Module loading references | 365 |
| Native skin references | 8 |
| Native UI references | 65 |
| Pointer references | 368 |
| Provider consumer references | 93 |
| Provider registration references | 65 |
| Recurring timer references | 47 |
| Settings references | 205 |
| Storage references | 345 |

The collector's keyboard category did not produce a reported positive count.

That is not yet proof that there are no keyboard-supported or keyboard-dependent interactions.

---

# 6. M18 executable-source investigation

## 6.1 Why these differences matter

The initial audit correctly identified that the M18 mechanism stores Lua module source inside generated Lua files.

The important distinction is:

```text
Loose source available in Git:
    Does not necessarily execute.

Embedded source installed by M18:
    Can take precedence over the loose source.

A matching filename:
    Does not establish matching implementation.

A matching version string:
    Does not establish matching implementation.
```

The current source contains five reported exceptions to loose-versus-embedded equality.

All five have been investigated at the source level in this installment.

## 6.2 Confirmed loader structure

Inspected entry points:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/init.lua

These entry points establish the following structure:

1. Register startup status.
2. Retain the original module-loading function.
3. Allocate embedded-source, module-cache and loading-state tables.
4. Read generated source chunks.
5. Install module source under its logical name.
6. Replace module resolution with an embedded-source-aware implementation.
7. Preload registered startup modules.
8. Execute the package entry body.
9. Mark startup ready after initialization.

The embedded loader checks its module cache before resolving a source.

When a bundled source exists, the embedded implementation takes precedence.

When a bundled source is absent, the original loader is available as fallback.

This makes the effective module identity a combination of:

```text
Package identity
+
Logical module name
+
Installed embedded source
+
Loader behavior
```

A repository path alone is insufficient.

## 6.3 Startup timing

The inspected entry points use a deterministic package-dependent startup stagger.

The stagger formula permits a nominal initial delay ranging from zero through 2.3 seconds.

Additional yielding occurs during chunk loading and module initialization.

Consequently:

- An installed package may not yet be ready.
- A loaded package may not yet expose all final services.
- A missing service immediately after startup is not necessarily a permanent compatibility failure.
- A simple fixed 2.3-second timeout is insufficient to prove initialization failure.

This reinforces C14.

The eventual passive probe must distinguish:

```text
NOT_INSTALLED
INSTALLED
LOADING
READY
FAILED
SUSPENDED
INCOMPATIBLE
UNSUPPORTED
UNKNOWN
```

This does not authorize implementing the passive probe yet.

## 6.4 Additional loader caveat

The inspected startup code explicitly handles failures during its protected preload loop.

However, some earlier chunk-reading and installation failures occur before that loop.

Therefore, the startup-status service alone must not be assumed to report every possible initialization failure correctly.

Future diagnostics should correlate readiness with host-reported errors and suspension state where available.

Classification: SOURCE-derived risk; runtime behavior VERIFY.

---

# 7. M18 discrepancy register

## 7.1 Summary

| ID | Package | Embedded module | Difference |
|---|---|---|---|
| B01 | `focus-target-xiv` | `src.xiv` | Native fallback timing |
| B02 | `target-bar-xiv` | `src.xiv` | Native fallback timing and status artwork interface |
| B03 | `target-bar-xiv` | `src.combat` | Spell provenance tracking |
| B04 | `target-bar-xiv` | `src.status_png` | Element-specific Threnody artwork |
| B05 | `xiv-party-list` | `src.status_png` | Status icon mapping changes |

These are packaging and compatibility differences.

They should not automatically be called defects in the existing installation.

The currently preferred installation may depend on the embedded behavior.

---

## 7.2 B01 — Focus and Last Target native fallback

Embedded source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/_m18_01.lua

Loose source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/src/xiv.lua

Entry point:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/init.lua

### Confirmed difference

The embedded native-visibility helper immediately changes a requested hide operation into a reveal operation when its active renderer is incomplete.

The loose implementation contains additional state that tracks how long the renderer remains incomplete.

It permits a delay of approximately 0.5 seconds before applying that fallback.

### Behavioral consequence

These implementations are not equivalent.

An automatic rebuild from the loose source could change:

- Native fallback timing.
- Temporary native visibility.
- Behavior during incomplete custom HUD rendering.
- Potential transient visual overlap.
- Recovery from stalled rendering.

The presence of different helper implementations is confirmed.

Whether this difference is reached during ordinary Focus rendering requires additional verification because the entry point also performs direct HUD mutations.

### Effective baseline

Preserve:

```text
focus-target-xiv/_m18_01.lua
    ::src.xiv
```

Do not introduce the loose fallback-delay behavior by accident.

### Future regression cases

- Ordinary focus acquisition.
- Focus lost.
- Last-target selection.
- Missing target entity.
- Zone transition.
- Incomplete custom rendering.
- Native focus fallback.
- Repeated settings changes.

Status: SOURCE confirmed; runtime effect VERIFY.

---

## 7.3 B02 — Target Bar native fallback and status presentation

Embedded source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_10.lua

Loose source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/src/xiv.lua

### Difference 1 — Native fallback

The embedded helper forces native visibility when the active renderer is incomplete.

The loose helper introduces per-piece stall timing with a 0.5-second threshold.

The target entry point additionally invokes native visibility management during:

- Initialization.
- Target presentation.
- Target loss.
- Zone changes.
- Login and logout handling.
- Enablement changes.

This makes the discrepancy relevant to an actively used rendering path.

### Difference 2 — Status artwork lookup

The embedded renderer supplies a status identifier to the artwork lookup.

The loose renderer additionally supplies the originating spell, where available.

This is a coordinated implementation difference with B03 and B04.

### Important engineering conclusion

Do not treat the three Target Bar mismatches as three independent cosmetic changes.

They form a related implementation group:

```text
Combat observation
        |
Source spell identification
        |
Status presentation row
        |
Status-art lookup
        |
Displayed status artwork
```

Replacing only one of these components may produce an incomplete implementation.

### Effective baseline

Preserve:

```text
target-bar-xiv/_m18_10.lua
    ::src.xiv
```

Status: SOURCE confirmed.

---

## 7.4 B03 — Target Bar combat observation

Embedded source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_11.lua

Loose source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/src/combat.lua

### Confirmed difference

The loose combat module maintains additional spell-source state.

The embedded module's initial combat state does not include that additional source table.

The loose implementation also supplies spell provenance in effect rows in several processing paths.

Additional cleanup appears in its zone-change and expiry processing.

### Consequences

Automatically substituting the loose combat implementation could change:

- Effect-row contents.
- Status provenance availability.
- Retained per-entity state.
- Cleanup work.
- Memory use.
- Artwork-selection behavior.

There is no basis yet for calling the additional state a measured performance problem.

It is a distinct implementation with potentially different recurring work.

### Existing embedded recurring work

The embedded combat module includes:

| Work | Configuration |
|---|---|
| Off-target effects reconciliation | Every 0.25 seconds |
| Cached provider result refresh eligibility | Approximately 0.2 seconds |
| Periodic cleanup | Every 1 second |
| Party snapshot refresh eligibility | Approximately 0.1 seconds |
| Maximum reconciliation selections per callback | 8 |

The reconciliation callback creates and sorts a collection of fallback entity IDs before processing a bounded number of entries.

The bound of eight limits selected reconciliation operations.

It does not limit the initial enumeration and sorting of all fallback entity identifiers.

### Performance implication

A future performance review must distinguish:

```text
Number of provider calls
Number of tracked entities
Number of effect rows
Number of cache entries
Number of cleanup operations
Sorting work
```

Do not incorrectly characterize the entire callback as constant-time simply because individual provider selections are capped.

### Effective baseline

Preserve:

```text
target-bar-xiv/_m18_11.lua
    ::src.combat
```

Status: SOURCE confirmed; performance impact VERIFY.

---

## 7.5 B04 — Target Bar Threnody artwork

Embedded source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_12.lua

Loose source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/src/status_png.lua

### Confirmed difference

The embedded status-art lookup uses the status identifier.

For status 217, the embedded table maps to:

```text
215431
```

The corresponding generated path is:

```text
img/status/215431.png
```

The loose implementation contains additional logic to select element-specific artwork when the source spell is available.

The inspected loose table includes:

| Element | Candidate artwork identifier |
|---|---:|
| Fire | 621 |
| Ice | 1702 |
| Wind | 685 |
| Earth | 5025 |
| Lightning | 576 |
| Water | 431 |
| Light | 3135 |
| Dark | 3136 |

The loose implementation also retains generic fallback behavior when an appropriate spell-specific selection cannot be established.

### Integration consequence

An automatic regeneration of all loose Target Bar sources could visibly change Threnody presentation.

That would violate the visual preservation rule if performed silently.

### Required future decision

The integrated project must first preserve the actual bundled baseline.

Element-specific artwork may be considered separately only if:

1. The originating spell is reliably available.
2. All corresponding assets are verified.
3. The presentation is deliberately approved.
4. Missing spell information falls back correctly.
5. Performance is acceptable.

No such change is implemented here.

### Effective baseline

Preserve:

```text
target-bar-xiv/_m18_12.lua
    ::src.status_png
```

Status: SOURCE confirmed.

---

## 7.6 B05 — Party List status artwork

Embedded source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/_m18_02.lua

Loose source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/src/status_png.lua

### Confirmed mapping differences

| Status ID | Embedded artwork | Loose artwork |
|---:|---:|---:|
| 110 | 215567 | 214833 |
| 294 | No replacement entry | 229047 |

The embedded and loose modules therefore do not present identical artwork.

The existing generated asset inventory contains all three corresponding Party List files:

```text
xiv-party-list/img/status/215567.png
xiv-party-list/img/status/214833.png
xiv-party-list/img/status/229047.png
```

Asset presence alone does not determine which artwork executes.

### Important distinction

For status 294, an absent embedded lookup entry need not mean that no icon appears.

The caller can use native fallback artwork.

The loose implementation instead specifies replacement artwork.

### Why this is particularly important

The two status modules have the same reported number of source lines.

A validator checking only:

- File existence.
- Module existence.
- Line counts.
- Manifest version.

could fail to notice this change.

Content hashing and semantic mapping comparison are both necessary.

### Confirmed execution path

The Party List entry point installs `_m18_02`.

Its embedded shared renderer imports the status artwork module.

The status artwork module does not need to appear independently in the startup preload list to be reachable.

This demonstrates why direct startup-import enumeration alone is insufficient.

### Effective baseline

Preserve:

```text
xiv-party-list/_m18_02.lua
    ::src.status_png
```

Status: SOURCE confirmed.

---

# 8. New audit findings A07–A15

These supplement A01–A06 from Part 1.

| ID | Finding | Classification |
|---|---|---|
| A07 | Part 1 `ui.native` count must be corrected from 12 to 11 | FIXTURE / REPORT |
| A08 | Focus embedded and loose native fallback timing differs | SOURCE |
| A09 | Target Bar embedded and loose native fallback timing differs | SOURCE |
| A10 | Target Bar loose combat module contains additional spell provenance state | SOURCE |
| A11 | Target Bar loose status-art lookup supports spell-dependent Threnody selection | SOURCE |
| A12 | Party List status 110 selects different artwork across source variants | SOURCE |
| A13 | Party List status 294 is mapped only in the inspected loose variant | SOURCE |
| A14 | M18 startup preload lists do not enumerate every transitively reachable module | SOURCE |
| A15 | Target Bar off-target polling limits selected requests but still enumerates and sorts fallback IDs | SOURCE |

No previously registered conflict is marked resolved merely because its cause is now better understood.

In particular, C12 remains open until the effective-source baseline, rebuild policy and executable validation have been established.

---

# 9. Source evidence register

All XIV paths below refer to:

`e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`

The short revision used in the project's raw links remains `e698ed5`.

| Evidence | Package-relative source |
|---|---|
| Focus embedded loader | `focus-target-xiv/init.lua` |
| Focus effective shared helper | `focus-target-xiv/_m18_01.lua` |
| Focus alternative helper | `focus-target-xiv/src/xiv.lua` |
| Target Bar embedded loader | `target-bar-xiv/init.lua` |
| Target Bar effective renderer | `target-bar-xiv/_m18_10.lua` |
| Target Bar alternative renderer | `target-bar-xiv/src/xiv.lua` |
| Target Bar effective combat module | `target-bar-xiv/_m18_11.lua` |
| Target Bar alternative combat module | `target-bar-xiv/src/combat.lua` |
| Target Bar effective artwork module | `target-bar-xiv/_m18_12.lua` |
| Target Bar alternative artwork module | `target-bar-xiv/src/status_png.lua` |
| Party List embedded loader | `xiv-party-list/init.lua` |
| Party List effective shared renderer | `xiv-party-list/_m18_01.lua` |
| Party List effective artwork module | `xiv-party-list/_m18_02.lua` |
| Party List alternative artwork module | `xiv-party-list/src/status_png.lua` |

Generated evidence:

```text
port/phase-0/phase-0a-e698ed5-report/summary.json
port/phase-0/phase-0a-e698ed5-report/bundles.json
port/phase-0/phase-0a-e698ed5-report/assets.json
port/phase-0/phase-0a-e698ed5-report/lua-files.json
port/phase-0/tests/regression/mod-identities.json
```

Vana source inspected in this installment:

```text
de46e1bda5281aa517f2bc3fcc7e24f96da3c668
crates/vana-client/src/client/lua/manifest.rs
```

---

# 10. Engineering decision — effective source precedence

## 10.1 Baseline selection

Use the implementation that the inspected package loader actually selects.

For the five differing modules, the source-preservation baseline is the embedded implementation.

This is a compatibility baseline, not a permanent decision that the loose implementation is inferior.

## 10.2 Prohibited automatic changes

Do not:

- Automatically overwrite embedded modules with loose sources.
- Automatically overwrite loose sources with embedded modules.
- Delete either variant.
- Treat a newer-looking comment as proof of preferred behavior.
- Remove artwork merely because it is not referenced by the currently effective lookup.
- Rebuild all 24 packages just to normalize their packaging.
- Modify a currently installed companion mod.

## 10.3 Future companion adaptation procedure

For each companion eventually requiring a change:

1. Preserve both original variants.
2. Record the existing effective module hash.
3. Establish the intended behavior for every existing discrepancy.
4. Prepare an editable source corresponding to the approved baseline.
5. Make only the required adaptation.
6. Generate the intended bundled implementation.
7. Compare the generated module against the approved editable source.
8. Verify the actual loader path.
9. Validate Lua syntax.
10. Test startup, fallback and reload.
11. Compare the visual baseline.
12. Verify rollback before changing an existing installation.

No companion is modified during this installment.

---

# 11. Repository files

The following are complete files for the current audit installment.

They are development documentation and offline validation material only.

No files belong in the Android mod directory.

## 11.1 `port/phase-0/BUNDLE-DIVERGENCES.md`

```markdown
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
```

## 11.2 `port/phase-0/PACKAGING-AUDIT.md`

```markdown
# XIHQ Vana — Packaging audit

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: IN PROGRESS

## Source references

XIV:

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Vana:

de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Vana manifest implementation:

crates/vana-client/src/client/lua/manifest.rs

## Existing source inventory

Existing mechanical collection reported:

- 4201 tracked objects.
- 24 manifests.
- 230 physical Lua files.
- 3937 asset candidates.
- 125 embedded-module candidates.
- Five bundle-versus-loose source differences.
- No reported mechanical errors.

These are inventory results, not package acceptance results.

## Manifest baseline

Package manifest: mod.toml

Default entry: init.lua

Default manifest API: 1

The inspected client manifest implementation supports declared
permissions, settings and command descriptions.

An omitted mod identity can depend on the containing directory.

Repository-derived identity must not be confused with confirmed Android
installation identity.

Spell Groups uses main.lua as its recorded non-default entry.

All effective manifest paths require validation against the pinned Git
tree and the actual installer behavior.

## M18 packages

The inspected Focus, Target Bar and Party List entry points install
embedded logical modules before executing their main body.

Logical module resolution is not equivalent to reading the loose file
with the same module-derived path.

Important cases:

- Embedded module overrides loose implementation.
- Module cache can avoid repeated loading.
- A module may be loaded transitively.
- Startup imports need not list every reachable module.
- Missing embedded sources may reach the original module loader.
- Chunk installation precedes normal startup completion.

See BUNDLE-DIVERGENCES.md for the five known differences.

## Baseline preservation

Do not automatically rebuild the existing packages.

Do not remove loose sources after finding an embedded equivalent.

Do not remove bundled sources merely because a loose equivalent exists.

Do not discard dormant assets without reviewing generated mappings,
dynamic references, fallback behavior and redistribution rights.

## Required static checks

- [x] Existing mechanical collector executed.
- [x] Existing manifest count recorded.
- [x] Existing physical Lua inventory generated.
- [x] Existing generated-module candidates recorded.
- [x] Five reported differences identified.
- [x] Behavioral examples established for all five differences.
- [ ] Independent Part 2 validator executed.
- [ ] Every tracked blob reconciled against the pinned tree.
- [ ] Every asset candidate content hash recorded.
- [ ] PNG structural validation reviewed.
- [ ] Every physical Lua file syntax checked with Lua 5.4.
- [ ] Every extracted logical module syntax checked with Lua 5.4.
- [ ] Chunk lists reconciled.
- [ ] Dynamic imports reviewed.
- [ ] All required assets resolved.
- [ ] Manifest setting types verified against the client.
- [ ] Installer archive-root behavior inspected.
- [ ] Installed-directory identity behavior verified.
- [ ] Package attribution and redistribution rights reviewed.

## Development package acceptance

A future development archive must pass:

1. Manifest and API compatibility.
2. Correct identity.
3. Correct entry.
4. Permission review.
5. Lua 5.4 syntax.
6. Module resolution.
7. Effective bundled-source comparison.
8. Asset coverage.
9. Case-sensitive path validation.
10. Archive-root validation.
11. No unexpected executable or development files.
12. Settings migration safety.
13. Source revision identification.
14. Attribution.
15. Clean install and upgrade testing.
16. Rollback verification.

## Archive naming

The first intended development archive remains:

xihq-vana-0.1.0-probe1.zip

It belongs to the passive integration probe milestone.

No installable archive is produced during this audit installment.

## Unverified installer behavior

The precise Android ZIP importer implementation has not been fully
verified in this installment.

Do not infer the accepted ZIP root from a generic modding convention.

The archive layout must be verified before distribution.

## Execution and rollback

The Part 2 validator runs outside Android.

It reads Git objects and existing report files.

It does not modify the source repository or installed mods.

Generated validation output must be written to a new directory.

Rollback consists of deleting that newly generated validation directory.
```

## 11.3 `port/phase-0/ASSET-AUDIT.md`

```markdown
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
```

## 11.4 `port/phase-0/HUD-CONFLICTS.md`

```markdown
# XIHQ Vana — HUD and native ownership audit

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: IN PROGRESS

## Purpose

Identify overlapping visual responsibilities and native replacement
behavior without changing the existing Android setup.

## Visual baseline

The two existing reference screenshots establish the preferred
relationship between the lower-center controller diamonds and the
player gauges.

The controller diamonds are above the player gauges.

The conceptual region diagram in the engineering specification is not
a mandatory replacement layout.

The lower-left chat region and lower-right maintenance region must
remain usable.

## Inspected native ownership

### Focus and Last Target

Package: focus-target-xiv

Entry: init.lua

Native component: focus

The entry requests visibility management for the native focus
component.

The inspected embedded helper uses immediate native fallback when
its active renderer is incomplete.

The loose helper contains different stall timing.

The drawing path also includes direct HUD mutations.

Do not introduce another native focus owner.

### Target Bar

Package: target-bar-xiv

Entry: init.lua

Native component: target

The package manages native target visibility during startup,
presentation and relevant state transitions.

Its custom renderer manages staged presentation and recovery behavior.

The embedded native helper and loose native helper differ.

Do not add an independent target renderer or target visibility owner.

### Party List

Package: xiv-party-list

Entry: init.lua

Native component: party

The inspected presentation path conditions native suppression on
presentation completeness and member availability.

The existing implementation also registers detail refresh and frame
processing.

Preserve the existing fallback model.

Do not suppress native party presentation from XIHQ Core.

## Future ownership boundaries

| Component | Intended owner |
|---|---|
| Player gauges | player-bars-xiv |
| Player casting | xiv-cast-bar |
| Target | target-bar-xiv |
| Focus and last target | focus-target-xiv |
| Party and alliance | xiv-party-list |
| Status artwork | xiv-status-art |
| Global skin | xiv-ui-skin |
| Chat visibility | xiv-hud-toggles |
| Enemy details | xiv-enemy-info |
| Crossbar | Future integrated xihq-vana |
| HUD navigation | Future integrated xihq-vana |
| Protected interactive windows | Vana Client |

This table records architecture, not a completed source-verification
claim for every owner.

## Protected native windows

Do not use global interface hiding to implement custom navigation.

Do not use zero-opacity placement to simulate closing an interactive
native window.

Preserve native interaction ownership for inventory, equipment,
dialogs, confirmations, trade, shops, event choices and related
workflows.

Native controller handoff must be independently verified later.

## Open checks

- [ ] Complete native hide and reveal enumeration.
- [ ] Complete native placement enumeration.
- [ ] Complete native resource replacement enumeration.
- [ ] Complete native palette replacement enumeration.
- [ ] Complete custom HUD identifier inventory.
- [ ] Duplicate visibility-owner detection.
- [ ] Startup-failure behavior.
- [ ] Unload restoration.
- [ ] Zone-transition restoration.
- [ ] Missing-provider fallback.
- [ ] Chat reservation interactions.
- [ ] Crossbar label reservation.
- [ ] Alliance and minimap collision checks.
- [ ] Controller-accessible details.
- [ ] Native focus restoration.

## Current implementation impact

This document introduces no runtime code.

No existing mod, setting, native window, resource or shortcut is changed.
```

## 11.5 `port/phase-0/tests/regression/bundle-divergences.json`

```json
{
  "schema": 1,
  "project": "xihq-vana",
  "phase": "0A",
  "revision": "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd",
  "expected_embedded_candidates": 125,
  "expected_differences": 5,
  "automatic_reconciliation_allowed": false,
  "baseline": "embedded",
  "differences": [
    {
      "id": "B01",
      "owner": "focus-target-xiv",
      "bundle": "focus-target-xiv/_m18_01.lua",
      "module": "src.xiv",
      "loose": "focus-target-xiv/src/xiv.lua",
      "embedded_sha256": "ea148ba849338e4b9df2d6b44e2158f84abe8609c9837e7913c51455047112db",
      "classification": "native_fallback_timing",
      "preserve_embedded": true
    },
    {
      "id": "B02",
      "owner": "target-bar-xiv",
      "bundle": "target-bar-xiv/_m18_10.lua",
      "module": "src.xiv",
      "loose": "target-bar-xiv/src/xiv.lua",
      "embedded_sha256": "1794b1afdbf2d22e4ba6aa9c9de03229783f041562eda58fb59aa68c6bd8ac1b",
      "classification": "native_fallback_and_status_lookup",
      "preserve_embedded": true
    },
    {
      "id": "B03",
      "owner": "target-bar-xiv",
      "bundle": "target-bar-xiv/_m18_11.lua",
      "module": "src.combat",
      "loose": "target-bar-xiv/src/combat.lua",
      "embedded_sha256": "8087330dd0f189ccc2d34e8d8015c52bc6b726a3fc21b39f8d523bb4c544136e",
      "classification": "spell_provenance",
      "preserve_embedded": true
    },
    {
      "id": "B04",
      "owner": "target-bar-xiv",
      "bundle": "target-bar-xiv/_m18_12.lua",
      "module": "src.status_png",
      "loose": "target-bar-xiv/src/status_png.lua",
      "embedded_sha256": "bed8d9962aba6c99dd132d04e8edaa2df35920a826218c3a9c468cfd84c30a2a",
      "classification": "threnody_artwork",
      "preserve_embedded": true,
      "embedded_status_map": {
        "217": 215431
      }
    },
    {
      "id": "B05",
      "owner": "xiv-party-list",
      "bundle": "xiv-party-list/_m18_02.lua",
      "module": "src.status_png",
      "loose": "xiv-party-list/src/status_png.lua",
      "embedded_sha256": "d151410661b7310caf649e777b1137a9bb6c34ffae48dc236e959e9b6444dc01",
      "classification": "party_status_artwork",
      "preserve_embedded": true,
      "embedded_status_map": {
        "110": 215567,
        "294": null
      },
      "loose_status_map": {
        "110": 214833,
        "294": 229047
      }
    }
  ],
  "protected_assets": [
    "xiv-party-list/img/status/215567.png",
    "xiv-party-list/img/status/214833.png",
    "xiv-party-list/img/status/229047.png",
    "target-bar-xiv/img/status/215431.png"
  ],
  "alternative_target_artwork": [
    621,
    1702,
    685,
    5025,
    576,
    431,
    3135,
    3136
  ],
  "runtime_confirmed": false,
  "semantic_audit_complete": false
}
```

## 11.6 `port/phase-0/tools/verify_part2.py`

This is a new offline validator.

It supplements the existing collector rather than replacing it.

It uses:

- Python 3.11 or later.
- Git.
- The existing `audit.py` for compatible bundle extraction and normalization.
- Lua 5.4's compiler when supplied.

It does not execute mod Lua code.

It performs syntax checking through the Lua compiler only when the compiler option is supplied.

```python
#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A Part 2 offline verification.

Requirements:
    Python 3.11+
    Git
    Existing audit.py beside this file
    Existing Part 1 report
    Existing regression fixtures

Optional:
    Lua 5.4 compiler, supplied with --luac

This program never executes the mod Lua sources.
It never writes into the XIV source repository.
It refuses to overwrite an existing output directory.

A successful run establishes only the implemented mechanical checks.
It does not certify semantic completeness or Android compatibility.
"""

from __future__ import annotations

import argparse
import binascii
import collections
import difflib
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
import tomllib
import unicodedata

import audit


ROOT = Path(__file__).resolve().parents[1]

PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

DEFAULT_REPORT = ROOT / "phase-0a-e698ed5-report"

DIVERGENCES = (
    ROOT / "tests" / "regression" / "bundle-divergences.json"
)

IDENTITIES = ROOT / "tests" / "regression" / "mod-identities.json"

EXPECTED_COUNTS = {
    "tracked_objects": 4201,
    "manifest_count": 24,
    "lua_file_count": 230,
    "asset_candidate_count": 3937,
    "embedded_module_candidates": 125,
}

EXPECTED_PERMISSIONS = {
    "ui.native": 11,
    "actions": 10,
    "input.capture": 4,
    "automation": 1,
    "packets.read": 1,
}

REPORT_FILES = (
    "summary.json",
    "tree.json",
    "manifests.json",
    "lua-files.json",
    "assets.json",
    "bundles.json",
    "source-candidates.json",
    "command-registrations.json",
    "commands.json",
    "providers.json",
    "consumers.json",
    "imports.json",
)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"

STATUS_IDS = re.compile(
    r"\blocal\s+ids\s*=\s*\{(.*?)\}",
    re.DOTALL,
)

STATUS_PAIR = re.compile(
    r"\[\s*(\d+)\s*\]\s*=\s*(\d+)"
)

LIST_PATTERN = {
    name: re.compile(
        rf"\blocal\s+{name}\s*=\s*\{{(.*?)\}}",
        re.DOTALL,
    )
    for name in ("chunks", "imports")
}

QUOTED_VALUE = re.compile(
    r"""["']([^"']+)["']"""
)

REQUIRE_LITERAL = re.compile(
    r"""\brequire\s*(?:\(\s*)?["']([^"']+)["']"""
)

ASSET_LITERAL = re.compile(
    r"""["']([^"'\r\n]+\.(?:png|jpg|jpeg|webp|bmp|dds|ttf|otf|wav|ogg))["']""",
    re.IGNORECASE,
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json(path: Path, value) -> None:
    path.write_text(
        json.dumps(
            value,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            default=str,
        ) + "\n",
        encoding="utf-8",
    )


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(repo: Path, *args: str) -> bytes:
    environment = os.environ.copy()
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    environment["GIT_OPTIONAL_LOCKS"] = "0"

    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=environment,
        check=False,
    )

    if result.returncode:
        raise RuntimeError(
            result.stderr.decode("utf-8", errors="replace")
        )

    return result.stdout


def git_tree(repo: Path) -> list[dict]:
    resolved = git(
        repo,
        "rev-parse",
        "--verify",
        PIN + "^{commit}",
    ).decode("ascii").strip()

    require(resolved == PIN, "Pinned commit mismatch")

    raw = git(repo, "ls-tree", "-r", "-z", "-l", PIN)
    result = []

    for record in raw.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()

        result.append({
            "path": raw_path.decode("utf-8"),
            "mode": mode.decode("ascii"),
            "kind": kind.decode("ascii"),
            "git_oid": oid.decode("ascii"),
            "bytes": int(size) if size != b"-" else None,
        })

    return result


def read_git_blobs(repo: Path, entries: list[dict]):
    environment = os.environ.copy()
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    environment["GIT_OPTIONAL_LOCKS"] = "0"

    process = subprocess.Popen(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        env=environment,
    )

    if process.stdin is None or process.stdout is None:
        process.kill()
        process.wait()
        raise RuntimeError("Unable to initialize Git blob reader")

    try:
        for item in entries:
            oid = item["git_oid"]

            process.stdin.write(oid.encode("ascii") + b"\n")
            process.stdin.flush()

            response = process.stdout.readline().strip().split()

            require(
                len(response) == 3,
                f"Invalid Git blob response for {item['path']}",
            )

            actual_oid, kind, size = response

            require(
                actual_oid.decode("ascii") == oid,
                f"Git object ID mismatch for {item['path']}",
            )

            require(
                kind == b"blob",
                f"Expected blob for {item['path']}",
            )

            length = int(size)
            payload = process.stdout.read(length)
            terminator = process.stdout.read(1)

            require(
                len(payload) == length and terminator == b"\n",
                f"Truncated Git blob: {item['path']}",
            )

            require(
                length == item["bytes"],
                f"Git size mismatch: {item['path']}",
            )

            git_header = b"blob " + str(length).encode("ascii") + b"\0"

            actual_hash = hashlib.sha1(
                git_header + payload
            ).hexdigest()

            require(
                actual_hash == oid,
                f"Git content hash mismatch: {item['path']}",
            )

            yield item["path"], payload

        process.stdin.close()
        return_code = process.wait(timeout=30)

        require(
            return_code == 0,
            f"Git batch reader exited with {return_code}",
        )

    finally:
        if process.poll() is None:
            process.kill()
            process.wait()

        if not process.stdin.closed:
            process.stdin.close()

        process.stdout.close()


def safe_path(path: str) -> bool:
    if not path:
        return False

    if "\\" in path or "\0" in path:
        return False

    if path.startswith("/") or re.match(r"^[A-Za-z]:", path):
        return False

    parts = path.split("/")

    if any(part in {"", ".", ".."} for part in parts):
        return False

    if any(any(ord(c) < 32 for c in part) for part in parts):
        return False

    return True


def png_structure(data: bytes) -> dict:
    require(
        data.startswith(PNG_SIGNATURE),
        "Invalid PNG signature",
    )

    offset = len(PNG_SIGNATURE)
    chunks = 0
    header = None
    saw_idat = False
    saw_iend = False

    while offset < len(data):
        require(
            offset + 12 <= len(data),
            "Truncated PNG chunk header",
        )

        length = struct.unpack_from(">I", data, offset)[0]
        chunk_type = data[offset + 4:offset + 8]

        start = offset + 8
        end = start + length

        require(
            end + 4 <= len(data),
            "Truncated PNG chunk payload",
        )

        payload = data[start:end]
        expected_crc = struct.unpack_from(">I", data, end)[0]

        calculated_crc = binascii.crc32(chunk_type)
        calculated_crc = binascii.crc32(
            payload,
            calculated_crc,
        ) & 0xFFFFFFFF

        require(
            expected_crc == calculated_crc,
            f"PNG CRC mismatch in {chunk_type!r}",
        )

        if chunks == 0:
            require(
                chunk_type == b"IHDR",
                "PNG does not begin with IHDR",
            )

        if chunk_type == b"IHDR":
            require(header is None, "Duplicate PNG IHDR")
            require(length == 13, "Invalid PNG IHDR size")

            (
                width,
                height,
                bit_depth,
                colour_type,
                compression,
                filtering,
                interlace,
            ) = struct.unpack(">IIBBBBB", payload)

            require(
                0 < width <= 2147483647,
                "Invalid PNG width",
            )

            require(
                0 < height <= 2147483647,
                "Invalid PNG height",
            )

            allowed_depths = {
                0: {1, 2, 4, 8, 16},
                2: {8, 16},
                3: {1, 2, 4, 8},
                4: {8, 16},
                6: {8, 16},
            }

            require(
                colour_type in allowed_depths
                and bit_depth in allowed_depths[colour_type],
                "Invalid PNG colour/depth combination",
            )

            require(
                compression == 0
                and filtering == 0
                and interlace in {0, 1},
                "Invalid PNG header options",
            )

            header = {
                "width": width,
                "height": height,
                "bit_depth": bit_depth,
                "colour_type": colour_type,
                "interlace": interlace,
                "rgba8_estimate_bytes": width * height * 4,
            }

        elif chunk_type == b"IDAT":
            saw_idat = True

        elif chunk_type == b"IEND":
            require(length == 0, "Invalid PNG IEND length")
            saw_iend = True

        chunks += 1
        offset = end + 4

        if saw_iend:
            break

    require(header is not None, "Missing PNG IHDR")
    require(saw_idat, "Missing PNG IDAT")
    require(saw_iend, "Missing PNG IEND")
    require(offset == len(data), "Unexpected bytes after PNG IEND")

    header["chunk_count"] = chunks
    header["structure_checked"] = True
    header["pixels_decoded"] = False

    return header


def parse_status_ids(text: str) -> dict[int, int]:
    match = STATUS_IDS.search(text)

    require(
        match is not None,
        "Missing status ID table",
    )

    result = {}

    for key, value in STATUS_PAIR.findall(match.group(1)):
        identifier = int(key)

        require(
            identifier not in result,
            f"Duplicate status ID {identifier}",
        )

        result[identifier] = int(value)

    require(bool(result), "Empty status ID table")

    return result


def parse_string_list(text: str, name: str):
    match = LIST_PATTERN[name].search(text)

    if match is None:
        return None

    return QUOTED_VALUE.findall(match.group(1))


def check_luac(executable: str) -> str:
    result = subprocess.run(
        [executable, "-v"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    version = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace").strip()

    require(
        result.returncode == 0
        and re.search(r"\bLua 5\.4(?:\.|\s|$)", version) is not None,
        f"Expected a Lua 5.4 compiler, received: {version}",
    )

    return version


def lua_syntax(executable: str, source: bytes) -> dict:
    result = subprocess.run(
        [executable, "-p", "-"],
        input=source,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=30,
    )

    return {
        "passed": result.returncode == 0,
        "stderr": result.stderr.decode(
            "utf-8",
            errors="replace",
        ).strip(),
    }


def unique_index(rows: list[dict], key: str) -> dict:
    result = {}

    for row in rows:
        value = row[key]

        require(
            value not in result,
            f"Duplicate report key {key}: {value}",
        )

        result[value] = row

    return result


def synthetic_png_chunk(name: bytes, payload: bytes) -> bytes:
    crc = binascii.crc32(name)
    crc = binascii.crc32(payload, crc) & 0xFFFFFFFF

    return (
        struct.pack(">I", len(payload))
        + name
        + payload
        + struct.pack(">I", crc)
    )


def self_test() -> None:
    import zlib

    require(safe_path("example/img/a.png"), "Safe path rejected")
    require(not safe_path("../a.png"), "Traversal accepted")
    require(not safe_path("/a.png"), "Absolute path accepted")
    require(not safe_path("C:/a.png"), "Drive path accepted")
    require(not safe_path("a\\b.png"), "Backslash accepted")

    test_png = (
        PNG_SIGNATURE
        + synthetic_png_chunk(
            b"IHDR",
            struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
        )
        + synthetic_png_chunk(
            b"IDAT",
            zlib.compress(b"\x00\x00\x00\x00\x00"),
        )
        + synthetic_png_chunk(b"IEND", b"")
    )

    info = png_structure(test_png)

    require(
        info["width"] == 1 and info["height"] == 1,
        "PNG dimensions incorrect",
    )

    invalid_png = bytearray(test_png)
    invalid_png[-1] ^= 1

    try:
        png_structure(bytes(invalid_png))
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid PNG CRC accepted")

    status = parse_status_ids(
        "local ids = { [110]=215567, [217]=215431 }"
    )

    require(
        status == {110: 215567, 217: 215431},
        "Status mapping parser failed",
    )

    sample = (
        'return {\n'
        '["src.sample"]=[=[\n'
        'return true\n'
        ']=]\n'
        '}\n'
    )

    matches = list(audit.EMBEDDED.finditer(sample))

    require(len(matches) == 1, "Module extraction failed")

    require(
        audit.embedded_source(matches[0].group(3))
        == "return true\n",
        "Embedded normalization failed",
    )

    require(
        parse_string_list(
            'local chunks={"_m18_00","_m18_01"}',
            "chunks",
        ) == ["_m18_00", "_m18_01"],
        "Chunk-list parser failed",
    )

    baseline = load_json(DIVERGENCES)

    require(
        baseline["revision"] == PIN,
        "Unexpected divergence fixture revision",
    )

    require(
        len(baseline["differences"]) == 5,
        "Expected exactly five protected divergences",
    )

    identities = load_json(IDENTITIES)

    permissions = collections.Counter(
        permission
        for mod in identities["mods"]
        for permission in mod["permissions"]
    )

    require(
        dict(permissions) == EXPECTED_PERMISSIONS,
        "Permission baseline changed",
    )

    print("PASS: Part 2 validator self-tests")


def verify(
    repo: Path,
    existing: Path,
    output: Path,
    luac: str | None,
) -> int:
    require(repo.is_dir(), "Source repository not found")
    require(existing.is_dir(), "Part 1 report not found")

    require(
        not output.exists(),
        "Output directory already exists",
    )

    for protected in (repo, existing, ROOT):
        require(
            not output.is_relative_to(protected),
            f"Output must be outside {protected}",
        )

    baseline = load_json(DIVERGENCES)
    fixture = load_json(IDENTITIES)

    require(
        baseline["revision"] == PIN,
        "Wrong divergence fixture revision",
    )

    require(
        fixture["revision"] == PIN[:7],
        "Wrong identity fixture revision",
    )

    reports = {}

    for filename in REPORT_FILES:
        path = existing / filename

        require(
            path.is_file(),
            f"Missing Part 1 report: {filename}",
        )

        reports[filename] = load_json(path)

    previous = reports["summary.json"]

    require(
        previous["revision"] == PIN,
        "Part 1 report revision mismatch",
    )

    require(
        previous["mechanical_checks_passed"] is True,
        "Part 1 collector reported failure",
    )

    for key, value in EXPECTED_COUNTS.items():
        require(
            previous[key] == value,
            f"Unexpected Part 1 {key}: {previous[key]}",
        )

    require(
        previous["requested_permission_counts"]
        == EXPECTED_PERMISSIONS,
        "Part 1 permission counts changed",
    )

    compiler_version = check_luac(luac) if luac else None

    tree = git_tree(repo)

    require(
        tree == reports["tree.json"],
        "Pinned Git tree differs from Part 1 tree.json",
    )

    output.mkdir(parents=True, exist_ok=False)
    diffs_dir = output / "diffs"
    diffs_dir.mkdir()

    errors = []
    warnings = []

    regular = {
        item["path"]: item
        for item in tree
        if item["kind"] == "blob"
        and item["mode"] in {"100644", "100755"}
    }

    for item in tree:
        if item["path"] not in regular:
            errors.append(
                f"Non-regular tracked object: {item['path']}"
            )

    report_assets = unique_index(
        reports["assets.json"],
        "path",
    )

    report_lua = unique_index(
        reports["lua-files.json"],
        "path",
    )

    report_manifests = unique_index(
        reports["manifests.json"],
        "folder",
    )

    expected_mods = unique_index(
        fixture["mods"],
        "folder",
    )

    folded = collections.defaultdict(list)

    for path in regular:
        if not safe_path(path):
            errors.append(f"Unsafe tracked path: {path}")

        normalized = unicodedata.normalize("NFC", path).casefold()
        folded[normalized].append(path)

    collisions = [
        paths for paths in folded.values() if len(paths) > 1
    ]

    for paths in collisions:
        errors.append(f"Normalized path collision: {paths}")

    all_files = []
    asset_rows = []
    remaining = []
    physical_sources = {}
    manifests = {}
    syntax_results = []
    owner_totals = collections.defaultdict(
        lambda: {
            "files": 0,
            "bytes": 0,
            "lua": 0,
            "assets": 0,
            "png": 0,
            "asset_bytes": 0,
        }
    )

    for path, raw in read_git_blobs(
        repo,
        list(regular.values()),
    ):
        owner = path.split("/", 1)[0] if "/" in path else "(root)"
        suffix = PurePosixPath(path).suffix.lower()

        record = {
            "path": path,
            "bytes": len(raw),
            "sha256": sha256(raw),
            "git_oid": regular[path]["git_oid"],
            "extension": suffix,
        }

        all_files.append(record)

        totals = owner_totals[owner]
        totals["files"] += 1
        totals["bytes"] += len(raw)

        if raw.startswith(LFS_PREFIX):
            errors.append(f"Git LFS pointer payload: {path}")

        if path.endswith("/mod.toml") or path == "mod.toml":
            try:
                manifest = tomllib.loads(
                    raw.decode("utf-8-sig")
                )
            except (UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
                errors.append(f"Manifest decode: {path}: {exc}")
                continue

            folder = str(PurePosixPath(path).parent)
            entry = manifest.get("entry", "init.lua")
            mod_id = manifest.get("id") or PurePosixPath(folder).name

            if folder in manifests:
                errors.append(f"Duplicate manifest: {folder}")

            manifests[folder] = {
                "folder": folder,
                "id": mod_id,
                "explicit_id": bool(manifest.get("id")),
                "entry": entry,
                "version": manifest.get("version", "0.0.0"),
                "api": manifest.get("api", 1),
                "permissions": manifest.get("permissions", []),
                "settings": manifest.get("settings", {}),
                "commands": manifest.get("commands", {}),
                "lobby": manifest.get("lobby", False),
                "sha256": record["sha256"],
            }

            if not isinstance(entry, str) or not safe_path(entry):
                errors.append(f"Unsafe entry: {path}: {entry!r}")
                continue

            full_entry = f"{folder}/{entry}"

            if full_entry not in regular:
                errors.append(f"Missing entry file: {full_entry}")

            if folder not in report_manifests:
                errors.append(f"Unreported manifest: {folder}")
                continue

            old = report_manifests[folder]

            comparisons = {
                "manifest_sha256": record["sha256"],
                "derived_id": mod_id,
                "entry": full_entry,
                "permissions": manifest.get("permissions", []),
                "settings": manifest.get("settings", {}),
                "commands": manifest.get("commands", {}),
                "version": manifest.get("version", "0.0.0"),
                "api": manifest.get("api", 1),
                "lobby": manifest.get("lobby", False),
            }

            for key, value in comparisons.items():
                if old.get(key) != value:
                    errors.append(
                        f"Manifest report mismatch: {folder}:{key}"
                    )

            if folder not in expected_mods:
                errors.append(f"Unexpected mod folder: {folder}")
                continue

            expected = expected_mods[folder]

            if manifest.get("version", "0.0.0") != expected["version"]:
                errors.append(f"Version changed: {folder}")

            if sorted(manifest.get("permissions", [])) != sorted(
                expected["permissions"]
            ):
                errors.append(f"Permissions changed: {folder}")

            api_version = manifest.get("api", 1)

            if type(api_version) is not int or not 0 <= api_version <= 1:
                errors.append(
                    f"Unsupported manifest API: {folder}:{api_version}"
                )

        elif suffix == ".lua":
            totals["lua"] += 1

            if path not in report_lua:
                errors.append(f"Unreported Lua file: {path}")
            else:
                old = report_lua[path]

                if (
                    old["sha256"] != record["sha256"]
                    or old["bytes"] != len(raw)
                ):
                    errors.append(f"Lua report mismatch: {path}")

            try:
                physical_sources[path] = raw.decode("utf-8-sig")
            except UnicodeDecodeError as exc:
                errors.append(f"Lua source decode: {path}: {exc}")
                continue

            if luac:
                check = lua_syntax(luac, raw)
                check["path"] = path
                check["representation"] = "physical"
                syntax_results.append(check)

                if not check["passed"]:
                    errors.append(f"Lua syntax failure: {path}")

        elif suffix not in {".toml", ".md", ".txt"}:
            totals["assets"] += 1
            totals["asset_bytes"] += len(raw)

            asset_record = dict(record)

            if path not in report_assets:
                errors.append(f"Unreported asset: {path}")
            elif report_assets[path] != regular[path]:
                errors.append(f"Asset report mismatch: {path}")

            if not raw:
                errors.append(f"Empty asset candidate: {path}")

            if suffix == ".png":
                totals["png"] += 1

                try:
                    asset_record["png"] = png_structure(raw)
                except ValueError as exc:
                    errors.append(f"PNG structure: {path}: {exc}")
                    asset_record["png_error"] = str(exc)
            else:
                asset_record["content_validation"] = "VERIFY"

            asset_rows.append(asset_record)

        else:
            remaining.append(record)

    if set(report_lua) != set(physical_sources):
        errors.append("Physical Lua inventory disagreement")

    if set(report_assets) != {
        row["path"] for row in asset_rows
    }:
        errors.append("Asset inventory disagreement")

    if set(manifests) != set(expected_mods):
        errors.append("Expected mod-folder inventory disagreement")

    if set(manifests) != set(report_manifests):
        errors.append("Manifest report inventory disagreement")

    permissions = collections.Counter(
        permission
        for manifest in manifests.values()
        for permission in manifest["permissions"]
    )

    if dict(permissions) != EXPECTED_PERMISSIONS:
        errors.append("Permission count disagreement")

    no_permissions = sorted(
        owner
        for owner, manifest in manifests.items()
        if not manifest["permissions"]
    )

    if len(no_permissions) != 5:
        errors.append("Expected five unprivileged manifests")

    embedded_rows = []
    embedded_sources = {}
    by_owner = collections.defaultdict(dict)
    actual_differences = set()

    expected_differences = {
        (item["bundle"], item["module"]): item
        for item in baseline["differences"]
    }

    previous_bundles = {
        (item["bundle"], item["module"]): item
        for item in reports["bundles.json"]
    }

    if len(previous_bundles) != len(reports["bundles.json"]):
        errors.append("Duplicate Part 1 bundle-module keys")

    for path, source in sorted(physical_sources.items()):
        if not PurePosixPath(path).name.startswith("_m18_"):
            continue

        matches = list(audit.EMBEDDED.finditer(source))

        if not matches:
            errors.append(f"No extracted modules in bundle: {path}")
            continue

        owner = path.split("/", 1)[0]

        for match in matches:
            name = match.group(1)
            body = audit.embedded_source(match.group(3))
            key = (path, name)

            if key in embedded_sources:
                errors.append(f"Duplicate embedded key: {key}")
                continue

            embedded_sources[key] = body

            if name in by_owner[owner]:
                errors.append(
                    f"Multiple chunks define {owner}:{name}"
                )
            else:
                by_owner[owner][name] = path

            loose_path = (
                owner + "/" + name.replace(".", "/") + ".lua"
            )

            digest = sha256(body.encode("utf-8"))

            if loose_path not in physical_sources:
                comparison = "NO_MATCHING_LOOSE_FILE"
                loose = None
                errors.append(
                    f"Missing loose comparison source: {loose_path}"
                )
            else:
                loose = audit.normalized_source(
                    physical_sources[loose_path]
                )

                comparison = (
                    "MATCH" if loose == body else "DIFFERENT"
                )

            row = {
                "owner": owner,
                "bundle": path,
                "module": name,
                "loose": loose_path,
                "embedded_sha256": digest,
                "loose_normalized_sha256": (
                    sha256(loose.encode("utf-8"))
                    if loose is not None
                    else None
                ),
                "comparison": comparison,
            }

            embedded_rows.append(row)

            previous_row = previous_bundles.get(key)

            if previous_row is None:
                errors.append(f"Unreported embedded module: {key}")
            else:
                if (
                    previous_row["sha256"] != digest
                    or previous_row["comparison"] != comparison
                    or previous_row["loose_candidate"] != loose_path
                ):
                    errors.append(
                        f"Embedded report mismatch: {key}"
                    )

            if comparison == "DIFFERENT":
                actual_differences.add(key)
                expected = expected_differences.get(key)

                if expected is None:
                    errors.append(f"Unexpected bundle difference: {key}")
                else:
                    if expected["embedded_sha256"] != digest:
                        errors.append(
                            f"Protected bundle hash changed: {key}"
                        )

                    if expected["loose"] != loose_path:
                        errors.append(
                            f"Protected loose path changed: {key}"
                        )

                    diff = difflib.unified_diff(
                        loose.splitlines(keepends=True),
                        body.splitlines(keepends=True),
                        fromfile=loose_path,
                        tofile=f"{path}::{name}",
                        n=3,
                    )

                    (diffs_dir / (expected["id"] + ".diff")).write_text(
                        "".join(diff),
                        encoding="utf-8",
                    )

                    for field, variant in (
                        ("embedded_status_map", body),
                        ("loose_status_map", loose),
                    ):
                        if field not in expected:
                            continue

                        table = parse_status_ids(variant)

                        for status, icon in expected[field].items():
                            identifier = int(status)

                            if icon is None:
                                if identifier in table:
                                    errors.append(
                                        f"Unexpected status mapping "
                                        f"{key}:{identifier}:{field}"
                                    )
                            elif table.get(identifier) != icon:
                                errors.append(
                                    f"Status mapping changed "
                                    f"{key}:{identifier}:{field}"
                                )

            if luac:
                check = lua_syntax(
                    luac,
                    body.encode("utf-8"),
                )

                check["path"] = f"{path}::{name}"
                check["representation"] = "embedded"
                syntax_results.append(check)

                if not check["passed"]:
                    errors.append(
                        f"Embedded Lua syntax failure: {key}"
                    )

    if actual_differences != set(expected_differences):
        errors.append(
            "Protected bundle divergence set is not exactly B01-B05"
        )

    if set(embedded_sources) != set(previous_bundles):
        errors.append("Embedded module inventory disagreement")

    loader_rows = []

    for owner, modules in sorted(by_owner.items()):
        manifest = manifests.get(owner)

        if manifest is None:
            errors.append(f"No manifest for embedded owner: {owner}")
            continue

        entry = owner + "/" + manifest["entry"]

        if entry not in physical_sources:
            errors.append(f"No readable entry source: {entry}")
            continue

        source = physical_sources[entry]
        chunks = parse_string_list(source, "chunks")
        imports = parse_string_list(source, "imports")

        discovered = sorted({
            PurePosixPath(path).stem
            for path in modules.values()
        })

        loader = {
            "owner": owner,
            "entry": entry,
            "declared_chunks": chunks,
            "discovered_chunks": discovered,
            "startup_imports": imports,
            "embedded_modules": sorted(modules),
            "loader_semantics": "VERIFY",
        }

        if chunks is None:
            warnings.append(
                f"Chunk declaration requires manual review: {owner}"
            )
        else:
            missing = sorted(set(chunks) - set(discovered))
            extra = sorted(set(discovered) - set(chunks))

            loader["missing_chunks"] = missing
            loader["unlisted_chunks"] = extra

            if missing:
                errors.append(
                    f"Missing declared chunk: {owner}:{missing}"
                )

            if extra:
                warnings.append(
                    f"Unlisted bundle chunk: {owner}:{extra}"
                )

            if len(chunks) != len(set(chunks)):
                errors.append(
                    f"Repeated chunk declaration: {owner}"
                )

        if imports is None:
            warnings.append(
                f"Startup import declaration requires review: {owner}"
            )
        else:
            outside = sorted(set(imports) - set(modules))

            loader["startup_imports_outside_bundle"] = outside

            if outside:
                warnings.append(
                    f"Startup imports outside bundle: {owner}:{outside}"
                )

            loader["not_directly_preloaded"] = sorted(
                set(modules) - set(imports)
            )

        loader_rows.append(loader)

    for path in baseline["protected_assets"]:
        if path not in report_assets or path not in regular:
            errors.append(f"Missing protected asset: {path}")

    alternative_assets = []

    for identifier in baseline["alternative_target_artwork"]:
        path = f"target-bar-xiv/img/status/{identifier}.png"

        alternative_assets.append({
            "path": path,
            "tracked": path in regular,
            "asset_inventory": path in report_assets,
        })

        if path not in regular:
            warnings.append(
                f"Alternative loose artwork missing: {path}"
            )

    all_sources = {}

    for path, source in physical_sources.items():
        if not PurePosixPath(path).name.startswith("_m18_"):
            all_sources[path] = source

    for (path, name), source in embedded_sources.items():
        all_sources[f"{path}::{name}"] = source

    import_rows = []
    literal_asset_rows = []

    for path, source in sorted(all_sources.items()):
        owner = path.split("/", 1)[0]

        for line_number, line in enumerate(
            source.splitlines(),
            start=1,
        ):
            if line.lstrip().startswith("--"):
                continue

            for match in REQUIRE_LITERAL.finditer(line):
                module = match.group(1)

                loose_path = (
                    owner + "/" + module.replace(".", "/") + ".lua"
                )

                package_init = (
                    owner + "/" + module.replace(".", "/") + "/init.lua"
                )

                embedded_path = by_owner.get(owner, {}).get(module)

                if embedded_path:
                    classification = "EMBEDDED_CANDIDATE"
                elif loose_path in physical_sources:
                    classification = "LOOSE_CANDIDATE"
                elif package_init in physical_sources:
                    classification = "PACKAGE_INIT_VERIFY"
                else:
                    classification = "UNRESOLVED_VERIFY"

                import_rows.append({
                    "path": path,
                    "line": line_number,
                    "module": module,
                    "classification": classification,
                    "embedded": embedded_path,
                    "loose": loose_path,
                })

            for match in ASSET_LITERAL.finditer(line):
                literal = match.group(1)
                full = owner + "/" + literal

                if not safe_path(literal):
                    classification = "NONLOCAL_OR_DYNAMIC_VERIFY"
                elif full in report_assets:
                    classification = "TRACKED"
                else:
                    classification = "UNRESOLVED_VERIFY"

                literal_asset_rows.append({
                    "path": path,
                    "line": line_number,
                    "literal": literal,
                    "candidate": full,
                    "classification": classification,
                })

    candidate_counts = collections.Counter()
    candidate_coverage = collections.defaultdict(
        lambda: collections.Counter()
    )

    for candidate in reports["source-candidates.json"]:
        path = candidate["path"]
        line = candidate["line"]
        category = candidate["category"]

        candidate_counts[category] += 1
        candidate_coverage[path.split("/", 1)[0]][category] += 1

        if path not in all_sources:
            errors.append(f"Unknown candidate source: {path}")
            continue

        if not 1 <= line <= len(all_sources[path].splitlines()):
            errors.append(
                f"Invalid source candidate line: {path}:{line}"
            )

    if dict(candidate_counts) != previous["candidate_counts"]:
        errors.append("Candidate count disagreement")

    for filename in (
        "command-registrations.json",
        "providers.json",
        "consumers.json",
        "imports.json",
    ):
        for record in reports[filename]:
            path = record["path"]
            line = record["line"]

            if path not in all_sources:
                errors.append(
                    f"Unknown evidence source in {filename}: {path}"
                )
                continue

            if not 1 <= line <= len(all_sources[path].splitlines()):
                errors.append(
                    f"Invalid evidence line in {filename}: "
                    f"{path}:{line}"
                )

    command_collisions = {
        name: row
        for name, row in reports["commands.json"].items()
        if row["collision_candidate"]
    }

    if "buffs" not in command_collisions:
        errors.append("Expected buffs collision missing")

    status_assets = []

    for (bundle, module), text in sorted(embedded_sources.items()):
        if module != "src.status_png":
            continue

        owner = bundle.split("/", 1)[0]

        try:
            mapping = parse_status_ids(text)
        except ValueError as exc:
            warnings.append(
                f"Status map requires manual review: {bundle}: {exc}"
            )
            continue

        for identifier, icon in sorted(mapping.items()):
            path = f"{owner}/img/status/{icon}.png"

            row = {
                "owner": owner,
                "bundle": bundle,
                "status": identifier,
                "icon": icon,
                "path": path,
                "tracked": path in report_assets,
            }

            status_assets.append(row)

            if path not in report_assets:
                errors.append(
                    f"Missing embedded status artwork: "
                    f"{owner}:{identifier}:{path}"
                )

    actual_counts = {
        "tracked_objects": len(tree),
        "manifest_count": len(manifests),
        "lua_file_count": len(physical_sources),
        "asset_candidate_count": len(asset_rows),
        "embedded_module_candidates": len(embedded_rows),
    }

    if actual_counts != EXPECTED_COUNTS:
        errors.append(
            f"Inventory counts changed: {actual_counts}"
        )

    if not luac:
        warnings.append("Lua 5.4 syntax validation not requested")

    unresolved_imports = [
        row for row in import_rows
        if row["classification"] == "UNRESOLVED_VERIFY"
    ]

    unresolved_assets = [
        row for row in literal_asset_rows
        if row["classification"] != "TRACKED"
    ]

    summary = {
        "schema": 1,
        "project": "xihq-vana",
        "phase": "0A",
        "audit_part": 2,
        "revision": PIN,
        "counts": actual_counts,
        "permission_counts": dict(permissions),
        "no_permission_manifests": no_permissions,
        "remaining_nonasset_objects": len(remaining),
        "bundle_differences": len(actual_differences),
        "png_structure_checks": sum(
            1 for item in asset_rows if "png" in item
        ),
        "png_pixel_decode_performed": False,
        "non_png_asset_candidates": sum(
            1 for item in asset_rows if item["extension"] != ".png"
        ),
        "loader_candidates": len(loader_rows),
        "literal_import_candidates": len(import_rows),
        "unresolved_literal_import_candidates": len(unresolved_imports),
        "literal_asset_candidates": len(literal_asset_rows),
        "unresolved_literal_asset_candidates": len(unresolved_assets),
        "embedded_status_references": len(status_assets),
        "reported_command_collisions": sorted(command_collisions),
        "compiler": compiler_version,
        "lua_syntax_requested": bool(luac),
        "lua_syntax_checks": len(syntax_results),
        "lua_syntax_failures": sum(
            1 for result in syntax_results
            if not result["passed"]
        ),
        "mechanical_checks_passed": not errors,
        "semantic_audit_complete": False,
        "lua_mod_code_executed": False,
        "android_tested": False,
        "errors": errors,
        "warnings": warnings,
    }

    outputs = {
        "summary.json": summary,
        "files.json": all_files,
        "owners.json": dict(owner_totals),
        "assets.json": asset_rows,
        "remaining-files.json": remaining,
        "manifests.json": manifests,
        "embedded-modules.json": embedded_rows,
        "loaders.json": loader_rows,
        "imports.json": import_rows,
        "unresolved-imports.json": unresolved_imports,
        "literal-assets.json": literal_asset_rows,
        "unresolved-assets.json": unresolved_assets,
        "status-assets.json": status_assets,
        "alternative-target-artwork.json": alternative_assets,
        "source-category-counts.json": {
            owner: dict(counts)
            for owner, counts in candidate_coverage.items()
        },
        "command-collisions.json": command_collisions,
        "lua-syntax.json": syntax_results,
        "path-collisions.json": collisions,
    }

    for filename, value in outputs.items():
        save_json(output / filename, value)

    print(json.dumps(summary, indent=2, ensure_ascii=False))

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="XIHQ Vana Phase 0A Part 2 verification"
    )

    parser.add_argument(
        "--self-test",
        action="store_true",
    )

    parser.add_argument(
        "--xiv",
        type=Path,
    )

    parser.add_argument(
        "--report",
        type=Path,
        default=DEFAULT_REPORT,
    )

    parser.add_argument(
        "--out",
        type=Path,
    )

    parser.add_argument(
        "--luac",
        type=str,
    )

    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0

    if args.xiv is None or args.out is None:
        parser.error("Provide --xiv and --out, or --self-test")

    return verify(
        args.xiv.resolve(),
        args.report.resolve(),
        args.out.resolve(),
        args.luac,
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (
        OSError,
        ValueError,
        RuntimeError,
        AssertionError,
        KeyError,
        TypeError,
        subprocess.SubprocessError,
    ) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)
```

## 11.7 `port/phase-0/tests/regression/test_verify_part2.py`

```python
#!/usr/bin/env python3
"""
Offline regression tests for verify_part2.py.

Run with Python 3.11 or newer.

No Vana or Android installation is required.
No mod Lua code is executed.
"""

from __future__ import annotations

import json
from pathlib import Path
import struct
import sys
import unittest
import zlib


ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "tools"))

import verify_part2 as validator


class PathTests(unittest.TestCase):
    def test_valid_paths(self):
        for path in (
            "mod.toml",
            "init.lua",
            "example/src/actions.lua",
            "example/img/status/215431.png",
        ):
            with self.subTest(path=path):
                self.assertTrue(validator.safe_path(path))

    def test_unsafe_paths(self):
        for path in (
            "",
            "/absolute.lua",
            "../escape.lua",
            "a/../escape.lua",
            "a/./b.lua",
            "a//b.lua",
            "C:/windows.lua",
            "a\\b.lua",
            "a/\x00.lua",
            "a/\n.lua",
        ):
            with self.subTest(path=path):
                self.assertFalse(validator.safe_path(path))


class PngTests(unittest.TestCase):
    def make_png(self):
        return (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(
                b"IDAT",
                zlib.compress(b"\x00\x00\x00\x00\x00"),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

    def test_valid_png(self):
        result = validator.png_structure(self.make_png())

        self.assertEqual(result["width"], 1)
        self.assertEqual(result["height"], 1)
        self.assertEqual(result["rgba8_estimate_bytes"], 4)
        self.assertFalse(result["pixels_decoded"])

    def test_invalid_signature(self):
        with self.assertRaises(ValueError):
            validator.png_structure(b"not a PNG")

    def test_invalid_crc(self):
        data = bytearray(self.make_png())
        data[-1] ^= 1

        with self.assertRaises(ValueError):
            validator.png_structure(bytes(data))

    def test_truncated_png(self):
        with self.assertRaises(ValueError):
            validator.png_structure(self.make_png()[:-5])

    def test_trailing_bytes(self):
        with self.assertRaises(ValueError):
            validator.png_structure(self.make_png() + b"extra")

    def test_missing_idat(self):
        data = (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

        with self.assertRaises(ValueError):
            validator.png_structure(data)

    def test_zero_width(self):
        data = (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 0, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(
                b"IDAT",
                zlib.compress(b"\x00\x00\x00\x00\x00"),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

        with self.assertRaises(ValueError):
            validator.png_structure(data)


class StatusTests(unittest.TestCase):
    def test_status_map(self):
        data = """
        local ids = {
            [110] = 215567,
            [217] = 215431,
        }
        local square = {
            [159] = true,
        }
        """

        result = validator.parse_status_ids(data)

        self.assertEqual(
            result,
            {110: 215567, 217: 215431},
        )

        self.assertNotIn(294, result)

    def test_duplicate_status(self):
        with self.assertRaises(ValueError):
            validator.parse_status_ids(
                "local ids = {[110]=1,[110]=2}"
            )

    def test_missing_table(self):
        with self.assertRaises(ValueError):
            validator.parse_status_ids("return {}")


class ModuleTests(unittest.TestCase):
    def test_chunk_list(self):
        text = 'local chunks={"_m18_00","_m18_01"}'

        self.assertEqual(
            validator.parse_string_list(text, "chunks"),
            ["_m18_00", "_m18_01"],
        )

    def test_import_list(self):
        text = "local imports={'src.xiv','src.catalog'}"

        self.assertEqual(
            validator.parse_string_list(text, "imports"),
            ["src.xiv", "src.catalog"],
        )

    def test_absent_list(self):
        self.assertIsNone(
            validator.parse_string_list(
                "return true",
                "chunks",
            )
        )

    def test_embedded_source(self):
        text = (
            'return {\n'
            '["src.xiv"]=[==[\n'
            'return {version=7}\n'
            ']==]\n'
            '}\n'
        )

        matches = list(
            validator.audit.EMBEDDED.finditer(text)
        )

        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].group(1), "src.xiv")

        self.assertEqual(
            validator.audit.embedded_source(
                matches[0].group(3)
            ),
            "return {version=7}\n",
        )

    def test_duplicate_index_rejected(self):
        with self.assertRaises(ValueError):
            validator.unique_index(
                [{"path": "a"}, {"path": "a"}],
                "path",
            )


class BaselineTests(unittest.TestCase):
    def test_baseline_revision(self):
        fixture = json.loads(
            validator.DIVERGENCES.read_text(
                encoding="utf-8"
            )
        )

        self.assertEqual(
            fixture["revision"],
            validator.PIN,
        )

        self.assertFalse(
            fixture["automatic_reconciliation_allowed"]
        )

        self.assertEqual(
            fixture["expected_differences"],
            5,
        )

    def test_known_difference_ids(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        identifiers = {
            row["id"] for row in fixture["differences"]
        }

        self.assertEqual(
            identifiers,
            {"B01", "B02", "B03", "B04", "B05"},
        )

    def test_bundle_hash_format(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        for row in fixture["differences"]:
            with self.subTest(identifier=row["id"]):
                self.assertRegex(
                    row["embedded_sha256"],
                    r"^[0-9a-f]{64}$",
                )

    def test_permission_count(self):
        fixture = validator.load_json(
            validator.IDENTITIES
        )

        owners = {
            row["folder"]
            for row in fixture["mods"]
            if "ui.native" in row["permissions"]
        }

        self.assertEqual(len(owners), 11)

    def test_empty_permission_count(self):
        fixture = validator.load_json(
            validator.IDENTITIES
        )

        owners = {
            row["folder"]
            for row in fixture["mods"]
            if not row["permissions"]
        }

        self.assertEqual(
            owners,
            {
                "player-bars-xiv",
                "timers",
                "xiv-config",
                "xiv-parser",
                "xiv-skillchain",
            },
        )

    def test_existing_report_summary(self):
        summary = validator.load_json(
            validator.DEFAULT_REPORT / "summary.json"
        )

        self.assertEqual(
            summary["revision"],
            validator.PIN,
        )

        for key, expected in validator.EXPECTED_COUNTS.items():
            with self.subTest(key=key):
                self.assertEqual(summary[key], expected)

        self.assertTrue(
            summary["mechanical_checks_passed"]
        )

        self.assertFalse(
            summary["semantic_audit_complete"]
        )

        self.assertFalse(summary["lua_executed"])
        self.assertFalse(summary["android_tested"])

    def test_registered_divergences_match_existing_report(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        report = validator.load_json(
            validator.DEFAULT_REPORT / "bundles.json"
        )

        actual = {
            (row["bundle"], row["module"]): row["sha256"]
            for row in report
            if row["comparison"] == "DIFFERENT"
        }

        expected = {
            (row["bundle"], row["module"]):
                row["embedded_sha256"]
            for row in fixture["differences"]
        }

        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

## 11.8 `port/phase-0/PART-2-VALIDATION.md`

```markdown
# XIHQ Vana — Phase 0A Part 2 validation

Date: 2026-12-18
Status: SUPPLIED — NOT YET EXECUTED

## Purpose

Reconcile the complete existing mechanical report with the pinned XIV
source tree.

Record content hashes, embedded module comparisons, selected status
artwork mappings, manifest details, structural PNG checks, source
candidate references and Lua 5.4 syntax results.

This is not a runtime mod.

## Requirements

- Python 3.11 or newer.
- Git.
- Existing project repository.
- Existing pinned XIV Git repository.
- Lua 5.4 compiler for syntax validation.

The XIV repository may be a no-checkout clone.

## Expected directory layout

workspace/
    xihq-vana/
    vana-xiv-mods/

The generated result directory must be outside both the original
source repository and port/phase-0/.

## Commands

Run from the xihq-vana repository root.

Check Python syntax:

    python3 -m py_compile port/phase-0/tools/verify_part2.py

Run the built-in validator self-test:

    python3 port/phase-0/tools/verify_part2.py --self-test

Run the separate regression tests:

    python3 port/phase-0/tests/regression/test_verify_part2.py

Confirm the Git revision:

    git -C ../vana-xiv-mods rev-parse e698ed5

Expected revision:

    e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Confirm the Lua compiler:

    luac5.4 -v

Run the full static checks:

    python3 port/phase-0/tools/verify_part2.py \
        --xiv ../vana-xiv-mods \
        --out ../phase-0a-e698ed5-part2-report \
        --luac luac5.4

If no Lua compiler is available, the inventory checks can still run:

    python3 port/phase-0/tools/verify_part2.py \
        --xiv ../vana-xiv-mods \
        --out ../phase-0a-e698ed5-part2-report-no-luac

This second command does not establish Lua syntax acceptance.

## Expected baseline

- 4201 tracked objects.
- 24 manifests.
- 230 physical Lua files.
- 3937 asset candidates.
- 125 embedded module candidates.
- Five protected bundle discrepancies.
- 11 ui.native manifest requests.
- 10 actions manifest requests.
- Four input.capture manifest requests.
- One automation manifest request.
- One packets.read manifest request.
- Five manifests without requested permissions.

If the physical and extracted module baselines reconcile, the full
syntax run should attempt 355 compiler checks.

This is an expectation, not a previously executed result.

## Exit codes

0: Implemented mechanical checks completed without recorded errors.
1: Verification completed and recorded one or more errors.
2: Setup, input or execution failure.

Warnings and unresolved candidates require review even after exit 0.

## Generated output

- summary.json
- files.json
- owners.json
- assets.json
- remaining-files.json
- manifests.json
- embedded-modules.json
- loaders.json
- imports.json
- unresolved-imports.json
- literal-assets.json
- unresolved-assets.json
- status-assets.json
- alternative-target-artwork.json
- source-category-counts.json
- command-collisions.json
- lua-syntax.json
- path-collisions.json
- diffs/B01.diff
- diffs/B02.diff
- diffs/B03.diff
- diffs/B04.diff
- diffs/B05.diff

The diff files compare normalized loose sources to extracted embedded
sources. They are diagnostic evidence, not patches to apply.

Review public redistribution permissions before publishing complete
source diffs.

## Limitations

The validator uses the same embedded-source extraction convention as
the original collector.

Independent Lua-aware bundle parsing remains desirable.

The validator does not:

- Execute mod code.
- Simulate Vana.
- Establish actual Android installation identities.
- Guarantee complete dynamic import resolution.
- Guarantee complete dynamic asset resolution.
- Fully decode PNG pixels.
- Verify native settings persistence.
- Establish real frame cost.
- Establish server compatibility.
- Establish complete semantic audit coverage.

## Rollback

Delete only the newly generated verification output directory if it
is no longer needed.

Do not delete or modify the source repositories.

No Android rollback is necessary.
```

---

# 12. Offline validation procedure

## 12.1 Required source layout

The easiest arrangement is:

```text
workspace/
├── xihq-vana/
└── vana-xiv-mods/
```

If the previous no-checkout clone is still available, reuse it.

There is no reason to download or reinstall the Android mods.

If a fresh Git clone is needed on the development computer:

```bash
git clone --no-checkout \
  https://github.com/erburnhot4-commits/vana-xiv-mods.git \
  vana-xiv-mods
```

This is source acquisition only.

It does not touch the phone.

## 12.2 Check the pinned revision

From the `xihq-vana` repository root:

```bash
git -C ../vana-xiv-mods rev-parse e698ed5
```

Expected:

```text
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd
```

If a different revision is returned, stop.

Do not substitute another commit.

## 12.3 Syntax-check the validator

```bash
python3 -m py_compile port/phase-0/tools/verify_part2.py
```

Expected:

```text
Exit code 0
No syntax error
```

## 12.4 Run the validator self-tests

```bash
python3 port/phase-0/tools/verify_part2.py --self-test
```

Expected:

```text
PASS: Part 2 validator self-tests
```

## 12.5 Run the independent regression file

```bash
python3 port/phase-0/tests/regression/test_verify_part2.py
```

Expected:

```text
OK
```

The tests cover:

- Safe relative paths.
- Parent-directory traversal rejection.
- Absolute path rejection.
- Windows-style path rejection.
- Valid PNG structure.
- Corrupted PNG CRC.
- Truncated PNG data.
- Trailing PNG data.
- Missing image data.
- Invalid image dimensions.
- Status mapping extraction.
- Duplicate status rejection.
- M18 module extraction.
- M18 chunk declaration parsing.
- Existing fixture consistency.
- Permission counts.
- Existing report summary.
- All five protected module hashes.

These tests have been written but not executed in this installment.

## 12.6 Verify Lua 5.4

```bash
luac5.4 -v
```

Expected:

```text
Lua 5.4.x
```

Use the installed Lua 5.4 compiler executable name if it differs.

The validator rejects an identified compiler outside Lua 5.4.

## 12.7 Execute the complete extended validator

```bash
python3 port/phase-0/tools/verify_part2.py \
  --xiv ../vana-xiv-mods \
  --out ../phase-0a-e698ed5-part2-report \
  --luac luac5.4
```

The output directory must not already exist.

Do not delete the original report to make space for the new one.

## 12.8 Expected output tree

```text
phase-0a-e698ed5-part2-report/
├── summary.json
├── files.json
├── owners.json
├── assets.json
├── remaining-files.json
├── manifests.json
├── embedded-modules.json
├── loaders.json
├── imports.json
├── unresolved-imports.json
├── literal-assets.json
├── unresolved-assets.json
├── status-assets.json
├── alternative-target-artwork.json
├── source-category-counts.json
├── command-collisions.json
├── lua-syntax.json
├── path-collisions.json
└── diffs/
    ├── B01.diff
    ├── B02.diff
    ├── B03.diff
    ├── B04.diff
    └── B05.diff
```

This is a generated evidence directory, not a mod archive.

## 12.9 Expected acceptance criteria

| Check | Expected result |
|---|---|
| Exact Git revision | Match |
| Existing tree reconciliation | Match |
| Tracked objects | 4,201 |
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded candidates | 125 |
| Asset candidates | 3,937 |
| Known differences | Exactly B01–B05 |
| Protected embedded hashes | Match |
| `ui.native` count | 11 |
| Empty permission manifests | 5 |
| Physical plus embedded Lua syntax attempts | 355 |
| Lua syntax failures | Target: 0 |
| Unexpected path collisions | Target: 0 |
| Missing effective status artwork | Target: 0 |
| Interactive Android changes | 0 |

The following values must not be invented in advance:

- Actual valid PNG count.
- Actual non-PNG asset count.
- Actual missing artwork count.
- Actual unresolved import count.
- Actual unresolved literal asset count.
- Exact loader count.
- Actual syntax failures.
- Actual additional warnings.

Those are outputs of the validator.

## 12.10 Important interpretation

A successful exit does not mean:

```text
Phase 0A complete
```

It means:

```text
Implemented mechanical checks passed
```

The remaining semantic review still needs to establish:

- Which implementations execute.
- Which potential interactions are reachable.
- Which commands are dynamically registered.
- Which native owners conflict.
- Which references are computed.
- Which provider operations are required.
- Which storage formats are actually persisted.

---

# 13. Performance impact

## 13.1 Android runtime impact of this installment

| Resource | Added |
|---|---:|
| Lua runtime files installed | 0 |
| Controller filters | 0 |
| Frame callbacks | 0 |
| Recurring timers | 0 |
| Deferred callbacks | 0 |
| Native overrides | 0 |
| HUD objects | 0 |
| Textures | 0 |
| Gameplay actions | 0 |
| Persistent settings | 0 |

This installment adds no Android runtime workload.

It does not require a performance benchmark on the phone.

## 13.2 Development-computer workload

The validator:

- Reads the pinned Git tree.
- Processes every regular tracked blob.
- Computes content hashes.
- Validates PNG structure where applicable.
- Stores Lua text for comparison.
- Extracts embedded modules.
- Starts compiler checks when requested.
- Produces JSON and diagnostic diffs.

Its workload is confined to offline validation.

The implementation reads asset payloads sequentially rather than retaining the complete artwork collection in memory.

It retains source text and structured report records during processing.

The Lua syntax checks use separate compiler invocations, favoring simple failure isolation over minimum offline execution time.

## 13.3 Existing gameplay performance targets

The controlling targets remain unchanged:

| Metric | Target |
|---|---:|
| Sustained gameplay | Approximately 60 FPS |
| Ideal integration delta | ≤ 0.00 ms |
| Preferred integration delta | ≤ 0.30 ms |
| Normal integration ceiling | ≤ 0.50 ms |
| Combat integration ceiling | ≤ 0.75 ms |
| Duplicate gameplay actions | 0 |
| Duplicate visible renderers | 0 |
| Unrecoverable controller traps | 0 |

The single 59 FPS observation in the reference screenshot remains a single-frame observation.

It is not a sustained benchmark.

---

# 14. Protected setup confirmation

No part of this installment requires:

- Disabling Pad Bars.
- Disabling Target Cycle.
- Removing Hotbars.
- Changing Enemy Info shortcuts.
- Changing HUD Toggles shortcuts.
- Resetting controller configuration.
- Replacing the Vana APK.
- Editing Android Lua files.
- Changing the existing visual layout.
- Running the ambiguous buffs command.
- Importing saved macro data.
- Installing a diagnostic mod.
- Starting a gameplay action.

The original working environment remains untouched.

---

# 15. Remaining Phase 0A work

The following work remains before Phase 0B may begin.

## 15.1 Part 2 validation completion

- Execute the extended validator.
- Review all five normalized differences.
- Review PNG structural results.
- Review asset classification.
- Review Lua 5.4 syntax results.
- Establish complete chunk ownership.
- Review unresolved imports.
- Review effective status artwork.
- Verify complete manifest setting schemas.

## 15.2 Part 3 — Effective execution and dependency audit

- Complete source-candidate record review.
- Establish effective loose and embedded module graphs.
- Resolve startup imports and transitive imports.
- Resolve dynamic import families.
- Identify every controller handler registration.
- Distinguish references from registrations.
- Identify keyboard bindings and keyboard-only operations.
- Enumerate pointer interaction behavior.
- Complete command registration ownership.
- Identify provider and consumer contracts.
- Resolve optional and missing provider identities.
- Verify provider readiness behavior.

## 15.3 Part 4 — Native ownership, settings and recurring work

- Complete native visibility ownership.
- Complete native skin ownership.
- Verify native unload and restoration behavior in pinned client source.
- Identify persistent file ownership.
- Identify all saved-data schemas.
- Separate manifest settings from independently stored data.
- Design reversible migration classifications.
- Complete per-frame callback inventory.
- Complete timer inventory.
- Identify hidden and background processing.
- Verify native installer and package identity behavior.
- Finish `MIGRATION-SCHEMAS.md`.
- Consolidate the ten required audit documents.
- Establish explicit Phase 0A exit evidence.

The remaining work may be divided differently if the validator produces significant findings.

No device-side probe is needed to perform the remaining static source investigation.

---

# 16. Status update

## 16.1 Step status changes

**No phase status changes.**

Step 1 remains 🔄 in progress.

It would be incorrect to mark Phase 0A complete merely because the collector previously ran successfully or because the five warnings have now been investigated.

Phase 0B remains unstarted.

## 16.2 `START-HERE.md`

Replace the current Step 1 subsection, beginning with its numbered Phase 0A line and ending immediately before Step 2, with:

```markdown
1. 🔄 **Phase 0A — Complete source and dependency audit** ← **CONTINUE HERE**
   - Started 2026-12-18.
   - Part 1: all 24 expected manifest headers located; versions and requested permissions recorded; selected controller filters, command dispatch, provider identities and M18 catalogue execution inspected against pinned source.
   - Part 1 offline collector executed successfully on 2026-12-18. Exact XIV commit: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
   - Existing mechanical report: `port/phase-0/phase-0a-e698ed5-report/`.
   - Existing inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates, 125 embedded module candidates.
   - Part 2: corrected `ui.native` request count to 11; investigated five M18 source differences B01–B05; documented native fallback, spell provenance and status artwork discrepancies; supplied extended offline validation material.
   - Preserve the effective embedded behavior of divergent modules. Do not automatically regenerate the existing bundles from loose sources.
   - Audit material: `port/phase-0/`.
   - Latest response: `chat history/004-astra-response-2026-12-18-phase-0a-part-2.md`.
   - Remaining: execute and review Part 2 verification; finish effective module, asset, settings, dependency, pointer, keyboard, controller, native ownership, recurring-work and packaging audit.
   - Do not start Phase 0B until Phase 0A is complete.
```

Replace the paragraph immediately following the numbered development-phase list with:

```markdown
Phase 0A is in progress. The initial collector has been executed successfully. Five loose-versus-embedded source discrepancies have been investigated and must be preserved as compatibility baselines until deliberately reconciled. Extended offline verification and the remaining semantic source audit are pending. No probe package, runtime gameplay implementation or Android validation exists yet.
```

Add the following item to the numbered reading order after the existing Part 1 response, renumbering the screenshot item accordingly:

```markdown
5. **Phase 0A Part 2 response (2026-12-18)** — source inventory reconciliation, bundle discrepancies B01–B05, permission-count correction, HUD and asset findings, extended offline validator:
   - Repo path: `chat history/004-astra-response-2026-12-18-phase-0a-part-2.md`
   - Raw: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/chat%20history/004-astra-response-2026-12-18-phase-0a-part-2.md
   - Read `port/phase-0/BUNDLE-DIVERGENCES.md`, `PACKAGING-AUDIT.md`, `ASSET-AUDIT.md`, `HUD-CONFLICTS.md`, `PART-2-VALIDATION.md`, the Part 2 validator and regression fixtures.
   - Read the Part 2 generated results if present.
```

Add the following entry to the verified chat-history listing when this response has been uploaded:

```markdown
- `004-astra-response-2026-12-18-phase-0a-part-2.md`
```

Replace the current status and next-task paragraphs under `## Current status and next task` with:

```markdown
Phase 0A is in progress. Preparation, architectural ownership and the initial collector execution are complete. Part 2 identified five behaviorally significant M18 bundle discrepancies and corrected the requested `ui.native` permission count to 11.

Next task: execute and review `port/phase-0/tools/verify_part2.py` and its regression tests using the pinned XIV Git repository. Review the generated asset, syntax, loader and divergence results. Continue the effective-source and semantic dependency audit without changing the existing Android installation. Do not begin Phase 0B until Phase 0A is complete.
```

## 16.3 `PROJECT-STATE.md`

Replace the outdated collector and audit-progress lines in the current-status section with:

```markdown
- 🔄 Phase 0A source audit in progress — Part 2 prepared 2026-12-18.
- All 24 expected manifests located; version and permission regression baseline recorded.
- Selected controller filters and provider dependencies reproduced against pinned source.
- Pinned Vana command dispatch confirms first eligible loaded owner for duplicate mod commands.
- Pad Bars historical identity discrepancy and Skillchain provider identity discrepancy reproduced statically.
- Additional audit findings A01–A15 recorded.
- Initial offline collector executed successfully on 2026-12-18.
- Exact XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
- Existing report: `port/phase-0/phase-0a-e698ed5-report/`.
- Mechanical inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates and 125 embedded module candidates.
- Corrected requested `ui.native` count: 11.
- Five M18 bundle differences B01–B05 investigated; preserve effective embedded behavior pending deliberate reconciliation.
- Extended offline validator and regression tests supplied but not yet executed.
- Exhaustive effective-source, asset, settings, dependency, controller, native ownership, migration and performance review remains incomplete.
- Latest response: `chat history/004-astra-response-2026-12-18-phase-0a-part-2.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe not yet built; first milestone `xihq-vana-0.1.0-probe1.zip`.
- No Android validation yet.
```

Replace the text under `## Next task` with:

```markdown
Complete Phase 0A Part 2 validation using `port/phase-0/PART-2-VALIDATION.md`, `port/phase-0/tools/verify_part2.py` and `port/phase-0/tests/regression/test_verify_part2.py`.

Review the generated results, including B01–B05, effective source hashes, loader lists, asset integrity, manifest comparisons and Lua 5.4 syntax.

Continue Phase 0A with exhaustive effective-module, dependency, command, controller, pointer, keyboard, native ownership, storage, migration and recurring-work review.

Do not automatically regenerate divergent M18 bundles from loose sources.

Do not mark extended offline validation complete without executed results.

Do not begin Phase 0B until Phase 0A is complete.
```

## 16.4 `port/phase-0/MOD-INVENTORY.md`

Replace:

```markdown
- ui.native: 12
```

With:

```markdown
- ui.native: 11
```

Replace the outstanding verification section with:

```markdown
## Outstanding verification

- Initial mechanical Git tree inventory completed; independent Part 2 reconciliation pending.
- Initial manifest TOML inventory completed; full client-schema compatibility review pending.
- Confirm effective entry and module-loading paths.
- Identify loaded runtime IDs through later passive diagnostics.
- Review all physical and embedded Lua source relationships.
- Complete asset integrity and packaging validation.
- Verify settings schemas and independent persistent-data ownership.

## Part 2 correction

The original prose reported 12 ui.native permission requests.

The regression fixture and executed collector establish 11.

The requesting packages are focus-target-xiv, hotbars-xiv, suggestions,
target-bar-xiv, xiv-buff-bar, xiv-cast-bar, xiv-exp-bar,
xiv-hud-toggles, xiv-party-list, xiv-status-art and xiv-ui-skin.

Permission requests do not establish actual grants.
```

## 16.5 `port/phase-0/AUDIT-PROGRESS.md`

Append:

```markdown
## Phase 0A Part 2 — 2026-12-18

Status: IN PROGRESS

### Completed

- Reconciled initial collector execution with stale project-state prose.
- Corrected ui.native requested-permission count from 12 to 11.
- Recorded full XIV commit e698ed53f7feb0cad7ebc08cda7871ea42eb88fd.
- Investigated all five reported bundle source differences.
- Established effective embedded source as the compatibility baseline
  for B01–B05.
- Inspected Focus, Target Bar and Party List loader paths.
- Inspected native fallback discrepancies.
- Identified Target Bar spell provenance and Threnody artwork differences.
- Identified Party List status artwork differences for 110 and 294.
- Recorded additional findings A07–A15.
- Prepared BUNDLE-DIVERGENCES.md.
- Prepared initial ASSET-AUDIT.md.
- Prepared initial PACKAGING-AUDIT.md.
- Prepared initial HUD-CONFLICTS.md.
- Prepared extended offline validator and regression tests.

### Execution status

Part 1 collector: PASS, previously executed.

Part 2 validator: NOT YET EXECUTED.

Lua 5.4 complete syntax pass: NOT YET EXECUTED.

Android runtime validation: NOT PERFORMED.

### Remaining

- Execute Part 2 validation.
- Review all generated result records.
- Complete effective-module dependency resolution.
- Complete manifest settings and saved-data schemas.
- Complete controller, keyboard and pointer inventories.
- Complete command and provider registries.
- Complete native visibility and skin ownership.
- Complete recurring timer and frame-work review.
- Verify packaging against pinned Android installer implementation.
- Finish all ten required Phase 0A audit documents.

### Restrictions

Do not automatically synchronize the five divergent bundles.

Do not change the existing Android installation.

Do not begin Phase 0B before Phase 0A is complete.

Latest response:

chat history/004-astra-response-2026-12-18-phase-0a-part-2.md
```

## 16.6 `port/phase-0/SOURCE-REVISION.txt`

Complete replacement file:

```text
PROJECT=xihq-vana
PHASE=0A
AUDIT_PART=2
AUDIT_DATE=2026-12-18
AUDIT_STATUS=IN_PROGRESS

SPECIFICATION=1.0
SPECIFICATION_PATH=chat history/xihq-vana-port-plan-v1.0.md

XIV_REPOSITORY=erburnhot4-commits/vana-xiv-mods
XIV_REVISION=e698ed5
XIV_FULL_REVISION=e698ed53f7feb0cad7ebc08cda7871ea42eb88fd
XIV_EXPECTED_MOD_COUNT=24

VANA_REPOSITORY=arusiasotto/vana-client
VANA_REVISION=de46e1bda5281aa517f2bc3fcc7e24f96da3c668
TARGET_PLATFORM=Android
TARGET_UI=Modern
FALLBACK_UI=Classic Lite
TARGET_LUA=5.4
TARGET_DEVICE=Motorola moto g57 power
TARGET_GPU=Adreno 710
TARGET_SERVER=CatsEyeXI

TARGET_FPS=60
PREFERRED_DELTA_MS=0.30
NORMAL_CEILING_MS=0.50
COMBAT_CEILING_MS=0.75

FIRST_PACKAGE=xihq-vana-0.1.0-probe1.zip
PACKAGE_CREATED=false

PART1_COLLECTOR_EXECUTED=true
PART1_COLLECTOR_PASSED=true
PART1_TRACKED_OBJECTS=4201
PART1_MANIFEST_COUNT=24
PART1_LUA_FILE_COUNT=230
PART1_ASSET_CANDIDATES=3937
PART1_EMBEDDED_MODULE_CANDIDATES=125
PART1_BUNDLE_DIFFERENCES=5

UI_NATIVE_REQUEST_COUNT=11
ACTIONS_REQUEST_COUNT=10
INPUT_CAPTURE_REQUEST_COUNT=4
AUTOMATION_REQUEST_COUNT=1
PACKETS_READ_REQUEST_COUNT=1
EMPTY_PERMISSION_MANIFEST_COUNT=5

PROTECTED_BUNDLE_DIFFERENCES=B01,B02,B03,B04,B05
AUTOMATIC_BUNDLE_RECONCILIATION=false

OFFLINE_TESTS_EXECUTED=true
PART2_VALIDATOR_EXECUTED=false
PART2_VALIDATOR_PASSED=false
LUA54_SYNTAX_COMPLETE=false
LUA_RUNTIME_TESTS_EXECUTED=false
ANDROID_TESTS_EXECUTED=false
EXHAUSTIVE_TREE_VERIFIED=false
SEMANTIC_AUDIT_COMPLETE=false
PHASE_0A_COMPLETE=false
PHASE_0B_STARTED=false
```

---

# 17. Files produced

## 17.1 Response document

Save this entire response as:

```text
chat history/004-astra-response-2026-12-18-phase-0a-part-2.md
```

This response document is the complete content of that file.

## 17.2 New repository files

| # | Exact repository path |
|---:|---|
| 1 | `port/phase-0/BUNDLE-DIVERGENCES.md` |
| 2 | `port/phase-0/PACKAGING-AUDIT.md` |
| 3 | `port/phase-0/ASSET-AUDIT.md` |
| 4 | `port/phase-0/HUD-CONFLICTS.md` |
| 5 | `port/phase-0/tests/regression/bundle-divergences.json` |
| 6 | `port/phase-0/tools/verify_part2.py` |
| 7 | `port/phase-0/tests/regression/test_verify_part2.py` |
| 8 | `port/phase-0/PART-2-VALIDATION.md` |

## 17.3 Existing repository files to update

| # | Exact repository path | Update method |
|---:|---|---|
| 1 | `START-HERE.md` | Replacement sections in 16.2 |
| 2 | `PROJECT-STATE.md` | Replacement sections in 16.3 |
| 3 | `port/phase-0/MOD-INVENTORY.md` | Replacement sections in 16.4 |
| 4 | `port/phase-0/AUDIT-PROGRESS.md` | Append section 16.5 |
| 5 | `port/phase-0/SOURCE-REVISION.txt` | Complete replacement in 16.6 |

## 17.4 Resulting relevant repository tree

```text
xihq-vana/
├── START-HERE.md
├── PROJECT-STATE.md
├── chat history/
│   ├── README.md
│   ├── xihq-vana-port-plan-v1.0.md
│   ├── 001-astra-response-2026-12-18-preparation.md
│   ├── 002-astra-response-2026-12-18-phase-0a-part-1.md
│   ├── 003-astra-response-2026-12-18-phase-0a-intake-blocked.md
│   └── 004-astra-response-2026-12-18-phase-0a-part-2.md
└── port/
    ├── reference-screenshots/
    │   ├── README.md
    │   ├── 2026-12-18-current-setup-commands.jpg
    │   └── 2026-12-18-current-setup-chat.jpg
    └── phase-0/
        ├── AUDIT-PROGRESS.md
        ├── MOD-INVENTORY.md
        ├── MOD-OWNERSHIP.md
        ├── MOD-DEPENDENCIES.md
        ├── CONTROLLER-CONFLICTS.md
        ├── COMMAND-CONFLICTS.md
        ├── PERFORMANCE-AUDIT.md
        ├── BUNDLE-DIVERGENCES.md
        ├── PACKAGING-AUDIT.md
        ├── ASSET-AUDIT.md
        ├── HUD-CONFLICTS.md
        ├── PART-2-VALIDATION.md
        ├── SOURCE-REVISION.txt
        ├── tools/
        │   ├── audit.py
        │   └── verify_part2.py
        ├── tests/
        │   └── regression/
        │       ├── mod-identities.json
        │       ├── controller-inputs.json
        │       ├── bundle-divergences.json
        │       └── test_verify_part2.py
        └── phase-0a-e698ed5-report/
            ├── summary.json
            ├── tree.json
            ├── manifests.json
            ├── lua-files.json
            ├── assets.json
            ├── bundles.json
            ├── source-candidates.json
            ├── command-registrations.json
            ├── commands.json
            ├── providers.json
            ├── consumers.json
            └── imports.json
```

This is the relevant audit tree, not a claim that the entire repository contains no other files.

## 17.5 Generated reports after execution

Once executed and reviewed, store the new structured report under:

```text
port/phase-0/phase-0a-e698ed5-part2-report/
```

Keep the original report.

Do not replace it with the new one.

Review the source-containing diagnostic diffs before publishing them.

Suggested commit message:

```text
Phase 0A Part 2: protect M18 divergences and extend offline verification
```

---

# 18. What I need from you

One development-side action is needed to complete the new validation evidence.

**Run the Part 2 validator and regression tests on the development computer, or have the same environment that executed Part 1 run them.**

From the root of `xihq-vana`, with the existing XIV repository alongside it:

```bash
python3 -m py_compile port/phase-0/tools/verify_part2.py

python3 port/phase-0/tools/verify_part2.py --self-test

python3 port/phase-0/tests/regression/test_verify_part2.py

git -C ../vana-xiv-mods rev-parse e698ed5

luac5.4 -v

python3 port/phase-0/tools/verify_part2.py \
  --xiv ../vana-xiv-mods \
  --out ../phase-0a-e698ed5-part2-report \
  --luac luac5.4
```

Return or upload:

1. Regression-test terminal output.
2. `summary.json`.
3. `owners.json`.
4. `loaders.json`.
5. `unresolved-imports.json`.
6. `unresolved-assets.json`.
7. `alternative-target-artwork.json`.
8. `command-collisions.json`.
9. `lua-syntax.json` if any syntax checks fail.
10. Any verification exception or error message in full.

Preferably retain the complete generated report for subsequent review.

If Lua 5.4 is unavailable, run the no-compiler command in `PART-2-VALIDATION.md`. That still permits substantial mechanical verification, with the syntax gate remaining open.

**No Android device testing is required now.**

No screenshots, controller model, installed client version, saved bindings, additional server approval or configuration changes are needed for this installment.

---

# 19. Next step

**Step 1 — 🔄 Phase 0A Part 3: Effective execution and semantic dependency audit.**

Trigger: availability of the Part 2 offline verification results for reconciliation.

Continue with effective Lua module resolution, startup dependencies, dynamic imports, complete command and service ownership, controller registrations, keyboard bindings and pointer-dependent interactions.

Carry forward B01–B05 as protected compatibility baselines.

Do not rebuild the existing installation.

Do not begin `xihq-vana-0.1.0-probe1.zip` until Phase 0A has passed its remaining static audit gates.

**The most important result of Part 2 is that blindly rebuilding the current XIV collection from its loose Lua sources would not necessarily preserve the behavior or appearance of the working setup. The project now has explicit regression evidence to prevent that mistake.**
````_

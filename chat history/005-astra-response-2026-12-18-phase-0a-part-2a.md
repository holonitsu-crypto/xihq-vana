# XIHQ Vana — Phase 0A, Part 2 — Source inventory and bundled-source audit

**Continuing:** Step 1 — 🔄 Phase 0A — Complete source and dependency audit.
**Deliverable:** Verified source inventory, effective Lua module identification, asset and packaging analysis, and reproducible offline validation.
**This reply:** Part 2A — collector-result reconciliation, five M18 discrepancies, newly confirmed visual compatibility risks, and an additional offline validation program.
**Status:** Phase 0A remains in progress. Phase 0B has not started.

Date: 2026-12-18  
Repository: `holonitsu-crypto/xihq-vana`  
Specification: Plan v1.0  
Authorized scope: Phase 0 only

---

# 1. Project-state reconciliation

## 1.1 Important discovery: the original collector has already run

The current repository contains the results of the previously supplied offline collector.

This resolves an important discrepancy between the project documents.

| Document | Recorded position |
|---|---|
| START-HERE.md — step summary | Collector execution and validation pending |
| START-HERE.md — chat-history notes | Collector executed; report uploaded |
| PROJECT-STATE.md | Collector not yet executed |
| AUDIT-PROGRESS.md — appended validation record | Collector executed successfully |
| Generated summary.json | Mechanical checks passed |
| SOURCE-REVISION.txt | Offline tests recorded as false |

The generated report and appended execution record supersede the earlier statements that the collector has not run.

I am therefore **not repeating Phase 0A Part 1 or asking you to execute the original collector again as an outstanding prerequisite**.

The distinction is:

- Original inventory collector execution: completed.
- Original collector mechanical checks: passed.
- Complete semantic source audit: incomplete.
- Lua execution validation: incomplete.
- Android validation: incomplete.

Evidence: `port/phase-0/AUDIT-PROGRESS.md` and the generated `summary.json`. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/AUDIT-PROGRESS.md))

## 1.2 Earlier blocked response

Response 003 was produced using an older repository state.

Its requests for the missing end of response 001 and confirmation of the chat-history directory are no longer controlling prerequisites.

The current START-HERE.md explicitly supplies the verified history list and instructs the reader not to block on directory enumeration failure.

I have followed that instruction.

The next response number is therefore **004**, based on the supplied authoritative fallback list. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/START-HERE.md))

## 1.3 Remaining access limitations

I cannot directly commit to GitHub, execute local programs, produce verified ZIP archives or run the Android client from this chat. I can provide complete repository-ready source files, validation programs and exact execution instructions.

The following distinction is important: the written project documents were retrieved in full, but the large generated machine-readable evidence collection could not all be inspected line by line within this installment.

I am not claiming that exhaustive reading or complete Phase 0A verification has occurred.

---

# 2. Mandatory reading and evidence coverage

## 2.1 Controlling documents

| Repository path | Result |
|---|---|
| `START-HERE.md` | Read in full |
| `PROJECT-STATE.md` | Read in full |
| `chat history/xihq-vana-port-plan-v1.0.md` | Read in full, all 27 sections |
| `chat history/001-astra-response-2026-12-18-preparation.md` | Read in full, including final lines |
| `chat history/002-astra-response-2026-12-18-phase-0a-part-1.md` | Read in full |
| `chat history/003-astra-response-2026-12-18-phase-0a-intake-blocked.md` | Read in full |
| `chat history/README.md` | Read in full |
| `port/reference-screenshots/README.md` | Read in full |
| `port/reference-screenshots/2026-12-18-current-setup-commands.jpg` | Actual image inspected |
| `port/reference-screenshots/2026-12-18-current-setup-chat.jpg` | Actual image inspected |

The controlling specification still requires completion of the static audit before beginning the passive probe.

The conceptual layout in the plan does not supersede the existing screenshot layout.

Sources: controlling documents, preparation response, Part 1 and reference images. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/START-HERE.md))

## 2.2 Existing audit material

| Repository path under `port/phase-0/` | Result |
|---|---|
| `AUDIT-PROGRESS.md` | Read in full |
| `MOD-INVENTORY.md` | Read in full |
| `MOD-OWNERSHIP.md` | Read in full |
| `CONTROLLER-CONFLICTS.md` | Read in full |
| `COMMAND-CONFLICTS.md` | Read in full |
| `MOD-DEPENDENCIES.md` | Read in full |
| `PERFORMANCE-AUDIT.md` | Read in full |
| `SOURCE-REVISION.txt` | Read in full |
| `tools/audit.py` | Read in full |
| `tests/regression/mod-identities.json` | Read in full |
| `tests/regression/controller-inputs.json` | Read in full |

Both fixtures referenced by the existing collector were accessible.

The additional suggested fixture paths `commands.json` and `compatibility.json` under `tests/regression/` were inaccessible. Their existence is not established.

Sources: existing audit documents and collector. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/MOD-INVENTORY.md))

## 2.3 Generated evidence

Report directory:

`port/phase-0/phase-0a-e698ed5-report/`

| File | Reported lines | Inspection |
|---|---:|---|
| `summary.json` | 56 | Complete |
| `tree.json` | 29,409 | Partial |
| `assets.json` | 27,561 | Partial, including targeted asset verification |
| `lua-files.json` | 1,612 | Partial |
| `manifests.json` | 1,961 | Partial, including permission reconciliation |
| `bundles.json` | 1,002 | Partial, including discrepancy investigation |
| `source-candidates.json` | 24,182 | Partial |
| `command-registrations.json` | 254 | Partial |
| `commands.json` | 373 | Partial |
| `providers.json` | 327 | Partial |
| `consumers.json` | 134 | Partial |
| `imports.json` | 1,517 | Partial |

All twelve generated report paths were accessible individually.

The incomplete portions remain a mandatory verification requirement. They must not be silently treated as reviewed merely because the collector generated them.

Sources: generated reports. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/summary.json))

## 2.4 Directory-access failures

The following requests were inaccessible:

```text
https://github.com/holonitsu-crypto/xihq-vana/tree/main/chat%20history

https://github.com/holonitsu-crypto/xihq-vana/tree/main/port/reference-screenshots

https://github.com/holonitsu-crypto/xihq-vana/tree/main/port/phase-0/tests/regression

https://api.github.com/repos/holonitsu-crypto/xihq-vana/git/trees/main?recursive=1
```

Individual raw files and both screenshot images were accessible.

Consequently:

- Chat history uses the explicit fallback list in START-HERE.md.
- Screenshot verification is complete.
- Additional unnamed regression fixtures remain VERIFY.
- No request for directory confirmation is necessary at present.

## 2.5 Scope of this installment

Because exhaustive generated-report reading remains incomplete, the findings below are limited to independently inspected source paths and mechanically recorded inventory evidence.

This is an incremental audit installment, not the final acceptance of the complete report collection.

---

# 3. Pinned source baseline

## 3.1 XIV collection

Repository:

```text
erburnhot4-commits/vana-xiv-mods
```

Previously recorded abbreviated pin:

```text
e698ed5
```

Full revision established by the uploaded collector output:

```text
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd
```

## 3.2 Vana Client

Repository:

```text
arusiasotto/vana-client
```

Pinned revision:

```text
de46e1bda5281aa517f2bc3fcc7e24f96da3c668
```

## 3.3 Revision policy

All new validation code in this installment uses the complete XIV commit identifier.

No branch substitution is permitted.

No newer client implementation is presumed to be compatible merely because a newer branch contains similar documentation.

The existing project pins remain unchanged.

---

# 4. Mechanical inventory reconciliation

## 4.1 Verified collector results

The uploaded report establishes the following results.

| Metric | Recorded result |
|---|---:|
| Tracked Git objects | 4,201 |
| Expected manifests | 24 |
| Parsed manifests | 24 |
| Physical Lua files | 230 |
| Asset candidates | 3,937 |
| Embedded module candidates | 125 |
| Capture-permission folders | 4 |
| Mechanical errors | 0 |
| Bundle warnings | 5 |
| Mechanical checks | PASS |
| Semantic audit | INCOMPLETE |
| Lua executed | NO |
| Android tested | NO |

These are actual previously recorded collector results, not estimates.

Source: generated `summary.json`. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/summary.json))

## 4.2 Important distinction: files versus executable modules

The following calculation is incorrect:

```text
230 physical Lua files
+ 125 embedded modules
= 355 independent runtime modules
```

The physical Lua inventory includes:

- Entry points.
- Loose supporting modules.
- Generated bundle containers.
- Data modules.
- Potentially inactive source copies.

The embedded inventory contains source bodies that can duplicate or supersede loose modules.

The correct accounting requires:

```text
Physical files
    |
    +-- Entry points
    |
    +-- Ordinary imported files
    |
    +-- Bundle containers
    |       |
    |       +-- Embedded module bodies
    |
    +-- Loose copies shadowed by embedded bodies
    |
    +-- Unresolved or conditional sources
```

This distinction is demonstrated directly by the pinned loaders inspected in Section 6.

## 4.3 Asset-count interpretation

The original collector classifies most non-Lua files outside its excluded document and manifest extensions as asset candidates.

Therefore:

```text
3,937 asset candidates
```

does not yet mean:

```text
3,937 validated graphical assets
```

Further checks must distinguish:

- PNG images.
- Other image formats.
- Data files.
- Generated resources.
- Non-runtime content.
- Exact duplicate content.
- Missing referenced assets.
- Invalid images.
- Orphaned assets.
- Case-sensitive path discrepancies.
- Assets needed exclusively by loose-source variants.

The existing collector does not fully perform those checks. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/tools/audit.py))

---

# 5. Finding A07 — incorrect ui.native permission count

## 5.1 Finding

The Part 1 inventory prose records:

```text
ui.native: 12
```

The actual regression fixture and generated collector report establish:

```text
ui.native: 11
```

I independently counted the permission-bearing entries in the complete regression fixture.

The eleven packages are:

1. `focus-target-xiv`
2. `hotbars-xiv`
3. `suggestions`
4. `target-bar-xiv`
5. `xiv-buff-bar`
6. `xiv-cast-bar`
7. `xiv-exp-bar`
8. `xiv-hud-toggles`
9. `xiv-party-list`
10. `xiv-status-art`
11. `xiv-ui-skin`

The generated manifest evidence supports this corrected count. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/tests/regression/mod-identities.json))

## 5.2 Corrected permission table

| Requested permission | Packages |
|---|---:|
| `ui.native` | 11 |
| `actions` | 10 |
| `input.capture` | 4 |
| `automation` | 1 |
| `packets.read` | 1 |
| No requested permissions | 5 |

The five packages with empty requested permissions are:

- `player-bars-xiv`
- `timers`
- `xiv-config`
- `xiv-parser`
- `xiv-skillchain`

These categories overlap except for the empty-permission category.

The permission totals must not be summed to determine the number of installed mods.

## 5.3 Engineering significance

This is a documentation error, not a reason to change any manifest.

The permission inventory must continue to distinguish:

1. Requested permission.
2. Permission granted on the device.
3. Functionality requiring that permission.
4. Functionality actually exercised.
5. Functionality capable of degrading when permission is unavailable.

Only the first category is settled by this count.

## 5.4 Disposition

```text
A07
Classification: DOCUMENTATION DISCREPANCY
Evidence: FIXTURE + GENERATED REPORT
Correction: 12 -> 11
Installed modification required: NO
```

---

# 6. Finding A08 — M18 source divergence affects actual execution

## 6.1 Five recorded discrepancies

The original collector found five embedded modules whose normalized source differs from the corresponding loose source.

| Package | Bundle | Module |
|---|---|---|
| `focus-target-xiv` | `_m18_01.lua` | `src.xiv` |
| `target-bar-xiv` | `_m18_10.lua` | `src.xiv` |
| `target-bar-xiv` | `_m18_11.lua` | `src.combat` |
| `target-bar-xiv` | `_m18_12.lua` | `src.status_png` |
| `xiv-party-list` | `_m18_02.lua` | `src.status_png` |

The collector's comparison normalizes line endings and accounts for the initial newline of Lua long-bracket strings.

These five differences therefore remain after that normalization.

Source: collector implementation and report warnings. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/tools/audit.py))

## 6.2 Loader verification

I inspected the pinned entry-point loaders of all three affected packages.

### Focus and Last Target

Source:

```text
focus-target-xiv/init.lua
```

The implementation explicitly installs:

```text
_m18_00
_m18_01
```

Its startup import list includes `src.xiv`.

Its custom module resolution checks the installed bundle source before delegating to the original loader.

Consequently, the differing embedded `src.xiv` is on the ordinary startup path.

### Target Bar

Source:

```text
target-bar-xiv/init.lua
```

The loader installs thirteen bundle chunks, numbered 00 through 12.

The startup import list includes:

```text
src.xiv
src.combat
```

The embedded `src.xiv` additionally imports `src.status_png`.

All three differing Target Bar modules therefore have identified source-level execution paths.

### Party List

Source:

```text
xiv-party-list/init.lua
```

The loader installs:

```text
_m18_00
_m18_01
_m18_02
```

The startup imports include `src.xiv`.

The embedded `src.xiv` in `_m18_01.lua` imports `src.status_png`, which is supplied by `_m18_02.lua`.

Therefore, the differing Party List mapping is also on an identified startup dependency path.

Sources: pinned entry loaders, Target Bar imports and embedded renderers. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/init.lua))

## 6.3 Effective source matrix

| Package | Module | Startup relationship | Expected implementation |
|---|---|---|---|
| Focus | `src.xiv` | Direct startup import | Embedded |
| Target Bar | `src.xiv` | Direct startup import | Embedded |
| Target Bar | `src.combat` | Direct startup import | Embedded |
| Target Bar | `src.status_png` | Imported by embedded renderer | Embedded |
| Party List | `src.status_png` | Imported by embedded renderer | Embedded |

Classification:

```text
SOURCE-confirmed static resolution
```

This establishes the expected source selection when the shipped package initializes normally.

It does not establish successful execution on Adam's device. Android execution remains VERIFY.

## 6.4 Consequence for development

**The loose sources cannot automatically be treated as the preferred visual or behavioral baseline.**

In particular, a blanket regeneration of all M18 bundles from their loose sources would potentially introduce changes to three protected packages before any intentional adaptation had been made.

That is not acceptable.

Future companion development must begin with a reconciled source baseline.

For every mismatching module:

1. Preserve the original bundle.
2. Preserve the loose source.
3. Extract the embedded source without executing it.
4. Generate an exact comparison.
5. Identify behavior and artwork differences.
6. Establish which behavior represents the installed baseline.
7. Make any intended change explicitly.
8. Regenerate and verify the bundle.
9. Test the actual bundled path.
10. Retain rollback material.

No bundle replacement is authorized by this installment.

---

# 7. Finding A09 — Target Bar has two different status-art pipelines

## 7.1 Source comparison

The Target Bar discrepancy is not limited to whitespace or comments.

I confirmed a coordinated difference involving:

```text
src.combat
src.xiv
src.status_png
```

These modules collectively affect the information available when selecting status artwork.

## 7.2 Combat observer

### Embedded source

```text
target-bar-xiv/_m18_11.lua
```

The inspected implementation tracks fallback status timing and cached timer-provider information.

### Loose source

```text
target-bar-xiv/src/combat.lua
```

The loose variant additionally tracks information about the action that applied a status through `C.src`.

The relevant source paths include recording source information and clearing it during applicable battle messages and zone changes.

This is a behavioral discrepancy, not merely an alternative formatting of the same program. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_11.lua))

## 7.3 Status renderer

The embedded renderer selects an icon using the status identifier.

The loose renderer additionally supplies the applying spell information to the lookup.

| Implementation | Lookup inputs |
|---|---|
| Embedded Target Bar renderer | Status ID |
| Loose Target Bar renderer | Status ID and applying spell |

Sources:

```text
target-bar-xiv/_m18_10.lua
target-bar-xiv/src/xiv.lua
```

The distinction is visible at the actual status-rendering call site. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_10.lua))

## 7.4 Status 217 — concrete example

The embedded Target Bar status mapping contains the following relationship:

```text
Status ID: 217
Icon: 215431
Path: img/status/215431.png
```

The loose status module contains additional logic for selecting element-specific Threnody artwork when the applying spell can be identified.

Examples of the alternative icon selection present in the loose source include:

| Element | Loose-source icon number |
|---|---:|
| Fire | 621 |
| Ice | 1702 |
| Wind | 685 |
| Earth | 5025 |
| Lightning | 576 |
| Water | 431 |
| Light | 3135 |
| Dark | 3136 |

The loose variant retains a generic fallback when the spell cannot be determined.

The embedded lookup does not implement that additional spell-dependent selection path.

Sources: pinned embedded and loose status modules. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_12.lua))

## 7.5 Asset verification

The generated asset inventory contains:

```text
target-bar-xiv/img/status/215431.png
```

Recorded size:

```text
1,805 bytes
```

Recorded Git object:

```text
0b54628877f77df22584f24e4ba8f1e778a25a0a
```

This establishes the presence of the generic artwork in the tracked inventory.

It does not independently establish successful PNG decoding or device rendering. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/assets.json))

## 7.6 Engineering decision

Do not automatically regenerate Target Bar from its current loose source.

The original plan classifies Target Bar as KEEP.

The source discrepancy reinforces that decision.

For the initial integration:

- Retain the original Target Bar package.
- Preserve the effective embedded status pipeline.
- Do not add a competing effect observer.
- Do not duplicate the Target Bar renderer.
- Do not silently introduce element-specific icon behavior.
- Treat any future status-art improvement as an explicit, separately reviewed change.

## 7.7 Performance consequence

The loose implementation's additional source tracking and conditional spell lookup must not be included automatically in performance estimates for the existing embedded implementation.

Existing and proposed workloads must be measured separately.

```text
A09
Classification: EFFECTIVE SOURCE / VISUAL BEHAVIOR DIVERGENCE
Affected package: target-bar-xiv
Affected modules: 3
Risk: High for unintended visual changes
Automatic repair: Forbidden
Android manifestation: VERIFY
```

---

# 8. Finding A10 — Party List status mapping differs from loose source

## 8.1 Verified artwork differences

The Party List embedded status map and loose status map contain visibly different mappings.

Two concrete differences are:

| Status ID | Embedded mapping | Loose mapping |
|---:|---:|---:|
| 110 | 215567 | 214833 |
| 294 | No mapped replacement | 229047 |

Sources:

```text
xiv-party-list/_m18_02.lua
xiv-party-list/src/status_png.lua
```

The mapping discrepancy is visible directly in the two source tables. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/_m18_02.lua))

## 8.2 Expected behavior for status 110

With the identified embedded execution path:

```text
Status 110
    |
    +-- Embedded mapping
    |
    +-- img/status/215567.png
```

With the loose mapping:

```text
Status 110
    |
    +-- Loose mapping
    |
    +-- img/status/214833.png
```

This is a direct potential artwork substitution.

## 8.3 Expected behavior for status 294

The embedded map does not assign a replacement artwork entry for status 294.

The loose map does.

The inspected Party List renderer falls back to a native status icon when its replacement lookup has no path.

Consequently, if status 294 reaches that rendering path:

| Implementation | Expected artwork behavior |
|---|---|
| Embedded | Native status fallback |
| Loose | Explicit XIV artwork |

This is a source-derived conclusion, not a claim about whether the status is currently visible on Adam's character. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/_m18_01.lua))

## 8.4 Asset inventory evidence

All three relevant artwork paths appear in the generated inventory.

| Path under `xiv-party-list/img/status/` | Bytes |
|---|---:|
| `215567.png` | 1,693 |
| `214833.png` | 1,239 |
| `229047.png` | 1,676 |

The corresponding Git object identifiers are:

```text
215567.png
03839b05b205e3fd62b5e2f8bdeb475245f911f4

214833.png
0b2d8d7725328bad3970bd5e96d74ed35de0af1a

229047.png
d7ef4d3d16a5014c1ccd78dda81aae0331d30ebe
```

Sources: generated asset inventory. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/assets.json))

## 8.5 Important packaging consequence

An asset may exist in a package without being selected by its effective bundled implementation.

Therefore:

```text
Asset exists
```

is not equivalent to:

```text
Asset is currently used
```

Correspondingly, an automatic asset-cleanup program that looks only at effective embedded references could remove assets needed by editable source variants.

The initial integration must not perform automatic asset pruning.

## 8.6 Engineering decision

Party List remains an independent ADAPT package.

When a future controller adapter is introduced:

- Preserve its existing renderer.
- Preserve its effective status mapping.
- Preserve native fallback behavior.
- Do not regenerate unrelated status resources.
- Keep all original artwork until the dependency graph is complete.
- Test status 110 and status 294 explicitly after any bundle regeneration.

```text
A10
Classification: EFFECTIVE STATUS-ART DIVERGENCE
Affected package: xiv-party-list
Risk: High for unintended artwork substitution
Automatic repair: Forbidden
```

---

# 9. Finding A11 — Target Bar and Timers workload relationship

## 9.1 Newly verified scheduling behavior

The effective Target Bar combat implementation contains more than one kind of periodic work.

The inspected embedded implementation contains:

- A per-target timer-provider cache.
- A cache freshness threshold of approximately 0.2 seconds.
- A recurring off-target reconciliation callback with a 0.25-second configured period.
- An upper bound of eight fallback target IDs processed by one reconciliation invocation.
- A separate one-second cleanup callback.
- Invalidation on relevant combat messages.
- Clearing of applicable transient state during zoning.

Source:

```text
target-bar-xiv/_m18_11.lua
```

This is confirmed directly in the embedded implementation. ([raw.githubusercontent.com](https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/_m18_11.lua))

## 9.2 Correct workload interpretation

A configured callback period of 0.25 seconds implies a nominal scheduling target of four invocations per second.

An eight-target reconciliation limit implies a nominal upper bound of:

```text
4 invocations/second × 8 targets
= 32 target reconciliation visits/second
```

This is not equivalent to 32 guaranteed inter-mod calls per second.

Actual provider requests depend on:

- Number of tracked fallback targets.
- Cache freshness.
- Other reads updating the same cache.
- Timer dispatch behavior.
- Combat activity.
- Runtime availability of the provider.

The reconciliation callback also constructs a target-ID collection and sorts it before applying its bounded processing loop.

Therefore, the eight-target cap does not bound every operation inside that callback.

## 9.3 Consequence for XIHQ

The future integrated crossbar and HUD focus should not continuously request complete target-effect information.

Preferred behavior:

```text
Ordinary gameplay:
    Existing Target Bar observers continue.

HUD focus enters target:
    Request the necessary compact information.

Focused target changes:
    Refresh the selected target information.

HUD focus exits:
    Stop additional focus-specific work.
```

This is a design recommendation.

It is not evidence that every desired detail-access service already exists.

## 9.4 Performance classification

| Workload | Existing implementation | New work introduced here |
|---|---|---|
| Target effect caching | Present | None |
| Off-target reconciliation | Present | None |
| Combat-message observation | Present | None |
| Periodic cleanup | Present | None |
| Additional cross-mod polling | Not introduced | None |
| Additional renderer | Not introduced | None |

No measured CPU or frame-time cost is claimed.

---

# 10. Finding A12 — mechanical candidate counts require deduplication

The existing collector scans ordinary loose source and extracted embedded bodies.

This is correct for collecting potential evidence.

It is not sufficient to count effective runtime work.

For example, the generated provider report contains occurrences of configuration service registration in both a loose module and its embedded equivalent.

The generated consumer report also contains Target Bar-to-Timers calls in both its loose combat source and embedded combat source. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/providers.json))

## 10.1 Recorded candidate counts

| Category | Original collector count |
|---|---:|
| Gamepad filter | 7 |
| Gamepad snapshot | 4 |
| Frame candidate | 15 |
| Recurring timer | 47 |
| Deferred timer | 14 |
| Provider registration | 65 |
| Provider consumer | 93 |
| Pointer candidate | 368 |
| Native UI | 65 |
| Native skin | 8 |
| Command registration | 20 |
| Dynamic Lua | 46 |
| Module-load candidate | 365 |
| Storage candidate | 345 |
| Settings candidate | 205 |
| HUD candidate | 271 |
| Asset-reference candidate | 2,828 |

Source: generated summary. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/phase-0a-e698ed5-report/summary.json))

## 10.2 Prohibited conclusions

The current report does not establish:

```text
47 active recurring timers
15 active per-frame callbacks
65 independent registered providers
7 independent controller filters
368 pointer-only features
```

These are candidate occurrence counts.

Additional reasons for overcounting or undercounting include:

- Embedded and loose duplication.
- References to functions rather than registrations.
- Conditional registration.
- Multiple matching expressions on one line.
- Aliases.
- Dynamic lookup.
- Multiline expressions.
- Generated code.
- Inactive development paths.
- Comment and string content.

## 10.3 Keyboard finding

The existing summary has no `keyboard_candidate` count.

This indicates that the collector did not record matches for that category using its current patterns.

It does not establish that the entire collection has no keyboard-dependent workflows.

The remaining keyboard audit must inspect actual input registration, native text entry, key handling and alternative activation paths.

```text
A12
Classification: AUDIT METHODOLOGY
Risk: Incorrect workload and ownership totals
Required correction: Effective-source classification before semantic counting
```

---

# 11. Additional offline validation

The following new program is intended to supplement the existing collector, not replace it.

It provides:

1. Full pinned revision verification.
2. Parsing of all twelve existing generated reports.
3. Reconciliation of reported inventory counts.
4. Verification of the original expected manifest fixture.
5. Exact Git-object inventory comparison.
6. Verification of physical Lua source hashes.
7. Verification of embedded-source hashes.
8. Full loose-versus-embedded unified diffs.
9. Status artwork mapping comparisons.
10. Basic PNG structure and CRC validation.
11. Physical asset byte accounting.
12. Duplicate asset-content reporting.
13. Case-fold collision detection.
14. Per-package inventory summaries.
15. Separate embedded and shadowed loose candidate counts.
16. Optional Lua 5.4 syntax checking without running mod code.
17. Explicit preservation of unresolved semantic gates.

It does not implement gameplay, register controller filters or change an installed mod.

The output directory must be new and outside the original XIV source repository.

The program deliberately refuses to overwrite an existing output directory.

---

# 12. Repository files

## 12.1 `port/phase-0/tools/verify_inventory.py`

```python
#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A supplementary inventory verifier.

Requirements:
    Python 3.11+
    Git
    Existing Phase 0A generated report
    Existing Phase 0A regression fixtures

Optional:
    Lua 5.4 compiler executable for syntax validation.

The program does not execute any XIV mod Lua code.
It does not modify the XIV source repository.
It does not replace or modify the original collector report.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import tomllib
import zlib

from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath


PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

ROOT = Path(__file__).resolve().parents[1]

DEFAULT_REPORT = ROOT / "phase-0a-e698ed5-report"

FIXTURE = ROOT / "tests" / "regression" / "mod-identities.json"

INPUT_FIXTURE = (
    ROOT / "tests" / "regression" / "controller-inputs.json"
)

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

EXPECTED_DIFFERENCES = {
    ("focus-target-xiv/_m18_01.lua", "src.xiv"),
    ("target-bar-xiv/_m18_10.lua", "src.xiv"),
    ("target-bar-xiv/_m18_11.lua", "src.combat"),
    ("target-bar-xiv/_m18_12.lua", "src.status_png"),
    ("xiv-party-list/_m18_02.lua", "src.status_png"),
}

EMBEDDED = re.compile(
    r"""\[\s*["']([^"']+)["']\s*\]\s*=\s*"""
    r"""\[(=*)\[(.*?)\]\2\]""",
    re.DOTALL,
)

STATUS_TABLE = re.compile(
    r"\blocal\s+ids\s*=\s*\{(.*?)\}",
    re.DOTALL,
)

STATUS_PAIR = re.compile(
    r"\[\s*(\d+)\s*\]\s*=\s*(\d+)"
)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj) -> None:
    path.write_text(
        json.dumps(
            obj,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            default=str,
        ) + "\n",
        encoding="utf-8",
    )


def git(repo: Path, *args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.decode("utf-8", errors="replace")
        )

    return result.stdout


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def embedded_body(text: str) -> str:
    text = normalize(text)

    if text.startswith("\n"):
        text = text[1:]

    return text


def parse_tree(repo: Path) -> list[dict]:
    raw = git(repo, "ls-tree", "-r", "-z", "-l", PIN)
    tree = []

    for record in raw.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()

        tree.append(
            {
                "path": raw_path.decode("utf-8"),
                "mode": mode.decode("ascii"),
                "kind": kind.decode("ascii"),
                "git_oid": oid.decode("ascii"),
                "bytes": (
                    int(size)
                    if size != b"-"
                    else None
                ),
            }
        )

    return tree


def indexed(
    rows: list[dict],
    key: str,
    description: str,
) -> dict[str, dict]:
    result = {}

    for row in rows:
        value = row[key]

        if value in result:
            raise ValueError(
                f"Duplicate {description}: {value}"
            )

        result[value] = row

    return result


def parse_status_table(source: str) -> dict[int, int]:
    match = STATUS_TABLE.search(source)

    if not match:
        raise ValueError("No supported local ids table")

    body = match.group(1)

    body = re.sub(r"--[^\n]*", "", body)

    result = {}

    for item in STATUS_PAIR.finditer(body):
        key = int(item.group(1))
        value = int(item.group(2))

        if key in result:
            raise ValueError(
                f"Duplicate status ID: {key}"
            )

        result[key] = value

    remainder = STATUS_PAIR.sub("", body)

    if remainder.strip(" \r\n\t,;"):
        raise ValueError(
            "Unsupported status table syntax"
        )

    if not result:
        raise ValueError("Empty status table")

    return result


def status_delta(
    embedded: dict[int, int],
    loose: dict[int, int],
) -> list[dict]:
    return [
        {
            "status": key,
            "embedded": embedded.get(key),
            "loose": loose.get(key),
        }
        for key in sorted(set(embedded) | set(loose))
        if embedded.get(key) != loose.get(key)
    ]


def png_structure(data: bytes) -> dict:
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("Invalid PNG signature")

    pos = len(PNG_SIGNATURE)
    width = None
    height = None
    chunks = 0
    idat_count = 0
    got_end = False

    while pos < len(data):
        if pos + 12 > len(data):
            raise ValueError("Truncated PNG chunk header")

        length = struct.unpack_from(">I", data, pos)[0]
        kind = data[pos + 4:pos + 8]

        end = pos + 12 + length

        if end > len(data):
            raise ValueError("Truncated PNG chunk body")

        payload = data[pos + 8:pos + 8 + length]

        expected_crc = struct.unpack_from(
            ">I",
            data,
            pos + 8 + length,
        )[0]

        actual_crc = zlib.crc32(kind)
        actual_crc = zlib.crc32(payload, actual_crc)
        actual_crc &= 0xFFFFFFFF

        if expected_crc != actual_crc:
            raise ValueError(
                f"PNG CRC failure: {kind!r}"
            )

        if chunks == 0 and kind != b"IHDR":
            raise ValueError("PNG first chunk is not IHDR")

        if kind == b"IHDR":
            if chunks != 0 or length != 13:
                raise ValueError("Invalid PNG IHDR")

            width, height = struct.unpack_from(
                ">II", payload, 0
            )

            if not width or not height:
                raise ValueError("Zero PNG dimension")

            if width > 0x7FFFFFFF or height > 0x7FFFFFFF:
                raise ValueError("Invalid PNG dimension")

        if kind == b"IDAT":
            idat_count += 1

        chunks += 1
        pos = end

        if kind == b"IEND":
            if length != 0:
                raise ValueError("Invalid PNG IEND")

            got_end = True
            break

    if not got_end:
        raise ValueError("PNG has no IEND")

    if not idat_count:
        raise ValueError("PNG has no IDAT")

    if pos != len(data):
        raise ValueError("Unexpected trailing PNG data")

    return {
        "width": width,
        "height": height,
        "chunks": chunks,
        "idat_chunks": idat_count,
        "structural_crc_pass": True,
        "pixel_decode_tested": False,
    }


def png_chunk(kind: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(kind + payload) & 0xFFFFFFFF

    return (
        struct.pack(">I", len(payload))
        + kind
        + payload
        + struct.pack(">I", crc)
    )


def self_test() -> None:
    source = (
        'return {\n'
        '["src.test"]=[=[\n'
        'return 42\n'
        ']=]\n'
        '}\n'
    )

    matches = list(EMBEDDED.finditer(source))

    if len(matches) != 1:
        raise AssertionError("Bundle extraction failure")

    if matches[0].group(1) != "src.test":
        raise AssertionError("Incorrect module name")

    if embedded_body(matches[0].group(3)) != "return 42\n":
        raise AssertionError("Incorrect embedded body")

    if embedded_body("\r\nabc\r\n") != "abc\n":
        raise AssertionError("Newline normalization failure")

    first = parse_status_table(
        "local ids = {[110]=215567,[111]=123}\n"
    )

    second = parse_status_table(
        "local ids = {[110]=214833,[111]=123,[294]=229047}\n"
    )

    expected = [
        {
            "status": 110,
            "embedded": 215567,
            "loose": 214833,
        },
        {
            "status": 294,
            "embedded": None,
            "loose": 229047,
        },
    ]

    if status_delta(first, second) != expected:
        raise AssertionError("Status-map delta failure")

    try:
        parse_status_table(
            "local ids = {[1]=100,[1]=200}"
        )
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Duplicate status ID was accepted"
        )

    png = (
        PNG_SIGNATURE
        + png_chunk(
            b"IHDR",
            struct.pack(
                ">IIBBBBB",
                1, 1, 8, 6, 0, 0, 0,
            ),
        )
        + png_chunk(
            b"IDAT",
            zlib.compress(b"\x00\x00\x00\x00\x00"),
        )
        + png_chunk(b"IEND", b"")
    )

    result = png_structure(png)

    if result["width"] != 1 or result["height"] != 1:
        raise AssertionError("PNG dimension failure")

    corrupted = bytearray(png)
    corrupted[-1] ^= 1

    try:
        png_structure(bytes(corrupted))
    except ValueError:
        pass
    else:
        raise AssertionError("Corrupt PNG was accepted")

    try:
        indexed(
            [{"path": "a"}, {"path": "a"}],
            "path",
            "test",
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate index accepted")

    print("PASS: supplementary verifier self-tests")


def load_reports(report: Path) -> dict:
    result = {}

    for filename in REPORT_FILES:
        path = report / filename

        if not path.is_file():
            raise ValueError(
                f"Missing generated report: {path}"
            )

        result[filename] = read_json(path)

    return result


def resolve_luac(command: str | None) -> str | None:
    if command is None:
        return None

    executable = shutil.which(command)

    if executable is None:
        raise ValueError(
            f"Lua compiler not found: {command}"
        )

    result = subprocess.run(
        [executable, "-v"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    version = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace")

    if result.returncode != 0:
        raise ValueError(
            f"Lua compiler version check failed: {version}"
        )

    if not re.search(r"\bLua 5\.4(?:\.|\s|$)", version):
        raise ValueError(
            f"Expected Lua 5.4 compiler, got: {version}"
        )

    return executable


def syntax_check(
    executable: str,
    source: bytes,
    label: str,
    temp: Path,
) -> dict:
    test_file = temp / "input.lua"
    test_file.write_bytes(source)

    result = subprocess.run(
        [executable, "-p", str(test_file)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    message = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace")

    message = message.replace(
        str(test_file), label
    )

    return {
        "path": label,
        "passed": result.returncode == 0,
        "message": message.strip(),
    }


def verify(
    repo: Path,
    report: Path,
    output: Path,
    luac_command: str | None,
) -> int:
    if output.exists():
        raise ValueError(
            "Output exists; select a new directory"
        )

    if output.is_relative_to(repo):
        raise ValueError(
            "Output cannot be inside the XIV repository"
        )

    if output.is_relative_to(report):
        raise ValueError(
            "Output cannot be inside the original report"
        )

    commit = git(
        repo,
        "rev-parse",
        "--verify",
        f"{PIN}^{{commit}}",
    ).decode("ascii").strip()

    if commit != PIN:
        raise ValueError(
            f"Wrong commit: {commit}"
        )

    reports = load_reports(report)
    primary = reports["summary.json"]

    if primary["revision"] != PIN:
        raise ValueError(
            "Original report revision mismatch"
        )

    if primary["schema"] != 1:
        raise ValueError(
            "Unsupported original report schema"
        )

    fixture = read_json(FIXTURE)
    input_fixture = read_json(INPUT_FIXTURE)

    if fixture["revision"] != PIN[:7]:
        raise ValueError(
            "Manifest fixture pin mismatch"
        )

    if input_fixture["revision"] != PIN[:7]:
        raise ValueError(
            "Controller fixture pin mismatch"
        )

    compiler = resolve_luac(luac_command)

    errors = []
    warnings = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    check(
        primary["mechanical_checks_passed"] is True,
        "Original collector did not pass",
    )

    check(
        primary["errors"] == [],
        "Original collector contains errors",
    )

    for key, value in EXPECTED_COUNTS.items():
        check(
            primary[key] == value,
            f"Unexpected original count: {key}",
        )

    actual_tree = parse_tree(repo)
    original_tree = reports["tree.json"]

    check(
        actual_tree == original_tree,
        "Original tree differs from full pinned Git tree",
    )

    check(
        len(actual_tree) == EXPECTED_COUNTS["tracked_objects"],
        "Tracked-object count mismatch",
    )

    tree = indexed(
        actual_tree,
        "path",
        "tracked path",
    )

    regular = {
        path: row
        for path, row in tree.items()
        if row["kind"] == "blob"
        and row["mode"] in {"100644", "100755"}
    }

    for path in sorted(set(tree) - set(regular)):
        errors.append(
            f"Non-regular tracked object: {path}"
        )

    blob_cache = {}

    def blob(path: str) -> bytes:
        record = regular[path]
        oid = record["git_oid"]

        if oid not in blob_cache:
            data = git(repo, "cat-file", "blob", oid)

            if len(data) != record["bytes"]:
                raise ValueError(
                    f"Blob size mismatch: {path}"
                )

            if len(oid) == 40:
                header = (
                    f"blob {len(data)}\0"
                ).encode("ascii")

                calculated = hashlib.sha1(
                    header + data
                ).hexdigest()

                if calculated != oid:
                    raise ValueError(
                        f"Git blob hash mismatch: {path}"
                    )

            blob_cache[oid] = data

        return blob_cache[oid]

    folded = defaultdict(list)

    for path in regular:
        folded[path.casefold()].append(path)

        parts = path.split("/")

        check(
            "\\" not in path,
            f"Backslash in tracked path: {path}",
        )

        check(
            not path.startswith("/")
            and all(
                part not in {"", ".", ".."}
                for part in parts
            ),
            f"Unsafe tracked path: {path}",
        )

    case_collisions = [
        sorted(paths)
        for paths in folded.values()
        if len(paths) > 1
    ]

    check(
        not case_collisions,
        "Case-folded tracked-path collision",
    )

    manifest_rows = indexed(
        reports["manifests.json"],
        "folder",
        "manifest folder",
    )

    fixture_rows = indexed(
        fixture["mods"],
        "folder",
        "fixture folder",
    )

    expected_manifest_paths = {
        f"{folder}/mod.toml"
        for folder in fixture_rows
    }

    actual_manifest_paths = {
        path
        for path in regular
        if PurePosixPath(path).name == "mod.toml"
    }

    check(
        actual_manifest_paths == expected_manifest_paths,
        "Pinned manifest set differs from fixture",
    )

    check(
        set(manifest_rows) == set(fixture_rows),
        "Generated manifest set differs from fixture",
    )

    permission_counts = Counter()
    empty_permissions = []
    capture = []
    command_owners = defaultdict(list)
    settings = {}
    packages = {}

    for folder, baseline in sorted(fixture_rows.items()):
        manifest_path = f"{folder}/mod.toml"

        if manifest_path not in regular:
            errors.append(
                f"Missing manifest: {manifest_path}"
            )
            continue

        source = blob(manifest_path)
        manifest = tomllib.loads(
            source.decode("utf-8-sig")
        )

        original = manifest_rows.get(folder)

        if original is None:
            errors.append(
                f"No report manifest for {folder}"
            )
            continue

        permissions = manifest.get("permissions", [])

        if (
            not isinstance(permissions, list)
            or not all(
                isinstance(item, str)
                for item in permissions
            )
        ):
            errors.append(
                f"Invalid permission list: {folder}"
            )
            continue

        check(
            len(permissions) == len(set(permissions)),
            f"Duplicate permission: {folder}",
        )

        permission_counts.update(permissions)

        if not permissions:
            empty_permissions.append(folder)

        if "input.capture" in permissions:
            capture.append(folder)

        check(
            sorted(permissions)
            == sorted(baseline["permissions"]),
            f"Fixture permission mismatch: {folder}",
        )

        check(
            original["permissions"] == permissions,
            f"Report permission mismatch: {folder}",
        )

        check(
            original["manifest_sha256"] == sha256(source),
            f"Manifest SHA-256 mismatch: {folder}",
        )

        version = manifest.get("version", "0.0.0")

        check(
            version == baseline["version"]
            and version == original["version"],
            f"Manifest version mismatch: {folder}",
        )

        mod_id = manifest.get("id") or folder

        check(
            mod_id == original["derived_id"],
            f"Derived ID mismatch: {folder}",
        )

        entry = manifest.get("entry", "init.lua")

        if not isinstance(entry, str):
            errors.append(
                f"Non-string entry point: {folder}"
            )
            continue

        entry_path = f"{folder}/{entry}"

        check(
            entry_path in regular,
            f"Missing entry point: {entry_path}",
        )

        check(
            entry_path == original["entry"],
            f"Entry point mismatch: {folder}",
        )

        declared_settings = manifest.get("settings", {})
        declared_commands = manifest.get("commands", {})

        check(
            declared_settings == original["settings"],
            f"Settings mismatch: {folder}",
        )

        check(
            declared_commands == original["commands"],
            f"Command declaration mismatch: {folder}",
        )

        settings[folder] = declared_settings

        for command in declared_commands:
            command_owners[command.lower()].append(folder)

        packages[folder] = {
            "id_from_repository": mod_id,
            "explicit_id": bool(manifest.get("id")),
            "version": version,
            "entry": entry_path,
            "permission_requests": permissions,
            "declared_settings": len(declared_settings),
            "declared_commands": len(declared_commands),
            "physical_lua": 0,
            "bundle_containers": 0,
            "embedded_bodies": 0,
            "shadowed_loose_candidates": 0,
            "asset_candidates": 0,
            "asset_bytes": 0,
            "runtime_identity_verified": False,
        }

    check(
        dict(permission_counts) == EXPECTED_PERMISSIONS,
        "Permission totals differ from corrected baseline",
    )

    check(
        dict(permission_counts)
        == primary["requested_permission_counts"],
        "Original permission total mismatch",
    )

    check(
        len(empty_permissions) == 5,
        "Expected five empty permission lists",
    )

    check(
        sorted(capture)
        == sorted(input_fixture["expected_capture_manifests"]),
        "Capture-permission ownership mismatch",
    )

    actual_lua = {
        path
        for path in regular
        if PurePosixPath(path).suffix.lower() == ".lua"
    }

    lua_report = indexed(
        reports["lua-files.json"],
        "path",
        "Lua report path",
    )

    check(
        actual_lua == set(lua_report),
        "Physical Lua inventory mismatch",
    )

    embedded = {}
    embedded_records = []
    source_text = {}
    syntax_results = []
    differences = []
    shadowed = set()
    bundle_containers = set()

    output.mkdir(parents=True, exist_ok=False)

    diff_dir = output / "bundle-diffs"
    diff_dir.mkdir()

    with tempfile.TemporaryDirectory(
        prefix="xihq-audit-"
    ) as directory:
        temporary = Path(directory)

        for path in sorted(actual_lua):
            raw = blob(path)
            source = raw.decode("utf-8-sig")
            source_text[path] = source

            folder = path.split("/", 1)[0]

            if folder in packages:
                packages[folder]["physical_lua"] += 1

            if path not in lua_report:
                errors.append(
                    f"Lua report missing: {path}"
                )
                continue

            record = lua_report[path]

            check(
                sha256(raw) == record["sha256"],
                f"Lua SHA-256 mismatch: {path}",
            )

            check(
                len(raw) == record["bytes"],
                f"Lua byte count mismatch: {path}",
            )

            check(
                len(source.splitlines()) == record["lines"],
                f"Lua line count mismatch: {path}",
            )

            if compiler:
                syntax_results.append(
                    syntax_check(
                        compiler,
                        raw,
                        path,
                        temporary,
                    )
                )

            if not PurePosixPath(path).name.startswith(
                "_m18_"
            ):
                continue

            bundle_containers.add(path)

            if folder in packages:
                packages[folder]["bundle_containers"] += 1

            matches = list(EMBEDDED.finditer(source))

            check(
                bool(matches),
                f"Unparsed M18 container: {path}",
            )

            for match in matches:
                module = match.group(1)
                body = embedded_body(match.group(3))

                if not re.fullmatch(
                    r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*",
                    module,
                ):
                    errors.append(
                        f"Unsupported module name: {module}"
                    )
                    continue

                key = (folder, module)

                if key in embedded:
                    errors.append(
                        f"Duplicate embedded module: {key}"
                    )
                    continue

                loose_path = (
                    f"{folder}/"
                    f"{module.replace('.', '/')}.lua"
                )

                virtual = f"{path}::{module}"

                embedded[key] = {
                    "body": body,
                    "bundle": path,
                    "loose": loose_path,
                    "virtual": virtual,
                }

                if folder in packages:
                    packages[folder]["embedded_bodies"] += 1

                if compiler:
                    syntax_results.append(
                        syntax_check(
                            compiler,
                            body.encode("utf-8"),
                            virtual,
                            temporary,
                        )
                    )

                comparison = "NO_MATCHING_LOOSE_FILE"
                loose_text = None

                if loose_path in regular:
                    shadowed.add(loose_path)

                    loose_text = normalize(
                        blob(loose_path).decode("utf-8-sig")
                    )

                    comparison = (
                        "MATCH"
                        if body == loose_text
                        else "DIFFERENT"
                    )

                row = {
                    "bundle": path,
                    "module": module,
                    "loose_candidate": loose_path,
                    "comparison": comparison,
                    "sha256": sha256(body.encode("utf-8")),
                    "lines": len(body.splitlines()),
                }

                embedded_records.append(row)

                if comparison == "DIFFERENT":
                    name = (
                        path.replace("/", "__")
                        + "__"
                        + module
                        + ".diff"
                    )

                    diff_path = diff_dir / name

                    unified = difflib.unified_diff(
                        body.splitlines(keepends=True),
                        loose_text.splitlines(keepends=True),
                        fromfile=virtual,
                        tofile=loose_path,
                    )

                    diff_path.write_text(
                        "".join(unified),
                        encoding="utf-8",
                    )

                    differences.append(
                        {
                            **row,
                            "loose_sha256": sha256(
                                loose_text.encode("utf-8")
                            ),
                            "diff": (
                                "bundle-diffs/" + name
                            ),
                            "automatic_repair_allowed": False,
                        }
                    )

                elif comparison != "MATCH":
                    errors.append(
                        f"Missing loose mapping: {virtual}"
                    )

    for path in shadowed:
        folder = path.split("/", 1)[0]

        if folder in packages:
            packages[folder][
                "shadowed_loose_candidates"
            ] += 1

    check(
        embedded_records == reports["bundles.json"],
        "Embedded inventory differs from original report",
    )

    check(
        len(embedded_records)
        == EXPECTED_COUNTS["embedded_module_candidates"],
        "Embedded module count mismatch",
    )

    actual_differences = {
        (row["bundle"], row["module"])
        for row in differences
    }

    check(
        actual_differences == EXPECTED_DIFFERENCES,
        "Unexpected M18 discrepancy set",
    )

    if compiler:
        for result in syntax_results:
            if not result["passed"]:
                errors.append(
                    f"Lua syntax failed: {result['path']}"
                )
    else:
        warnings.append(
            "Lua syntax not checked; supply --luac"
        )

    actual_assets = {
        path
        for path in regular
        if PurePosixPath(path).suffix.lower()
        not in {".lua", ".toml", ".md", ".txt"}
    }

    original_assets = indexed(
        reports["assets.json"],
        "path",
        "asset report path",
    )

    check(
        actual_assets == set(original_assets),
        "Asset candidate inventory mismatch",
    )

    asset_records = []
    duplicate_assets = defaultdict(list)
    extension_counts = Counter()
    extension_bytes = Counter()
    png_dimensions = Counter()
    png_failures = []

    for path in sorted(actual_assets):
        row = regular[path]

        check(
            original_assets.get(path) == row,
            f"Asset metadata mismatch: {path}",
        )

        data = blob(path)
        extension = PurePosixPath(path).suffix.lower()
        folder = path.split("/", 1)[0]

        extension_counts[extension] += 1
        extension_bytes[extension] += len(data)

        if folder in packages:
            packages[folder]["asset_candidates"] += 1
            packages[folder]["asset_bytes"] += len(data)

        digest = sha256(data)
        duplicate_assets[digest].append(path)

        item = {
            "path": path,
            "bytes": len(data),
            "git_oid": row["git_oid"],
            "sha256": digest,
            "extension": extension,
        }

        if len(data) == 0:
            errors.append(f"Empty asset candidate: {path}")

        if data.startswith(
            b"version https://git-lfs.github.com/spec/v1"
        ):
            errors.append(
                f"Unresolved Git LFS pointer: {path}"
            )

        if extension == ".png":
            try:
                info = png_structure(data)

                item["png"] = info

                dimension = (
                    f"{info['width']}x{info['height']}"
                )

                png_dimensions[dimension] += 1

            except ValueError as exc:
                png_failures.append(
                    {
                        "path": path,
                        "error": str(exc),
                    }
                )

                errors.append(
                    f"PNG validation failure: {path}: {exc}"
                )

        asset_records.append(item)

    duplicate_groups = [
        {
            "sha256": digest,
            "paths": sorted(paths),
            "copies": len(paths),
            "bytes_per_copy": regular[paths[0]]["bytes"],
        }
        for digest, paths in sorted(
            duplicate_assets.items()
        )
        if len(paths) > 1
    ]

    status_reports = []

    for key, item in sorted(embedded.items()):
        folder, module = key

        if module != "src.status_png":
            continue

        loose_path = item["loose"]

        if loose_path not in source_text:
            errors.append(
                f"Missing status source: {loose_path}"
            )
            continue

        try:
            embedded_map = parse_status_table(
                item["body"]
            )

            loose_map = parse_status_table(
                source_text[loose_path]
            )

        except ValueError as exc:
            warnings.append(
                f"Status mapping needs manual review: "
                f"{folder}: {exc}"
            )
            continue

        delta = status_delta(
            embedded_map, loose_map
        )

        missing_embedded = []
        missing_loose = []

        for icon in sorted(set(embedded_map.values())):
            path = f"{folder}/img/status/{icon}.png"

            if path not in actual_assets:
                missing_embedded.append(path)

        for icon in sorted(set(loose_map.values())):
            path = f"{folder}/img/status/{icon}.png"

            if path not in actual_assets:
                missing_loose.append(path)

        if missing_embedded:
            errors.append(
                f"Missing embedded status assets: {folder}"
            )

        if missing_loose:
            warnings.append(
                f"Missing loose status assets: {folder}"
            )

        if folder == "xiv-party-list":
            expected = [
                {
                    "status": 110,
                    "embedded": 215567,
                    "loose": 214833,
                },
                {
                    "status": 294,
                    "embedded": None,
                    "loose": 229047,
                },
            ]

            for expected_row in expected:
                check(
                    expected_row in delta,
                    "Party status discrepancy not reproduced: "
                    + str(expected_row["status"]),
                )

        if folder == "target-bar-xiv":
            check(
                embedded_map.get(217) == 215431,
                "Target status 217 baseline mismatch",
            )

        status_reports.append(
            {
                "folder": folder,
                "bundle": item["bundle"],
                "loose": loose_path,
                "embedded_map_entries": len(embedded_map),
                "loose_map_entries": len(loose_map),
                "differences": delta,
                "missing_embedded_assets": missing_embedded,
                "missing_loose_assets": missing_loose,
                "dynamic_lookup_audited": False,
            }
        )

    status_folders = {
        row["folder"] for row in status_reports
    }

    check(
        {"target-bar-xiv", "xiv-party-list"}
        <= status_folders,
        "Required status-map comparisons incomplete",
    )

    known_virtual = {
        item["virtual"]
        for item in embedded.values()
    }

    candidate_groups = defaultdict(Counter)
    grouped_candidates = []

    candidates = reports["source-candidates.json"]

    for item in candidates:
        path = item["path"]

        if path in known_virtual:
            classification = "EMBEDDED_BODY"

        elif path in shadowed:
            classification = "SHADOWED_LOOSE_CANDIDATE"

        elif path in bundle_containers:
            classification = "BUNDLE_CONTAINER"

        elif path in actual_lua:
            classification = "ORDINARY_PHYSICAL_LUA"

        else:
            classification = "UNKNOWN_SOURCE"
            errors.append(
                f"Unknown candidate source: {path}"
            )

        candidate_groups[classification][
            item["category"]
        ] += 1

        grouped_candidates.append(
            {
                **item,
                "source_class": classification,
                "runtime_registration_verified": False,
            }
        )

    check(
        dict(Counter(
            item["category"]
            for item in candidates
        )) == primary["candidate_counts"],
        "Original candidate category counts mismatch",
    )

    allowed_source_paths = (
        actual_lua | known_virtual
    )

    for filename in (
        "command-registrations.json",
        "providers.json",
        "consumers.json",
        "imports.json",
    ):
        for row in reports[filename]:
            check(
                row["path"] in allowed_source_paths,
                f"Unknown source in {filename}: "
                f"{row['path']}",
            )

    declared = {
        name: sorted(owners)
        for name, owners in sorted(command_owners.items())
    }

    for name, owners in declared.items():
        original = reports["commands.json"].get(name)

        check(
            original is not None
            and original["manifest_owners"] == owners,
            f"Declared command ownership mismatch: {name}",
        )

    command_collision = reports["commands.json"].get(
        "buffs", {}
    )

    check(
        set(command_collision.get("manifest_owners", []))
        == {"xiv-spell-groups", "xiv-rdm-buffs"},
        "Expected buffs manifest collision missing",
    )

    check(
        set(command_collision.get("source_candidates", []))
        == {"xiv-spell-groups", "xiv-rdm-buffs"},
        "Expected buffs source collision missing",
    )

    report_hashes = {
        name: sha256((report / name).read_bytes())
        for name in REPORT_FILES
    }

    summary = {
        "schema": 1,
        "project": "xihq-vana",
        "phase": "0A",
        "part": "2A",
        "revision": PIN,
        "reports_parsed": len(reports),
        "tracked_objects": len(tree),
        "manifest_count": len(manifest_rows),
        "physical_lua_files": len(actual_lua),
        "bundle_containers": len(bundle_containers),
        "embedded_module_candidates": len(embedded),
        "shadowed_loose_candidates": len(shadowed),
        "bundle_differences": len(differences),
        "asset_candidates": len(actual_assets),
        "asset_bytes": sum(extension_bytes.values()),
        "asset_extension_counts": dict(extension_counts),
        "asset_extension_bytes": dict(extension_bytes),
        "png_dimensions": dict(png_dimensions),
        "png_structural_failures": len(png_failures),
        "duplicate_asset_groups": len(duplicate_groups),
        "permission_counts": dict(permission_counts),
        "empty_permission_folders": empty_permissions,
        "capture_folders": sorted(capture),
        "candidate_source_classes": {
            key: dict(value)
            for key, value in candidate_groups.items()
        },
        "lua_compiler": compiler,
        "lua_syntax_checks": len(syntax_results),
        "lua_syntax_passed": (
            all(row["passed"] for row in syntax_results)
            if compiler
            else None
        ),
        "mechanical_checks_passed": not errors,
        "semantic_audit_complete": False,
        "lua_mod_code_executed": False,
        "android_tested": False,
        "archive_created": False,
        "errors": errors,
        "warnings": warnings,
    }

    write_json(output / "summary.json", summary)

    write_json(
        output / "original-report-sha256.json",
        report_hashes,
    )

    write_json(
        output / "package-inventory.json",
        packages,
    )

    write_json(
        output / "manifest-settings.json",
        settings,
    )

    write_json(
        output / "declared-commands.json",
        declared,
    )

    write_json(
        output / "bundle-comparisons.json",
        embedded_records,
    )

    write_json(
        output / "bundle-differences.json",
        differences,
    )

    write_json(
        output / "status-map-differences.json",
        status_reports,
    )

    write_json(
        output / "asset-integrity.json",
        asset_records,
    )

    write_json(
        output / "duplicate-assets.json",
        duplicate_groups,
    )

    write_json(
        output / "png-failures.json",
        png_failures,
    )

    write_json(
        output / "case-collisions.json",
        case_collisions,
    )

    write_json(
        output / "classified-candidates.json",
        grouped_candidates,
    )

    write_json(
        output / "lua-syntax.json",
        syntax_results,
    )

    print(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
            sort_keys=True,
        )
    )

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Supplementary XIHQ Vana Phase 0A verifier"
        )
    )

    parser.add_argument(
        "--self-test",
        action="store_true",
    )

    parser.add_argument(
        "--xiv",
        type=Path,
        help="Local Git clone of the XIV collection",
    )

    parser.add_argument(
        "--report",
        type=Path,
        default=DEFAULT_REPORT,
        help="Original Phase 0A collector report",
    )

    parser.add_argument(
        "--out",
        type=Path,
        help="New output directory",
    )

    parser.add_argument(
        "--luac",
        help="Optional Lua 5.4 compiler executable",
    )

    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0

    if args.xiv is None or args.out is None:
        parser.error(
            "Supply --xiv and --out, or --self-test"
        )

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
        UnicodeError,
    ) as exc:
        print(
            f"ERROR: {exc}",
            file=sys.stderr,
        )
        sys.exit(2)
```

## 12.2 `port/phase-0/tests/regression/bundle-divergence.json`

```json
{
  "schema": 1,
  "project": "xihq-vana",
  "phase": "0A",
  "part": "2A",
  "revision": "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd",
  "automatic_bundle_repair_allowed": false,
  "automatic_asset_pruning_allowed": false,
  "mechanical_baseline": {
    "tracked_objects": 4201,
    "manifests": 24,
    "physical_lua_files": 230,
    "asset_candidates": 3937,
    "embedded_module_candidates": 125,
    "bundle_difference_count": 5,
    "ui_native_permission_count": 11
  },
  "differences": [
    {
      "package": "focus-target-xiv",
      "bundle": "_m18_01.lua",
      "module": "src.xiv",
      "loose": "src/xiv.lua",
      "resolution": "embedded",
      "startup_path": "direct",
      "semantic_difference": "VERIFY",
      "automatic_repair": false
    },
    {
      "package": "target-bar-xiv",
      "bundle": "_m18_10.lua",
      "module": "src.xiv",
      "loose": "src/xiv.lua",
      "resolution": "embedded",
      "startup_path": "direct",
      "semantic_difference": "status_lookup_arguments",
      "automatic_repair": false
    },
    {
      "package": "target-bar-xiv",
      "bundle": "_m18_11.lua",
      "module": "src.combat",
      "loose": "src/combat.lua",
      "resolution": "embedded",
      "startup_path": "direct",
      "semantic_difference": "applying_action_source_tracking",
      "automatic_repair": false
    },
    {
      "package": "target-bar-xiv",
      "bundle": "_m18_12.lua",
      "module": "src.status_png",
      "loose": "src/status_png.lua",
      "resolution": "embedded",
      "startup_path": "src.xiv",
      "semantic_difference": "spell_dependent_status_art",
      "automatic_repair": false
    },
    {
      "package": "xiv-party-list",
      "bundle": "_m18_02.lua",
      "module": "src.status_png",
      "loose": "src/status_png.lua",
      "resolution": "embedded",
      "startup_path": "src.xiv",
      "semantic_difference": "status_art_mapping",
      "automatic_repair": false
    }
  ],
  "status_regressions": [
    {
      "package": "target-bar-xiv",
      "status": 217,
      "embedded_icon": 215431,
      "loose_spell_dependent": true,
      "preserve_embedded_baseline": true
    },
    {
      "package": "xiv-party-list",
      "status": 110,
      "embedded_icon": 215567,
      "loose_icon": 214833,
      "preserve_embedded_baseline": true
    },
    {
      "package": "xiv-party-list",
      "status": 294,
      "embedded_icon": null,
      "embedded_fallback": "native_status_icon",
      "loose_icon": 229047,
      "preserve_embedded_baseline": true
    }
  ],
  "validation": {
    "original_collector_executed": true,
    "supplementary_verifier_executed": false,
    "lua_runtime_verified": false,
    "android_verified": false,
    "semantic_audit_complete": false
  }
}
```

## 12.3 `port/phase-0/BUNDLE-AUDIT.md`

```markdown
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
```

## 12.4 `port/phase-0/ASSET-AUDIT.md`

```markdown
# XIHQ Vana — Asset audit

Date: 2026-12-18
Phase: 0A
Part: 2A
Status: IN PROGRESS

## Baseline

XIV revision:
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

The existing offline collector identifies 3937 asset candidates.

This is a file-classification result, not proof that all candidates
are graphical assets or that all are used at runtime.

## Protected artwork

Preserve:

- Existing Pad Bars action artwork.
- Existing Pad Bars icon geometry.
- Existing action-name shadows.
- Player Bars artwork.
- Target Bar status artwork.
- Party List status artwork.
- Native status replacements.
- Existing global UI skin.
- Current visual arrangement.

## Verified targeted inventory

| Package | Path | Bytes |
|---|---|---:|
| target-bar-xiv | img/status/215431.png | 1805 |
| xiv-party-list | img/status/215567.png | 1693 |
| xiv-party-list | img/status/214833.png | 1239 |
| xiv-party-list | img/status/229047.png | 1676 |

These entries exist in the original collector inventory.

PNG decoding and actual Android rendering remain VERIFY.

## Status mapping discrepancies

Target Bar:

The embedded status 217 mapping uses icon 215431.

The loose source can select spell-dependent alternatives.

Party List:

The embedded status 110 mapping uses icon 215567.
The loose source uses icon 214833.

The embedded status table has no replacement for status 294.
The loose source maps status 294 to icon 229047.

The original effective artwork behavior is the initial baseline.

## Asset ownership rule

Physical presence does not prove runtime use.

A resource can be referenced by:

- Effective embedded source.
- Loose editable source.
- A generated data table.
- A dynamic runtime path.
- A conditional fallback.
- A configuration or preview feature.

Do not remove an asset solely because a simple literal-reference
search does not identify it.

## Offline validation

Supplementary verifier:

tools/verify_inventory.py

Required generated evidence:

- asset-integrity.json
- duplicate-assets.json
- png-failures.json
- case-collisions.json
- status-map-differences.json
- package-inventory.json

The supplementary verifier performs structural PNG checks, including
chunk boundaries, dimensions and CRCs.

It does not establish complete pixel decoding, correct visual content,
texture residency or runtime rendering performance.

## Pending verification

- All asset candidates classified by extension.
- All candidate byte sizes reconciled with Git objects.
- All candidate hashes calculated.
- Duplicate-content groups identified.
- All PNG structural errors investigated.
- All paths checked for case-sensitive mismatches.
- Exact Pad Bars icon-map references resolved.
- Generated status references resolved.
- Dynamic artwork paths reviewed.
- Asset fallback paths reviewed.
- Missing-resource handling reviewed.
- Runtime-only resource paths identified.
- Redistribution and attribution requirements documented.
- Texture-memory behavior assessed separately on Android.

## Packaging policy

Do not duplicate retained companion assets inside the new core unless
the integration requires ownership of that artwork.

Do not redistribute unchanged companions unnecessarily.

Do not automatically prune apparently unused artwork.

Do not change asset filenames or letter case merely for cosmetic
consistency.

Do not substitute generic artwork for a protected existing visual
without a documented and verified reason.

No installed assets are changed by this audit.
```

## 12.5 `port/phase-0/PACKAGING-AUDIT.md`

```markdown
# XIHQ Vana — Packaging audit

Date: 2026-12-18
Phase: 0A
Part: 2A
Status: IN PROGRESS

## Pinned references

XIV:
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Vana:
de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Target:
Vana Client Android, Lua 5.4

## Manifest baseline

The pinned client uses mod.toml.

The default entry point is init.lua.

An omitted or empty mod identifier derives from its containing
directory.

The pinned Spell Groups package specifies main.lua.

Repository-derived identifiers must not be mistaken for confirmed
installed Android identities.

## Mechanical results already recorded

- 4201 tracked objects.
- 24 manifests.
- 230 physical Lua files.
- 3937 asset candidates.
- 125 embedded module candidates.
- Five differing embedded-source comparisons.
- No reported original collector errors.

The original collector passed its mechanical checks.

The original collector did not execute Lua mod code.

## Corrected permission totals

| Permission | Count |
|---|---:|
| ui.native | 11 |
| actions | 10 |
| input.capture | 4 |
| automation | 1 |
| packets.read | 1 |
| No requested permissions | 5 |

The old ui.native count of 12 is superseded.

## M18 restrictions

The following packages contain identified differing source bodies:

- focus-target-xiv
- target-bar-xiv
- xiv-party-list

See BUNDLE-AUDIT.md.

Do not regenerate these packages from loose source without an
explicit reconciliation of the intended runtime implementation.

## Source checks required before packaging

- Full Git revision verification.
- Complete manifest set.
- Valid manifest schema.
- Correct entry point.
- Correct case-sensitive source paths.
- Verified requested permissions.
- Verified effective module loading.
- Lua 5.4 syntax.
- Conditional imports.
- Generated bundle consistency.
- Missing-resource checks.
- Correct per-package artwork ownership.
- No unresolved Git LFS pointers.
- No accidental source-control metadata.
- No unnecessary development files.
- Preserved attribution.
- Documented redistribution eligibility.
- Recorded package version.
- Recorded source revision.

## Android archive checks

VERIFY against pinned installer implementation:

- Accepted ZIP root layout.
- Required top-level files.
- Directory-name treatment.
- Identity selection.
- Archive size restrictions.
- Extraction restrictions.
- Case-sensitive behavior.
- Upgrade and replacement handling.
- Existing settings preservation.
- Uninstall behavior.
- Partial installation recovery.

The archive layout is not yet approved.

Do not invent a ZIP layout from the source repository structure.

## First milestone

Reserved archive name:

xihq-vana-0.1.0-probe1.zip

The first probe is passive.

No archive has been created during Phase 0A.

## Prohibited packaging behavior

- Do not modify the Vana APK.
- Do not create a client fork.
- Do not package native injection code.
- Do not add a mandatory DAT replacement.
- Do not distribute a modified existing companion as an incidental
  part of the passive probe.
- Do not overwrite original bindings or layout data.
- Do not request unrelated permissions.
- Do not use packaging to change existing controller ownership.

## Remaining acceptance gates

- Supplementary offline verification executed.
- Full asset inventory reviewed.
- All effective Lua modules classified.
- Bundle discrepancies reconciled.
- Pinned installer implementation reviewed.
- Manifest validation completed against pinned client semantics.
- Packaging tests completed.
- Rollback process documented.

Phase 0B remains pending completion of Phase 0A.
```

## 12.6 `port/phase-0/OFFLINE-VALIDATION.md`

```markdown
# XIHQ Vana — Phase 0A offline validation

Date: 2026-12-18
Status: IN PROGRESS

## Existing collector

Program:

tools/audit.py

Previously recorded execution:

- Python compilation: PASS.
- Collector self-tests: PASS.
- Pinned inventory generation: PASS.
- Mechanical errors: zero.
- Bundle comparison warnings: five.
- Semantic audit complete: false.
- Lua executed: false.
- Android tested: false.

Existing evidence:

phase-0a-e698ed5-report/

Do not overwrite this directory.

## Supplementary verifier

Program:

tools/verify_inventory.py

Dependencies:

- Python 3.11 or newer.
- Git.
- Original generated collector report.
- Original regression fixtures.
- Local XIV Git clone containing the pinned revision.
- Optional Lua 5.4 compiler for syntax validation.

The original no-checkout Git clone is sufficient.

## Commands

From the xihq-vana repository root, with the XIV clone located
in a sibling directory:

    python3 -m py_compile port/phase-0/tools/verify_inventory.py

    python3 port/phase-0/tools/verify_inventory.py --self-test

    python3 port/phase-0/tools/verify_inventory.py \
      --xiv ../vana-xiv-mods \
      --report port/phase-0/phase-0a-e698ed5-report \
      --out port/phase-0/phase-0a-e698ed5-verification-01 \
      --luac luac5.4

If the Lua 5.4 compiler is unavailable, omit the --luac argument.

Do not substitute a different Lua compiler version.

An existing output directory is not overwritten.

For a repeat run use a new numbered output directory.

## Expected self-test output

    PASS: supplementary verifier self-tests

## Expected baseline

- Full revision matches the pinned commit.
- Original report count is 12.
- Tracked objects: 4201.
- Manifests: 24.
- Physical Lua files: 230.
- Asset candidates: 3937.
- Embedded module candidates: 125.
- Existing bundle differences: 5.
- ui.native requests: 11.
- input.capture requests: 4.
- Empty permission lists: 5.

Any new failures require investigation.

Do not alter the source packages merely to obtain a passing report.

## Exit codes

0: No supplementary mechanical errors detected.

1: One or more supplementary mechanical checks failed.

2: Execution, input, environment or report error.

An exit code of zero does not establish semantic audit completion,
runtime correctness, Android compatibility or release readiness.

## Generated files

- summary.json
- original-report-sha256.json
- package-inventory.json
- manifest-settings.json
- declared-commands.json
- bundle-comparisons.json
- bundle-differences.json
- status-map-differences.json
- asset-integrity.json
- duplicate-assets.json
- png-failures.json
- case-collisions.json
- classified-candidates.json
- lua-syntax.json
- bundle-diffs/

## Limitations

The M18 extraction follows the original collector's supported
long-bracket source representation.

Static extraction is not a complete Lua parser.

The source classification does not establish complete reachability.

Classification as a shadowed loose candidate does not prohibit a
separate direct file read or alternate loading path.

The status-map parser supports the inspected literal numeric tables.

Dynamic mappings require separate semantic inspection.

PNG validation checks structural integrity and CRCs, not full decoded
pixel correctness.

Lua compiler syntax checking does not execute mod code or validate
host-provided facilities.

## Android

No Android test is requested for this validation.

No mods should be installed, removed, disabled or modified.
```

---

# 13. Exact offline execution procedure

The following commands assume a development computer or another environment capable of running Python and Git.

They are not Android installation instructions.

## 13.1 Expected directory structure before execution

```text
workspace/
├── vana-xiv-mods/
│   └── .git/
└── xihq-vana/
    ├── START-HERE.md
    ├── PROJECT-STATE.md
    └── port/
        └── phase-0/
            ├── tools/
            │   ├── audit.py
            │   └── verify_inventory.py
            ├── tests/
            │   └── regression/
            │       ├── mod-identities.json
            │       ├── controller-inputs.json
            │       └── bundle-divergence.json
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

The already existing no-checkout XIV clone may be reused.

There is no need to install or unpack the XIV mods into the Android client.

## 13.2 Verify the pinned revision

```bash
git -C ../vana-xiv-mods rev-parse \
  --verify 'e698ed53f7feb0cad7ebc08cda7871ea42eb88fd^{commit}'
```

Expected output:

```text
e698ed53f7feb0cad7ebc08cda7871ea42eb88fd
```

## 13.3 Python syntax validation

```bash
python3 -m py_compile \
  port/phase-0/tools/verify_inventory.py
```

Expected:

```text
Exit code 0.
No Python syntax-error message.
```

## 13.4 Built-in regression tests

```bash
python3 port/phase-0/tools/verify_inventory.py --self-test
```

Expected:

```text
PASS: supplementary verifier self-tests
```

The self-tests cover:

- Embedded M18 extraction.
- Long-bracket initial newline treatment.
- Line-ending normalization.
- Status mapping comparison.
- Duplicate status-ID rejection.
- PNG dimension extraction.
- Corrupted PNG CRC rejection.
- Duplicate inventory-key rejection.

## 13.5 Full verification with Lua 5.4 syntax checking

First determine whether the compiler is available:

```bash
luac5.4 -v
```

If that executable is available and reports Lua 5.4:

```bash
python3 port/phase-0/tools/verify_inventory.py \
  --xiv ../vana-xiv-mods \
  --report port/phase-0/phase-0a-e698ed5-report \
  --out port/phase-0/phase-0a-e698ed5-verification-01 \
  --luac luac5.4
```

If the correct compiler is named `luac` rather than `luac5.4`, verify its reported version first, then use:

```bash
python3 port/phase-0/tools/verify_inventory.py \
  --xiv ../vana-xiv-mods \
  --report port/phase-0/phase-0a-e698ed5-report \
  --out port/phase-0/phase-0a-e698ed5-verification-01 \
  --luac luac
```

The program verifies the compiler version.

## 13.6 Verification without the Lua compiler

If Lua 5.4 is not installed:

```bash
python3 port/phase-0/tools/verify_inventory.py \
  --xiv ../vana-xiv-mods \
  --report port/phase-0/phase-0a-e698ed5-report \
  --out port/phase-0/phase-0a-e698ed5-verification-01
```

This is still useful.

The output will explicitly identify that Lua syntax testing was not performed.

Do not install a different Lua version merely to satisfy the test.

## 13.7 Expected generated evidence tree

```text
port/phase-0/phase-0a-e698ed5-verification-01/
├── summary.json
├── original-report-sha256.json
├── package-inventory.json
├── manifest-settings.json
├── declared-commands.json
├── bundle-comparisons.json
├── bundle-differences.json
├── status-map-differences.json
├── asset-integrity.json
├── duplicate-assets.json
├── png-failures.json
├── case-collisions.json
├── classified-candidates.json
├── lua-syntax.json
└── bundle-diffs/
    ├── focus-target-xiv___m18_01.lua__src.xiv.diff
    ├── target-bar-xiv___m18_10.lua__src.xiv.diff
    ├── target-bar-xiv___m18_11.lua__src.combat.diff
    ├── target-bar-xiv___m18_12.lua__src.status_png.diff
    └── xiv-party-list___m18_02.lua__src.status_png.diff
```

This is the expected tree if the recorded five discrepancies are reproduced and execution reaches report generation.

These are generated evidence files, not files I claim to have generated or tested in this chat.

## 13.8 Acceptance criteria

| Check | Required result |
|---|---|
| Python compilation | PASS |
| Built-in tests | PASS |
| Exact Git revision | Match |
| Original inventory tree | Match |
| Manifest count | 24 |
| Lua file count | 230 |
| Asset candidate count | 3,937 |
| Embedded modules | 125 |
| Known bundle differences | Exactly five |
| `ui.native` | 11 |
| Capture owners | Exactly four expected folders |
| Physical Lua hashes | Match |
| Embedded hashes | Match |
| Missing effective status artwork | Zero or explicitly investigated |
| PNG structural errors | Zero or explicitly investigated |
| Case-fold collisions | Zero or explicitly investigated |
| Lua syntax | PASS when compiler available |
| Android execution | Not performed |
| Semantic completion flag | False |

The expected counts are baseline assertions.

PNG integrity, exact asset totals, syntax results and any previously unknown discrepancies are not predeclared as successful results.

## 13.9 Failure procedure

If any supplementary check fails:

1. Preserve the original collector report.
2. Preserve the supplementary output directory.
3. Preserve the complete error output.
4. Do not edit the pinned XIV source.
5. Do not regenerate bundles.
6. Do not remove assets.
7. Do not attempt Android installation.
8. Classify the failure against the original pinned source.

A failed validation is useful engineering evidence.

It is not a reason to conceal the discrepancy by changing the baseline.

---

# 14. Validation status

| Work item | Result |
|---|---|
| Existing original collector implementation reviewed | PASS |
| Original execution record located | PASS |
| Original generated summary reviewed | PASS |
| Manifest permission fixture recounted | PASS |
| Corrected `ui.native` count | 11 |
| Five bundle warning identities established | PASS |
| Three affected package loaders inspected | PASS |
| Target Bar status pipeline divergence confirmed | PASS |
| Party List status 110 difference confirmed | PASS |
| Party List status 294 difference confirmed | PASS |
| Four relevant asset records located | PASS |
| Supplementary validation program supplied | YES |
| Supplementary validation program executed | NOT RUN |
| Supplementary test suite passed | VERIFY |
| Complete generated evidence reviewed manually | INCOMPLETE |
| All asset bytes validated | VERIFY |
| All Lua sources parsed by Lua 5.4 | VERIFY |
| All runtime source paths semantically classified | VERIFY |
| Android device testing | NOT RUN |
| Installable archive | NOT CREATED |

The newly supplied Python program has been prepared for offline execution, but it has not been executed here.

Its self-test results and real-source results must be established through an actual run.

---

# 15. Protected configuration and performance accounting

## 15.1 Installed setup

| Property | Changes |
|---|---:|
| Existing mods modified | 0 |
| Existing mods disabled | 0 |
| Existing mods uninstalled | 0 |
| Existing shortcuts changed | 0 |
| Controller settings changed | 0 |
| Existing bindings migrated | 0 |
| Existing artwork replaced | 0 |
| Existing bundles regenerated | 0 |
| APK modifications | 0 |
| Gameplay actions dispatched | 0 |

## 15.2 Android runtime workload

The supplementary verifier runs entirely outside Vana Client.

| Runtime item | Added |
|---|---:|
| Frame callbacks | 0 |
| Recurring timers | 0 |
| Deferred timers | 0 |
| Controller filters | 0 |
| Inter-mod calls | 0 |
| HUD elements | 0 |
| Texture allocations | 0 |
| Lua runtime modules | 0 |

There is no added Android runtime workload from the supplied audit files.

## 15.3 Performance targets retained

| Metric | Target |
|---|---:|
| Sustained gameplay | Approximately 60 FPS |
| Ideal integration delta | ≤ 0.00 ms |
| Preferred integration delta | ≤ 0.30 ms |
| Normal integration ceiling | ≤ 0.50 ms |
| Combat integration ceiling | ≤ 0.75 ms |
| Duplicate actions | 0 |
| Duplicate renderers | 0 |
| Unrecoverable controller traps | 0 |

These remain engineering targets, not measured results.

No performance result can be inferred from the absence of changes to the runtime.

---

# 16. Remaining Phase 0A work

The following is an engineering subdivision of the existing Phase 0A step.

It does not create new authorization requirements or replace the controlling plan.

## 16.1 Part 2A — Inventory and M18 divergence

Completed in this reply:

- Original collector status reconciliation.
- Correction of the permission-count discrepancy.
- Identification of all five reported module divergences.
- Static verification of the affected startup paths.
- Target Bar status-art investigation.
- Party List mapping investigation.
- Additional timer workload finding.
- Supplementary validation implementation.

Remaining:

- Execute the supplementary verifier.
- Inspect complete generated diffs.
- Investigate the Focus source difference fully.
- Complete the generated-report review.
- Resolve any newly reported validation failures.

## 16.2 Part 2B — Effective Lua and asset inventory

Required:

- Complete per-package physical Lua inventory.
- Complete bundle-container inventory.
- Complete embedded module registry.
- Confirm startup imports and conditional imports.
- Confirm original-loader fallback paths.
- Classify shadowed loose source.
- Identify source loaded outside ordinary require paths.
- Review the complete generated asset inventory.
- Verify dynamic icon references.
- Verify remaining packaging semantics.
- Inspect pinned Android installer behavior.

## 16.3 Part 3 — Controller, pointer and keyboard ownership

Required:

- Reconcile all seven gamepad filter candidates.
- Identify every actual filter registration.
- Inspect blocked-event behavior.
- Inspect complete press and release ownership.
- Inspect simultaneous transitions.
- Inspect deferred action execution.
- Inspect modal repeat behavior.
- Inspect controller reconnect handling.
- Inspect keyboard-dependent workflows.
- Classify pointer-only features.
- Inspect the pinned native controller dispatch implementation.

## 16.4 Part 4 — Commands and dependencies

Required:

- Complete declared command inventory.
- Complete dynamic command resolution.
- Native reserved command verification.
- Complete effective provider registry.
- Complete consumer registry.
- Inter-mod event ownership.
- Missing providers.
- Historical identity discrepancies.
- Staggered startup dependencies.
- Suspension and reload behavior.
- Optional-provider fallback.

## 16.5 Part 5 — HUD, native ownership and migration schemas

Required:

- All native visibility owners.
- All native skin owners.
- All protected interaction contexts.
- Native restoration and unload behavior.
- Existing settings schemas.
- Persistent data formats.
- Character versus account storage.
- Pad Bars binding preservation.
- Existing layout profiles.
- Spell Groups saved-data handling.
- Legacy macro review requirements.
- Reversible migration design.

The following two required audit documents remain to be produced:

```text
port/phase-0/HUD-CONFLICTS.md
port/phase-0/MIGRATION-SCHEMAS.md
```

They should be based on their corresponding detailed source investigations, not filled with speculative content.

## 16.6 Part 6 — Performance and final audit acceptance

Required:

- Effective recurring timer inventory.
- Effective frame callback inventory.
- Startup scheduling.
- Hidden observer workloads.
- Recurring allocations and polling.
- Cross-provider workload.
- Dynamic source loading.
- Lua syntax and mock-test evidence.
- Final packaging acceptance.
- Final unresolved VERIFY register.
- Updated ten-document audit set.
- Phase 0A acceptance decision.

Only after the static deliverables and relevant offline checks are complete should Phase 0B begin.

The remaining runtime-only questions should be clearly transferred to the passive probe rather than incorrectly claimed as statically proven.

---

# Status update

## Step status changes

No numbered step has changed its status.

Phase 0A remains 🔄.

The original collector's execution subtask has been reconciled:

```text
Original collector execution:
Previously recorded as pending -> Confirmed executed

Original mechanical inventory checks:
Previously recorded as pending -> Confirmed passed

ui.native permission count:
12 -> 11

Supplementary verification:
Not previously supplied -> Supplied, execution pending
```

The following are exact replacement instructions for the living project documents.

## `START-HERE.md`

Replace the complete existing Step 1 entry, including its indented bullets, with:

```markdown
1. 🔄 **Phase 0A — Complete source and dependency audit** ← **CONTINUE HERE**
   - Started 2026-12-18. Part 1: all 24 expected manifest headers located, version and permission fixtures supplied, selected controller and dependency paths inspected.
   - Original offline collector executed successfully on 2026-12-18. Full XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`. Recorded inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates and 125 embedded module candidates. Mechanical checks passed.
   - Part 2A: ui.native permission count corrected to 11. Five M18 source divergences identified. Affected startup paths verified statically. Target Bar and Party List artwork discrepancies confirmed. Findings A07–A12 recorded.
   - Audit material: `port/phase-0/`.
   - Original report: `port/phase-0/phase-0a-e698ed5-report/`.
   - Supplementary verifier: `port/phase-0/tools/verify_inventory.py` — supplied, not yet executed.
   - Latest response: `chat history/004-astra-response-2026-12-18-phase-0a-part-2a.md`.
   - Remaining: complete generated-report review, supplementary verification execution, exact bundle diffs, effective Lua and asset inventory, packaging, controller, keyboard, pointer, dependency, native ownership, migration and performance audit.
   - Do not automatically regenerate differing M18 bundles from loose source.
   - Do not begin Phase 0B until Phase 0A is complete.
```

Replace the standalone paragraph immediately after the numbered phase list with:

```markdown
Phase 0A is in progress. The original offline collector has executed successfully and its mechanical inventory report is available. Part 2A identified five differing M18 module bodies, including source-confirmed artwork behavior differences. Supplementary validation and the remaining semantic audit are pending. No probe package, runtime gameplay implementation or Android validation exists.
```

Add the following entry to the verified chat-history fallback list:

```markdown
- `004-astra-response-2026-12-18-phase-0a-part-2a.md` — inventory reconciliation, M18 execution paths, artwork divergences, findings A07–A12 and supplementary verifier.
```

Add the following to the required audit reading material:

```markdown
Additional Phase 0A Part 2A material: `port/phase-0/BUNDLE-AUDIT.md`, `port/phase-0/ASSET-AUDIT.md`, `port/phase-0/PACKAGING-AUDIT.md`, `port/phase-0/OFFLINE-VALIDATION.md`, `port/phase-0/tools/verify_inventory.py`, `port/phase-0/tests/regression/bundle-divergence.json` and `chat history/004-astra-response-2026-12-18-phase-0a-part-2a.md`. If a `phase-0a-e698ed5-verification-*` generated directory has been supplied, inspect its actual results before continuing.
```

Replace the existing `Current status and next task` paragraphs with:

```markdown
Phase 0A is in progress. Part 1 and the original offline collector execution are complete. Part 2A established five differing M18 source bodies and confirmed that loose-source regeneration could change protected artwork or behavior.

Next task: continue Phase 0A Part 2B. Read the complete existing audit material, generated evidence and response 004. Inspect supplementary verification results if available, otherwise retain their execution as an outstanding gate. Complete the effective physical/embedded Lua inventory, asset-reference audit, Focus source divergence analysis and pinned installer packaging verification. Continue the remaining semantic audit before Phase 0B.

Do not automatically regenerate bundles, remove assets, modify installed mods or start gameplay implementation.
```

## `PROJECT-STATE.md`

Preserve the existing current-phase heading and authorization restriction.

Replace the current status bullets beginning with the Phase 0A progress bullet and ending with the Android-validation bullet with:

```markdown
- 🔄 Phase 0A source audit in progress — Part 2A prepared 2026-12-18.
- All 24 expected manifest headers identified; version and permission fixtures recorded.
- Original offline collector executed successfully on 2026-12-18. Mechanical checks passed.
- Full XIV revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
- Recorded inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates and 125 embedded module candidates.
- Corrected permission totals: ui.native 11, actions 10, input.capture 4, automation 1, packets.read 1, five packages with no requested permissions.
- Five differing M18 module bodies identified across focus-target-xiv, target-bar-xiv and xiv-party-list.
- Static startup resolution inspected for all five differing bodies.
- Target Bar status 217 and Party List status 110/294 artwork differences confirmed in pinned source.
- Do not automatically regenerate differing bundles from loose source or prune apparently unused assets.
- Findings A01–A12 recorded.
- Original collector report: `port/phase-0/phase-0a-e698ed5-report/`.
- Supplementary verifier: `port/phase-0/tools/verify_inventory.py` — supplied, execution pending.
- Full generated-report reading and remaining semantic source audit incomplete.
- Latest response: `chat history/004-astra-response-2026-12-18-phase-0a-part-2a.md`.
- Audit progress: `port/phase-0/AUDIT-PROGRESS.md`.
- Probe not built; first milestone `xihq-vana-0.1.0-probe1.zip`.
- No Android validation yet.
```

Replace the complete text under `## Next task` with:

```markdown
Continue Phase 0A Part 2B: inspect supplementary verification results when available, complete generated-report review, classify physical and embedded Lua sources, investigate complete bundle diffs, verify asset references and inspect pinned Android installer packaging behavior.

Then complete controller, keyboard, pointer, command, dependency, native ownership, persistent schema and recurring-work verification.

Do not mark supplementary validation complete without actual execution results. Do not automatically rebuild differing M18 bundles. Do not start Phase 0B until Phase 0A is complete.
```

## `port/phase-0/MOD-INVENTORY.md`

Replace:

```markdown
- ui.native: 12
```

With:

```markdown
- ui.native: 11
```

Immediately after the permission summary, add:

```markdown
Correction A07, 2026-12-18: the original prose count of 12 was incorrect. The complete manifest regression fixture and successful original collector report establish 11 requested ui.native permissions. This counts declarations, not grants.
```

## `port/phase-0/AUDIT-PROGRESS.md`

Append the following complete section:

```markdown
## Phase 0A Part 2A — 2026-12-18

Status: IN PROGRESS.

The original offline collector execution recorded above is accepted
as completed mechanical inventory evidence.

The original collector does not establish semantic audit completion.

### Additional findings

A07: The correct ui.native requested-permission count is 11, not 12.

A08: All five reported differing M18 module bodies have identified
static startup dependency paths.

A09: Target Bar loose and embedded sources differ in applying-action
tracking and spell-dependent status artwork selection. Status 217
has embedded generic mapping 215431.

A10: Party List embedded status 110 maps to 215567, while loose
source maps to 214833. Status 294 has no embedded replacement and
maps to 229047 in loose source.

A11: The effective Target Bar combat module includes approximately
0.2-second timer-provider caching, a 0.25-second reconciliation
callback with up to eight target visits per invocation, and a
separate one-second cleanup callback.

A12: Original collector occurrence counts combine physical loose
and embedded source. They must not be interpreted as confirmed
runtime registration counts.

### New material

- BUNDLE-AUDIT.md
- ASSET-AUDIT.md
- PACKAGING-AUDIT.md
- OFFLINE-VALIDATION.md
- tools/verify_inventory.py
- tests/regression/bundle-divergence.json

### Validation

The supplementary verifier is supplied but has not been executed.

Full generated-report reading remains incomplete.

The complete semantic explanation of the Focus source discrepancy
remains VERIFY.

No original XIV source or installed companion has been modified.

No new Android runtime code exists.

### Next task

Continue Phase 0A Part 2B with supplementary verification results,
complete generated evidence review, effective source classification,
asset dependency analysis and pinned Android installer verification.

Do not automatically regenerate differing M18 bundles.

Do not begin Phase 0B.
```

## `port/phase-0/SOURCE-REVISION.txt`

Replace the complete file with:

```text
PROJECT=xihq-vana
PHASE=0A
AUDIT_PART=2A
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
ORIGINAL_COLLECTOR_EXECUTED=true
ORIGINAL_COLLECTOR_MECHANICAL_PASS=true
ORIGINAL_COLLECTOR_ERRORS=0
ORIGINAL_COLLECTOR_WARNINGS=5

TRACKED_OBJECTS=4201
MANIFEST_COUNT=24
PHYSICAL_LUA_FILES=230
ASSET_CANDIDATES=3937
EMBEDDED_MODULE_CANDIDATES=125
M18_DIFFERENCES=5

UI_NATIVE_REQUESTS=11
ACTIONS_REQUESTS=10
INPUT_CAPTURE_REQUESTS=4
AUTOMATION_REQUESTS=1
PACKETS_READ_REQUESTS=1
EMPTY_PERMISSION_LISTS=5

SUPPLEMENTARY_VERIFIER_SUPPLIED=true
SUPPLEMENTARY_VERIFIER_EXECUTED=false
LUA_SYNTAX_VERIFIED=false
LUA_RUNTIME_VERIFIED=false
ANDROID_TESTS_EXECUTED=false
ALL_GENERATED_REPORTS_REVIEWED=false
SEMANTIC_AUDIT_COMPLETE=false
AUTOMATIC_BUNDLE_REPAIR_ALLOWED=false
AUTOMATIC_ASSET_PRUNING_ALLOWED=false
PHASE_0B_STARTED=false
```

---

# Files produced

## New files — complete contents supplied

```text
chat history/004-astra-response-2026-12-18-phase-0a-part-2a.md

port/phase-0/BUNDLE-AUDIT.md
port/phase-0/ASSET-AUDIT.md
port/phase-0/PACKAGING-AUDIT.md
port/phase-0/OFFLINE-VALIDATION.md

port/phase-0/tools/verify_inventory.py

port/phase-0/tests/regression/bundle-divergence.json
```

The response document is this entire Markdown response, without its outermost extraction fence.

## Existing files — exact updates supplied

```text
START-HERE.md
PROJECT-STATE.md
port/phase-0/MOD-INVENTORY.md
port/phase-0/AUDIT-PROGRESS.md
port/phase-0/SOURCE-REVISION.txt
```

## Generated evidence — pending actual execution

```text
port/phase-0/phase-0a-e698ed5-verification-01/
```

This directory is intentionally not populated with fabricated test results.

## Suggested commit title

```text
Phase 0A Part 2A: reconcile collector results and audit M18 artwork divergences
```

## Suggested rollback

All supplied changes are documentation, regression data and offline development code.

Rollback consists of reverting the repository commit containing these changes.

No Android rollback procedure is required because nothing is installed or modified on the device.

---

# What I need from you

One offline execution is needed to complete the new mechanical verification work.

The original collector has already run. Do not repeat its previous execution solely for this request.

Please have the same development environment that ran the original collector run the following new verifier after saving the supplied files.

From the `xihq-vana` repository root:

```bash
python3 -m py_compile \
  port/phase-0/tools/verify_inventory.py

python3 port/phase-0/tools/verify_inventory.py \
  --self-test

python3 port/phase-0/tools/verify_inventory.py \
  --xiv ../vana-xiv-mods \
  --report port/phase-0/phase-0a-e698ed5-report \
  --out port/phase-0/phase-0a-e698ed5-verification-01
```

If Lua 5.4's compiler is already available, include the appropriate `--luac` argument in the final command as described in Section 13.

Upload the resulting directory to:

```text
port/phase-0/phase-0a-e698ed5-verification-01/
```

If execution fails before producing the directory, provide the complete error output instead.

There is no need to modify the original XIV clone.

There is no need to send saved settings, additional screenshots, a controller model, client version confirmation or server permission confirmation.

**No Android device test is required.**

Keep your existing working configuration exactly as it is.

---

# Next step

**Step 1 — Phase 0A Part 2B: effective Lua module, asset and packaging verification.**

Trigger: continuation of the current static audit, using the supplementary verification report when available.

The next installment must inspect the generated evidence, complete the Focus source discrepancy investigation, classify effective versus shadowed Lua sources, reconcile asset dependencies and verify the pinned Vana installer requirements.

The most important practical result of this installment is that **the existing loose XIV sources are not universally equivalent to the implementations selected by their shipped M18 loaders**.

At least two protected visual systems would be at risk of unintended changes from indiscriminate bundle regeneration.

Preserve those effective implementations until their differences have been explicitly reconciled.

Phase 0B remains unstarted.
Phase 1 and later remain unauthorized.

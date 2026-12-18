<!--
Source: Capriole AI guest chat, GPT-6.3 Astra Thinking
Date: 2026-12-18, completed approximately 11:20 CET
Input/Output tokens reported by Capriole: 87,638 / 8,593
Note: Extracted from the Capriole page. Inline formatting and citation link targets may not be perfectly preserved.
-->

# XIHQ → Vana Client Android — Development preparation

## 1. Source document verification

I successfully fetched and read the entire accessible Markdown document, from beginning to end, including all 27 numbered sections, the source reference register, and Appendix A, sections A.1 through A.5. I retrieved it in overlapping sections to ensure the middle of the document was not skipped.

| Verification | Result |
| --- | --- |
| Source URL accessible | ✅ Yes |
| Beginning matches your description | ✅ Yes |
| Sections 1–27 reviewed | ✅ Yes |
| Appendix A reviewed | ✅ Yes |
| Final sentence matches your description | ✅ Yes |
| Exact original byte count verified | ⚠️ No |
| Exact original line count verified | ⚠️ No |

First line:

```markdown
# XIHQ → Vana Client Android — Combined Plan v3.1
```

Last line:

```markdown
3. Promote an alternative only on measured evidence; otherwise stay with v3.0.
```

Both match exactly. (muse.ai)

There is one discrepancy worth being transparent about: the retrieved text reports 5,433 lines, whereas you specified 5,814 lines and 140,112 bytes. This could be a result of whitespace normalization during retrieval, but I cannot establish that conclusively.

I have read the complete text made available to me, with no apparent missing sections. However, I cannot certify byte-for-byte equivalence with your original file.

You do not need to paste the document in parts. I would nevertheless recommend putting the original Markdown file on GitHub alongside the development project so we have a permanent, version-controlled specification.

## 2. External source availability

I have also started checking the actual repositories and supporting documentation rather than relying exclusively on the engineering plan.

| Resource | Status |
| --- | --- |
| Your combined v3.1 plan | ✅ Read |
| Your XIV mod repository | ✅ Accessible |
| XIV pinned commit e698ed5 | ✅ Accessible |
| XIV repository README | ✅ Verified |
| XIV WIP development notes | ✅ Accessible |
| Pad Bars manifest | ✅ Verified |
| Your XIHQ Android fork | ✅ Accessible |
| XIHQ crossbar implementation | ✅ Accessible |
| Vana pinned modding documentation | ✅ Accessible |
| CatsEyeXI addon policy | ✅ Accessible |
| Complete recursive source audit | ⏳ Pending |
| Complete asset audit | ⏳ Pending |
| Offline Lua tests | ⏳ Pending |
| Android runtime testing | ⏳ Pending |

### Independently confirmed findings

- Your XIV repository contains the documented collection of 24 unpacked mods.
- The repository includes the WIP versions of Pad Mode Expanded and XIV Aggro List.
- Pad Mode Expanded uses version 2.0.1+icons.4.shadow.3.
- XIV Aggro List uses version 1.2.11.
- Your XIHQ implementation defines eight sets of 48 logical slots.
- Its crossbar ordering and trigger timing match the engineering plan.
- The pinned Vana documentation supports discovering installed and loaded mods, their exposed services, execution timings, memory consumption and errors.
- Basic inter-mod communication is documented as not requiring additional permissions. (raw.githubusercontent.com)

This is a promising starting point for the passive integration probe.

These checks are preliminary source verification, not the completed Phase 0A audit.

## 3. Project specification — established baseline

I will treat the following as the controlling development specification unless you explicitly change something.

### Target environment

| Property | Target |
| --- | --- |
| Project name | XIHQ Vana |
| Mod identifier | xihq-vana |
| Platform | Android |
| Device | Motorola moto g57 power |
| GPU | Adreno 710 |
| Server | CatsEyeXI |
| Primary interface | Modern |
| Secondary interface | Classic Lite fallback |
| Input | Physical gamepad exclusively |
| Performance target | Sustained approximately 60 FPS |
| Reported stock performance | 60–70 FPS |
| Implementation | Lua 5.4 |
| First development build | 0.1.0-probe1 |
| Specification | Combined v3.1 |
| Currently authorized scope | Phase 0 |

### Source revisions

| Repository | Development reference |
| --- | --- |
| erburnhot4-commits/vana-xiv-mods | e698ed5 |
| erburnhot4-commits/xihq | android-xi-on-anything |
| arusiasotto/vana-client | de46e1bda5281aa517f2bc3fcc7e24f96da3c668 |
| NaturalGhast/xihq | Upstream behavioral reference |
| Vana release specified in plan | Android 1.0.17-rc17 |

The XIHQ branch should additionally be pinned to an exact commit before implementation begins.

I will not silently substitute newer source revisions for these references.

### Architectural rules

- No APK modifications.
- No custom client fork.
- No native library injection or memory patching.
- No mandatory DAT replacement.
- No Ashita compatibility layer.
- No unnecessary duplicate renderers.
- No competing controller handlers.
- No required mouse, keyboard or touchscreen interaction during ordinary gameplay.
- No automatic gameplay execution.
- No destructive configuration migration.
- No removal of existing working functionality before replacement verification.
- No progression beyond Phase 0 without your authorization.

The v3.0 architecture remains the default. Appendix A alternatives are candidates for evaluation, not automatic changes. (muse.ai)

## 4. Final development architecture

The objective is not to recreate XIHQ from scratch or replace your entire XIV collection.

The objective is to integrate XIHQ's gameplay interaction with your existing preferred visual foundation.

### Core design principle

One controller input should have one owner. Existing visual components should remain responsible for their respective displays, while XIHQ coordinates how the player interacts with them.

## 5. All 24 existing mods accounted for

The following is the initial development ownership matrix, not an instruction to change your installed setup.

| # | Mod | Decision |
| --- | --- | --- |
| 1 | Focus and Last Target XIV | Adapt |
| 2 | Hotbars XIV | Disable after migration |
| 3 | Pad Mode Expanded | Merge into core |
| 4 | Pending Actions XIV | Optional |
| 5 | Player Bars XIV | Preserve |
| 6 | Battle Suggestions | Optional |
| 7 | Target Bar XIV | Preserve |
| 8 | Target Cycle XIV | Merge into core |
| 9 | Timers | Adapt |
| 10 | XIV Aggro List | Adapt |
| 11 | XIV Buff Bar | Adapt |
| 12 | XIV Cast Bar | Preserve |
| 13 | XIV Config | Extend |
| 14 | XIV Enemy Info | Adapt |
| 15 | XIV Experience Bar | Preserve |
| 16 | XIV HUD Toggles | Adapt |
| 17 | XIV Notify | Preserve |
| 18 | XIV Parser | Optional |
| 19 | XIV Party List | Adapt |
| 20 | XIV RDM Buffs | Rework, optional |
| 21 | XIV Skillchain | Preserve |
| 22 | XIV Spell Groups | Adapt |
| 23 | XIV Status Art | Preserve |
| 24 | XIV UI Skin | Preserve |

### Intended final configuration

- 17 retained independent mods.
- 2 existing mods absorbed into the core.
- 4 optional components.
- 1 additional hotbar implementation disabled.
- 1 new integrated XIHQ core.

That gives us 18 enabled packages in the recommended main profile, excluding Vana's own bundled components and optional additions. (muse.ai)

## 6. Critical engineering issues registered

These will take priority over cosmetic development.

| ID | Issue | Planned resolution |
| --- | --- | --- |
| C01 | Enemy Info consumes Start | Transfer shortcut to central router |
| C02 | HUD Toggles consumes Back | Transfer shortcut while retaining HUD management |
| C03 | Start + Back recovery conflict | Dedicated recovery state |
| C04 | Pad Bars owns shoulder buttons | Integrate controller ownership |
| C05 | Pad Bars owns triggers | Replace with XIHQ trigger state machine |
| C06 | Target Cycle can switch attack targets | Separate selection from attacking |
| C07 | Duplicate //buffs command | Separate Spell Groups and RDM commands |
| C08 | pad-bars-expanded identity mismatch | Verify actual runtime identities |
| C09 | Skillchain provider identity mismatch | Verify provider discovery |
| C10 | Existing macro automation dependency | Replace ordinary execution path |
| C11 | Pointer-only interactions | Implement controller navigation |
| C12 | Bundled Lua sources | Regenerate and verify actual runtime code |
| C13 | Native macro activation | Prevent conflicting activation |
| C14 | Staggered mod initialization | Distinguish loading from missing |
| C15 | Native window focus | Explicit handoff and neutral-input recovery |
| C16 | Minimap compatibility | Evaluate bundled implementation first |
| C17 | Android controller delivery | Verify physical button behavior |
| C18 | Performance overhead | Measure against your actual configuration |

These are issues identified in the plan and preliminary checks. Each must be reproduced against the exact development source before being marked resolved.

### Especially important: bundled Lua files

I have noted the M18 packaging issue.

Some of your mods execute embedded Lua sources from _m18_*.lua files rather than simply loading their loose source files. Your WIP notes also explicitly document this for Aggro List. (muse.ai)

Therefore, modifications will need to follow this process:

```text
1. Modify loose source.
2. Regenerate embedded bundle.
3. Compare generated output with source.
4. Verify packaged mod uses regenerated code.
5. Record source-to-runtime relationship.
```

Otherwise, a modified mod could look correct in GitHub while continuing to execute its previous implementation on your phone.

## 7. Controller and crossbar specification

The development baseline will preserve the following behavior.

### Crossbar capacity

| Property | Value |
| --- | --- |
| Sets per job | 8 |
| Slots per set | 48 |
| Logical slots per job | 384 |
| Ordinary visible slots | 16 |
| Additional focused chord slots | 8 |
| Default activation mode | Hold |
| Trigger activation threshold | 0.50 |
| Trigger release threshold | 0.30 |
| Double-tap window | 300 ms |
| Maximum first tap | 250 ms |

### Proposed Pad Bars migration

| Existing group | XIHQ equivalent | Slots |
| --- | --- | --- |
| L2 | LT | 1–8 |
| R2 | RT | 9–16 |
| L2 + R2 | LT → RT | 17–24 |
| L1 + R1 | RT → LT | 25–32 |
| L1 | Double LT | 33–40 |
| R1 | Double RT | 41–48 |

This mapping will remain configurable. It will not overwrite your existing bindings automatically.

### Controller assignments

| Input | Intended function |
| --- | --- |
| Start | Main launcher |
| Back / Select | HUD focus |
| Start + Back for two seconds | Emergency recovery |
| LB | Shortcut modifier |
| RB tap | Next crossbar set |
| RB + button | Direct set selection |
| LT | Left crossbar |
| RT | Right crossbar |
| LT → RT | Expanded left |
| RT → LT | Expanded right |
| Double LT | Additional left |
| Double RT | Additional right |
| LB + X | Inventory |
| LB + Y | Actions |
| LB + B | Character |
| LB + Down | Full map |

These assignments are subject to actual Android controller testing.

The planned crossbar structure is consistent with the accessible XIHQ implementation. (raw.githubusercontent.com)

## 8. Visual preservation requirements

I will treat these as protected visual references:

- Your existing Player Bars.
- Pad Mode artwork.
- Pad Mode skill-name positioning.
- Pad Mode icon spacing.
- Existing blue and black skill-name shadows.
- Existing target presentation.
- Existing party and alliance presentation.
- Existing status artwork.
- Existing XIV UI Skin.

I also found the detailed WIP notes explaining your skill-name background preferences, including the feathered elliptical glow and the revised black shadow. Those details will be relevant when preserving the current renderer. (raw.githubusercontent.com)

There will be no wholesale redesign merely to make the result resemble historical XIHQ screenshots.

## 9. Recommended GitHub preparation

### I recommend creating one additional repository

Suggested name:

```text
erburnhot4-commits/xihq-vana
```

This would become the dedicated development repository.

Keep the existing repositories separate:

| Repository | Purpose |
| --- | --- |
| vana-xiv-mods | Existing mod reference and original implementations |
| xihq | Original gameplay behavior reference |
| xihq-vana | New Android port and integration project |

This avoids mixing experimental changes with your working mod collection.

### Suggested repository structure

```text
xihq-vana/
├── README.md
├── PROJECT-STATE.md
├── CHANGELOG.md
├── LICENSE
├── docs/
│   ├── specification/
│   │   └── combined-plan-v3.1.md
│   ├── architecture.md
│   ├── compatibility-matrix.md
│   ├── controller-specification.md
│   ├── visual-preservation.md
│   ├── server-policy.md
│   └── testing.md
├── src/
│   └── xihq-vana/
│       ├── mod.json
│       ├── main.lua
│       ├── core/
│       ├── controller/
│       ├── crossbar/
│       ├── hud/
│       ├── launcher/
│       ├── integrations/
│       ├── migration/
│       └── diagnostics/
├── tests/
│   ├── mocks/
│   ├── unit/
│   └── regression/
├── tools/
│   ├── validate.lua
│   ├── package.lua
│   └── bundle-check.lua
├── .github/
│   └── workflows/
│       └── validate.yml
└── releases/
    └── README.md
```

You do not need to create all those directories manually. Creating an empty repository initialized with a README and uploading the specification is sufficient for now.

The structure above is the proposed implementation layout; it has not yet been created remotely.

### Why I recommend PROJECT-STATE.md

This should become the permanent project handover document.

It should record:

- Current development phase.
- Exact source revisions.
- Completed work.
- Remaining work.
- Confirmed compatibility findings.
- Unresolved problems.
- Device test results.
- Your preferences and decisions.
- Latest working build.
- Latest known-good rollback build.
- Next authorized task.

This will make future development much easier, including if you start another conversation. We should not depend exclusively on conversation history to preserve a project of this size.

### Initial content

You can put this into PROJECT-STATE.md if you create the repository now:

```markdown
# XIHQ Vana — Project State

## Current phase
Phase 0 preparation

## Specification
Combined Plan v3.1

## Target
- Android
- Motorola moto g57 power
- Adreno 710
- CatsEyeXI
- Modern UI primary
- Classic Lite fallback
- Physical gamepad only

## Source references
- vana-xiv-mods: e698ed5
- xihq branch: android-xi-on-anything
- vana-client: de46e1bda5281aa517f2bc3fcc7e24f96da3c668

## Current status
- Specification reviewed
- Architecture established
- Full source audit pending
- Probe not yet built
- No Android validation yet

## Next task
Complete Phase 0A source and dependency audit.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.
```

## 10. What I need from you

There are several things that would materially improve development readiness.

### Priority 1 — Original version 1.0 specification

This is the most important missing document.

Your v3.1 document explicitly retains portions of version 1.0 that are not reproduced in full, including:

- Release-specific Vana technical information.
- Native UI capability matrices.
- Native window restrictions.
- Map projection requirements.
- Performance calculations.
- Server verification procedures.
- Earlier offline regression tests.

These remain applicable unless overridden. (muse.ai)

If you still have it, please upload it or provide a direct link.

The complete v2.0 plan would also be useful, but it is less important because Appendix A already captures its main alternatives.

| Document | Priority |
| --- | --- |
| Original v1.0 plan | High |
| Original combined v3.1 Markdown | High |
| Full v2.0 plan | Recommended |
| Separate v3.0 plan | Optional |
| Earlier research notes | Optional |

If version 1.0 no longer exists, tell me. We can reconstruct the missing technical requirements through source inspection.

### Priority 2 — Confirm your installed Vana version

Please confirm whether you are actually using:

```text
Vana Android 1.0.17-rc17
```

Or a different release.

A screenshot of the client version screen is sufficient.

I also need:

- Android OS version.
- Whether you use Vana directly or launch it through another application.
- Whether your current installation is an official release or a custom build.
- Whether Modern UI is currently enabled.

I do not need your APK at this stage.

### Priority 3 — Your exact controller

Please provide:

| Information | Your answer |
| --- | --- |
| Controller manufacturer |  |
| Controller model |  |
| Connection: USB-C/Bluetooth/other |  |
| Xbox/PlayStation/Nintendo-style layout |  |
| Analog or digital triggers, if known |  |
| Additional rear buttons |  |
| Controller operating mode |  |
| Current Confirm button |  |
| Current Cancel button |  |
| Any buttons intercepted by Android |  |

This matters because controller delivery is the central technical risk of the entire port.

In particular, I want to establish whether Android delivers:

- Start independently.
- Back/Select independently.
- Start + Back simultaneously.
- Both triggers simultaneously.
- Analog trigger values.
- Stick clicks.
- Reliable button-release transitions.

You do not need to manually test these yet. The diagnostic build should eventually handle most of that.

### Priority 4 — Your currently installed mod versions

I can access the 24-mod GitHub repository, so you do not need to upload those same mods again unless the versions on your phone differ.

However, the repository README and WIP notes distinguish between approved and experimental versions. (raw.githubusercontent.com)

Please confirm which of these you are actually using:

| Mod | Repository version | Installed version |
| --- | --- | --- |
| Pad Mode Expanded | 2.0.1+icons.4.shadow.3 | ? |
| XIV Aggro List | 1.2.11 | ? |
| XIV Config | 1.0.3 | ? |
| Target Cycle XIV | 0.1.0 | ? |
| Player Bars XIV | 1.2.8 | ? |
| Party List XIV | 1.2.19 | ? |
| Target Bar XIV | 1.2.16 | ? |

The easiest way is probably screenshots of your installed mod manager, including which mods are enabled.

Also tell me if you have any additional mods outside the GitHub collection, including bundled Vana mods that you use regularly.

### Priority 5 — Saved configurations and bindings

These are important for preserving your current setup and eventually designing reversible migration.

If accessible, I would like copies of the following:

| Configuration | Priority |
| --- | --- |
| Pad Bars saved bindings | Critical for migration |
| Pad Bars saved settings | Critical |
| XIV Config layouts | Critical |
| Vana controller settings | Critical |
| HUD Toggles settings | High |
| Target Cycle settings | High |
| Spell Groups custom lists | High |
| RDM Buffs preferences | Recommended |
| Hotbars bindings | Recommended |
| Other individual mod settings | Recommended |
| Original XIHQ profiles | If available |

I don't want to guess these files' locations or formats until the installed version and storage implementation have been verified.

If you cannot access the configuration files through Android, don't worry. We can investigate supported export mechanisms or design the diagnostic mod to help establish the relevant configuration state.

Do not publish personal configuration data on a public GitHub repository without reviewing it first.

Remove or redact:

- Account passwords.
- Authentication tokens.
- Private server credentials.
- Personal chat logs.
- Unrelated personal files.
- Any other sensitive account information.

I only need configuration and gameplay-related data.

### Priority 6 — Screenshots of your preferred interface

These are not blocking the initial source audit, but they will be essential before visual integration.

#### Minimum useful screenshot collection

- Idle with no target.
- Idle with an enemy targeted.
- Left crossbar held.
- Right crossbar held.
- Combined crossbar held.
- Ordinary combat.
- Multiple buffs active.
- Party visible.
- Inventory open.
- Minimap visible.

#### Additional useful screenshots

- Alliance.
- Active cooldowns.
- Expanded chat.
- Spell Groups.
- XIV Config.
- Enemy information.
- Low HP.
- Dark indoor area.
- Bright outdoor area.
- Your preferred skill-name glow.
- Any existing UI overlap or clipping.

Original-resolution screenshots are preferable to compressed ones.

You don't need to manufacture unusual gameplay situations just to collect these. Capture them naturally when convenient.

### Priority 7 — Existing development utilities

Your WIP documentation mentions earlier testing scripts and source synchronization work.

If you have any of the following outside the public repository, please preserve and eventually provide them:

- M18 bundle generators.
- Lua validation scripts.
- Existing regression test scripts.
- Vana mock environments.
- ZIP packaging scripts.
- Icon mapping generators.
- Asset-processing utilities.
- Previous build instructions.
- Previous development handover notes.
- FOLDERS.md.
- Previous known-good versions of experimental mods.

These could prevent us from unnecessarily rebuilding existing development infrastructure.

If none exist, we can create suitable replacements.

## 11. Phase 0 execution plan

Once the necessary references are established, the work should proceed in this order.

### Phase 0A — Complete source and dependency audit

This comes before creating the gameplay implementation.

#### Deliverables

```text
docs/compatibility-matrix.md
docs/controller-ownership.md
docs/command-registry.md
docs/dependency-map.md
docs/bundle-registry.md
tests/regression/compatibility.json
```

I would additionally include:

```text
tests/regression/commands.json
tests/regression/controller-inputs.json
tests/regression/mod-identities.json
```

The machine-readable files would allow future automated regression checks.

The audit should identify:

- Every manifest.
- Actual runtime entry points.
- Loose and embedded Lua modules.
- Controller filters.
- Existing pointer interactions.
- Commands and command collisions.
- Settings schemas.
- Inter-mod dependencies.
- Recurring timers.
- Per-frame work.
- Native visibility ownership.
- Native resource overrides.
- Asset references.
- Permission requirements.

### Phase 0B — Passive integration probe

First intended development package:

```text
xihq-vana-0.1.0-probe1.zip
```

The initial startup state must be passive.

It should not:

- Take over gameplay.
- Disable other mods.
- Modify existing bindings.
- Replace skins.
- Execute gameplay actions automatically.
- Permanently change existing settings.

The probe should establish:

- Controller availability.
- Native UI mode.
- Installed mod identities.
- Loaded providers.
- Provider readiness.
- Known input conflicts.
- Observed controller transitions.
- Performance measurements.
- Lua errors.
- Memory usage.

The pinned Vana documentation confirms that much of the mod inventory and performance information is available through its supported modding facilities. (raw.githubusercontent.com)

### Phase 0C — Minimal crossbar proof

Only after the relevant integrations are understood:

- Reuse existing Pad Mode visuals.
- Implement ordered dual triggers.
- Implement double-tap proof.
- Test direct set selection.
- Test controller recovery.
- Validate supported player-requested actions.
- Prevent duplicate execution.

No full legacy migration yet.

### Phase 0D — Native integration proof

Verify:

- Start opens the intended launcher.
- Back opens HUD focus.
- Enemy Info does not interfere.
- Chat visibility remains functional.
- Player Bars details are reachable.
- Target Bar details are reachable.
- Spell Groups opens safely.
- XIV Config opens safely.
- Inventory opens natively.
- All windows close safely.
- Ordinary gameplay resumes correctly.

### Phase 0E — Real performance comparison

Measure three main configurations:

| Profile | Configuration |
| --- | --- |
| A | Stock Modern |
| B | Your current preferred XIV configuration |
| C | Integrated XIHQ and retained XIV configuration |

The most meaningful number will be the difference between C and B.

The engineering plan's performance targets are:

| Metric | Target |
| --- | --- |
| Sustained gameplay | ~60 FPS |
| Ideal integration overhead | ≤ 0 ms |
| Preferred overhead | ≤ 0.30 ms |
| Normal overhead ceiling | ≤ 0.50 ms |
| Combat overhead ceiling | ≤ 0.75 ms |
| Duplicate actions | 0 |
| Unrecoverable controller traps | 0 |
| Duplicate visual renderers | 0 |

These are development targets, not measured results or guarantees. (muse.ai)

## 12. Server policy — important finding

I checked the official CatsEyeXI addon policy.

It distinguishes between cosmetic/accessibility changes, informational displays, attended active helpers, unattended automation and cheating.

The important part for this project is that unlisted active gameplay addons require review before use, even when the player is actively present.

Purely informational and cosmetic functionality is generally treated differently. (catseyexi.com)

I also did not find an explicit mention of Vana on the policy page itself. (catseyexi.com)

Therefore, if you already have confirmation from CatsEyeXI staff regarding Vana Client or your specific controller mods, please provide it.

Otherwise, I recommend eventually sending them something like:

> Hello, I am developing a controller-accessibility and interface addon for Vana Client Android.
>
> The addon is intended to provide a cross-hotbar, controller navigation, HUD focus and targeting accessibility.
>
> Gameplay actions would require deliberate individual physical controller input. It would not perform unattended gameplay, automated rotations, automated movement, automatic claiming or bypass normal gameplay restrictions.
>
> Could you confirm whether Vana Client Android is permitted and whether this type of controller addon requires individual approval before testing on CatsEyeXI?

This does not prevent source auditing, offline development or preparation of passive diagnostics.

It is a gate before active gameplay testing on the server.

## 13. Testing and release strategy

I propose retaining the approximately six meaningful device deliveries from your plan.

| Build | Purpose |
| --- | --- |
| 0.1.0-probe1 | Diagnostics and compatibility proof |
| 0.2.0-alpha1 | Controller, targeting and initial crossbar |
| 0.3.0-alpha2 | Crossbar completion, migration and editor |
| 0.4.0-beta1 | Launcher, HUD focus and integration |
| 0.5.0-beta2 | Android layout, companions and minimap |
| 1.0.0-rc1 | Final compatibility and performance validation |

Where practical, GitHub Actions should eventually handle:

- Lua syntax validation.
- Automated tests.
- Manifest validation.
- Dependency verification.
- Bundle synchronization checks.
- Asset path checks.
- ZIP structure validation.
- Development build packaging.
- Checksums.
- Test reports.

The objective is to minimize repetitive installation and troubleshooting on your phone.

You should primarily be responsible for actual device verification, not manually debugging Lua or editing source code on Android.

## 14. What I can and cannot currently do

I can work on:

- Source-code analysis.
- Lua implementation.
- Porting existing logic.
- Architecture and dependency analysis.
- Regression tests.
- Mock environments.
- GitHub workflow definitions.
- Packaging scripts.
- Debugging supplied logs.
- Review of screenshots and observed behavior.
- Configuration migration design.
- Exact file contents and incremental patches.

However, in this conversation I currently cannot directly clone into a persistent development workspace, execute Lua tests, write commits into your GitHub account, run your Android client or produce and verify an actual compiled/package archive myself.

GitHub-based source control and automated validation will therefore be particularly useful. I can prepare the relevant files and workflows for you to commit and use their results for further development.

I will distinguish clearly between:

- Planned.
- Implemented.
- Statically reviewed.
- Offline tested.
- Device tested.
- Confirmed working.

I will not mark anything as tested merely because the source looks correct.

## 15. Your immediate checklist

To avoid overwhelming you with unnecessary preparation, these are the only things I would prioritize right now.

### Please do now

- ☐ Create erburnhot4-commits/xihq-vana on GitHub, if you're comfortable doing so.
- ☐ Upload the original combined v3.1 Markdown there.
- ☐ Upload or link the original v1.0 engineering plan, if available.
- ☐ Tell me your exact installed Vana version.
- ☐ Tell me your controller manufacturer and model.
- ☐ Confirm whether the GitHub XIV collection matches your installed mods.
- ☐ Tell me whether your XIHQ Android branch contains all your latest intended changes.

### Can wait until later

- ☐ Saved Pad Bars bindings.
- ☐ Saved XIV Config layouts.
- ☐ Mod configuration backups.
- ☐ Screenshots.
- ☐ Existing build and testing scripts.
- ☐ Performance measurements.
- ☐ Server approval for active behavior.

### Do not do yet

- Do not uninstall your existing mods.
- Do not disable Pad Bars.
- Do not disable Target Cycle.
- Do not change Enemy Info shortcuts.
- Do not modify HUD Toggles.
- Do not reset your controller settings.
- Do not replace your current working APK.
- Do not publish credentials or private configuration data.

### Final readiness assessment

| Area | Status |
| --- | --- |
| Engineering plan review | ✅ Complete for accessible document |
| Architecture | ✅ Established |
| Mod ownership | ✅ Established |
| Controller specification | ✅ Established |
| Visual preservation requirements | ✅ Established |
| Development roadmap | ✅ Established |
| Initial GitHub accessibility | ✅ Confirmed |
| Initial server policy review | ✅ Completed |
| Exact installed environment | 🟡 Awaiting confirmation |
| Original v1.0 requirements | 🟡 Awaiting document |
| Full source audit | ⏳ Next task |
| Development infrastructure | ⏳ To be created |
| Actual mod implementation | ⏳ Not started |
| First installable archive | ⏳ Not built |
| Offline validation | ⏳ Not performed |
| Android validation | ⏳ Not performed |

My recommendation is to proceed with the existing v3.1 plan, not develop another major revision of the engineering document. We have enough architectural direction. The next useful work is reproducible source auditing and actual development preparation.

The first implementation milestone remains xihq-vana-0.1.0-probe1.zip, with your existing working setup preserved throughout.

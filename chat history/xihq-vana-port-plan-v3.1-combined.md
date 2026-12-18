# XIHQ → Vana Client Android — Combined Plan v3.1

Base: user's Astra version 3.0 md (5,762 lines, source-reviewed, commit e698ed5), reproduced below.
Appendix A adds alternatives from Muse's Astra version 2.0 where they differ. Base wins unless an alternative is explicitly chosen.

---

# XIHQ → Vana Client Android
# Existing XIV Mod Ecosystem Integration

## Source-reviewed engineering specification and development plan

**Document version:** 3.0  
**Research date:** 2026-12-18  
**Reference XIV commit:** `e698ed5`  
**Primary target:** Vana Client Android Modern UI  
**Secondary target:** Classic UI compatibility fallback  
**Device:** Motorola moto g57 power  
**GPU:** Adreno 710  
**Server:** CatsEyeXI  
**Input:** Physical gamepad only  
**Status:** Architecture recommended; Phase 0 initially authorized

---

# Revision notes

## Changes from version 2.0

The GitHub repository has been unpacked into one source folder per mod.

The reference commit is:

    e698ed5
    Unpack mods into one folder per mod, remove zips

The previous assumption that the repository contained only packaged ZIP archives is obsolete.

The source-level architectural review covered the Lua entry points of all 24 mods, including selected supporting modules, configuration code, bundled module sources, controller handlers, rendering logic and inter-mod communication.

The source inspection changes several previous recommendations.

The existing mod collection is considerably more integrated than initially understood.

The most important discoveries are:

- **XIV Config already implements much of the configuration architecture previously proposed for development.** Retain and extend it rather than replacing it.
- **XIV HUD Toggles should remain independent.** Only its conflicting controller shortcut needs to be transferred.
- **Enemy Info already captures Start.** This directly conflicts with the planned XIHQ launcher.
- **Pad Bars already has exactly the same eight-button slot ordering as XIHQ.** This makes integration substantially easier.
- **Spell Groups and RDM Buffs both register `//buffs`.** This is an actual source-level conflict.
- **Target Bar is already a shared combat-information provider**, not merely a visual renderer.
- **Party List already implements sophisticated alliance support, staged rendering and performance protections.**
- **Several existing mods already have controller-compatible detail windows.** The main requirement is to make them accessible through XIHQ navigation.
- **Pad Bars currently uses automation permission and deferred macro execution.** Its execution path cannot simply be transplanted into the original restricted-permission architecture.

The port should be built around the existing mod ecosystem rather than introducing a parallel ecosystem.

---

# Table of contents

1. Executive summary
2. Source review scope
3. Final architecture
4. Final mod ownership matrix
5. Critical source-confirmed conflicts
6. Pad Bars integration — detailed engineering specification
7. Controller implementation
8. Target Cycle integration
9. Existing configuration architecture
10. Existing visual-mod detailed decisions
11. Existing gameplay utility decisions
12. Existing dependency architecture
13. Android controller interaction specification
14. Android-specific layout
15. Minimap
16. Native interactive window policy
17. Performance strategy — source-informed revision
18. Permission architecture
19. Revised development structure
20. Bundled-source packaging requirements
21. Phase 0 — revised first development task
22. Revised development phases
23. Additional offline regression tests
24. Recommended final enabled-mod profile
25. Revised engineering effort
26. Final engineering recommendation
27. Source reference register

---

# 1. Executive summary

## 1.1 Project objective

Implement the useful XIHQ gameplay experience inside Vana Client Android while preserving and extending the user's existing XIV mod collection.

The project is not primarily a graphical port anymore.

It is a controller, interaction, navigation and gameplay integration project.

The existing visual collection already supplies most of the required presentation.

The remaining main objectives are:

1. XIHQ controller behavior.
2. Complete XIHQ cross-hotbar functionality.
3. Controller-accessible gameplay and configuration.
4. Unified targeting.
5. Controller-accessible HUD interaction.
6. Controller-accessible existing mod windows.
7. Proper native menu handoff.
8. Elimination of conflicting controller owners.
9. Android-specific layout improvements.
10. Sustained performance on the actual device.

## 1.2 Final design principle

```text
Existing XIV mods provide the presentation.

XIHQ provides the gameplay interaction.

Vana provides the native gameplay and protected windows.

One integrated controller router coordinates everything.
```

## 1.3 Visual reference priority

| Priority | Reference |
|---:|---|
| 1 | Explicit user preferences |
| 2 | Current preferred Vana appearance |
| 3 | Android readability |
| 4 | Existing XIV visual implementation |
| 5 | XIHQ interaction design |
| 6 | XIHQ visual design |
| 7 | Exact historical parity |

For example:

- Existing XIV Player Bars win over XIHQ Player Bars.
- Existing Pad Mode action-name positioning wins over XIHQ.
- Existing Pad Mode icon art wins unless an individual icon requires correction.
- Existing XIV Party List remains the default party presentation.
- Existing XIV Target Bar remains the default target presentation.

XIHQ is not automatically the superior visual reference.

## 1.4 Hard constraints

Retain all applicable architectural constraints from version 1.0:

- Device: Motorola moto g57 power.
- GPU: Adreno 710.
- Server: CatsEyeXI.
- Platform: Android.
- Primary UI preference: Modern.
- Input: gamepad-only gameplay.
- Performance goal: sustained 60 FPS wherever stock performance permits.
- Stock client performance reported by user: approximately 60–70 FPS.
- No Vana APK modification.
- No XI on Anything APK modification.
- No custom Rust client fork.
- No native library injection.
- No client memory patching.
- No Ashita compatibility layer.
- Standalone Lua gameplay core plus permitted companion mods and assets.
- Preserve cross-hotbar and minimap as core functionality.
- Minimize installation and device-testing cycles.
- Verify offline before distributing each development build.
- No mandatory DAT replacement pack.

Additionally:

- Do not introduce unnecessary duplicate renderers.
- Do not make existing preferred visuals worse merely for consistency with XIHQ.
- Do not require the player to type commands to configure normal gameplay.
- Do not require hover, dragging or right-clicking.
- Do not require independent gameplay mods to compete for the same controller inputs.
- Do not require touchscreen, mouse or keyboard interaction for ordinary gameplay.
- Every included player-facing feature must have a complete controller interaction path.

## 1.5 Relationship to the previous specification

This document supersedes versions 1.0 and 2.0 regarding:

- Component ownership.
- Existing-mod integration.
- Controller architecture.
- Visual implementation priorities.
- Configuration architecture.
- Development phases.
- Performance comparison methodology.
- Probe 1 implementation priorities.

The detailed Vana release-specific technical reference, native UI capability matrices, map projection mathematics, frame-time calculations, server verification procedures and applicable offline tests from version 1.0 remain valid unless explicitly overridden here.

---

# 2. Source review scope

## 2.1 Repository reviewed

```text
Repository:
    erburnhot4-commits/vana-xiv-mods

Commit:
    e698ed5

Commit description:
    Unpack mods into one folder per mod, remove zips

Mod count:
    24
```

Repository:

https://github.com/erburnhot4-commits/vana-xiv-mods

Pinned revision:

https://github.com/erburnhot4-commits/vana-xiv-mods/tree/e698ed5

Pinned README:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/README.md

## 2.2 Inspection coverage

The review covered:

- Actual Lua entry points of all 24 mods.
- Selected manifests.
- Pad Bars macro execution.
- Pad Bars rendering.
- Pad Bars editor integration.
- Buff Bar interaction implementation.
- Spell Groups window implementation.
- Spell Groups command definitions.
- XIV Config bundled catalogue.
- Native UI overrides.
- Selected inter-mod services.
- Existing controller capture behavior.
- Selected performance optimizations.
- Existing permission dependencies.

This is a source-level architectural review.

It is not an exhaustive execution audit of every imported module, generated data table, asset or runtime branch.

No Android performance measurements or device screenshots have been produced by this review.

## 2.3 Evidence labels

| Label | Meaning |
|---|---|
| SOURCE | Confirmed in Lua implementation during architectural review |
| MANIFEST | Confirmed in mod configuration |
| USER | Explicit user preference |
| DESIGN | Engineering recommendation |
| VERIFY | Requires deeper inspection or device test |

A design recommendation must not be mistaken for a verified implementation capability.

All source findings must be reproduced against the exact development checkout before implementation changes are finalized.

## 2.4 Vana Client reference

```text
Repository:
    arusiasotto/vana-client

Reference release:
    Android 1.0.17-rc17

Branch:
    android

Source commit:
    de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Release date:
    2026-12-17
```

Repository:

https://github.com/arusiasotto/vana-client

Pinned revision:

https://github.com/arusiasotto/vana-client/tree/de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Use the pinned source when implementing against this release.

Do not assume the current Android branch remains identical to the installed APK.

## 2.5 XIHQ reference

Primary implementation reference:

https://github.com/erburnhot4-commits/xihq

Reference branch:

    android-xi-on-anything

Original repository:

https://github.com/NaturalGhast/xihq

High-priority behavioral references:

```text
addon/xihq/modules/pad/xbar.lua
addon/xihq/modules/pad/input.lua
addon/xihq/modules/pad/init.lua
addon/xihq/modules/pad/binds.lua
addon/xihq/modules/pad/nav.lua
addon/xihq/modules/pad/wire.lua
addon/xihq/modules/pad/vcursor.lua
addon/xihq/modules/ui/hotbars.lua
addon/xihq/modules/ui/windows/crossbar/
```

Use the user's exact development archive if it differs from the public branch.

---

# 3. Final architecture

## 3.1 Recommended architecture

```text
VANA CLIENT ANDROID
│
├── Native Modern UI
│   ├── Protected interactive windows
│   ├── Inventory
│   ├── Equipment
│   ├── Status
│   ├── Chat
│   ├── NPC interactions
│   ├── Shops / trade
│   ├── Native confirmations
│   └── Native gameplay
│
├── XIHQ VANA CORE
│   ├── Central gamepad router
│   ├── Controller interaction contexts
│   ├── XIHQ crossbar behavior
│   ├── Existing Pad Bars presentation
│   ├── Existing Pad Bars artwork
│   ├── Integrated targeting
│   ├── Controller launcher
│   ├── HUD focus navigation
│   ├── Controller binding configuration
│   ├── Contextual actions
│   ├── Minimap controls
│   ├── Native handoff
│   ├── Recovery
│   └── Diagnostics
│
├── XIV CONFIG — existing, extended
│   ├── Existing owner services
│   ├── Existing layout profiles
│   ├── Existing preview transactions
│   ├── Existing configuration UI
│   └── Additional component adapters
│
├── XIV VISUAL COMPONENTS
│   ├── Player Bars
│   ├── Party List
│   ├── Target Bar
│   ├── Focus and Last Target
│   ├── Buff Bar
│   ├── Cast Bar
│   ├── Enemy Info
│   ├── Experience Bar
│   ├── Status Art
│   ├── UI Skin
│   └── HUD Toggles
│
├── XIV GAMEPLAY UTILITIES
│   ├── Spell Groups
│   ├── Timers
│   ├── Aggro
│   ├── Skillchain Observer
│   ├── Notifications
│   └── Adapted RDM Buffs
│
└── OPTIONAL COMPONENTS
    ├── Parser
    ├── Battle Suggestions
    ├── Pending Actions
    └── Additional Hotbars
```

## 3.2 Major change from version 2.0

Do not create another general-purpose HUD configuration framework.

The existing `xiv-config` implementation already provides:

- Component discovery through a catalogue.
- Owner-specific configuration.
- Editing transactions.
- Draft values.
- Preview.
- Save.
- Cancel.
- Session renewal.
- Named layouts.
- Density presets.
- Visibility management.

The implementation is explicitly designed around native controller-compatible configuration controls.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/init.lua

The correct approach is to extend this existing infrastructure.

## 3.3 Architectural ownership rules

```text
One owner per controller input.

One owner per visual component.

One owner per gameplay action.

One owner per native override.

One accessible configuration workflow.
```

Independent mods are acceptable.

Independent competing controller systems are not.

## 3.4 Standalone requirement clarification

The original standalone requirement is revised as follows:

- XIHQ Vana Core must be independently installable.
- It must function without the other XIV mods.
- Missing optional mods must not cause initialization failure.
- Native Vana components must provide safe fallback presentation.
- The recommended complete profile may depend on the existing XIV visual collection.
- The user must not be forced to reinstall every visual mod when updating the core.

The goal is a standalone gameplay core, not necessarily one monolithic ZIP containing every existing addon.

---

# 4. Final mod ownership matrix

## 4.1 Decision categories

| Code | Meaning |
|---|---|
| KEEP | Independent mod, preserve implementation |
| ADAPT | Independent mod, targeted compatibility changes |
| MERGE | Integrate essential implementation into XIHQ Core |
| OPTIONAL | Independent optional component |
| OFF | Disabled in recommended profile |
| REWORK | Preserve functionality but replace unsuitable interaction |

## 4.2 All 24 mods

| Mod folder | Decision | Port responsibility | Priority |
|---|---|---|---:|
| `focus-target-xiv` | ADAPT | Add controller access | P0 |
| `hotbars-xiv` | OFF | Migrate useful bindings only | P2 |
| `pad-bars` | **MERGE** | Primary crossbar presentation and editor | P0 |
| `pending-actions-xiv` | OPTIONAL | Keep separate from core permissions | P1 |
| `player-bars-xiv` | **KEEP** | Preserve visuals | P0 |
| `suggestions` | OPTIONAL | Native battle menu enhancement | P2 |
| `target-bar-xiv` | **KEEP** | Shared target/combat provider | P0 |
| `target-cycle-xiv` | **MERGE** | Unified targeting | P0 |
| `timers` | ADAPT | Existing timer service | P0 |
| `xiv-aggro` | ADAPT | Existing hostile activity list | P0 |
| `xiv-buff-bar` | ADAPT | Controller details and cancel | P0 |
| `xiv-cast-bar` | KEEP | Preserve existing presentation | P0 |
| `xiv-config` | **ADAPT** | Existing layout/configuration infrastructure | P0 |
| `xiv-enemy-info` | ADAPT | Remove Start conflict | P0 |
| `xiv-exp-bar` | KEEP | Preserve existing progress display | P1 |
| `xiv-hud-toggles` | **ADAPT** | Retain native visibility and chat logic | P0 |
| `xiv-notify` | KEEP | Existing inventory and party notifications | P1 |
| `xiv-parser` | OPTIONAL | Independent observer | P2 |
| `xiv-party-list` | **ADAPT** | Preserve renderer and alliance support | P0 |
| `xiv-rdm-buffs` | REWORK | Controller-oriented individual actions | P1 |
| `xiv-skillchain` | KEEP | Existing combat analysis service | P1 |
| `xiv-spell-groups` | ADAPT | Controller-accessible action groups | P0 |
| `xiv-status-art` | KEEP | Native status artwork | P0 |
| `xiv-ui-skin` | KEEP | Existing native appearance | P0 |

## 4.3 Final consolidation scope

Only two existing packages should be fully absorbed into XIHQ Core:

```text
pad-bars
target-cycle-xiv
```

Two additional controller shortcuts must move into the centralized router:

```text
xiv-enemy-info:
    Start

xiv-hud-toggles:
    Back / Select
```

The corresponding visual and configuration implementations remain independent.

This is a smaller and safer consolidation than originally proposed.

## 4.4 Replacement authorization rule

Do not disable any existing functional package before its replacement has passed equivalent tests.

For every component being merged:

1. Preserve the original implementation.
2. Record its configuration.
3. Record its visual baseline.
4. Produce the adapted implementation.
5. Test offline.
6. Compare on device.
7. Verify rollback.
8. Disable the superseded component only after successful verification.

---

# 5. Critical source-confirmed conflicts

## 5.1 Controller ownership matrix

| Input | Existing owner | Planned XIHQ use | Conflict |
|---|---|---|---|
| Start | Enemy Info | Main launcher | Critical |
| Back | HUD Toggles | HUD focus | Critical |
| Start + Back | Both above | Emergency recovery | Critical |
| LB | Pad Bars | Shortcuts / autorun | Critical |
| RB | Pad Bars | Set selection | Critical |
| LT | Pad Bars | XIHQ left crossbar | Critical |
| RT | Pad Bars | XIHQ right crossbar | Critical |
| LB + RB | Pad Bars | Configurable controller behavior | High |
| LT + RT | Pad Bars | Ordered expanded bars | Critical |
| D-pad Left/Right | Target Cycle | Integrated targeting | Critical |
| Trigger + D-pad | Pad Bars | XIHQ crossbar | Critical |
| Trigger + face | Pad Bars | XIHQ crossbar | Critical |

## 5.2 Enemy Info Start interception

### SOURCE

`xiv-enemy-info/init.lua`, approximately lines 535–560.

The mod registers a gamepad handler for:

```text
start
menu
options
```

When the enemy information bag is displayed, it consumes Start and toggles its information panel.

It also tracks the corresponding release.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-enemy-info/init.lua

### Actual problem

Without modification:

```text
Player targets enemy
        |
Enemy information becomes available
        |
Player presses Start
        |
Enemy information opens instead of XIHQ launcher
```

This behavior is conditional, making it potentially confusing during gameplay.

### Decision

Retain Enemy Info.

Add a setting:

```text
Direct Start shortcut:
    Enabled — legacy behavior
    Disabled — integrated controller behavior
```

Default in XIHQ profile:

```text
Disabled
```

Expose its information through:

```text
HUD Focus → Target → Enemy Information
```

And optionally:

```text
LB + D-pad Right
```

Only assign that additional shortcut after conflict testing.

Do not rely on mod installation order to resolve Start ownership.

## 5.3 HUD Toggles Back interception

### SOURCE

`xiv-hud-toggles/init.lua` includes a configurable controller binding for chat visibility.

Available bindings include:

```text
Back
Start
L3
R3
LB
RB
```

The implementation independently tracks hidden chat state, native HUD pieces and per-character chat line limits.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-hud-toggles/init.lua

### Actual problem

The existing default Back behavior conflicts directly with XIHQ HUD focus.

It also conflicts with the emergency recovery chord.

### Decision

Do not remove the entire mod.

Use its existing setting:

```text
chat_key = false
```

Retain:

- Native clock visibility.
- Native compass visibility.
- Native location visibility.
- Network visibility.
- Chat visibility.
- Character-specific chat line configuration.
- Original-value restoration.

Transfer only the decision about when to toggle chat into XIHQ Core.

The existing `//xht chat` command already provides a useful integration target, although a direct owner service is preferable.

### Recommended new workflow

```text
Back
    └── HUD Focus
         └── Chat
              └── Toggle visibility
```

Optional additional bind:

```text
LB + D-pad Left
```

## 5.4 Spell Groups and RDM Buffs command collision

### SOURCE

Spell Groups defines:

```lua
command = "buffs"
```

with a default self-target.

RDM Buffs independently registers:

```lua
commands.register("buffs", ...)
```

Both implementations therefore claim the same command name.

Sources:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/groups.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-rdm-buffs/init.lua

### Risk

Depending on command-registration behavior:

- One command registration may fail.
- One implementation may become inaccessible.
- Existing Pad Mode bindings may open an unexpected window.
- Behavior may depend on load order.

The precise runtime resolution requires verification.

### Decision

Reserve:

```text
//buffs
```

for Spell Groups, because it is a general-purpose action browser.

Rename the specialist RDM command:

```text
//rdmbuffs
```

Provide separate launcher entries:

```text
Actions
├── Buffs
└── RDM Maintenance
```

### Migration requirement

Every existing Pad Bars macro containing `//buffs` must be inspected.

Do not automatically assume which implementation the user intended.

## 5.5 Pad Bars modifier ownership

### SOURCE

The existing Pad Bars gamepad handler:

- Reads the current controller snapshot.
- Checks whether the mod is enabled.
- Ignores already-blocked events.
- Consumes all four shoulder/trigger modifiers.
- Resolves the held mask.
- Schedules macro execution through a deferred callback.

Its existing activation masks are independent of XIHQ's ordered trigger state machine.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua

### Decision

Do not run standalone Pad Bars alongside an active XIHQ crossbar.

Instead, reuse:

```text
Pad Bars artwork
Pad Bars rendering geometry
Pad Bars label presentation
Pad Bars editor components
Pad Bars binding data
```

Replace:

```text
Pad Bars input capture
Pad Bars activation ownership
Pad Bars gameplay dispatch
```

---

# 6. Pad Bars integration — detailed engineering specification

## 6.1 Primary integration candidate

Reference:

```text
pad-bars/
Version: 2.0.1+icons.4.shadow.3
```

Major source files:

```text
init.lua
src/actions.lua
src/art.lua
src/runner.lua
src/builder.lua
src/icon_picker.lua
src/profile_ui.lua
```

The entry point directly loads the action, execution and artwork modules, with further editor functionality loaded when required.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua

## 6.2 Existing button ordering is compatible

### SOURCE

Pad Bars already defines the physical slot order as:

```lua
{
    "up",
    "right",
    "down",
    "left",
    "y",
    "b",
    "a",
    "x"
}
```

This matches the intended XIHQ ordering.

### Engineering consequence

No physical button-order conversion is necessary.

The main migration challenge is the relationship between six existing activation groups and the XIHQ set model.

## 6.3 Existing storage structure

The current six groups are:

| Display group | Storage key |
|---|---|
| L1 | `l1` |
| R1 | `r1` |
| L2 | `lt` |
| R2 | `rt` |
| L1 + R1 | `l1r1` |
| L2 + R2 | `l2r2` |

This represents:

```text
6 groups × 8 buttons = 48 bindings per populated job profile
```

The existing storage keys retain legacy LT/RT compatibility.

## 6.4 Proposed default migration

The six existing groups can populate one complete XIHQ set.

| Existing group | Proposed XIHQ destination | Logical slots |
|---|---|---:|
| L2 | LT | 1–8 |
| R2 | RT | 9–16 |
| L2 + R2 | LT → RT | 17–24 |
| L1 + R1 | RT → LT | 25–32 |
| L1 | Double LT | 33–40 |
| R1 | Double RT | 41–48 |

This is a proposed conversion, not an assertion that the user's preferred action arrangement matches it.

The migration wizard must allow the six groups to be reassigned before import.

### Important source-remapping rule

If expanded and double-tap groups are configured to reference other sets, the migration must not overwrite those referenced sets without confirmation.

Offer:

```text
Import into independent slots
Import into referenced sets
Choose destinations manually
```

## 6.5 Preserve existing presentation

The existing renderer includes several deliberate visual refinements:

- Rounded action artwork.
- Art inset relative to slot dimensions.
- Fixed four-diamond canvas.
- Chord positioning in the central two diamonds.
- Centered action labels.
- Label spacing below icons.
- Dedicated space for shadow margins.
- Alignment against the chat reservation or bottom of the screen.
- Dynamic glow sizing using actual text measurements.
- Bounded glow measurement retries.
- Recast presentation independent of selected artwork.

These details are visible directly in the presentation implementation.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua

### Decision

Preserve these visual characteristics during integration.

Do not substitute XIHQ's original action-name geometry.

Do not redesign the placement merely to make it look more like the XIHQ screenshots.

## 6.6 Preserve configurable presentation settings

Existing manifest settings include:

| Setting | Existing default |
|---|---:|
| Slot size | 46 |
| Name shadow | Blue |
| Vertical offset | 12 |
| Bottom anchor | Chat |
| Minimum slot size | 30 |
| Maximum slot size | 72 |

The existing configuration also supports black shadow and disabled shadow, plus configurable activation masks.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/mod.toml

Import the actual saved settings rather than blindly restoring these defaults.

## 6.7 Preserve editor features

The existing editor provides:

```text
Build
Icon
Save
Clear
Sets
Close
```

The save path preserves arbitrary existing slot metadata and stores:

```text
name
lines
icon_style
pbe_icon
pbe_generated
```

Manual editing clears generated-slot refreshability.

Preserve compatible data fields during conversion.

Especially preserve:

- Custom action names.
- Manually selected artwork.
- Native icon overrides.
- Generated-action metadata.
- Existing macro lines as data.
- Job associations.
- Saved profiles.

Do not convert everything into a lossy `action_id`-only model.

## 6.8 Proposed unified binding structure

```lua
{
    schema = 2,

    job = 5,
    set = 1,
    slot = 15,

    action = {
        kind = "spell",
        id = 123,
        target = "<t>"
    },

    presentation = {
        label = "Example",
        icon_style = "auto",
        pbe_icon = nil,
        shadow = "inherit"
    },

    legacy = {
        source = "pad-bars",
        group = "rt",
        button = "a",
        lines = {},
        metadata = {}
    }
}
```

The legacy record is retained for reversible migration.

Unsupported action lines must remain visible in the migration report.

## 6.9 Existing execution path must not be copied unchanged

The current Pad Bars manifest requests:

```text
automation
input.capture
```

Its gamepad handler schedules `runner.run_checked()` through a zero-delay timer.

The runner supports multiline macros, waits and waiting for a cast to finish.

Sources:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/mod.toml

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/src/runner.lua

This is not equivalent to the original project's proposed player-initiated action-only implementation.

### New execution architecture

```text
Controller press
    |
Resolve context
    |
Resolve physical slot
    |
Resolve logical binding
    |
Validate action
    |
Dispatch one permitted player-requested action
    |
Update visual feedback
```

No ordinary crossbar action should require the automation permission.

### Migration classification

| Existing binding type | Initial treatment |
|---|---|
| Single spell | Convert |
| Single ability | Convert |
| Single weapon skill | Convert |
| Single item | Convert |
| Supported menu shortcut | Convert |
| Spell Group | Convert |
| Supported mount action | Verify and convert |
| Custom artwork | Preserve |
| Multiple gameplay commands | Preserve but disable pending review |
| Wait-based execution | Preserve but disable pending review |
| Unknown mod command | Report |
| Arbitrary executable code | Reject |

Do not silently execute imported legacy macro data.

## 6.10 Existing performance opportunities

### SOURCE

The existing draw implementation:

- Runs from a frame callback.
- Builds presentation signatures including macro contents.
- Clears and reconstructs bars when the signature changes.
- Reads recast information.
- Updates active cooldown presentation.
- Removes inactive cooldown elements.

The glow measurement already includes a bounded retry mechanism.

### Recommended optimization

Preserve the visual output.

Replace unnecessary internal work where profiling supports it:

```text
Current:
    Build complete signature from macro strings

Preferred:
    Binding revision counter
```

```text
Current:
    Clear and rebuild visual bars on changed signature

Preferred:
    Reuse physical slot objects
    Change only affected properties
```

```text
Current:
    Remove inactive cooldown elements repeatedly

Preferred:
    Remove or hide once on cooldown transition
```

```text
Current:
    Read recasts during every active draw

Preferred:
    Central recast snapshot
    Event-driven invalidation
    Bounded periodic reconciliation
```

Do not replace working optimizations simply because another implementation appears theoretically cleaner.

## 6.11 Physical slot budget

The production design should retain:

```text
16 ordinary physical slots
8 focused chord slots where appropriate
384 logical addresses per job
```

An expanded group does not require another permanently visible 48-slot renderer.

The selected group should replace or emphasize the appropriate existing diamonds.

## 6.12 Crossbar source architecture

Support:

```text
Own eight slots
Set 1 left
Set 1 right
Set 2 left
Set 2 right
...
Set 8 left
Set 8 right
```

Example:

```text
LT → RT       = Set 8 left
RT → LT       = Set 8 right
Double LT     = Set 7 left
Double RT     = Set 7 right
```

Also support independent logical slots.

The editor must identify when a displayed action comes from another set.

Editing a referenced action must make it clear whether the player is modifying the source or creating an independent binding.

## 6.13 Pet crossbar

Support a separate pet action model.

When enabled:

- Pet-specific actions appear when an eligible pet is present.
- The player can switch between ordinary and pet presentation.
- Direct set selection returns to ordinary bars.
- Pet dismissal restores ordinary state.
- Pet appearance or disappearance must not execute an action.

Test independently for applicable job types.

## 6.14 Controller-only editor

The integrated crossbar must be fully editable without a mouse, keyboard or touchscreen.

Required workflow:

```text
Start
    └── Actions
         └── Crossbar editor
              ├── Choose job/profile
              ├── Choose set
              ├── Choose side
              ├── Choose physical slot
              ├── Choose action type
              ├── Choose action
              ├── Choose target
              ├── Choose icon
              └── Save
```

Required operations:

- Assign.
- Replace.
- Clear.
- Copy.
- Move.
- Swap.
- Change target.
- Change icon.
- Change label.
- Choose source set.
- Copy entire side.
- Copy entire set.
- Reset selected slot.
- Restore previous binding.
- Review unsupported imported bindings.

Avoid requiring arbitrary text for ordinary editing.

Provide:

- Category browsing.
- Job filtering.
- Learned-action filtering.
- Available-action filtering.
- Recently used actions.
- Favorites.
- Alphabetical grouping.
- Controller page navigation.

Provide a gamepad character picker or verified gamepad-accessible text entry for custom labels and genuinely necessary text.

---

# 7. Controller implementation

## 7.1 XIHQ features to port

Preserve:

- Eight sets per job.
- 48 logical positions per set.
- LT and RT activation.
- LT → RT.
- RT → LT.
- Double LT.
- Double RT.
- Source remapping.
- Pet action mode.
- Hold mode.
- Toggle mode.
- Mixed mode.
- Configurable thresholds.
- Configurable double-tap timing.
- Set switching.
- Direct set selection.

## 7.2 Trigger defaults

```text
Analog activation:       0.50
Analog release:          0.30
Double-tap window:       300 ms
Maximum first tap:       250 ms
```

Preserve the native-threshold compatibility option.

## 7.3 Recommended controller map

| Input | Field behavior |
|---|---|
| Left stick | Movement |
| Right stick | Camera |
| Confirm | Native/contextual interaction |
| Cancel | Native cancel/back |
| Start | XIHQ launcher |
| Back | HUD focus |
| LB | Shortcut modifier |
| RB tap | Next crossbar set |
| RB + button | Direct set selection |
| LT | Left actions |
| RT | Right actions |
| LT → RT | Expanded first group |
| RT → LT | Expanded second group |
| Double LT | Additional left |
| Double RT | Additional right |
| LB + X | Inventory |
| LB + Y | Actions / Spell Groups |
| LB + B | Character |
| LB + Down | Map |
| LB + Left | Chat toggle candidate |
| LB + Right | Enemy information candidate |
| Start + Back hold | Emergency recovery |

Additional shortcuts remain subject to device testing.

## 7.4 Controller ownership architecture

```text
XIHQ Router
│
├── Recovery
├── Invalid state
├── Native event
├── Native prompt
├── Native interactive window
├── Independent mod window
├── XIHQ custom window
├── HUD focus
├── Crossbar
├── Targeting
├── Field shortcuts
└── Native fallback
```

When an existing controller-compatible mod window opens, the core should yield navigation to that window rather than reinventing all its navigation.

## 7.5 Direct set selection

| RB held + | Set |
|---|---:|
| Y | 1 |
| B | 2 |
| A | 3 |
| X | 4 |
| Up | 5 |
| Right | 6 |
| Down | 7 |
| Left | 8 |

The selector must temporarily present the corresponding mapping visually.

The player should not have to memorize all eight bindings.

Releasing RB after direct selection must not additionally advance the set.

## 7.6 Trigger modes

| Mode | Behavior |
|---|---|
| Hold | Active while physically held |
| Toggle | Press to activate, press again to release |
| Mixed | Quick tap latches; ordinary hold behaves as hold |

Default:

```text
Hold
```

Hold mode is the lowest-risk starting point for avoiding unintended controller ownership.

## 7.7 Simultaneous transitions

The previously identified Vana input dispatch order remains important.

```text
b, x, y, a,
right, left, up, down,
lb, lt, l3,
rb, rt, r3,
start, back
```

The current snapshot can contain modifier information before its individual callback has been dispatched.

Do not resolve controller chords solely from previously received modifier callbacks.

Use the complete current snapshot.

Examples requiring simultaneous-transition testing:

- Trigger + A.
- Trigger + D-pad.
- LB + inventory.
- RB + set selection.
- Start + Back recovery.
- Both triggers transitioning together.

If both triggers become active in the same sample:

- Preserve known previous trigger ownership where available.
- Otherwise apply a deterministic ambiguity policy.
- Do not dispatch two gameplay actions.

## 7.8 Emergency recovery

Default:

```text
Hold Start + Back for two seconds.
```

Required effect:

- Suspend XIHQ action dispatch.
- Clear pending chords.
- Clear latched modifiers.
- Release controller sticks.
- Close custom gameplay navigation.
- Clear focused HUD selection.
- Remove core-owned native overrides.
- Restore native interaction.
- Notify cooperating mods that the core is suspended.

Verify that Android actually delivers both physical buttons.

Provide an alternative configurable recovery combination if necessary.

Do not assume that a crashed or suspended mod can execute its own recovery handler.

Prove native mod disablement and unload behavior separately.

---

# 8. Target Cycle integration

## 8.1 Source-confirmed functionality

The existing `target-cycle-xiv` implementation:

- Intercepts Left and Right only.
- Leaves Up and Down to native party targeting.
- Ignores blocked events.
- Ignores shoulder and trigger modifiers.
- Uses a recent hostile-action window.
- Maintains a candidate cache.
- Supports camera-based projection.
- Uses an index-based fallback.
- Validates candidates before selection.

These are useful implementation foundations.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-cycle-xiv/init.lua

## 8.2 Critical behavior requiring correction

The implementation explicitly sets:

```lua
local attack = engaged and not in_prompt
```

Its selection function then calls:

```lua
actions.attack(...)
```

instead of ordinary target selection when that condition is true.

This explains the previously observed attack-switching behavior.

## 8.3 Revised implementation

Reuse the candidate-discovery and filtering logic.

Move it behind the central input router.

Separate:

```text
Candidate discovery
Candidate filtering
Candidate ordering
Selection
Attack switching
```

### Default

```text
D-pad cycling:
    Select only

Explicit attack-switch action:
    Attack selected target
```

### Preserve

- Friendly entity exclusion.
- Enemy validity checks.
- Threat-based activation.
- Native Up/Down where adequate.
- Camera-relative selection.
- Candidate-cache invalidation.

### Correct

- Unexpected attack switching.
- Behind-camera selection.
- Target-lock behavior.
- Interactions with the combat action menu.
- Trigger threshold conflicts.
- Stale targets during zoning.

## 8.4 Soft-targeting investigation

Before forcing native target changes, evaluate a true mod-local candidate selection:

```text
Current attack target remains unchanged
        |
Controller cycles highlighted candidate
        |
Player explicitly confirms
        |
Supported target action occurs
```

This may be particularly useful for:

- Healing.
- Party support.
- Enemy debuffs.
- Selecting secondary enemies.

Do not portray a local candidate as the actual native selected target until the native state confirms it.

## 8.5 Required targeting tests

- [ ] Target ahead.
- [ ] Target behind camera.
- [ ] Target offscreen.
- [ ] Target dead.
- [ ] Entity despawn.
- [ ] Target lock.
- [ ] Engaged target.
- [ ] Party selection while engaged.
- [ ] Trigger plus D-pad.
- [ ] NPC interaction.
- [ ] Native battle command navigation.
- [ ] Multiple enemies.
- [ ] No valid next target.
- [ ] Rapid target changes.
- [ ] Zoning during selection.
- [ ] Target disappears before confirmation.
- [ ] Target selection does not unintentionally initiate combat.

---

# 9. Existing configuration architecture

## 9.1 XIV Config — KEEP AND EXTEND

This is one of the most important changes from the previous plan.

The existing package is not simply a controller remapping mod.

It is already a centralized visual configuration and layout manager.

The source implements a fixed component catalogue and communicates with component owners through:

```lua
mods.call(id, "xiv_config", operation, ...)
```

Its configuration workflow includes operations such as:

```text
info
begin
set
cancel
renew
```

and supports editing sessions, preview and profile application.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/init.lua

## 9.2 Existing catalogue

The bundled catalogue includes entries for:

```text
target-bar-xiv
focus-target-xiv
xiv-party-list
xiv-enemy-info
xiv-notify
player-bars-xiv
xiv-exp-bar
xiv-cast-bar
xiv-aggro
xiv-parser
xiv-skillchain
pad-bars-expanded
```

It also references optional additional components outside the current collection.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/_m18_00.lua

## 9.3 Important compatibility discrepancy

The current configuration catalogue refers to:

```text
pad-bars-expanded
```

The unpacked repository contains:

```text
pad-bars
```

Several existing mods also query:

```lua
mods.call("pad-bars-expanded", "editing")
```

The reviewed Pad Bars entry file does not itself register the corresponding provider.

This requires runtime identification and verification of any registrations in supporting modules.

Do not assume that the existing WIP Pad Bars package satisfies the historical integration contract.

## 9.4 Proposed correction

Introduce a single supported crossbar-owner identity:

```text
xihq-vana
```

Update the configuration catalogue to recognize the integrated owner.

Provide compatible services from XIHQ Core:

```text
xiv_config
editing
busy
layout
startup_status
```

These are proposed additions to the new core.

The existing owner lookup should support a controlled migration period.

## 9.5 Existing profile slots

The source already defines five named layout slots:

```text
Controller
Compact
Alternate
Custom A
Custom B
```

Use them.

Do not introduce another incompatible layout database.

Recommended interpretation:

| Existing slot | Recommended use |
|---|---|
| Controller | Main preferred XIV setup |
| Compact | Small-screen compact layout |
| Alternate | Combat-focused layout |
| Custom A | User-defined |
| Custom B | User-defined |

## 9.6 Required additions

Extend the catalogue or provide equivalent controller configuration access for:

- XIHQ crossbar layout.
- Buff Bar.
- HUD Toggles.
- Timers.
- Minimap.
- Optional supported components.

Keep native permission-management and mod enablement under native control.

## 9.7 Android layout editor

The existing configuration window uses fixed logical widths, including a 620-unit main window and 480-unit editing window.

Verify:

- Fitting at the actual UI scale.
- Button label clipping.
- Readability.
- List height.
- Controller focus.
- Horizontal overflow.
- Confirmation visibility.

Prefer responsive dimensions when necessary.

An advanced visual move mode can be added later, but the existing controller increment/decrement controls should be reused initially.

## 9.8 Proposed advanced layout controls

```text
Start
    └── HUD & Settings
         └── Layout
              └── Select component
                   ├── Move
                   ├── Resize
                   ├── Change visibility
                   ├── Change anchor
                   ├── Reset
                   └── Restore previous
```

| Input | Behavior |
|---|---|
| D-pad | Small movement |
| Left stick | Continuous movement |
| LB/RB | Change movement increment |
| LT/RT | Decrease/increase size |
| Confirm | Save |
| Cancel | Undo current edit |
| Y | Reset component |
| X | Toggle alignment guides |

Include:

- Screen bounds.
- Snap guides.
- Preview.
- Undo.
- Safe-area margins.
- Restore previous profile.

Use supported operations only.

---

# 10. Existing visual-mod detailed decisions

## 10.1 Player Bars XIV

**Decision: KEEP**

### Source observations

The actual implementation includes:

- Time-normalized smoothing.
- Cached geometry.
- Compact and normal styles.
- MP-less layouts.
- A two-gauge or three-gauge presentation.
- Precomposed track artwork.
- Quantized fill artwork.
- Conditional suppression of unchanged presentation updates.
- Cast bar reservation avoidance.
- A player-vitals detail window.
- Existing layout and busy services.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/player-bars-xiv/init.lua

### Architectural assessment

This is already a specialized, optimized visual implementation.

Recreating it inside XIHQ would be unnecessary.

The user explicitly prefers its HP/MP presentation.

### Required integration

```text
Back → Player Vitals → Confirm
```

Open the existing detail window.

Reuse the existing layout provider for focus highlighting.

### Do not implement

- XIHQ player gauges.
- Additional HP/MP renderer.
- Duplicate TP display.
- Independent cast avoidance.

### Additional performance investigation

The fill implementation selects percentage-specific texture assets.

Profile texture residency and cache behavior before considering any change.

Do not replace the visuals merely because a primitive rectangle would be simpler.

---

## 10.2 Party List XIV

**Decision: KEEP AND ADAPT**

### Source observations

The implementation is considerably more advanced than a simple party renderer.

It includes:

- Party, alliance and pet rows.
- Separate full and compact layouts.
- Status selection.
- Member details.
- Existing configuration owner.
- Cast information caching.
- Batched cast lookups.
- Retry backoff.
- Staged rendering.
- Per-draw preparation limits.
- First-visible and ready-state diagnostics.
- Native party fallback until the custom presentation is ready.

The code specifically delays hiding the aggregate native party until the required party/alliance presentation is complete.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/init.lua

### Decision

Do not create an XIHQ party renderer.

Do not create an independent XIHQ alliance implementation.

### Required adaptation

Expose or reuse:

```text
Current visible members
Current member selection
Member details
Status details
Controller target selection
Focusable row geometry
```

Keep target validation when converting clicks into controller actions.

### Android-specific issue

The current full panel uses approximately 410 logical width units, with compact alliance panels using approximately 220.

Alliance panels are positioned at the right side.

This can collide with:

- Minimap.
- Aggro.
- Focus target.
- Timers.

Implement a dedicated alliance profile.

Possible behavior:

```text
Normal:
    Existing preferred layout

Alliance:
    Compact alliance columns
    Reduced optional right-side information
    Minimap remains available
```

### Performance issue to measure

The existing preparation guard considers approximately four milliseconds of preparation time, while individual native calls cannot be preempted.

This is a guard, not a measured normal workload.

The earlier target of a fraction of a millisecond for all party work must therefore be treated as aspirational until profiled.

---

## 10.3 Target Bar XIV

**Decision: KEEP**

### Source observations

Target Bar is already a shared combat-information service.

It exposes:

```text
layout
cast
casts_for
effects
busy
```

The implementation caches target effects and casting information and invalidates presentation state on relevant events.

Its combat observers continue independently of HUD visibility.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/init.lua

### Architectural consequence

Do not implement another independent casting or effect observer unless a missing feature is demonstrated.

The existing Target Bar should remain the primary target-information provider.

### Preserve

- Existing target HP appearance.
- Existing casting information.
- Existing target statuses.
- Existing target-of-target presentation.
- Existing detail window.
- Existing combat services.

### Add

- HUD Focus access.
- Controller target status details.
- Controller target context menu.
- Optional soft-target indication.

### Important

Hiding Target Bar is not a valid benchmark for removing its complete CPU workload.

Its observer remains active.

---

## 10.4 Focus and Last Target XIV

**Decision: KEEP AND ADAPT**

### Source observations

The implementation reads native focus-target and last-target state.

It:

- Draws separate rows.
- Uses Target Bar layout as an anchor.
- Supports clicking a row to select its associated target.
- Includes drag handling.
- Limits settled presentation checks to approximately 15 Hz.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/init.lua

### Required addition

Make the existing click behavior reachable through:

```text
HUD Focus
    └── Focus / Last Target
         ├── Focus target
         ├── Last target
         └── Confirm selection
```

Do not recreate the display.

Investigate the existing unbuilt/hidden per-frame path only if profiling identifies meaningful cost.

---

## 10.5 Buff Bar XIV

**Decision: KEEP AND ADAPT**

### Source observations

The existing bar:

- Hides native player status icons.
- Rebuilds on relevant status changes.
- Uses a 0.5-second update timer.
- Supports existing artwork.
- Supports drag placement.
- Supports pointer tooltips.
- Supports cancellation of eligible effects.
- Revalidates effect cancellability.
- Includes native fallback when its renderer fails.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-buff-bar/init.lua

### Required controller adaptation

Add a logical focused-effect index.

```text
Back
    └── Buff Bar
         ├── D-pad: select effect
         ├── Confirm: effect details
         ├── X: effect actions
         ├── Cancel: return
         └── Back: exit
```

### Cancellation workflow

```text
Select effect
    |
Open context action
    |
Choose Remove Effect
    |
Confirm
    |
Revalidate status ID and cancellability
    |
Request supported cancellation
```

Never directly map ordinary Confirm to effect removal.

### Important implementation detail

When the buff list changes, keep focus associated with the effect's identity rather than its old screen index.

Otherwise, an expiring effect can move a different status into the selected slot.

### Layout integration

Add an existing-style configuration owner service.

The current drag implementation must not be the only mechanism for moving the bar.

---

## 10.6 Cast Bar XIV

**Decision: KEEP**

### Source observations

The current implementation does more than render spell progress.

It also tracks:

- Observed melee attack rounds.
- Observed ranged attack intervals.
- Weapon association.
- Interrupted casting.
- Completion feedback.
- Zone reset.
- Optional attack interval presentation.

Its attack timing is explicitly an estimate.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-cast-bar/init.lua

### Decision

Do not port:

- XIHQ player cast renderer.
- A second swing timer.
- An independent ranged interval gauge.

Preserve the current integration with Player Bars.

### Recommended phone profile

Retain player spell casting.

Allow estimated attack intervals to be controlled separately.

Optional secondary gauges should not permanently compete with crossbar labels unless the user wants them.

---

## 10.7 Enemy Info XIV

**Decision: KEEP AND ADAPT**

### Source observations

The implementation includes:

- Zone-specific data management.
- Deferred file lookup.
- Target Bar anchoring.
- Weakness icons.
- Drop information.
- Clickable bag control.
- Hover tooltips.
- Start-button interaction.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-enemy-info/init.lua

### Required work

1. Disable direct Start capture in integrated mode.
2. Preserve the existing visual rows.
3. Expose the panel toggle to the controller launcher.
4. Expose text details through controller focus.
5. Ensure scrolling of long lists.
6. Preserve no-data and zone-change handling.

### Default presentation

Do not replace the current icon arrangement until device comparison demonstrates an improvement.

---

## 10.8 XP / Limit / Capacity Bar XIV

**Decision: KEEP**

### Source observations

The existing implementation supports data for:

- Experience.
- Limit points.
- Merits.
- Capacity.
- Job points.
- Master level.
- Exemplar points.
- Rate tracking.
- Estimated time.
- Detailed information.

It maintains cached selected presentation and invalidates on relevant state changes.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-exp-bar/init.lua

### Required integration

Expose the existing detailed window through:

```text
HUD Focus → Experience
```

No duplicate XIHQ progress renderer.

---

## 10.9 XIV Status Art

**Decision: KEEP**

### Source observations

The implementation is a small native resource override.

It maps shared native status sprite names to replacement artwork.

It uses either:

```text
img/fit/
img/fill/
```

and applies on initialization and setting changes.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-status-art/init.lua

### Decision

Keep completely independent.

Do not duplicate this mechanism inside XIHQ.

It already improves multiple native windows through a shared resource replacement.

---

## 10.10 XIV UI Skin

**Decision: KEEP**

### Source observations

The implementation replaces:

- Palette values.
- Frames.
- Interface sprites.
- Menu artwork.

It applies resources through staged operations rather than submitting every resource in one uninterrupted operation.

It also tracks errors and invalidates pending work when clearing the theme.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-ui-skin/init.lua

### Decision

Cancel the original proposal for a complete new XIHQ skin.

New XIHQ-specific windows should match the existing XIV theme.

The core should not own global native skin replacement.

### Startup verification

Compare:

- Skin initialization time.
- Status Art initialization.
- First usable controller frame.
- Startup hitching.
- Reload behavior.

Do not assume staged resource application is free.

---

# 11. Existing gameplay utility decisions

## 11.1 Spell Groups

**Decision: KEEP AND ADAPT**

### Source observations

The manifest declares `main.lua` as its actual entry point.

Its implementation:

- Registers commands dynamically for supported groups.
- Accepts an optional target.
- Prevents opening during an event.
- Closes on job change.
- Supports repeated-command toggling.
- Supports manual sorting.
- Supports pruning.
- Uses native list-selection events.
- Supports three independent custom lists.

Sources:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/mod.toml

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/main.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/window.lua

### Architectural decision

Do not port a complete alternative XIHQ action browser for functionality already provided by Spell Groups.

Add a direct controller-accessible integration entry.

Proposed service:

```text
open_group(group_id, target)
```

The existing command handler and the new controller entry should call the same internal function.

### Integration example

```text
Start
    └── Actions
         ├── Magic
         ├── Abilities
         ├── Weapon Skills
         ├── Pet Actions
         ├── Buffs
         ├── Debuffs
         ├── Trusts
         ├── Teleports
         ├── Custom 1
         ├── Custom 2
         └── Custom 3
```

### Crossbar integration

A crossbar slot should be able to open one of these lists directly.

Example:

```text
LT + Up      → Buffs
LT + Right   → Debuffs
LT + Down    → Trusts
```

This provides access to many actions without displaying extra permanent hotbars.

### Mandatory safety condition

The controller press that opens a group must not also select or execute the first listed action.

Require a fresh confirmation transition.

---

## 11.2 Timers

**Decision: KEEP AND ADAPT**

### Source observations

The existing Timers implementation includes:

- Duration data.
- Tracking engine.
- Recast presentation.
- Beneficial effects.
- Effects applied to monsters.
- Separate Modern edge windows.
- Combined Classic presentation.
- A service through which other mods can add timer rows.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/timers/init.lua

### Decision

Do not create a new generic XIHQ timing engine.

Use the existing Timers implementation.

### Ownership

| Information | Owner |
|---|---|
| Visible slot recasts | Integrated crossbar |
| General ability recasts | Timers |
| Player status icon durations | Buff Bar |
| Additional beneficial effect details | Timers |
| Enemy effects | Existing Target Bar / Timers |
| Attack interval estimates | Cast Bar |
| Skillchain estimates | Skillchain Observer |

### Required adaptation

Make the timer sections:

- Reachable by controller.
- Scrollable where necessary.
- Configurable without chat commands.
- Accessible through the main launcher.

Do not render complete copies of the same active timers in several places.

---

## 11.3 XIV Aggro List

**Decision: KEEP AND ADAPT**

### Source observations

The current implementation already exposes:

```text
rows
busy
```

It includes a native details window with:

```text
Target selected
Refresh
Close
```

It also clearly distinguishes observed action recipients from authoritative threat information.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-aggro/init.lua

### Important correction

The previous plan proposed building controller navigation for the enemy list from scratch.

That is unnecessary.

The current details window already provides an appropriate starting point.

### Required work

Expose it directly from:

```text
HUD Focus → Enemy List
```

Preserve:

- Row validity checks.
- Actual HP information.
- Observed hostile actions.
- Recipient indicators.
- Selection without automatic attack.

### Recommended compact profile

Start with:

```text
4 visible enemy rows
```

Keep additional rows available through details.

Preserve the user's existing row count if it is already comfortable.

---

## 11.4 XIV Skillchain / Burst Observer

**Decision: KEEP**

### Source observations

The existing implementation provides:

```text
facts
rules
busy
```

It computes observed skillchain results, estimated resonance windows, estimated burst timing and candidate closing actions.

The implementation explicitly distinguishes observed and estimated information.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-skillchain/init.lua

### Decision

Retain its tracking and rendering.

Do not port another XIHQ skillchain engine.

### Future optional integration

Use its existing facts to provide:

- Additional crossbar highlighting.
- Controller-accessible candidate details.
- Optional burst opportunity indication.

Do not automatically execute suggested gameplay actions.

### Performance

Fetch expanded facts only when needed.

Do not continuously copy full candidate lists into the core.

---

## 11.5 XIV Notify

**Decision: KEEP**

### Source observations

The implementation is not merely a generic popup renderer.

It includes:

- Inventory change tracking.
- Item removal tracking.
- Initial inventory seeding.
- Party membership changes.
- Deferred inventory reconciliation.
- Notification presentation.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-notify/init.lua

### Decision

Keep the independent observer.

Do not introduce a competing inventory-change notification engine.

### Important distinction

The XIHQ Core may still require a minimal feedback channel for:

- Invalid binding.
- Missing action.
- Recovery mode.
- Controller connection.
- Unsupported action.
- Configuration errors.

Do not assume XIV Notify exposes a generic external notification interface until verified.

Where appropriate, add such a service rather than creating competing large notification stacks.

---

## 11.6 XIV Observed DPS / HPS Parser

**Decision: OPTIONAL**

### Source observations

The parser processes combat action context and maintains derived display data, including:

- Damage.
- Healing.
- Pet combinations.
- Skillchain separation.
- Burst separation.
- Actor filtering.
- Rate calculations.

It caches display rows but invalidates relevant state on combat activity.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-parser/init.lua

### Decision

Retain independently.

Default recommended Android profile:

```text
Parser HUD:
    Hidden or disabled

Parser history:
    Optional
```

Test separately:

1. Parser unloaded.
2. Parser loaded but not visibly presented.
3. Parser actively displayed.
4. Party combat.
5. Dense combat activity.

Keep it available through:

```text
Start → Combat Information → Damage / Healing
```

No XIHQ parser port is required.

---

## 11.7 XIV Pending Actions

**Decision: OPTIONAL — independent**

This decision changes from the previous recommendation.

### Source observations

The mod is not simply an immediate button feedback indicator.

It observes action requests and potential refusal information.

The implementation includes:

- Waiting state.
- Refused state.
- Timeout handling.
- Battle message matching.
- Incoming packet observation.

The manifest declares:

```text
packets.read
```

Sources:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pending-actions-xiv/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pending-actions-xiv/mod.toml

### Architectural consequence

Do not merge this component into XIHQ Core.

Doing so would introduce additional permissions and protocol-specific dependencies into an otherwise independent controller mod.

### Recommendation

Keep it optional.

Enable only if:

- The existing behavior is useful to the user.
- Server policy permits it.
- Its observed refusal behavior is correct on CatsEyeXI.
- It does not obscure casting or action labels.

The core must remain functional without it.

### Ownership distinction

```text
XIHQ:
    "I received your controller input."

Pending Actions:
    "The requested gameplay action is still waiting
     or appears to have been refused."
```

These are different responsibilities.

---

## 11.8 Battle Suggestions

**Decision: OPTIONAL — disabled by default**

### Source observations

The implementation periodically evaluates suggested actions while the Modern battle menu is displaying its commands.

It places suggestions into the native battle menu and emits suggestion information.

It also attempts to access a skillchain provider using the identifier:

```text
skillchain
```

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/suggestions/init.lua

The existing XIV observer directory is:

```text
xiv-skillchain
```

and exposes a compatible-looking rules service.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-skillchain/init.lua

### Required verification

Check the actual runtime mod IDs.

Do not assume the existing suggestions implementation automatically consumes XIV Skillchain's rules.

### Decision

Do not incorporate suggestions into XIHQ Core.

Its operation depends on native battle-menu presentation, whereas the primary controller gameplay should depend on the crossbar.

Keep it available as an optional native combat profile.

---

## 11.9 XIV RDM Buffs

**Decision: REWORK AS A SEPARATE SPECIALIST COMPONENT**

### Source observations

The existing implementation includes useful logic for:

- Identifying desired effects.
- Selecting eligible spells and abilities.
- Detecting missing or expiring effects.
- Checking resource costs.
- Checking recasts.

However, it also includes:

- Canvas-based hover highlighting.
- Pointer-coordinate row selection.
- A multi-action casting loop.
- Waiting for cast start and completion.
- The conflicting `//buffs` command.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-rdm-buffs/init.lua

### Decision

Do not preserve the current interaction design unchanged.

Do not move the entire specialized job implementation into the core.

### Preserve

- Desired buff list.
- Job filtering.
- Missing-effect detection.
- Current duration information.
- Recast calculations.
- Available spell selection.
- Existing artwork.

### Replace

- Mouse-only row interaction.
- Hover-dependent selection.
- Ambiguous command registration.
- Default multi-action execution.

### Recommended new implementation

```text
RDM MAINTENANCE

> Refresh II         Ready
  Haste II           Ready
  Phalanx            00:42
  Stoneskin          Ready
  Enspell            Ready

A  Use selected
X  Configure
Y  Details
B  Close
```

A native selectable list is the simplest initial solution.

If larger artwork remains important, retain the existing canvas artwork but add explicit controller-selected row state and focus highlighting.

Each gameplay action requires deliberate player selection in the initial profile.

---

## 11.10 XIV Hotbars

**Decision: DISABLE IN THE DEFAULT PROFILE**

### Source observations

This mod is a separate hotbar and macro-management implementation.

It includes:

- Manager.
- Slot menu.
- Action library.
- Drag-and-drop palette.
- Native palette visibility management.
- Binding refresh.
- Recast calculations.
- Periodic recast scheduling.

Source:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/hotbars-xiv/init.lua

### Decision

Do not keep this additional action interface running by default.

The integrated crossbar will provide the principal gameplay action system.

### Before disabling

Export or preserve:

- Useful macro bindings.
- Job-specific entries.
- Icon overrides.
- Any unique utility actions.
- Useful library metadata.

### Important risk

The existing hotbar mod may own native macro palette visibility.

Verify restoration before enabling the new integrated crossbar.

---

# 12. Existing dependency architecture

## 12.1 Source-confirmed relationships

The current collection is already partially interconnected.

```text
xiv-config
    |
    +-- xiv_config owner services
    |
    +-- Existing visual layout profiles

target-bar-xiv
    |
    +-- layout
    +-- cast
    +-- casts_for
    +-- effects
    |
    +---- focus-target-xiv
    +---- xiv-enemy-info
    +---- xiv-party-list (cast integration)

xiv-cast-bar
    |
    +-- layout
    |
    +---- player-bars-xiv

xiv-skillchain
    |
    +-- rules
    +-- facts

xiv-aggro
    |
    +-- rows

xiv-status-art
    |
    +-- Native Modern status sprites
    |
    +---- Multiple native windows
```

## 12.2 Do not create a competing generic bridge

The previous plan proposed a new universal `XIV Bridge v1`.

That is unnecessary for most of the existing collection.

Instead:

1. Reuse existing `xiv_config` operations.
2. Reuse existing `busy` services.
3. Reuse existing `layout` services.
4. Reuse existing combat-information services.
5. Add only missing controller-access functions.

## 12.3 Proposed additional interface

Where missing, introduce a small optional controller contract:

```text
focus_info
focus_move
open_details
open_context
close_details
```

Example proposed provider response:

```lua
{
    version = 1,
    available = true,
    component = "player-bars",

    bounds = {
        x = 320,
        y = 510,
        w = 472,
        h = 28
    },

    details = true,
    context_actions = false
}
```

Do not request this information from every component every frame.

Use it when:

- Entering HUD Focus.
- Changing focus.
- Changing resolution.
- Changing layout.
- The focused component changes state.

## 12.4 Execution ownership

The central router owns physical controller interpretation during ordinary gameplay.

Independent native mod windows can retain their own explicit selection handlers when they have focus.

This distinction is important:

```text
One gameplay controller router
```

does not mean:

```text
Every supported gameplay action must be executed
inside one enormous Lua source file.
```

For example, Spell Groups can remain responsible for executing a deliberately confirmed spell inside its own focused window.

The core must ensure the same press cannot also activate the crossbar.

## 12.5 Inter-mod communication performance policy

Vana's supported inter-mod communication facilities should be used conservatively.

Do not:

- Request every mod's entire state each frame.
- Transfer large icon mapping tables repeatedly.
- Transfer complete entity lists continuously.
- Develop a per-frame cross-mod rendering pipeline.
- Repeatedly discover providers during ordinary gameplay.
- Block gameplay on unavailable optional providers.

Prefer:

- Cached capabilities.
- Small structured responses.
- Explicit requests on focus.
- Occasional events.
- Revision counters.
- Bounded collections.

## 12.6 Missing-provider behavior

```text
Provider unavailable
    |
    +-- Disable associated optional feature
    +-- Restore applicable native component
    +-- Remove inaccessible menu entries
    +-- Show concise explanation
    +-- Continue normal gameplay
```

A missing optional parser must never prevent crossbar operation.

A missing visual provider must never leave corresponding essential information permanently invisible.

---

# 13. Android controller interaction specification

## 13.1 Main launcher

Use a compact launcher.

```text
MAIN MENU

> Character
  Inventory
  Actions
  Party
  Map
  Combat Information
  HUD & Settings
  System
```

Avoid displaying every installed mod as a top-level item.

Expose gameplay functions rather than technical package names.

## 13.2 HUD focus

```text
Back / Select
    |
    +-- Player Vitals
    +-- Party / Alliance
    +-- Target
    +-- Focus / Last Target
    +-- Buffs
    +-- Enemy Information
    +-- Aggro List
    +-- Timers
    +-- Minimap
    +-- Experience
    +-- Notifications
    +-- Chat
```

### Navigation

| Input | Behavior |
|---|---|
| LB/RB | Previous/next component |
| D-pad | Navigate inside component |
| Confirm | Open details or select |
| X | Context actions |
| Y | Additional information |
| Cancel | Previous level |
| Back | Leave HUD focus |

## 13.3 Existing-window reuse

Use existing windows wherever possible.

| Component | Existing foundation | Required addition |
|---|---|---|
| Player Bars | Vitals window | Controller opening |
| Party List | Member/status details | Controller entry and row selection |
| Target Bar | Effects/details list | Controller opening |
| Focus | Clickable rows | Controller targeting |
| Aggro | Selectable details window | Controller opening |
| XP | Progress details | Controller opening |
| Spell Groups | Controller-friendly list | Launcher access |
| Config | Controller configuration | Additional catalogue entries |
| Buff Bar | Tooltip and click behavior | Controller selection |
| Enemy Info | Start toggle/pointer details | Centralized navigation |
| RDM Buffs | Canvas rows | Explicit row navigation |

This eliminates substantial unnecessary UI development.

## 13.4 Gamepad-only acceptance

Every enabled player-facing feature must be:

- Reachable.
- Navigable.
- Readable.
- Configurable.
- Usable.
- Cancellable.
- Closable.

A feature accessible only through chat commands does not pass.

A feature accessible only through pointer hover does not pass.

A feature accessible only through dragging does not pass.

A feature accessible only through a mouse click does not pass.

## 13.5 Desktop interaction conversion

| Desktop interaction | Required Android equivalent |
|---|---|
| Mouse hover | Controller focus |
| Left click | Confirm |
| Right click | Context action |
| Double click | Explicit activation |
| Mouse wheel | D-pad, shoulder buttons or stick |
| Drag | Move mode |
| Resize handle | Controller size adjustment |
| Tooltip | Focused details |
| Keyboard shortcut | Configurable controller shortcut |
| Text search | Category navigation or controller text entry |
| Typed slash command | Menu entry or assigned action |
| Ctrl/Shift modifier | Controller modifier or explicit mode |
| Escape | Cancel |
| Tab | Section switching |

A free-moving cursor is not an adequate substitute for well-designed focus navigation.

## 13.6 Main menu structure

### Character

```text
Character
├── Status
├── Equipment
├── Skills
├── Job information
├── Buffs
├── Experience
└── Additional available information
```

### Inventory

```text
Inventory
├── Items
├── Equipment
├── Storage
├── Key items
└── Other supported inventory views
```

### Actions

```text
Actions
├── Magic
├── Job abilities
├── Weapon skills
├── Pet commands
├── Spell Groups
├── Custom action groups
├── Crossbar editor
└── Native macros
```

### Party

```text
Party
├── Party members
├── Alliance
├── Member targeting
├── Available party actions
└── Party configuration
```

### Map

```text
Map
├── Full map
├── Minimap zoom
├── Minimap settings
├── Available markers
└── Map presentation
```

### Combat Information

```text
Combat Information
├── Target details
├── Enemy weaknesses
├── Enemy resistances
├── Aggro list
├── Timers
├── Skillchains
├── Damage / healing
└── Notifications
```

### HUD & Settings

```text
HUD & Settings
├── Controller
├── Crossbar
├── HUD layout
├── Player bars
├── Party list
├── Target bar
├── Buffs
├── Minimap
├── Timers
├── Notifications
├── Interface appearance
├── Performance
├── Diagnostics
└── Restore defaults
```

### System

```text
System
├── Native main menu access
├── Native configuration
├── Mod management
├── Recovery mode
├── Log out
└── Shut down
```

Hide or disable entries that lack a corresponding available provider.

Preserve access to the native main menu even if the custom launcher normally intercepts Start.

---

# 14. Android-specific layout

## 14.1 Preserve the current layout first

Do not force a new XIHQ layout onto the existing preferred setup.

Before making changes, capture the actual user's layout and settings.

The default profile should reproduce that layout as closely as possible.

## 14.2 Proposed functional regions

```text
┌─────────────────────────────────────────────────────────────────┐
│ Buffs                Target + Enemy Info            Minimap     │
│                      Enemy Casting                             │
│                                                                │
│ Party List                                     Focus Target    │
│                                                Aggro List      │
│                                                                │
│                    Unobstructed World                          │
│                                                                │
│                   Player HP / MP / TP                          │
│                     Player Casting                             │
│ Chat                                           Key Timers      │
│                                                                │
│             [Left Crossbar] [Right Crossbar]                   │
│                   Existing Action Names                        │
│                       XP / Progress                            │
└─────────────────────────────────────────────────────────────────┘
```

This is an occupancy diagram, not an instruction to discard existing positions.

## 14.3 Main collision groups

### Lower center

```text
Player Bars
Cast Bar
Pending Actions
Crossbar
Crossbar Labels
Chat
Experience
```

### Upper center

```text
Target Bar
Enemy Cast
Enemy Info
Target Statuses
Focus Target
```

### Right side

```text
Minimap
Aggro
Alliance
Timers
Skillchain Observer
Parser
```

### Left side

```text
Player Buffs
Party
Pets
Chat
```

## 14.4 Collision-resolution priority

When space becomes constrained:

1. Native mandatory prompts.
2. Player and target vitals.
3. Crossbar and action names.
4. Casting information.
5. Party health.
6. Important status effects.
7. Minimap.
8. Enemy activity.
9. Important timers.
10. Skillchain information.
11. Experience.
12. Parser.
13. Decorative information.

Lower-priority information should become accessible on demand rather than simply being removed.

## 14.5 Avoid constant automatic repositioning

The player should develop muscle memory for:

- Vitals.
- Crossbar.
- Target.
- Party.
- Minimap.

Do not move these components constantly during gameplay.

Use stable profiles:

```text
Standard
Alliance
Compact
Configuration
```

Reserve space for temporary information.

Prefer temporary visibility reduction over moving unrelated components every few seconds.

## 14.6 Initial readability targets

Initial design targets expressed as equivalent physical screen pixels at a 1080-pixel render height:

| Text category | Initial target |
|---|---:|
| Primary vitals | 24–30 px |
| Target name | 24–30 px |
| Menu entries | 24–30 px |
| Crossbar names | 18–23 px |
| Cooldown numbers | 20–26 px |
| Secondary timers | 18–22 px |
| Critical warnings | 26–34 px |

These are proposed readability starting points, not mandatory replacements for the current typography.

Convert appropriately between Vana text units, UI scale and actual render dimensions.

Preserve the user's currently preferred text placement unless device comparison identifies a problem.

## 14.7 Visual baseline capture

Before changing the existing layout, capture:

1. Idle, no target.
2. Idle, enemy targeted.
3. Idle, party visible.
4. Ordinary combat.
5. Party combat.
6. LT or equivalent bar held.
7. RT or equivalent bar held.
8. Combined bar.
9. Several cooldowns active.
10. Several player buffs.
11. Enemy debuffs and casting.
12. Inventory open.
13. Spell Groups open.
14. Chat expanded.
15. Minimap visible.
16. Low-health state.
17. Bright outdoor environment.
18. Dark indoor environment.

Record:

```text
Render resolution
UI scale
Modern theme
HUD positions
HUD sizes
Font settings
Pad settings
Enabled mods
Controller profile
```

## 14.8 Protected visual references

The following are protected by default:

- XIV Player Bars.
- Pad Mode action-name positioning.
- Pad Mode action artwork.
- Pad Mode icon spacing.
- Existing target presentation.
- Existing party presentation.
- Existing status artwork.
- Existing global UI skin.

Changing these requires a documented reason.

## 14.9 Visual comparison scoring

When comparing an existing implementation with an XIHQ-inspired replacement, score both.

| Criterion | Weight |
|---|---:|
| Gamepad usability | 30% |
| Readability on actual phone | 25% |
| Information clarity | 15% |
| Screen-space efficiency | 10% |
| Existing visual preference | 10% |
| Performance | 10% |

Unacceptable input reliability is an automatic rejection regardless of score.

## 14.10 Replacement rule

```text
Existing implementation adequate?
    |
    +-- YES
    |    |
    |    +-- Keep it
    |
    +-- NO
         |
         +-- Can a small adaptation solve the issue?
         |      |
         |      +-- YES: adapt
         |
         +-- NO
              |
              +-- Consider replacing the component
```

---

# 15. Minimap

## 15.1 Repository finding

The current 24-package collection does not include a dedicated standalone minimap replacement.

The original minimap requirement therefore remains unresolved.

## 15.2 Recommended decision

Start with Vana's bundled minimap.

Retain it if:

- It is readable.
- Current position is satisfactory.
- Required information is available.
- Controller zoom can be provided.
- Configuration is controller-accessible.
- It fits the existing XIV layout.

## 15.3 Alternative implementation

If the bundled minimap fails the controller or layout gate, implement an integrated persistent map.

Retain version 1.0 requirements for:

- Correct projection.
- Player position.
- Player direction.
- Target marker.
- Party markers where available and permitted.
- Zoom.
- Zone and floor transitions.
- Missing maps.
- Bounded marker pools.
- Performance measurement.

## 15.4 Controller workflow

```text
LB + Down
    └── Full map

HUD Focus → Minimap
    ├── LT: zoom out
    ├── RT: zoom in
    ├── Confirm: full map
    ├── X: settings
    └── Cancel: return
```

Do not require mouse-wheel zoom.

Do not implement a second map renderer purely to change the border appearance.

## 15.5 Persistent map fallback

Example candidate:

```lua
ui.native.hide("minimap", true)

hud.map("xihq.map", {
    x = -230,
    y = 40,
    w = 200,
    h = 200,
    span = 128,
    me = true
})
```

Confirm exact behavior against the installed Vana release.

Do not hide the existing minimap until the alternative has initialized successfully.

## 15.6 Marker projection

For a square player-centered map:

```text
k = map.px_per_unit × width / span

screen_x = center_x + (entity_x - player_x) × k
screen_y = center_y - (entity_z - player_z) × k
```

Account for:

- Marker radius.
- Map boundaries.
- Current map region.
- Changes in map scale.
- Custom center if not following the player.
- Floors and vertically separated areas.

The span value is measured in map pixels, not yalms.

Use actual map information instead of hardcoded zone tables where possible.

## 15.7 Marker policy

Initial default:

- Player.
- Current target where appropriate.
- Party where appropriate.
- User-selected waypoint where supported.

Do not automatically add:

- Every nearby monster.
- Every nearby NPC.
- Hidden information.
- Server-restricted information.

Additional markers require explicit server-policy evaluation.

## 15.8 Acceptance

- [ ] Player position is correct.
- [ ] Player direction is correct.
- [ ] Target projection is accurate.
- [ ] Markers remain aligned while moving.
- [ ] Zoom is readable.
- [ ] Zoom is controllable through gamepad.
- [ ] No duplicate minimap remains.
- [ ] No missing-map retry loop occurs.
- [ ] No stale markers survive zone transitions.
- [ ] Minimap does not collide with alliance information.
- [ ] Incremental cost meets the performance profile.

---

# 16. Native interactive window policy

Retain the native-window capability and restriction analysis from version 1.0.

Protected Modern window identifiers remain architectural constraints:

```text
command
window
list
cats
loot
check
```

## 16.1 Preferred native destinations

| Workflow | Initial implementation |
|---|---|
| Inventory | Native |
| Equipment | Native |
| Status | Native |
| Storage | Native |
| Magic | Native or Spell Groups |
| Job abilities | Native or grouped actions |
| Weapon skills | Native or grouped actions |
| Treasure | Native |
| Examine | Native |
| Trade | Native |
| Shops | Native |
| NPC dialogue | Native |
| Event choices | Native |
| Death / raise | Native |
| Chat | Native |

## 16.2 Required controller handoff

```text
LB + X
    |
XIHQ consumes initiating shortcut
    |
Open native Items destination
    |
Verify native window state
    |
Suspend XIHQ gameplay input
    |
Native window owns navigation
    |
Native window closes
    |
Wait for controller neutrality
    |
Resume XIHQ gameplay
```

Never create an invisible native window with active controller ownership.

## 16.3 Native battle menu

Keep it visible initially.

Verify:

- Trigger activation.
- Native confirmation.
- Native cancellation.
- Disengagement.
- Target selection.
- D-pad ownership.
- Native macro suppression.
- Enemy Info interaction.
- Controller recovery.

Only consider visual hiding after the interaction behavior is proven safe.

## 16.4 Protected native window replacement

Incorrect:

```text
Press Start
    |
Native menu opens
    |
Hide native menu
    |
Draw custom menu
```

Correct:

```text
Press Start
    |
Check current interaction context
    |
Native interaction owns input?
    |
    +-- YES: preserve native behavior
    |
    +-- NO
         |
         +-- Consume Start
         +-- Open custom launcher
         +-- Navigate with controller
         +-- Close custom launcher
         +-- Open native destination if needed
```

## 16.5 Macro palette

Visual hiding does not disable macros.

Do not assume:

```text
Hidden native macro palette = disabled native macro execution
```

The integrated controller router must prevent conflicting native activation before hiding the palette.

## 16.6 Native chat

Retain native chat.

Preserve:

- Event text.
- Confirmation text.
- Required dialogue.
- Chat history.
- Native log workflows.
- Contextual interaction instructions.

Do not port XIHQ's complete chat renderer initially.

## 16.7 Global interface hiding

Do not use:

```lua
ui.native.interface(false)
```

as a native-renderer replacement mechanism.

It hides the complete interface, including custom HUD output.

## 16.8 Zero-opacity restriction

Do not use:

```lua
ui.native.place("window", {
    alpha = 0
})
```

as a substitute for closing an interactive native window.

Opacity does not establish that:

- Input has been released.
- Native focus is gone.
- The window is closed.
- Navigation is disabled.
- Rendering work has stopped.

---

# 17. Performance strategy — source-informed revision

## 17.1 Benchmark against the real existing setup

Three measurements are essential:

```text
A. Stock Modern

B. Current preferred XIV setup

C. Integrated XIHQ + retained XIV setup
```

The main practical result is:

```text
Integration delta = C - B
```

measured in frame intervals.

The full addon workload is:

```text
Total addon cost = C - A
```

## 17.2 Initial source-based performance priorities

| Subsystem | Potential concern | Priority |
|---|---|---|
| Party List | Entity snapshots, multiple rows, cast lookup | High |
| Pad Bars | Signature generation, reconstruction, recasts | High |
| Target Bar | Combat observers and cast/effect sampling | High |
| Parser | Combat action processing | High in large fights |
| Enemy Info | Target presentation and layout checks | Medium |
| Aggro | Combat observation and row refresh | Medium |
| Skillchain | Candidate calculations | Medium |
| Player Bars | Percentage texture changes | Medium |
| Focus | Unbuilt or hidden frame polling | Medium |
| Hotbars | Duplicate recast and palette processing | Avoidable |
| Buff Bar | Event-driven rebuild and periodic labels | Lower |
| UI Skin | Staged resource application | Startup |
| Status Art | Resource replacement | Startup/settings |
| Config | Modal configuration and owner calls | Mainly while open |

These are investigation priorities, not measured rankings.

## 17.3 Avoid duplicate polling

Existing source inspection demonstrates that multiple components already have specialized caches and staged presentation.

Do not centralize every game-state read by default.

The most useful initial consolidation is:

```text
Controller snapshots
Controller state
Trigger normalization
Targeting decisions
Crossbar action resolution
Visible action recasts
```

Only consolidate other shared game state where repeated profiling demonstrates meaningful benefit.

## 17.4 Revised benchmark profiles

| ID | Profile |
|---|---|
| B0 | Stock Modern |
| B1 | Actual preferred existing mod configuration |
| B2 | Existing setup plus passive diagnostics |
| B3 | Existing setup without additional Hotbars |
| B4 | Existing setup without standalone Pad Bars |
| B5 | Existing setup without Target Cycle |
| B6 | Retained XIV components with core controller |
| B7 | Integrated crossbar idle |
| B8 | Integrated crossbar held |
| B9 | Integrated crossbar with cooldowns |
| B10 | Target Bar + Enemy Info |
| B11 | Six-member party |
| B12 | Alliance and pets |
| B13 | Combat observers |
| B14 | Parser on/off |
| B15 | Skillchain activity |
| B16 | Existing minimap |
| B17 | Alternative minimap if necessary |
| B18 | Complete recommended configuration |
| B19 | Compact performance configuration |
| B20 | Sustained combat |
| B21 | Controller menus |
| B22 | Zoning |
| B23 | Startup and reload |
| B24 | Classic Lite fallback |

## 17.5 Performance goals

| Metric | Target |
|---|---:|
| Sustained gameplay | Approximately 60 FPS |
| Ideal integration delta | ≤ 0 ms |
| Preferred integration delta | ≤ 0.30 ms |
| Normal integration ceiling | ≤ 0.50 ms |
| Combat integration ceiling | ≤ 0.75 ms |
| Visible duplicate renderers | 0 |
| Duplicate gameplay actions | 0 |
| Unrecoverable input traps | 0 |

Actual stock frame-time headroom remains authoritative.

The original version 1.0 frame interval calculations remain applicable.

## 17.6 Performance degradation order

If necessary:

1. Disable unnecessary Hotbars.
2. Remove duplicate controller work.
3. Remove unnecessary recast updates.
4. Optimize crossbar reconstruction.
5. Disable optional parser workload.
6. Reduce unnecessarily frequent entity snapshots.
7. Reduce optional enemy-information presentation.
8. Reduce auxiliary timer density.
9. Reduce optional glow effects.
10. Reduce optional observer frequency.
11. Evaluate Modern Compact.
12. Evaluate Classic Lite.

Do not remove the player's preferred HP/MP presentation simply because it is custom.

Do not remove the minimap.

Do not remove the crossbar.

Do not remove essential cooldown feedback.

## 17.7 Corrected frame-time model

Target:

```text
60 FPS = 16.6667 ms per frame
```

Effective frame-time headroom:

```text
headroom = 16.6667 - (1000 / baseline_fps)
```

| Baseline FPS | Frame interval | Maximum effective addition for 60 FPS |
|---:|---:|---:|
| 60 | 16.667 ms | 0.000 ms |
| 61 | 16.393 ms | 0.273 ms |
| 62 | 16.129 ms | 0.538 ms |
| 63 | 15.873 ms | 0.794 ms |
| 64 | 15.625 ms | 1.042 ms |
| 65 | 15.385 ms | 1.282 ms |
| 66 | 15.152 ms | 1.515 ms |
| 67 | 14.925 ms | 1.741 ms |
| 68 | 14.706 ms | 1.961 ms |
| 69 | 14.493 ms | 2.174 ms |
| 70 | 14.286 ms | 2.381 ms |

Apply this calculation separately to:

- Stock Vana.
- Current preferred XIV setup.
- Complete integrated profile.
- Compact profile.
- Classic fallback.

These are effective frame-interval calculations, not direct GPU or CPU spare-time measurements.

## 17.8 Example practical calculation

Hypothetical example:

```text
Stock Modern:
    68 FPS = 14.706 ms

Current XIV setup:
    64 FPS = 15.625 ms

Integrated profile:
    63 FPS = 15.873 ms
```

Results:

```text
Existing setup cost:
    0.919 ms

Integration delta:
    0.248 ms

Complete mod cost:
    1.167 ms

Remaining effective 60 FPS headroom:
    0.794 ms
```

This would represent a successful practical integration even though the total existing mod collection already consumed much of the earlier allocation.

Actual device measurements remain authoritative.

## 17.9 Benchmark methodology

Record:

- Phone model.
- Android version.
- Installed client version.
- UI mode.
- Native theme.
- Native UI scale.
- Render resolution.
- Display refresh rate.
- Frame limiter.
- Graphics settings.
- Zone.
- Camera position.
- Character and job.
- Party composition.
- Other enabled mods.
- Touch-controls status.
- Charging state.
- Performance mode.
- Approximate thermal conditions.

Warm the device for approximately ten minutes.

Use paired testing:

```text
A = baseline profile
B = test profile

A → B → B → A
```

Repeat important comparisons at least three times.

Suggested timing:

```text
Settling period:          5–10 seconds
Measurement period:       45–60 seconds
Sustained validation:     30–60 minutes
```

Do not compare a cold baseline against a thermally throttled integrated profile.

## 17.10 Required metrics

Collect where available:

- Total sampled frames.
- Total elapsed time.
- Average FPS.
- Mean frame interval.
- Median frame interval.
- P95 frame interval.
- P99 frame interval.
- Frames over 16.67 ms.
- Frames over 25 ms.
- Frames over 33.33 ms.
- Per-mod execution time.
- Per-mod memory.
- Visible custom HUD count.
- Stored custom HUD count.
- HUD mutations per second.
- Controller transitions.
- Controller consumption.
- Duplicate action requests.
- Native input leaks.
- Lua errors.
- Recovery events.

Use:

```text
average_fps = frames / elapsed_seconds
```

Do not calculate average FPS by naïvely averaging instantaneous reciprocal frame times.

Distinguish:

- Lua execution cost.
- Mod-phase time.
- Application frame interval.
- Displayed frame pacing.

Where possible, validate final presentation through an independent Android measurement method.

---

# 18. Permission architecture

## 18.1 XIHQ Core

Initial requested permissions:

```text
input.capture
actions
ui.native
```

Do not add by default:

```text
automation
packets.read
packets.write
net
files.outside
exec
process
mods
```

Confirm any additional requirement against the pinned Vana release.

## 18.2 Existing companion permissions

Separate companion permissions from core permissions.

| Component | Relevant consideration |
|---|---|
| Existing Pad Bars | Currently requests automation |
| Target Cycle | Existing player-input actions |
| Pending Actions | Packet observation |
| Buff Bar | Supported effect cancellation |
| Enemy Info | Existing controller capture |
| HUD Toggles | Native configuration and controller shortcut |
| UI Skin | Native theme modification |
| Status Art | Native resource replacement |
| RDM Buffs | Existing multi-action workflow |
| Spell Groups | Player-requested actions |

Each companion must be reviewed according to its actual enabled behavior.

Do not interpret separate packaging as permission to bypass server rules.

## 18.3 Server compatibility

Retain all CatsEyeXI compatibility gates from version 1.0.

In particular:

- Client permission.
- Intended addon behavior.
- Expanded inventory correctness.
- Custom item interpretation.
- Custom NPC interaction.
- Server-specific menu handling.
- Player-requested gameplay actions.
- Marker permissions.
- Action sequencing restrictions.

Do not assume that an existing implementation is automatically permitted merely because it already works technically.

CatsEyeXI addon policy reference:

https://catseyexi.com/addon-policy

## 18.4 Inventory safety procedure

Use low-value, replaceable items.

Test:

1. A standard item.
2. A CatsEye-specific item.
3. An item near a normal bag boundary.
4. An item beyond normal boundaries if expanded slots are available.
5. Bag-to-bag movement.
6. Equip and unequip.
7. Correct count and description.
8. Correct persistence after relog.
9. Comparison with the known-good client.

Stop testing if the client:

- Displays contradictory item identities.
- Moves an unexpected item.
- Misinterprets bag indices.
- Loses track of equipment.
- Shows incorrect server-confirmed state.

Do not compensate for suspected protocol or inventory corruption through a visual overlay.

## 18.5 Gameplay execution policy

The initial implementation should:

- Respond to deliberate player input.
- Dispatch only the requested supported action.
- Respect native gameplay restrictions.
- Not automatically attack.
- Not automatically move the character.
- Not automatically claim monsters.
- Not automatically play unattended.
- Not bypass native interaction requirements.
- Not circumvent server restrictions.

Complex legacy macro behavior requires separate compatibility and policy review.

---

# 19. Revised development structure

```text
xihq-vana/
├── mod.toml
├── init.lua
│
├── core/
│   ├── lifecycle.lua
│   ├── state.lua
│   ├── capabilities.lua
│   ├── settings.lua
│   ├── diagnostics.lua
│   └── recovery.lua
│
├── controller/
│   ├── router.lua
│   ├── context.lua
│   ├── snapshot.lua
│   ├── triggers.lua
│   ├── shortcuts.lua
│   ├── bindings.lua
│   ├── navigation.lua
│   └── handoff.lua
│
├── crossbar/
│   ├── model.lua
│   ├── sources.lua
│   ├── sets.lua
│   ├── chords.lua
│   ├── pets.lua
│   ├── actions.lua
│   ├── recasts.lua
│   ├── availability.lua
│   │
│   ├── presentation/
│   │   ├── pad_view.lua
│   │   ├── pad_geometry.lua
│   │   ├── pad_labels.lua
│   │   ├── pad_art.lua
│   │   └── cooldowns.lua
│   │
│   └── editor/
│       ├── editor.lua
│       ├── builder.lua
│       ├── icon_picker.lua
│       ├── profile_ui.lua
│       └── controller_text.lua
│
├── targeting/
│   ├── candidates.lua
│   ├── filtering.lua
│   ├── projection.lua
│   ├── ordering.lua
│   ├── selection.lua
│   └── soft_target.lua
│
├── integration/
│   ├── catalog.lua
│   ├── providers.lua
│   ├── xiv_config.lua
│   ├── compatibility.lua
│   ├── focus.lua
│   ├── commands.lua
│   └── ownership.lua
│
├── navigation/
│   ├── launcher.lua
│   ├── actions.lua
│   ├── combat_info.lua
│   ├── hud_focus.lua
│   ├── context_menu.lua
│   └── controller_settings.lua
│
├── native/
│   ├── mode.lua
│   ├── windows.lua
│   ├── menus.lua
│   └── restore.lua
│
├── map/
│   ├── provider.lua
│   ├── controls.lua
│   └── fallback/
│
├── migration/
│   ├── pad_bars.lua
│   ├── xihq.lua
│   ├── hotbars.lua
│   ├── commands.lua
│   └── report.lua
│
├── benchmark/
│   ├── inventory.lua
│   ├── conflicts.lua
│   ├── scenarios.lua
│   ├── metrics.lua
│   └── report.lua
│
├── assets/
│   ├── actions/
│   ├── controller/
│   ├── crossbar/
│   └── navigation/
│
└── tests/
    ├── mocks/
    ├── controller/
    ├── crossbar/
    ├── targeting/
    ├── integration/
    ├── migration/
    └── packaging/
```

## 19.1 Independent companion modifications

Maintain separate source folders for adapted existing mods.

```text
companions/
├── xiv-config/
├── xiv-enemy-info/
├── xiv-hud-toggles/
├── xiv-buff-bar/
├── xiv-party-list/
├── focus-target-xiv/
├── xiv-spell-groups/
├── xiv-rdm-buffs/
└── other-required-adapters/
```

Do not unnecessarily fork every existing component.

Add minimal, backward-compatible adapters wherever possible.

## 19.2 Deliberately excluded core renderers

Do not create new core renderers for:

```text
player_bars.lua
party_renderer.lua
alliance_renderer.lua
target_renderer.lua
buff_renderer.lua
cast_renderer.lua
experience_renderer.lua
global_theme.lua
parser.lua
generic_timers.lua
skillchain_observer.lua
general_notifications.lua
```

Integration adapters are not replacements for existing renderers.

## 19.3 Abstraction boundaries

Game-specific access should be isolated behind:

```text
Platform
GameState
Controller
NativeUI
HudRenderer
ActionDispatcher
MapProvider
Settings
Diagnostics
CompanionProviders
```

Crossbar logic must not directly depend on native rendering.

Controller behavior must not directly depend on individual screen coordinates.

Migration must not execute arbitrary legacy scripts.

Mode-specific differences must remain isolated.

---

# 20. Bundled-source packaging requirements

## 20.1 Source-confirmed M18 architecture

Several existing mods use an M18 startup implementation.

This implementation:

1. Registers startup status.
2. Reads bundled `_m18_*` source tables.
3. Installs module source strings.
4. Routes internal module loading through the bundle.
5. Staggers startup work.
6. Reports initialization failures.

This is directly visible in Player Bars, Config, Timers, Party List and other entry points.

Example sources:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/player-bars-xiv/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/timers/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/init.lua

## 20.2 Mandatory rule

The repository being unpacked does not mean every loose Lua file is automatically executed.

For M18-based mods:

```text
Editable source
    |
Regenerate bundled source
    |
Verify embedded module
    |
Package
    |
Execute runtime-path tests
```

Do not edit a loose file and assume the packaged implementation changed.

## 20.3 Build verification

For each modified companion:

- Determine actual entry point.
- Determine bundled modules.
- Determine authoritative editable source.
- Regenerate affected bundles.
- Compare source content.
- Validate Lua syntax.
- Validate runtime module loading.
- Test startup delay handling.
- Test missing dependency.
- Test repeated reload.
- Verify version.
- Verify manifest.
- Verify asset paths.

## 20.4 Startup synchronization

XIHQ Core must not immediately classify staggered components as broken.

Use available `startup_status` services where present.

Distinguish:

```text
NOT_INSTALLED
INSTALLED
LOADING
READY
FAILED
SUSPENDED
INCOMPATIBLE
UNSUPPORTED
```

A component that has not completed startup must not be treated as permanently missing.

## 20.5 Packaging requirements

Every development archive must verify:

- Lua 5.4 syntax.
- All required imports.
- Actual runtime source.
- No unsupported LuaJIT dependencies.
- Correct manifest.
- Correct entry point.
- Correct mod identity.
- Correct permissions.
- No unnecessary permissions.
- All required assets included.
- Case-sensitive paths.
- No Windows-only paths.
- Android installer-compatible ZIP layout.
- No accidental nested root directory.
- Settings migration.
- Version and source revision embedded.
- Attribution included.
- Development-only files excluded as appropriate.

## 20.6 Release naming

Recommended naming:

```text
xihq-vana-0.1.0-probe1.zip
xihq-vana-0.2.0-alpha1.zip
xihq-vana-0.3.0-alpha2.zip
xihq-vana-0.4.0-beta1.zip
xihq-vana-0.5.0-beta2.zip
xihq-vana-1.0.0-rc1.zip
```

Preserve a consistent mod identity across development builds.

Do not create a new APK.

---

# 21. Phase 0 — revised first development task

## 21.1 Authorization

Only Phase 0 is initially authorized.

The earlier requirement to extract the repository's 24 ZIP packages is removed.

The repository now contains the unpacked source folders.

## 21.2 Phase 0A — complete static dependency audit

Using commit `e698ed5` or a newer explicitly pinned revision:

1. Enumerate every manifest.
2. Enumerate every executable Lua module.
3. Identify generated bundles.
4. Identify all gamepad filters.
5. Identify all keyboard bindings.
6. Identify pointer-only controls.
7. Identify native visibility ownership.
8. Identify native skin ownership.
9. Identify duplicate commands.
10. Identify inter-mod service providers.
11. Identify missing service consumers.
12. Identify execution permissions.
13. Identify per-frame callbacks.
14. Identify recurring timers.
15. Identify persistent saved-data formats.
16. Identify the actual client-loaded mod IDs.

### Known issues identified during architectural review

```text
Enemy Info:
    Start conflict

HUD Toggles:
    Back conflict

Pad Bars:
    Modifier ownership
    Deferred execution
    Automation dependency

Target Cycle:
    Attack-switching behavior

RDM Buffs:
    Pointer-only individual selection
    Multi-action casting
    //buffs conflict

Spell Groups:
    //buffs conflict

Config:
    pad-bars-expanded identity discrepancy

Suggestions:
    skillchain provider identity discrepancy
```

### Static audit deliverables

```text
MOD-INVENTORY.md
MOD-OWNERSHIP.md
MOD-DEPENDENCIES.md
CONTROLLER-CONFLICTS.md
HUD-CONFLICTS.md
COMMAND-CONFLICTS.md
ASSET-AUDIT.md
PERFORMANCE-AUDIT.md
PACKAGING-AUDIT.md
MIGRATION-SCHEMAS.md
```

Generate machine-readable versions where practical.

## 21.3 Phase 0B — passive integration probe

First development package:

```text
xihq-vana-0.1.0-probe1.zip
```

Startup:

```text
No active gameplay ownership
No automatic mod disabling
No skin replacement
No automatic gameplay actions
No persistent modification of existing settings
```

### Dashboard

```text
XIHQ VANA — SOURCE INTEGRATION PROBE

UI mode:              MODERN
Controller:           CONNECTED
Installed client:     --

XIV providers:
    Player Bars       --
    Party List        --
    Target Bar        --
    Enemy Info        --
    Cast Bar          --
    Config            --
    Skillchain        --
    Aggro             --
    Spell Groups      --

Controller conflicts:
    Start             --
    Back              --
    LT / RT           --
    LB / RB           --
    D-pad             --

Command conflicts:
    buffs             --

Core ownership:       PASSIVE
Recovery:             AVAILABLE
```

The probe must distinguish statically known risks from actual runtime observations.

## 21.4 Phase 0C — minimum crossbar proof

Reuse existing Pad Bars presentation.

Implement:

- Existing button ordering.
- Existing artwork.
- Existing action-name placement.
- Existing shadow behavior.
- Existing ordinary bar arrangement.
- XIHQ LT/RT.
- Ordered dual triggers.
- Double-tap proof.
- Set selection.
- Minimal supported action dispatch.
- Controller recovery.

No full production macro migration yet.

## 21.5 Phase 0D — native integration proof

Demonstrate:

1. Start opens the custom launcher without Enemy Info interference.
2. Back enters HUD focus without toggling chat.
3. HUD focus reaches Player Bars.
4. HUD focus reaches Target Bar.
5. HUD focus reaches Enemy Info.
6. Existing Spell Groups opens.
7. Existing XIV Config opens.
8. Existing Aggro details opens.
9. Native inventory opens.
10. All windows close safely.
11. Normal gameplay resumes.

## 21.6 Phase 0E — performance comparison

Measure current and integrated profiles.

Do not build unnecessary synthetic replacements for visual systems that are already retained.

Use actual existing components as the main feasibility benchmark.

## 21.7 Phase 0 supporting files

Alongside the development package, deliver:

```text
README.md
INSTALL.md
TEST-PLAN.md
CURRENT-MOD-INVENTORY.md
MOD-OWNERSHIP.md
CONTROLLER-CONFLICTS.md
HUD-CONFLICTS.md
SOURCE-AUDIT.md
KNOWN-LIMITATIONS.md
OFFLINE-TEST-RESULTS.md
SOURCE-REVISION.txt
CHANGELOG.md
ROLLBACK.md
```

The device test plan must require minimal typing.

Do not require a long sequence of chat commands.

Do not require manually editing Lua source on Android.

## 21.8 Explicit Phase 0 exclusions

Do not build:

- A new global XIHQ theme.
- A new player bar.
- A new party renderer.
- A new target renderer.
- A new buff renderer.
- A new general timers renderer.
- A new damage parser.
- A new full chat renderer.
- A complete custom inventory.
- A complete custom equipment system.
- A second independent gamepad input system.
- A permanent alternative minimap without justification.
- Full legacy configuration conversion before schema inspection.
- Automatic gameplay behavior.
- Any APK modification.

---

# 22. Revised development phases

## Phase 0 — compatibility and integration

Deliver:

- Complete remaining source audit.
- Runtime provider verification.
- Controller conflict proof.
- Minimal preferred crossbar implementation.
- Existing mod window integration.
- Performance baseline.
- Minimap assessment.
- Server compatibility assessment.
- Rollback proof.

Exit condition:

The planned modular integration is demonstrated to be technically feasible.

Do not proceed automatically.

---

## Phase 1 — controller and targeting

Deliver:

- Central router.
- XIHQ trigger behavior.
- Native context detection.
- Enemy Info shortcut handoff.
- Chat shortcut handoff.
- Integrated Target Cycle.
- Correct target selection.
- Controller shortcuts.
- Recovery.

Exit condition:

Representative exploration and combat are possible without unintended native or duplicate actions.

---

## Phase 2 — complete preferred crossbar

Deliver:

- Existing Pad Bars visuals.
- Existing icon mapping.
- Existing label geometry.
- Eight job-specific sets.
- 48 logical positions.
- Expanded source mapping.
- Double taps.
- Pet bars.
- Controller editor.
- Existing binding migration.
- Full supported action categories.

Exit condition:

The integrated crossbar is functionally superior to or equal to the existing Pad Mode while preserving its preferred presentation.

---

## Phase 3 — launcher and HUD focus

Deliver:

- Main launcher.
- Existing detail-window access.
- Native menu shortcuts.
- HUD selection outlines.
- Controller tooltips.
- Controller action menus.
- Party selection.
- Focus selection.
- Buff management.
- Enemy information.
- Spell Groups access.

Exit condition:

The player can interact with every required visible gameplay component without a pointer.

---

## Phase 4 — companion adaptations

Deliver:

- Extended XIV Config catalogue.
- Compatible owner identities.
- Controller-accessible Buff Bar.
- Controller-accessible specialist RDM Buffs.
- Controller-accessible Timers.
- Missing visual-component adapters.
- Command conflict corrections.
- Layout integration.

Exit condition:

Existing visual mods behave as a coherent controller-operated system.

---

## Phase 5 — Android presentation and minimap

Deliver:

- Screen-safe layout.
- Alliance layout.
- Compact configuration profile.
- Minimap controller operation.
- Alternative minimap if necessary.
- Text-entry solutions for required workflows.
- Performance improvements.

Exit condition:

The interface remains readable and usable during actual handheld gameplay.

---

## Phase 6 — additional XIHQ functionality

Review missing XIHQ features individually.

Implement only meaningful functionality missing from existing Vana and XIV implementations.

Potential areas:

- Additional contextual actions.
- Advanced targeting.
- Additional job workflows.
- Equipment shortcuts.
- Inventory improvements.
- More specialized controller shortcuts.
- Optional presentation refinements.

Do not implement a feature merely because it existed in XIHQ.

---

## Phase 7 — validation and release

Deliver:

- Full regression tests.
- Extended combat tests.
- Thermal performance validation.
- CatsEyeXI compatibility tests.
- Controller disconnect/reconnect.
- Mod recovery.
- Package upgrades.
- Settings migration.
- Production archive.
- Rollback documentation.

Exit condition:

The complete recommended profile satisfies controller, compatibility, visual acceptance and sustained performance requirements.

---

# 23. Additional offline regression tests

Retain applicable controller, rendering, native-window, mode, packaging and migration tests from version 1.0.

Add the following integration-specific tests.

## 23.1 Controller conflicts

- [ ] Start with no target.
- [ ] Start with enemy target.
- [ ] Start with Enemy Info bag visible.
- [ ] Start with Enemy Info panel open.
- [ ] Back with chat visible.
- [ ] Back with chat hidden.
- [ ] Start + Back simultaneous.
- [ ] Start + Back staggered.
- [ ] LB + inventory.
- [ ] LB + actions.
- [ ] RB direct selection.
- [ ] LT + RT simultaneous.
- [ ] Trigger held while native window opens.
- [ ] Trigger held while independent mod window opens.
- [ ] Controller reconnect while a modifier is held.
- [ ] No duplicate gameplay dispatch.

## 23.2 Source-specific crossbar tests

- [ ] Existing storage key migration.
- [ ] Existing physical ordering preserved.
- [ ] All six groups migrated.
- [ ] Existing custom labels preserved.
- [ ] Existing selected artwork preserved.
- [ ] Existing icon styles preserved.
- [ ] Generated-slot metadata preserved.
- [ ] Existing unknown metadata preserved.
- [ ] Unsupported macros reported.
- [ ] Duplicate activation masks handled safely.
- [ ] Chord art uses expected diamond positions.
- [ ] Glow width follows actual text.
- [ ] Missing bounds stop retrying.
- [ ] Cooldown action follows actual binding, not artwork.
- [ ] Unchanged presentation avoids unnecessary rebuild.
- [ ] Legacy profile rollback works.

## 23.3 Existing-mod tests

- [ ] Config discovers the new crossbar owner.
- [ ] Existing owners remain discoverable.
- [ ] Configuration draft cancellation works.
- [ ] Layout rollback works.
- [ ] Configuration session expiry works.
- [ ] Staggered startup does not cause false failure.
- [ ] Target Bar services remain available.
- [ ] Focus target anchoring works.
- [ ] Cast Bar avoidance works.
- [ ] Party/alliance fallback remains safe.
- [ ] Buff cancellation revalidates the effect.
- [ ] Aggro row targeting revalidates the entity.
- [ ] Spell Group sorting cannot cast.
- [ ] Spell Group pruning cannot cast.
- [ ] RDM command namespace is distinct.
- [ ] Chat line settings restore correctly.
- [ ] Missing optional mods do not block gameplay.

## 23.4 Gamepad accessibility

- [ ] No required hover.
- [ ] No required mouse click.
- [ ] No required drag.
- [ ] No required mouse wheel.
- [ ] No required keyboard command.
- [ ] No required touch interaction during gameplay.
- [ ] All required settings available.
- [ ] All detail windows closable.
- [ ] All confirmations accessible.
- [ ] All required action lists navigable.
- [ ] Every included interactive HUD element reachable.

## 23.5 Crossbar state-machine tests

- [ ] All 384 logical addresses exist.
- [ ] Independent slots resolve correctly.
- [ ] Referenced slots resolve correctly.
- [ ] Intentional shared references remain shared.
- [ ] Default source mapping correct.
- [ ] Custom source mapping correct.
- [ ] Double-tap face-only behavior.
- [ ] Double-tap full-button behavior.
- [ ] Hold mode.
- [ ] Toggle mode.
- [ ] Mixed mode.
- [ ] Pet set appears correctly.
- [ ] Pet set disappears correctly.
- [ ] Pet set selection does not change ordinary bindings.
- [ ] Legacy Pad Mode bindings preserved.
- [ ] Existing icon overrides preserved.
- [ ] Missing icons produce valid fallback.
- [ ] Opening a spell group does not execute its first action.
- [ ] Slow trigger transitions.
- [ ] Digital-only triggers.
- [ ] Same-sample trigger and button presses.
- [ ] Ambiguous simultaneous trigger activation.
- [ ] Controller disconnect while latched.
- [ ] Recovery while a chord is active.

## 23.6 Cross-mod reliability

- [ ] All 24 packages inventoried.
- [ ] Actual runtime entry points identified.
- [ ] Bundled chunks synchronized with source.
- [ ] No unknown essential controller owner.
- [ ] No duplicate active crossbar controller.
- [ ] No duplicate target cycling.
- [ ] No duplicate global skin ownership.
- [ ] No duplicate player bars.
- [ ] No duplicate target bars.
- [ ] No duplicate casting presentation.
- [ ] Missing optional provider handled.
- [ ] Suspended provider handled.
- [ ] Provider reload handled.
- [ ] Invalid provider version handled.
- [ ] Inter-mod errors do not terminate gameplay.
- [ ] Disabled provider does not leave native UI permanently hidden.
- [ ] Core unload does not permanently alter independent mod settings.

## 23.7 Visual regression

- [ ] Player Bars match preferred baseline.
- [ ] Pad icon artwork matches preferred baseline.
- [ ] Pad names remain correctly aligned.
- [ ] Current shadow options preserved.
- [ ] Long action labels remain usable.
- [ ] No clipped text.
- [ ] No unexpected icon stretching.
- [ ] Target information remains readable.
- [ ] Buff countdown remains readable.
- [ ] Party health remains readable.
- [ ] Enemy casting remains readable.
- [ ] Layout survives resolution change.
- [ ] Layout survives chat expansion.
- [ ] No focus indicator obscures important information.
- [ ] Native confirmations remain visible.

## 23.8 Native interaction

- [ ] No duplicate native/custom main menu.
- [ ] No zero-opacity focus suppression.
- [ ] Protected native windows are never blindly hidden.
- [ ] Hidden combat remains treated as potentially interactive.
- [ ] Native prompts override custom navigation.
- [ ] Native events override crossbar chords.
- [ ] Native chat return suppresses conflicting custom presentation.
- [ ] Action-menu context does not disable all combat shortcuts.
- [ ] Native operation failures are handled safely.
- [ ] Inventory navigation works.
- [ ] Equipment navigation works.
- [ ] NPC dialogue works.
- [ ] Shop navigation works.
- [ ] Treasure selection works.
- [ ] KO/raise works.
- [ ] Controller configuration remains accessible.

## 23.9 Packaging

- [ ] Lua 5.4 syntax validation.
- [ ] All required imports resolve.
- [ ] No unsupported LuaJIT dependencies.
- [ ] Manifest validated against target release.
- [ ] Correct entry point.
- [ ] Correct mod ID.
- [ ] Correct permissions.
- [ ] No unnecessary permissions.
- [ ] Bundled modules regenerated.
- [ ] Embedded modules match intended source.
- [ ] All required assets included.
- [ ] Case-sensitive paths verified.
- [ ] No Windows-only paths.
- [ ] ZIP layout verified against Android installer.
- [ ] No accidental nested root directory.
- [ ] Settings migration verified.
- [ ] Version and source revision embedded.
- [ ] Attribution included.
- [ ] Development-only files excluded where appropriate.

Offline tests cannot establish actual Android performance, physical controller delivery, server compatibility or final visual correctness.

Those remain device gates.

---

# 24. Recommended final enabled-mod profile

This is the proposed production configuration after the required adaptations have passed testing.

## 24.1 Main integrated package

```text
ENABLED

xihq-vana
```

Includes the necessary functionality formerly provided by:

```text
pad-bars
target-cycle-xiv
```

## 24.2 Existing independent components

```text
ENABLED

focus-target-xiv
player-bars-xiv
target-bar-xiv
timers
xiv-aggro
xiv-buff-bar
xiv-cast-bar
xiv-config
xiv-enemy-info
xiv-exp-bar
xiv-hud-toggles
xiv-notify
xiv-party-list
xiv-skillchain
xiv-spell-groups
xiv-status-art
xiv-ui-skin
```

## 24.3 Optional components

```text
OPTIONAL

pending-actions-xiv
suggestions
xiv-parser
xiv-rdm-buffs — adapted version only
```

Enable according to the player's actual usage, permission requirements and measured workload.

## 24.4 Disabled components

```text
DISABLED

pad-bars
target-cycle-xiv
hotbars-xiv
```

Reasons:

```text
pad-bars:
    Integrated into the new core.

target-cycle-xiv:
    Integrated into the new core.

hotbars-xiv:
    Additional independent gameplay action presentation
    unnecessary in the default controller profile.
```

## 24.5 Required companion settings

```text
xiv-enemy-info:
    Standalone Start capture disabled

xiv-hud-toggles:
    chat_key = false

xiv-config:
    Integrated crossbar owner registered

xiv-rdm-buffs:
    Distinct command name
    Controller row selection
    Deliberate action selection

suggestions:
    Verify skillchain provider identity before enabling
```

These are intended production conditions, not instructions to disable the existing setup immediately.

## 24.6 Summary counts

| Category | Count |
|---|---:|
| Existing independent components retained in main profile | 17 |
| Existing packages merged into core | 2 |
| Existing optional packages | 4 |
| Existing additional Hotbars disabled | 1 |
| Total existing packages accounted for | 24 |
| New integrated gameplay core | 1 |

Recommended main gameplay profile:

```text
17 retained independent mods
+ 1 integrated XIHQ Core
= 18 enabled packages
```

Optional components are additional.

This count excludes bundled Vana components and other unrelated installed mods.

## 24.7 Rollback

At all times preserve:

- Original Pad Mode package.
- Original controller settings.
- Original target-cycle settings.
- Original HUD positions.
- Existing visual package versions.
- Existing saved data.

Rollback must not require reinstalling Vana.

Proposed rollback procedure:

```text
Disable XIHQ Core
    |
Confirm native input restoration
    |
Restore original companion settings
    |
Restore Enemy Info shortcut if desired
    |
Restore HUD Toggles shortcut
    |
Re-enable original Pad Bars
    |
Re-enable original Target Cycle
    |
Verify original layout and gameplay
```

Do not overwrite original persistent data during initial migration.

---

# 25. Revised engineering effort

The existing configuration framework, detail windows and combat-information services eliminate a significant amount of originally planned work.

However, controller adaptation and compatibility testing remain substantial.

| Phase | Estimated focused development |
|---|---:|
| Phase 0 — remaining audit and probe | 3–6 days |
| Phase 1 — controller and targeting | 3–7 days |
| Phase 2 — integrated crossbar | 4–8 days |
| Phase 3 — launcher and HUD focus | 3–6 days |
| Phase 4 — companion adaptations | 3–7 days |
| Phase 5 — Android layout and minimap | 2–6 days |
| Phase 6 — additional parity | 2–6 days |
| Phase 7 — release validation | 4–8 days |
| **Total** | **24–54 focused days** |

First useful gameplay integration:

```text
Approximately 6–13 focused development days
```

These estimates assume timely device feedback and no major unsupported Vana behavior.

They are planning estimates, not completion guarantees.

## 25.1 Revised delivery strategy

Target approximately six meaningful device deliveries.

| Build | Deliverable |
|---|---|
| Probe 1 | Existing-mod audit, diagnostics, controller proof, baseline |
| Alpha 1 | Integrated controller, preferred crossbar presentation, targeting |
| Alpha 2 | Complete crossbar logic, migration and editor |
| Beta 1 | Launcher, HUD focus and independent-mod integration |
| Beta 2 | Android layout, required companion adaptations, minimap |
| RC | Performance, compatibility and reliability validation |

## 25.2 Companion delivery strategy

The preferred development package is:

```text
xihq-vana-<version>.zip
```

When companion mods require changes, deliver only the modified companions alongside the core.

Example:

```text
XIHQ-Vana-Beta1/
├── xihq-vana-0.4.0.zip
├── companions/
│   ├── xiv-config-adapted.zip
│   ├── xiv-party-list-adapted.zip
│   ├── xiv-enemy-info-adapted.zip
│   └── xiv-buff-bar-adapted.zip
├── INSTALL.md
├── ENABLED-MODS.md
├── DISABLED-MODS.md
├── TEST-PLAN.md
├── CHANGELOG.md
└── ROLLBACK.md
```

Do not redistribute unchanged mods unnecessarily.

Verify artwork and source redistribution permissions separately.

Do not assume that being present in a public GitHub repository automatically grants redistribution rights.

---

# 26. Final engineering recommendation

The actual Lua implementation supports a stronger modular architecture than the original plan assumed.

The existing collection already provides:

- A sophisticated player gauge implementation.
- A sophisticated party and alliance implementation.
- Shared target combat services.
- Existing controller-compatible configuration infrastructure.
- Existing profile management.
- Existing action lists.
- Existing combat detail windows.
- Existing status replacement.
- Existing native skinning.
- Existing controller-oriented macro construction.
- Existing preferred Pad Mode presentation.

The port should concentrate on the missing functionality rather than recreate those systems.

## 26.1 Final responsibility split

| Responsibility | Final owner |
|---|---|
| Physical controller routing | XIHQ Core |
| Crossbar behavior | XIHQ Core |
| Crossbar appearance | Integrated existing Pad Bars |
| Crossbar action editing | Integrated existing builder + new controller navigation |
| Target cycling | Integrated Target Cycle |
| Controller launcher | XIHQ Core |
| HUD focus | XIHQ Core |
| Controller binding settings | XIHQ Core |
| General HUD configuration | Existing XIV Config |
| Player gauges | Existing Player Bars |
| Party and alliance | Existing Party List |
| Target combat state | Existing Target Bar |
| Focus and last target | Existing Focus mod |
| Statuses | Existing Buff Bar |
| Native status artwork | Existing Status Art |
| Native theme | Existing UI Skin |
| General timing | Existing Timers |
| Enemy information | Existing Enemy Info |
| Aggro | Existing Aggro List |
| Skillchains | Existing Skillchain Observer |
| Grouped actions | Existing Spell Groups |
| Chat visibility and layout | Existing HUD Toggles |
| Minimap | Bundled first, integrated fallback |
| Complex native workflows | Vana |

## 26.2 Final project rules

1. **Port XIHQ's gameplay, not its entire renderer.**
2. **Preserve the user's existing preferred visual design.**
3. **Merge Pad Bars and Target Cycle into the gameplay core.**
4. **Retain XIV Config and extend its existing owner architecture.**
5. **Resolve Start, Back and modifier ownership before visual development.**
6. **Fix the Spell Groups/RDM Buffs command collision.**
7. **Reuse existing detail windows before creating replacements.**
8. **Provide controller equivalents for every required pointer interaction.**
9. **Keep optional privileged features independent from the core.**
10. **Benchmark against the user's current actual setup.**
11. **Preserve the unmodified Vana APK.**
12. **Verify offline before every device delivery.**

## 26.3 Next authorized development task

```text
Build xihq-vana-0.1.0-probe1.zip

Using:
    Existing Pad Bars presentation
    Existing XIV configuration architecture
    Existing target-information services
    Existing visual components
    New centralized XIHQ controller behavior
```

The goal is not to replace 24 existing mods with another 24 implementations.

The goal is to make the existing collection behave like **one coherent, gamepad-first Android interface**, with XIHQ supplying the gameplay functionality it currently lacks.

## 26.4 Final decision

Proceed with:

```text
MODERN VANA CLIENT
        +
EXISTING XIV VISUAL FOUNDATION
        +
INTEGRATED XIHQ CONTROLLER CORE
        +
EXISTING PAD MODE VISUAL PRESENTATION
        +
EXISTING XIV CONFIGURATION FRAMEWORK
        +
CONTROLLER-ACCESSIBLE GAMEPLAY UTILITIES
        +
NATIVE COMPLEX INTERACTIVE WINDOWS
        +
OPTIMIZED MINIMAP
```

Do not begin a large-scale visual rewrite.

Do not discard existing preferred artwork.

Do not confuse a unified interface with a requirement for one enormous mod.

Do not sacrifice controller reliability for cosmetic parity.

**The visual foundation is already largely built. The main remaining engineering problem is making the entire experience work together as a controller-first Android interface.**

---

# 27. Source reference register

## 27.1 Primary repositories

### Existing XIV ecosystem

Repository:

https://github.com/erburnhot4-commits/vana-xiv-mods

Pinned source:

https://github.com/erburnhot4-commits/vana-xiv-mods/tree/e698ed5

Pinned README:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/README.md

Recursive tree:

https://api.github.com/repos/erburnhot4-commits/vana-xiv-mods/git/trees/e698ed5?recursive=1

### XIHQ Android fork

https://github.com/erburnhot4-commits/xihq/tree/android-xi-on-anything

### Original XIHQ

https://github.com/NaturalGhast/xihq

### Vana Client

https://github.com/arusiasotto/vana-client

https://github.com/arusiasotto/vana-client/releases

https://github.com/arusiasotto/vana-client/tree/de46e1bda5281aa517f2bc3fcc7e24f96da3c668

---

## 27.2 All 24 existing mod entry points

### 1. Focus and Last Target

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/focus-target-xiv/init.lua

### 2. XIV Hotbars

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/hotbars-xiv/init.lua

### 3. Pad Bars

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/mod.toml

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pad-bars/src/runner.lua

### 4. Pending Actions

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pending-actions-xiv/init.lua

### 5. Player Bars

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/player-bars-xiv/init.lua

### 6. Battle Suggestions

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/suggestions/init.lua

### 7. Target Bar

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-bar-xiv/init.lua

### 8. Target Cycle

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/target-cycle-xiv/init.lua

### 9. Timers

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/timers/init.lua

### 10. Aggro

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-aggro/init.lua

### 11. Buff Bar

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-buff-bar/init.lua

### 12. Cast Bar

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-cast-bar/init.lua

### 13. XIV Config

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/init.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-config/_m18_00.lua

### 14. Enemy Info

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-enemy-info/init.lua

### 15. Experience Bar

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-exp-bar/init.lua

### 16. HUD Toggles

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-hud-toggles/init.lua

### 17. Notify

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-notify/init.lua

### 18. Parser

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-parser/init.lua

### 19. Party List

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-party-list/init.lua

### 20. RDM Buffs

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-rdm-buffs/init.lua

### 21. Skillchain Observer

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-skillchain/init.lua

### 22. Spell Groups

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/mod.toml

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/main.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/window.lua

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-spell-groups/groups.lua

### 23. Status Art

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-status-art/init.lua

### 24. UI Skin

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/xiv-ui-skin/init.lua

---

## 27.3 Vana modding documentation

### General modding reference

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/README.md

### Inter-mod communication

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1bda5281aa517f2bc3fcc7e24f96da3c668/docs/modding/reference/mods.md

### Controller input

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/input.md

### Actions

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/actions.md

### Native UI

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/ui.native.md

### Native skinning

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/ui.skin.md

### Persistent HUD

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/hud.md

### Game state

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/game.md

### Events

https://raw.githubusercontent.com/arusiasotto/vana-client/android/docs/modding/reference/events.md

When branch documentation differs from the pinned release implementation, the pinned implementation is authoritative for the target APK.

---

## 27.4 Vana implementation references

### Native UI registration

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/native.rs

### UI mode detection

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/state.rs

### Skin implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/skin.rs

### HUD implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/hud.rs

### Modern custom HUD rendering

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/modern/hudmods.rs

### Modern combat

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/modern/combat.rs

### Modern native rendering and focus

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/modern/mod.rs

### Android controller backend

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/gamepad_android.rs

### Shared controller implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/gamepad.rs

### Lua controller implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/input.rs

### Lua actions implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/actions.rs

### Mod host

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/mod.rs

### Manifest implementation

https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1b/crates/vana-client/src/client/lua/manifest.rs

---

## 27.5 XIHQ behavioral references

### Crossbar logic

https://raw.githubusercontent.com/erburnhot4-commits/xihq/android-xi-on-anything/addon/xihq/modules/pad/xbar.lua

### Input handling

https://raw.githubusercontent.com/erburnhot4-commits/xihq/android-xi-on-anything/addon/xihq/modules/pad/input.lua

### Controller initialization and contexts

https://raw.githubusercontent.com/erburnhot4-commits/xihq/android-xi-on-anything/addon/xihq/modules/pad/init.lua

Use the user's exact delivered archive if it differs from the public branch.

---

## 27.6 Server policy

CatsEyeXI addon policy:

https://catseyexi.com/addon-policy

Confirm the applicable policy and obtain any required approval before real gameplay testing of active controller behavior.

---

# End of document

**Version 3.0 — Existing XIV Mod Ecosystem Integration**

**Primary implementation decision:**

```text
Preserve existing preferred visuals.
Integrate controller ownership.
Port missing XIHQ gameplay.
Extend existing configuration.
Require complete gamepad accessibility.
Measure against the actual existing setup.
Preserve the stock APK.
```

---

# Appendix A — Alternatives from Muse's Astra v2.0

These are options, not decisions. Default remains v3.0 above.

## A.1 Decision differences (7 mods)

| Mod | v3.0 base | v2.0 alternative | When to choose alternative |
|---|---|---|---|
| xiv-buff-bar | ADAPT: keep mod, add controller details/cancel | INTEGRATE into core, preserve art/countdowns | If adapting pointer hover/drag/click-cancel proves messier than rebuilding inside core HUD focus |
| xiv-hud-toggles | ADAPT: keep, move only Back/Select shortcut to router | INTEGRATE visibility/chat controls into core | If native-visibility ownership conflicts (multiple mods hiding/restoring same panels) keep recurring |
| xiv-rdm-buffs | REWORK: keep, controller-oriented rows | INTEGRATE into core | If //buffs collision + mouse rows make standalone maintenance not worth it |
| suggestions | OPTIONAL | DROP entirely | If combat-menu density / suggestion evaluation cost shows in Phase 0 benchmarks |
| xiv-parser | OPTIONAL | DROP (unload in 60fps profile; hidden != inactive) | If parser polling costs measurable frame time even hidden |
| pending-actions-xiv | OPTIONAL | UNDECIDED: test before enabling (packet permission, CatsEyeXI policy, stock duplication, accuracy) | Always test first; alternative is stricter gating of the same optional status |
| xiv-enemy-info | ADAPT, Start capture removed (lines 535-560) | KEEP + patch Start | Same outcome; v3.0 detail preferred |

## A.2 Alternative consolidation scope

v2.0 absorbs 5 mods (pad-bars, target-cycle, buff-bar, hud-toggles, rdm-buffs) and drops 3 (hotbars, suggestions, parser), vs v3.0 absorbing 2 (pad-bars, target-cycle), reworking 1, optional 3, off 1.
Trade-off: fewer independent mods / single ownership afterwards, but larger upfront rewrite and more regression risk. Choose per-mod via A.1 triggers during Phase 0, not wholesale.

## A.3 Points v2.0 adds that v3.0 covers differently

- Performance budget must cover entire enabled ecosystem, not just new core; retained mods are not free. (v3.0 Phase 0E A/B/C measurement covers this; keep v2.0 framing as acceptance criterion.)
- Target Bar is shared provider for Party List/Focus/Enemy Info; Timers is shared service — do not treat retained mods as isolated. (Consistent with v3.0.)
- Parser hidden is not necessarily inactive — verify unload vs hide in benchmarks.
- Pending Actions packet-reading permission needs CatsEyeXI policy check before enabling.
- Enemy Info Start + HUD Toggles Back conflicts must be resolved before visual work. (Same in v3.0.)

## A.4 Points v3.0 has that v2.0 missed (keep from base)

- //buffs command collision: spell-groups and rdm-buffs both register it.
- pad-bars already uses XIHQ's exact eight-button slot ordering.
- pad-bars automation permission + deferred macro execution cannot transplant into restricted-permission architecture unchanged.
- xiv-config already implements owner/layout/preview configuration architecture; extend, don't replace.
- Several mods already have controller-compatible detail windows; expose via navigation instead of rebuilding.

## A.5 Recommended resolution order

1. Phase 0 probe as in v3.0 (xihq-vana-0.1.0-probe1.zip only).
2. During Phase 0, test A.1 triggers: buff-bar adapt effort, hud-toggles ownership conflicts, parser/suggestions frame cost, pending-actions policy/accuracy.
3. Promote an alternative only on measured evidence; otherwise stay with v3.0.

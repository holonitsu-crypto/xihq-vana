# START HERE — XIHQ Vana

You are picking up an existing project. Read this file first, then read the other markdown files listed under "Read these next" in full before doing any work. Do not rely on summaries alone.

## The goal

Fork/port the XIHQ mod gameplay experience into **Vana Client Android** as a new mod (`xihq-vana`), preserving Adam's existing XIV mod collection and its visuals.

In short:

```text
Existing XIV mods provide the presentation.
XIHQ provides the gameplay interaction (cross-hotbar, controller navigation, targeting, HUD focus).
Vana provides the native gameplay and protected windows.
One integrated controller router coordinates everything.
One controller input should have one owner.
```

Scope is **Vana Client only**. The XIHQ gameplay behavior to implement is specified in the plan; there is no other client or external XIHQ source involved.

## Plan summary — steps and status

Last updated: 2026-12-19. Statuses: ✅ finished, 🔄 in progress, ⏳ not started, 🔒 not authorized yet.
**Continue from the first 🔄 step if one exists; otherwise continue from the first ⏳ step.** When you finish or start a step, update its status here and in `PROJECT-STATE.md` in the same commit as your work.

0. ✅ **Preparation** — finished 2026-12-18
   - ✅ Plan written and reviewed (plan v1.0 + Astra response in `chat history/`)
   - ✅ Architecture and ownership decisions for all 24 existing mods; conflicts C01-C18 registered
   - ✅ Repository created with `port/`, `other mods/`, `chat history/`, `PROJECT-STATE.md`, this file
   - ✅ Reference screenshots of current setup stored in `port/reference-screenshots/`
   - ✅ Confirmations recorded: newest Vana Client, installed mods match GitHub, CatsEyeXI permission obtained
1. ✅ **Phase 0A — Complete source and dependency audit** — finished 2026-12-19 (static acceptance, response 009)
   - Started 2026-12-18.
   - Part 1: all 24 expected manifest headers located; versions and requested permissions recorded; selected controller filters, command dispatch, provider identities and M18 catalogue execution inspected against pinned source.
   - Part 1 offline collector executed successfully on 2026-12-18. Exact XIV commit: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`.
   - Existing mechanical report: `port/phase-0/phase-0a-e698ed5-report/`.
   - Existing inventory: 4201 tracked objects, 24 manifests, 230 physical Lua files, 3937 asset candidates, 125 embedded module candidates.
   - Part 2: corrected `ui.native` request count to 11; investigated five M18 source differences B01–B05; documented native fallback, spell provenance and status artwork discrepancies; supplied extended offline validation material.
   - Preserve the effective embedded behavior of divergent modules. Do not automatically regenerate the existing bundles from loose sources.
   - Audit material: `port/phase-0/`.
   - Part 2 and Part 2A offline validation executed PASS on 2026-12-18 (see SUMMARY.md / AUDIT-PROGRESS.md for exact results).
   - Part 3A done 2026-12-19; Part 3B + completion review 008 + final static reconciliation 009 done 2026-12-19: S01-S06 PASS, PHASE_0A_STATIC_ACCEPTED, R01-R15 runtime VERIFY retained (PART-3B-CLOSURE.md; runtime execution/dynamic providers/archive-root/cost remain VERIFY): findings A16–A27; 87 unresolved asset occurrences categorized (52 Pad Bars icon-map fragments, 34 conditional status-background, 1 Player Bars dynamic template); semantic verifier executed PASS (self-test 24 tests OK, exit 0, mechanical_collection_passed true, review queue 75, installer SOURCE_LOCATIONS_FOUND_REVIEW_REQUIRED), report `port/phase-0/phase-0a-e698ed5-part3-report/`.
   - Latest response (newest, intact): `chat history/015-astra-response-2026-12-19-phase-0c-targeted-retest.md`. Responses 001-014 archived under `chat history/archive/`, summarized in `chat history/SUMMARY.md` (regenerated from archived originals).
   - Runtime-only VERIFY items R01-R15 explicitly retained for Phase 0B probe/device evidence.
2. ✅ **Phase 0B — Passive integration probe** (`xihq-vana-0.1.1-probe1.zip`, accepted 2026-12-19; device test and identity retest PASS; response 012)
   - Passive diagnostics only: controller availability/transitions, native UI mode, installed/loaded mods and providers, known input conflicts, performance, Lua errors, and memory where exposed.
   - Acceptance completed 2026-12-19. Runtime identities resolved by the probe to `xiv-party-list`, `xiv-cast-bar`, `xiv-aggro`, and `xiv-spell-groups`.
   - Device evidence: Modern UI, controller connected, 44 passive pad events, 1 already-blocked event observed, FPS 60, no probe error, dashboard opened and closed, existing visuals and shortcuts unchanged.
   - The single blocked event was not caused by a probe ownership claim. Its origin remains VERIFY for later controller integration work.
   - Probe reload behavior is documented: an already-enabled mod may require toggling only the probe OFF and ON after installation.
   - No gameplay ownership, input capture, crossbar, targeting, HUD focus, launcher, native handoff, action dispatch, settings migration, APK change, or bundle regeneration was performed.
   - Phase 0C was authorized by Adam on 2026-12-19 and is in progress (responses 013-015); Phase 0D remains not authorized.
3. 🔄 **Phase 0C — Minimal crossbar proof** — authorized by Adam 2026-12-19; implementation package produced in response 013 (`xihq-vana-0.2.0-alpha1.zip`, offline tests PASS); device evidence so far: load OK, LT_RT/RT_LT/RIGHT, double LT/RT, RB set changing with Pad Bars working, duplicate=0, Start+Back suspend worked, rollback (disabling mod) fine, FPS 60, no Lua errors; local fixes after response 015 (commit `123b30e`): Set 1 LT+A = ATTACK proof slot (dispatch was permanently 0 because all proof slots were empty) and Start+Back hold again resumes (suspend was one-way) — Adam's retest of dispatch + suspend/resume pending; Phase 0C not yet accepted; do not start Phase 0D without Adam's authorization
   - Reuse Pad Mode visuals; ordered dual triggers, double-tap proof, direct set selection, controller recovery, supported player-requested actions, no duplicate execution.
4. ⏳ **Phase 0D — Native integration proof**
   - Start opens launcher, Back opens HUD focus, Enemy Info/chat do not interfere, Player/Target Bar details, Spell Groups, XIV Config and native Inventory reachable, all windows close safely, gameplay resumes.
5. ⏳ **Phase 0E — Performance comparison**
   - Measure Stock Modern vs current XIV setup vs integrated setup on Adam's device; minimap assessment, server compatibility assessment, rollback proof.
   - Phase 0 exit: modular integration demonstrated technically feasible. **Stop and get Adam's authorization before Phase 1.**
6. 🔒 **Phase 1 — Controller and targeting** (not authorized yet)
   - Central router, trigger behavior, native context detection, Enemy Info/chat shortcut handoff, integrated Target Cycle, correct target selection, shortcuts, recovery.
7. 🔒 **Phase 2 — Complete preferred crossbar** (not authorized yet)
   - Pad Bars visuals/icon mapping/label geometry preserved; 8 job sets, 48 logical positions, double taps, pet bars, controller editor, binding migration, full action categories.
8. 🔒 **Phase 3 — Launcher and HUD focus** (not authorized yet)
   - Main launcher, detail-window access, native menu shortcuts, HUD outlines/tooltips/action menus, party/focus selection, buff management, enemy info, Spell Groups access — no pointer required.
9. 🔒 **Phase 4 — Companion adaptations** (not authorized yet)
   - Extended XIV Config catalogue, compatible identities, controller-accessible Buff Bar/RDM Buffs/Timers, visual adapters, command-conflict fixes, layout integration.
10. 🔒 **Phase 5 — Android presentation and minimap** (not authorized yet)
    - Screen-safe/alliance/compact layouts, minimap controller operation (alternative minimap only if needed), text-entry solutions, performance improvements.
11. 🔒 **Phase 6 — Additional XIHQ functionality** (not authorized yet)
    - Review missing XIHQ features individually; implement only meaningful gaps (contextual actions, advanced targeting, job workflows, equipment/inventory shortcuts, presentation refinements).
12. 🔒 **Phase 7 — Validation and release** (not authorized yet)
    - Full regression + extended combat tests, thermal/performance validation, CatsEyeXI compatibility, controller disconnect/reconnect, mod recovery, package upgrades, settings migration, production archive, rollback documentation.

Phase 0A is complete (static acceptance, response 009). Phase 0B was accepted on 2026-12-19 in response 012: probe 0.1.1-probe1 passed offline validation, Android installation, passive device observation, and identity-fallback retest. Actual runtime IDs observed were `xiv-party-list`, `xiv-cast-bar`, `xiv-aggro`, and `xiv-spell-groups`. Five loose-versus-embedded source discrepancies (B01–B05) remain protected compatibility baselines; do not auto-regenerate bundles. Phase 0C (authorized by Adam 2026-12-19) minimal crossbar proof exists under `port/phase-0c/` and is device-tested as recorded in responses 013-015 plus the local `123b30e` dispatch/recovery fix; it is not yet accepted. Do not start Phase 0D without Adam's authorization.

## Read these next (in order)

1. **Project state** — current status, decisions, what is still needed, next task:
   - Repo path: `PROJECT-STATE.md`
   - Raw: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/PROJECT-STATE.md
2. **The plan (controlling specification, v1.0)** — architecture, mod ownership for all 24 mods, conflicts, controller/crossbar spec, Phase 0 plan, source reference register:
   - Repo path: `chat history/xihq-vana-port-plan-v1.0.md`
   - Raw: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/chat%20history/xihq-vana-port-plan-v1.0.md
3. **Response summary** — authoritative summary of archived responses 001-014 (decisions, conflicts C01-C18, findings A01-A15, B01-B05, executed validation results). Read this instead of the archived originals; fetch `chat history/archive/...` only for exact detail if needed:
   - Repo path: `chat history/SUMMARY.md`
   - Raw: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/chat%20history/SUMMARY.md
4. **Newest response, intact (Phase 0C targeted retest, 2026-12-19)** — Phase 0C in progress/not yet accepted, Phase 0D not authorized:
   - Repo path: `chat history/015-astra-response-2026-12-19-phase-0c-targeted-retest.md`
   - Raw: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/chat%20history/015-astra-response-2026-12-19-phase-0c-targeted-retest.md
   - Also read the audit documents in `port/phase-0/` (AUDIT-PROGRESS.md first, then MOD-INVENTORY, MOD-OWNERSHIP, CONTROLLER-CONFLICTS, COMMAND-CONFLICTS, MOD-DEPENDENCIES, PERFORMANCE-AUDIT, BUNDLE-DIVERGENCES, BUNDLE-AUDIT, PACKAGING-AUDIT, ASSET-AUDIT, HUD-CONFLICTS, PART-2-VALIDATION, OFFLINE-VALIDATION) and the generated reports `phase-0a-e698ed5-report/`, `phase-0a-e698ed5-part2-report/`, `phase-0a-e698ed5-verification-01/`.
5. **Archived responses 001-014 (only if needed)** — do not read these in full by default; SUMMARY.md covers them. Fetch an original from `chat history/archive/` only when you need exact wording/detail the summary points to.
6. **Reference screenshots** of Adam's current setup (commands menu + chat views):
   - Repo path: `port/reference-screenshots/` (read its `README.md` too)
   - https://github.com/holonitsu-crypto/xihq-vana/tree/main/port/reference-screenshots

Also check `chat history/` for any newer AI response .md files — response files are numbered (001, 002, ...) in chronological order; read them in numeric order:
https://github.com/holonitsu-crypto/xihq-vana/tree/main/chat%20history

Current `chat history/` contents (verified 2026-12-19; if directory enumeration fails, trust this list and do not block on it). Older responses are archived under `chat history/archive/` and summarized in `chat history/SUMMARY.md` — read SUMMARY.md instead of the archived originals; fetch an archived file only for exact detail:
- `SUMMARY.md` (summary of archived responses 001-014, regenerated from the archived files)
- `xihq-vana-port-plan-v1.0.md`
- `archive/001-astra-response-2026-12-18-preparation.md`
- `archive/002-astra-response-2026-12-18-phase-0a-part-1.md`
- `archive/003-astra-response-2026-12-18-phase-0a-intake-blocked.md` (note: that session read a stale cached START-HERE.md and did not see Part 1; its blockers are already resolved — Part 1 is done, collector executed, generated report in `port/phase-0/phase-0a-e698ed5-report/`)
- `archive/004-astra-response-2026-12-18-phase-0a-part-2.md`
- `archive/005-astra-response-2026-12-18-phase-0a-part-2a.md`
- `archive/006-astra-response-2026-12-19-phase-0a-part-3a.md`
- `archive/007-astra-response-2026-12-19-phase-0a-part-3b.md`
- `archive/008-astra-response-2026-12-19-phase-0a-completion-review.md`
- `archive/009-astra-response-2026-12-19-phase-0a-final-static-reconciliation.md`
- `archive/010-astra-response-2026-12-19-phase-0b-probe-design.md`
- `archive/011-astra-response-2026-12-19-phase-0b-identity-fix.md`
- `archive/012-astra-response-2026-12-19-phase-0b-acceptance.md`
- `archive/013-astra-response-2026-12-19-phase-0c-start.md`
- `archive/014-astra-response-2026-12-19-phase-0c-rb-diagnosis.md`
- `015-astra-response-2026-12-19-phase-0c-targeted-retest.md` (newest, intact)

Phase 0A audit material (historical; Phase 0A is complete): Part 3 material: `port/phase-0/PART-3-SEMANTIC-AUDIT.md`, `ASSET-RECONCILIATION-PART3.md`, `MIGRATION-SCHEMAS.md`, `PART-3-VALIDATION.md`, `tools/verify_part3.py`, `tests/regression/part3-baseline.json`, generated `phase-0a-e698ed5-part3-report/`. Earlier material: `port/phase-0/AUDIT-PROGRESS.md`, `MOD-INVENTORY.md`, `MOD-OWNERSHIP.md`, `CONTROLLER-CONFLICTS.md`, `COMMAND-CONFLICTS.md`, `MOD-DEPENDENCIES.md`, `PERFORMANCE-AUDIT.md`, `SOURCE-REVISION.txt`, `tools/audit.py`, `tests/regression/`, and generated report `port/phase-0/phase-0a-e698ed5-report/` (summary.json etc.). Raw base: https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/port/phase-0/

## This repository

- Repo: https://github.com/holonitsu-crypto/xihq-vana
- Recursive file tree (API): https://api.github.com/repos/holonitsu-crypto/xihq-vana/git/trees/main?recursive=1
- `START-HERE.md` — this file
- `PROJECT-STATE.md` — living project state; keep it updated
- `chat history/` — plan + AI response markdown files
- `port/` — port work, including `port/reference-screenshots/`
- `other mods/` — other mods

## Key facts and decisions (do not re-ask these)

- Device: Motorola moto g57 power, Adreno 710. Server: CatsEyeXI. Modern UI primary, Classic Lite fallback. Physical gamepad only; Lua 5.4.
- Vana Client installed is the **newest release** (confirmed 2026-12-18). Do not ask for the exact version.
- Exact controller model is **not required**. Do not ask for it.
- Adam already has **CatsEyeXI permission**. Do not ask staff for permission or gate work on approval.
- Installed mods **match** the GitHub XIV collection (confirmed 2026-12-18).
- Old plan versions are outdated and not needed. The current plan is **v1.0**; do not ask for older versions.
- Currently authorized scope is **Phase 0 only**. Do not progress beyond Phase 0 without Adam's authorization.
- First milestone: `xihq-vana-0.1.1-probe1.zip` (passive integration probe, accepted). Current proof package: `xihq-vana-0.2.0-alpha1.zip` (Phase 0C, authorized 2026-12-19, not yet accepted).
- Protect the existing working setup: do not uninstall/disable mods, change Enemy Info/HUD Toggles shortcuts, reset controller settings, or replace the working APK.
- No Vana APK modification, no custom client fork, no native injection/memory patching, no mandatory DAT pack.
- Performance target: sustained ~60 FPS; stock reported 60-70 FPS.

## Current status and next task

Phase 0A is complete; Phase 0B accepted 2026-12-19 in response 012 (probe device test + identity retest PASS). Part 2 identified five behaviorally significant M18 bundle discrepancies (B01-B05, protected baselines — do not auto-regenerate bundles) and corrected the requested `ui.native` permission count to 11.

Executed offline validation (2026-12-18, all PASS): Part 1 collector; Part 2 validator `verify_part2.py` (self-test PASS, regression 24 tests OK, full run exit 0, mechanical checks passed, Lua 5.4 syntax 355/355, PNG structure 3,667 checks, 0 unresolved literal imports, 87 unresolved literal asset candidates, only command collision `buffs`; report `port/phase-0/phase-0a-e698ed5-part2-report/`, source-containing diffs withheld); Part 2A supplementary verifier `verify_inventory.py` (self-test PASS, full run exit 0, Lua syntax 355 passed, PNG failures 0, bundle differences 5, duplicate asset groups 612; report `port/phase-0/phase-0a-e698ed5-verification-01/`, source diffs withheld).

Next task: **Phase 0C acceptance decision (response 016) after Adam's retest of the `123b30e` fix** — LT+A dispatch counter increments by exactly 1, and Start+Back hold suspends then a second hold resumes. Already proven: RB set changing with Pad Bars working, duplicate=0, rollback fine. Do not start Phase 0D without Adam's separate authorization. Next AI response number: **016**.

Still useful later (not blocking): saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any.

## Important links

All GitHub, raw-file, documentation/API and implementation links from the plan and Astra response are collected below. Pinned revisions: XIV mods at `e698ed5`, Vana Client at `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`. When branch documentation differs from the pinned release implementation, the pinned implementation is authoritative.

Additional API tree links:

- This repo: https://api.github.com/repos/holonitsu-crypto/xihq-vana/git/trees/main?recursive=1
- XIV mods (pinned): https://api.github.com/repos/erburnhot4-commits/vana-xiv-mods/git/trees/e698ed5?recursive=1
- Vana Client (pinned): https://api.github.com/repos/arusiasotto/vana-client/git/trees/de46e1bda5281aa517f2bc3fcc7e24f96da3c668?recursive=1

### Primary repositories

### Existing XIV ecosystem

Repository:

https://github.com/erburnhot4-commits/vana-xiv-mods

Pinned source:

https://github.com/erburnhot4-commits/vana-xiv-mods/tree/e698ed5

Pinned README:

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/README.md

Recursive tree:

https://api.github.com/repos/erburnhot4-commits/vana-xiv-mods/git/trees/e698ed5?recursive=1

### Vana Client

https://github.com/arusiasotto/vana-client

https://github.com/arusiasotto/vana-client/releases

https://github.com/arusiasotto/vana-client/tree/de46e1bda5281aa517f2bc3fcc7e24f96da3c668

---

### All 24 existing mod entry points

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

https://raw.githubusercontent.com/erburnhot4-commits/vana-xiv-mods/e698ed5/pending-actions-xiv/mod.toml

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

### Vana modding documentation (API reference)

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

### Vana implementation references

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

# XIHQ Vana — Response summary (archived responses)

Last regenerated: 2026-12-19, from the archived response files themselves
(001–013). This file is regenerated from the archived .md files each time a
new response is archived — never by summarizing a previous summary.

## How to use this file (for the next AI session)

- This summary is authoritative for archived responses 001–013. You do not
  need to read them in full.
- The newest response(s) stay intact in `chat history/` — read those in full.
- Archived originals live in `chat history/archive/`. Fetch one only when you
  need exact wording/detail this summary points to. If directory enumeration
  fails, use the exact paths in the index below; do not block on it.
- Controlling documents remain: `START-HERE.md`, `PROJECT-STATE.md`, and the
  plan `chat history/xihq-vana-port-plan-v1.0.md`. If this summary conflicts
  with them, they win; report the conflict.

## Project snapshot

- Fork/port XIHQ gameplay into Vana Client Android as `xihq-vana`, preserving
  Adam's existing XIV mod collection/visuals. Scope: Vana Client only.
- Device Motorola moto g57 power, Adreno 710, server CatsEyeXI (permission
  already obtained — do not ask again), Modern UI primary, Classic Lite
  fallback, physical gamepad only (exact model not required), Lua 5.4.
- Vana Client installed is the newest release (do not ask version). Installed
  mods match GitHub collection. Plan v1.0 only; old versions outdated.
- Authorized scope: Phase 0 only. Do not progress beyond Phase 0 without
  Adam's authorization. First milestone: `xihq-vana-0.1.1-probe1.zip`.
- Pinned sources: XIV mods `erburnhot4-commits/vana-xiv-mods` @
  `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` (short `e698ed5`); Vana Client
  `arusiasotto/vana-client` @ `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`.
- Protect the working setup: no uninstall/disable mods, no shortcut/settings
  changes, no APK replacement, everything reversible. No APK modification,
  custom client fork, native injection, or mandatory DAT pack.
- Architecture: XIV mods = presentation, XIHQ = gameplay interaction
  (cross-hotbar, controller navigation, targeting, HUD focus), Vana = native
  gameplay/protected windows, one integrated controller router, one input =
  one owner.
- Performance targets (targets, not measurements): ~60 FPS sustained,
  integration overhead ≤0.30 ms preferred, ≤0.50 ms normal, ≤0.75 ms combat,
  zero duplicate actions/renderers/input traps.

## Status

- Phase 0A ✅ complete (static acceptance, response 009). Phase 0B ✅ accepted
  2026-12-19 in response 012 (newest intact response; not archived).
  Phase 0C–0E ⏳, Phase 0C not authorized — wait for Adam's explicit
  authorization. Steps 6–12 (Phase 1–7) 🔒 not authorized.

## Archived response index

- `archive/001-astra-response-2026-12-18-preparation.md` — plan review:
  architecture, ownership for all 24 mods, conflicts C01–C18, crossbar spec,
  visual preservation, Phase 0 sequence.
- `archive/002-astra-response-2026-12-18-phase-0a-part-1.md` — Phase 0A
  Part 1 handover: 24-manifest inventory, controller/command/dependency
  findings, A01–A06, offline collector `port/phase-0/tools/audit.py`.
- `archive/003-astra-response-2026-12-18-phase-0a-intake-blocked.md` —
  blocked intake (stale cached START-HERE.md, directory enumeration failed).
  Its blockers are resolved; do not re-ask its questions.
- `archive/004-astra-response-2026-12-18-phase-0a-part-2.md` — Phase 0A
  Part 2: M18 divergences B01–B05, ui.native correction, findings A07–A15,
  extended validator `verify_part2.py`, bundle/asset/packaging/HUD audits.
- `archive/005-astra-response-2026-12-18-phase-0a-part-2a.md` — parallel Part 2
  variant: findings A07–A12, supplementary verifier verify_inventory.py
  executed PASS (Lua syntax 355, PNG failures 0, duplicate asset groups 612),
  report `phase-0a-e698ed5-verification-01/`.
- `archive/006-astra-response-2026-12-19-phase-0a-part-3a.md` — Part 3A:
  findings A16–A27, 87 asset occurrences categorized 52/34/1,
  verify_part3.py executed PASS, review queue 75, migration schemas.
- `archive/007-astra-response-2026-12-19-phase-0a-part-3b.md` — Part 3B static review/closure.
- `archive/008-astra-response-2026-12-19-phase-0a-completion-review.md` — completion review A28-A44.
- `archive/009-astra-response-2026-12-19-phase-0a-final-static-reconciliation.md` — Phase 0A static acceptance.
- `archive/010-astra-response-2026-12-19-phase-0b-probe-design.md` — Phase 0B probe design.
- `archive/011-astra-response-2026-12-19-phase-0b-identity-fix.md` — Phase 0B
  device-observation analysis and identity-lookup fix: probe looked for
  party-list-xiv-style IDs; actual runtime IDs are `xiv-party-list`,
  `xiv-cast-bar`, `xiv-aggro`, `xiv-spell-groups`; exact-ID then
  name/token fallback implemented, validator + identity regression PASS,
  `xihq-vana-0.1.1-probe1.zip` built, retest PASS (44 pad events, 1 blocked,
  UI MODERN, FPS 60, no probe error).
- `archive/012-astra-response-2026-12-19-phase-0b-acceptance.md` — Phase 0B acceptance.
- Newest intact response: `013-astra-response-2026-12-19-phase-0c-start.md`
  (Phase 0B accepted/closed; R01–R15 dispositions with later VERIFY items
  retained; Phase 0C not authorized). Read it in full.

## Key decisions and specifications (from 001)

- Crossbar baseline: 8 sets/job, 48 slots/set, 384 logical slots/job,
  16 ordinary visible + 8 focused chord slots, Hold default, trigger
  activation threshold 0.50 / release 0.30, double-tap window 300 ms,
  max first tap 250 ms.
- Intended final main profile: 18 enabled packages (excl. bundled/optional).
- Visual preservation is mandatory: Player Bars, Pad Mode artwork, skill-name
  positioning/icon spacing, blue/black skill-name shadows incl. feathered
  elliptical glow, target/party/alliance presentation, status artwork,
  XIV UI Skin, crossbar diamonds above HP/MP/TP above EXP bar.
- Reference screenshots: `port/reference-screenshots/` (Nitsuwu RDM60/NIN10;
  59 FPS in one shot is a single observation, not a benchmark).

## Conflict register C01–C18 (from 001, evidence updated in 002/004/005)

- C01 Enemy Info consumes Start (conditional capture incl. release).
- C02 HUD Toggles consumes configured chat/Back button (conditional).
- C03 Start+Back recovery overlap — Android VERIFY.
- C04/C05 Pad Bars shoulder/trigger ownership; can consume valid input with
  empty/no macro; duplicate mask = no action; release can be consumed.
- C06 Target Cycle Left/Right can request attack switching while engaged;
  ordinary cycling must be selection-only, attack needs deliberate action.
- C07 Duplicate `//buffs`: Spell Groups 0.4.3 vs RDM Buffs 1.2.0. Vana
  dispatch picks first eligible unsuspended loaded registration. Planned:
  `//buffs` stays Spell Groups, RDM moves to `//rdmbuffs`, no auto-rewriting
  legacy bindings, never test by executing `//buffs`. Device order VERIFY.
- C08 Pad Bars identity: folder `pad-bars`, no explicit id/entry, derived ID
  `pad-bars`, display "Pad Mode Expanded 2.0", version
  `2.0.1+icons.4.shadow.3`; Config catalogue/Skillchain reference
  `pad-bars-expanded`. Installed identity VERIFY. Future owner `xihq-vana`.
- C09 Battle Suggestions requests `skillchain/rules`; provider derives
  `xiv-skillchain` (1.1.8, command `xsc`). Bundled provider VERIFY.
- C10 Macro automation dependency / deferred dispatch.
- C11 Pointer-only interactions (incl. RDM Buffs row selection is
  pointer-coordinate based, 0.5 s refresh).
- C12 XIV Config bundled execution: `init.lua` → `_m18_00` → embedded
  sources → custom require → `src.catalog`; editing loose `catalog.lua`
  alone is insufficient. Catalogue has 14 entries (12 historical + 2 optional
  not in the 24). Bundled `_m18_*.lua` sources generally.
- C13 Native macro/window focus — VERIFY.
- C14 Staggered startup: missing early service ≠ permanent absence.
- C15 Minimap / modal overlap (icon picker is a second gamepad filter:
  must become exclusive ICON_PICKER context).
- C16 Visual preservation implementation pending.
- C17 Android controller delivery — device VERIFY.
- C18 Performance overhead — measurements pending.
- None resolved by implementation yet.

## Additional findings

- A01 Host forces declared Boolean `on` setting true on load; distinguish
  manifest/installed/loaded/permission/visibility/workload; invisible ≠ passive.
- A02 Storage namespace depends on mod ID (`account.json`,
  `character-<world>-<character>.json`); preserve original namespace, read
  legacy without executing, convert separately, keep rollback.
- A03 Pad Bars icon picker: independent filter + frame-callback repeat,
  no explicit blocked check — modal hazard.
- A04 Protected-call success ≠ request/native/attack/server confirmation.
- A05 Suggestions: 0.01 s menu timer + ~0.5 s rule guard; rule frequency
  ≠ callback frequency.
- A06 Icon-picker frame callback idle/active costs separate.
- A07–A15 (004/005): ui.native count is 11 not 12; M18 divergence affects
  actual execution; Target Bar has two status-art pipelines; Party List
  status mapping differs (110: embedded 215567 vs loose 214833; 294: loose
  229047, no embedded replacement; Target Bar 217 embedded generic 215431);
  Target Bar/Timers workload relationship (~0.2 s timer cache, 0.25 s
  reconciliation up to 8 target visits, 1 s cleanup); collector candidate
  counts combine loose+embedded and need deduplication, not runtime counts.

## M18 bundle divergences B01–B05 (004) — protected baselines

Five loose-vs-embedded differences are behaviorally significant (native
fallback, spell provenance, Threnody/status artwork). **Do not automatically
regenerate bundles from loose sources** — that could change behavior/appearance
of the working setup. Effective embedded implementation is the compatibility
baseline until deliberately reconciled. Details: `port/phase-0/BUNDLE-DIVERGENCES.md`,
`BUNDLE-AUDIT.md`, fixtures `tests/regression/bundle-divergences.json` and
`bundle-divergence.json`.

## Mechanical inventory and validation (executed, not just supplied)

- Collector (`tools/audit.py`): executed 2026-12-18, PASS. 4,201 tracked
  objects, 24 manifests, 230 physical Lua files, 3,937 asset candidates,
  125 embedded-module candidates, 4 capture folders (pad-bars,
  target-cycle-xiv, xiv-enemy-info, xiv-hud-toggles). Report:
  `port/phase-0/phase-0a-e698ed5-report/`.
- Permission requests: ui.native 11, actions 10, input.capture 4,
  automation 1, packets.read 1, 5 manifests with none (player-bars-xiv,
  timers, xiv-config, xiv-parser, xiv-skillchain). Requests ≠ grants.
- Part 2 validator (`tools/verify_part2.py`): executed PASS, regression
  24 tests OK, Lua 5.4 syntax 355 checks 0 failures, PNG structure 3,667,
  unresolved imports 0, unresolved asset candidates 87, command collisions:
  `buffs` only. Report: `port/phase-0/phase-0a-e698ed5-part2-report/`
  (JSON only; source diffs withheld).
- Part 2A supplementary verifier (`tools/verify_inventory.py`): executed
  PASS, Lua syntax 355 passed, PNG failures 0, duplicate asset groups 612.
  Report: `port/phase-0/phase-0a-e698ed5-verification-01/`.
- Manifest format is `mod.toml` (not mod.json); id defaults to folder name,
  entry defaults to `init.lua`, API version 1, setting types
  bool/int/number/enum/string/colour/key. Duplicate mod IDs rejected.
- Semantic audit is NOT complete; Android not tested; no Lua mod code executed.

## Audit material in repo

`port/phase-0/`: AUDIT-PROGRESS, MOD-INVENTORY, MOD-OWNERSHIP,
CONTROLLER-CONFLICTS, COMMAND-CONFLICTS, MOD-DEPENDENCIES, PERFORMANCE-AUDIT,
BUNDLE-DIVERGENCES, BUNDLE-AUDIT, ASSET-AUDIT, PACKAGING-AUDIT, HUD-CONFLICTS,
PART-2-VALIDATION, OFFLINE-VALIDATION, SOURCE-REVISION.txt, tools/
(audit.py, verify_part2.py, verify_inventory.py), tests/regression/, and the
three generated report directories above.

## Next step

Wait for Adam's explicit authorization to begin Phase 0C — Minimal crossbar
proof. Do not begin Phase 0C automatically. Next AI response number: 013.

## Process notes

- Responses are numbered chronologically (001, 002, ...). Newest stays intact
  in `chat history/`; older ones move to `chat history/archive/` and are
  folded into this summary, regenerated from the archived files.
- Astra output format: entire reply as ONE markdown code block.
- Do not re-ask: CatsEyeXI permission, Vana version, controller model,
  installed-mods match, old plan versions, screenshots, bindings/settings
  (not needed yet).

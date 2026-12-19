# Response 015 — Phase 0C Retest-A decision and remaining verification

## 1. Acceptance decision

**Retest A is accepted as partial Phase 0C evidence, not full Phase 0C acceptance.**

Accepted:

- `rb_down_seen` patch is present in `port/phase-0c/minimal-crossbar/router.lua`.
- Offline validation already recorded: Lua PASS and seven crossbar-model tests PASS.
- Adam’s Retest A confirms that RB direct-set/cycling reaches XIHQ.
- Pad Bars continues working simultaneously; RB is therefore not fully blocked in the tested path.
- Existing visuals remain unchanged.
- No new router patch is required at this time.
- The one-input/one-owner rule remains protected: blocked events must not be force-dispatched by XIHQ.
- Phase 0D and later phases remain unauthorized.

Not yet accepted:

- Actual non-empty slot dispatch.
- Start+Back recovery into/out of the suspended state.
- Rollback/recovery of the installed package.
- Duplicate-counter result after the RB Retest-A sequence.

The source review supports this boundary: the router only dispatches a slot when a binding exists, recovery requires the Start+Back pair to remain held until `recovery.update()` completes, and blocked events are intentionally left unclaimed rather than bypassed. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/ad840db2f4e0fcb26566d06c1e54b04bff643918/port/phase-0c/minimal-crossbar/router.lua))

**Phase 0C status: targeted verification remains open. Do not start Phase 0D.**

## 2. Exact minimal remaining retest

Use the already-built/current `rb_down_seen` package only. Do not change XIV mods, Pad Bars settings, shortcuts, APK/client files, visuals, or controller configuration.

### A. Actual slot dispatch

1. Start from a clean load with the current XIHQ-Vana package.
2. Confirm the proof HUD shows `READY`, the expected set, and no Lua error.
3. Use one **already-configured non-empty test binding** in the current proof profile; do not create a new API or modify the existing mod collection.
4. Hold `LT`.
5. Press the configured face/d-pad slot once.
6. Release the slot, then release `LT`.
7. Record:
   - set number;
   - active side;
   - last-action/binding label;
   - `dispatch` before and after;
   - `duplicate` before and after;
   - any Lua error.
8. Repeat once with `RT` if a configured right-side binding exists.

Pass requires:

```text
dispatch increases by exactly 1 for one physical slot press;
duplicate does not increase;
the selected binding/action is visibly recorded;
no Lua error;
existing XIV visuals remain unchanged.
```

If the proof profile has no non-empty binding, record `slot dispatch = NOT TESTABLE`, rather than treating `dispatch=0` as PASS. The prior `dispatch=0` evidence cannot prove dispatch without a known non-empty binding. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/ad840db2f4e0fcb26566d06c1e54b04bff643918/chat%20history/014-astra-response-2026-12-19-phase-0c-rb-diagnosis.md))

### B. Start+Back recovery

1. With the current package loaded, hold `Start` and `Back` simultaneously.
2. Keep both held until the proof HUD changes state or the recovery result is visibly reported.
3. Release both buttons.
4. Record whether the state reaches `SUSPENDED`, whether recovery returns it to `READY`, and whether the active side resets to `none`.
5. Repeat once after selecting a trigger side, so the reset is observable.

Pass requires:

```text
Start+Back is consumed as one recovery gesture;
the suspended state is entered or cleared as intended by the package;
after recovery, side = none;
trigger-order/direct-set transient state is cleared;
no duplicate action is produced;
no Lua error.
```

Do not induce a crash or deliberately corrupt the installation to create the suspended state. If the package cannot enter a testable suspended state through its existing recovery path, record `recovery = NOT TESTABLE`, not PASS. The previous nil-`buttons` crash fix is already recorded, but on-device recovery itself remains unverified. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/ad840db2f4e0fcb26566d06c1e54b04bff643918/port/phase-0c/minimal-crossbar/router.lua))

### C. Rollback

1. Preserve the current package and screenshots/logs.
2. Remove or disable **only** the XIHQ-Vana package using the existing reversible mod procedure; do not uninstall or disable any XIV visual mod.
3. Restore the previously accepted Phase 0B probe package.
4. Confirm:
   - existing XIV visuals still load;
   - Pad Bars still works;
   - no XIHQ-Vana Lua error remains;
   - the setup is usable without changing client/APK/settings.
5. Reinstall the current Phase 0C package only after the rollback result is recorded.

Pass requires a reversible return to the accepted Phase 0B state with the protected setup intact. If the normal mod procedure cannot restore the prior package, record `rollback = FAIL` and stop; do not improvise a replacement installation method.

### D. RB post-check

After A–C, perform:

```text
one plain RB tap;
one RB + direct-selector press;
one additional plain RB tap.
```

Record:

```text
set before;
set after each action;
dispatch before/after;
duplicate before/after;
Pad Bars result;
XIHQ result;
visual result.
```

Expected:

```text
plain RB cycles exactly once;
RB + selector selects the mapped set and does not also cycle on release;
no duplicate counter increase from a single accepted input;
Pad Bars and XIHQ do not both dispatch the same gameplay action.
```

If any RB event is reported as `blocked`, leave it unclaimed and report the owner; do not bypass the blocked-event guard. Pad Bars ownership of modifier events and the project’s one-owner requirement are still the governing integration constraints. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/ad840db2f4e0fcb26566d06c1e54b04bff643918/chat%20history/014-astra-response-2026-12-19-phase-0c-rb-diagnosis.md))

## 3. Self-check and exact status update

Self-check:

- [x] Vana Client only.
- [x] No Phase 0D work started.
- [x] Existing XIV visuals and B01–B05 protected.
- [x] No controller model, client version, CatsEyeXI permission, or old-plan questions repeated.
- [x] Pinned repository source checked at `ad840db2f4e0fcb26566d06c1e54b04bff643918`.
- [x] `PROJECT-STATE.md` conflict identified as stale: it still says Phase 0C is unauthorized, while the verified user state authorizes Phase 0C.
- [x] No invented API or source-tree assumption used.
- [x] Untested items remain explicitly marked VERIFY/NOT TESTABLE until device evidence exists.
- [x] No new code patch is justified by Retest A.

### Status update — exact replacements

Replace the stale current-phase/status text in `PROJECT-STATE.md` with:

```text
## Current phase

Phase 0C — Minimal controller router integration (🔄 in progress; authorized 2026-12-19 by Adam's verified state). Phase 0A is complete and Phase 0B is accepted. Retest A accepted as partial evidence: RB direct-set/cycling reaches XIHQ and Pad Bars continues working simultaneously. Actual slot dispatch, Start+Back recovery, rollback, and post-RB duplicate-counter verification remain open. Phase 0D+ is not authorized.
```

Replace the Phase 0C status entry with:

```text
- 🔄 Phase 0C in progress — `rb_down_seen` patch applied and validated offline; Lua PASS and seven model tests PASS. Device Retest A confirms RB direct-set/cycling reaches XIHQ while Pad Bars remains functional. Still VERIFY: actual non-empty slot dispatch, Start+Back recovery, rollback, and duplicate-counter result after RB. No Phase 0D work authorized.
```

Append to `port/phase-0c/DEVICE-TEST-2026-12-19.md`:

```text
Retest A decision — 2026-12-19:
Accepted as partial Phase 0C evidence only. Adam reports sets changing and Pad Bars working simultaneously, proving that RB reaches XIHQ in the tested path and is not fully blocked. Full Phase 0C acceptance remains VERIFY pending actual non-empty slot dispatch, Start+Back recovery, rollback, and post-RB duplicate-counter evidence. No Phase 0D work authorized.
```

**Status update:** Phase 0C remains in progress; Retest A is partial PASS; targeted dispatch/recovery/rollback retest required; Phase 0D+ remains not authorized.

**Files produced:** `chat history/015-astra-response-2026-12-19-phase-0c-retest-a-decision.md` (this response). No new code or package patch is required.

**What I need from you:** Run only the three targeted checks above and return the observed values/screenshots for slot dispatch, Start+Back recovery, rollback, and the final duplicate counter. If a check is unavailable through the existing package path, report `NOT TESTABLE` rather than changing the setup.

**Next step:** Keep Phase 0C open, run the targeted retest, then make the final Phase 0C acceptance decision from those results. 

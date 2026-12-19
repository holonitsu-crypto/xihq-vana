# Response 016 — Phase 0C acceptance and RB ownership follow-up

## Decision

**Phase 0C is accepted with one non-blocking runtime verification item.**

Accepted evidence:

- Minimal crossbar loads successfully.
- Existing XIV visuals and B01–B05 protected behavior remain unchanged.
- LT/RT side activation and ordered dual-trigger behavior work.
- Double-LT and double-RT proof behavior works.
- RB frame-polling reaches XIHQ for cycle and direct-set selection.
- `LT + A` dispatches the configured `ATTACK` proof binding exactly once: `dispatch` increments by `1`.
- `duplicate` remains `0`.
- Recovery toggles between suspended and active states.
- Disabling the XIHQ package provides the tested rollback path.
- Lua validation passes.
- All seven crossbar-model tests pass.
- Phase 0D and later phases remain unauthorized.

The remaining two-second Start+Back hold timing check is retained as **VERIFY**, not as a Phase 0C blocker. The stale timer defect was fixed by calling `recovery.end_hold()` when the pair is released; Adam can verify the physical two-second behavior later without reopening the acceptance decision. The recovery result must not be reported as timing PASS until that device check is performed. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/025da384c78a658d074b7ba02ef75e2a6a13fd18/port/phase-0c/DEVICE-TEST-2026-12-19.md))

## RB ownership decision

The RB result is accepted as **proof of technical reachability only**, not as final ownership.

Current observed behavior:

- Pad Bars claims/interacts with the physical RB event.
- XIHQ does not receive the normal RB event callback.
- XIHQ frame-polls `pad.buttons.rb` and therefore detects RB edges locally.
- XIHQ cycle/direct-set behavior works through that workaround.
- Pad Bars can also react to the same physical RB input.

That is an unresolved violation of the project rule that one physical input has one owner. The frame-poll workaround must therefore remain explicitly marked as a Phase 0C diagnostic/proof mechanism. It must not be treated as the production controller architecture or extended into Phase 0D. The source plan already identifies RB as a Pad Bars/XIHQ conflict and requires a single-owner resolution. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/025da384c78a658d074b7ba02ef75e2a6a13fd18/chat%20history/xihq-vana-port-plan-v1.0.md))

### Ownership plan for the next authorized controller work

1. Preserve the current Pad Bars and XIHQ installation unchanged.
2. Do not force-dispatch blocked RB events and do not add another competing RB callback path.
3. Treat Pad Bars as the current observed RB owner until a supported handoff is demonstrated.
4. Investigate only existing supported ownership/configuration behavior:
   - whether Pad Bars can relinquish RB;
   - whether XIHQ can receive a claimed RB event through the existing event path;
   - whether the router can become the sole owner without frame-polling.
5. If no supported handoff exists, RB direct-set/cycle must remain disabled or diagnostic-only in any production profile rather than allowing both mods to react.
6. Re-test the final choice with:
   - RB tap;
   - RB + each direct selector;
   - selector release while RB remains held;
   - RB release after direct selection;
   - Pad Bars-visible behavior;
   - `duplicate == 0`;
   - no unexpected Pad Bars action.

No new API, native injection, APK modification, shortcut change, Pad Bars setting change, or visual change is authorized by this response.

## Recorded verification boundary

- `ATTACK` dispatch: **PASS**
- Duplicate suppression: **PASS**
- Rollback by disabling the package: **PASS**
- Recovery toggle state: **PASS**
- Recovery physical hold duration: **VERIFY**
- RB frame-poll detection: **PASS as proof workaround**
- RB single-owner resolution: **VERIFY / unresolved**
- Phase 0D: **NOT AUTHORIZED**

### Self-check

1. No Phase 0D work was started.
2. No existing XIV mod, Pad Bars setting, shortcut, APK/client file, visual, or protected B01–B05 behavior was changed.
3. No unverified two-second timing or single-owner RB result was promoted to PASS.

Status update

Phase 0C is **ACCEPTED with non-blocking VERIFY items** for physical two-second recovery timing and final RB ownership. The current RB frame-poll workaround is retained only as proof evidence. Phase 0D remains **NOT AUTHORIZED**. ([raw.githubusercontent.com](https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/025da384c78a658d074b7ba02ef75e2a6a13fd18/PROJECT-STATE.md))

Files produced

- `chat history/archive/015-astra-response-2026-12-19-phase-0c-targeted-retest.md` — archived unchanged.
- `chat history/016-astra-response-2026-12-19-phase-0c-acceptance.md` — this acceptance decision and RB ownership plan.
- No runtime patch required beyond the already-recorded local fixes:
  - `ATTACK` proof binding;
  - recovery toggle;
  - RB frame-polling/direct selectors;
  - `recovery.end_hold()` on release.
- Lua validation: PASS.
- Seven model tests: PASS.

What I need from you

Nothing.

Next step

Keep the current Phase 0C proof package unchanged. When convenient, perform only the pending physical two-second Start+Back timing check. Do not begin Phase 0D. Any further RB work requires a separately authorized single-owner investigation.

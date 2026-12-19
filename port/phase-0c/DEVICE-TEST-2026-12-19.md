# Phase 0C device test — 2026-12-19
First install crashed: router.lua:197 attempt to index nil (field 'buttons'), 20 errors/60s, mod suspended. Cause: start_back_recovery(pad) called as start_back_recovery(button,pad) and start_back_recovery("frame",pad). Fixed locally, commit fdc75b6, zip rebuilt.
Retest screenshots prove: load OK, SET 1 LT_RT ACTIVE, SET 1 RT_LT ACTIVE, SET 1 RIGHT ACTIVE, double LT and double RT recorded, dispatch=0 duplicate=0, READY ACTIVE, FPS 60, no Lua error, existing visuals unchanged.
UNVERIFIED: RB+button direct set selection (Adam thinks it did not work, unsure), plain RB cycling, actual slot dispatch, Start+Back recovery/SUSPENDED, rollback. Do not assume these passed; diagnose RB from source (Pad Bars capture/blocked events are suspects).

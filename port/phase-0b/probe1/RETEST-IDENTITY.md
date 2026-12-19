# XIHQ Vana — Probe1 identity-fallback retest
## Purpose
Retest only the corrected runtime identity display. This is not a new gameplay test and does not authorize Phase 0C.
## Safety rules
- Do not uninstall or disable existing XIV mods.- Do not change shortcuts, bindings, or settings.- Do not execute `//buffs`.- Do not deliberately trigger gameplay actions through the probe.- Do not change the existing visual collection.- Toggle only the probe OFF/ON if the client requires a reload after installation.- Stop and roll back if an existing visual, shortcut, or controller behavior changes.
## Steps
1. Run the offline validator and package builder.2. Install `dist/xihq-vana-0.1.1-probe1.zip`.3. If the enabled probe is not reloaded by installation, toggle only the probe OFF and ON in the Mods window.4. Open `/xihqprobe`.5. Record:   - Party List row;   - Cast Bar row;   - Aggro row;   - Spell Groups row;   - runtime IDs shown in parentheses;   - whether the match is marked `[id tokens]` or `[name tokens]`.6. Confirm UI mode is `MODERN`.7. Confirm controller is `CONNECTED`.8. Confirm blocked count remains `0`.9. Confirm last probe error is `none`.10. Confirm FPS remains approximately `60`.11. Confirm Player Bars, Party List, Target Bar, Enemy Info, Pad Bars, status artwork, and skin are unchanged.12. Close the dashboard.13. Confirm normal controller use and one safe pre-existing window still work.14. Record the exact local date/time and any error text.15. Roll back by disabling/removing only the probe if required.
## Pass criteria
Pass if all of the following hold:
- dashboard opens and closes;- no permission prompt appears;- no existing mod is changed;- no controller input is blocked by the probe;- no new error appears;- the affected rows resolve to correct runtime entries or are supported by clear device evidence as genuinely unavailable;- rollback is successful.
## Failure criteria
Fail and roll back if:
- a visual changes;- an existing shortcut stops working;- controller input becomes stuck or blocked;- the client becomes unresponsive;- another mod is disabled or unloaded;- the probe requests a permission;- repeated probe errors appear;- the dashboard cannot close;- a gameplay action occurs solely because of the probe.

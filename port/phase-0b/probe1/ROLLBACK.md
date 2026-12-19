# Probe 1 rollback
## Normal rollback
1. Close the probe dashboard with its `Close` button.2. Open the Vana Client Mods window.3. Select `XIHQ Vana — Source Integration Probe`.4. Unload or disable only that probe.5. If necessary, remove only the installed `xihq-vana` probe package through the Mods window.6. Restart Vana Client only if the client requests it.7. Confirm existing XIV mods, visuals, shortcuts, settings, layouts, and saved data are unchanged.
## Command-line-style rollback
If the client accepts the normal mod command:
```text/lua unload xihq-vana```
Do not unload any other mod.
## What rollback does not require
- no APK replacement;- no settings reset;- no shortcut changes;- no existing mod disablement;- no bundle restoration;- no migration reversal;- no account-data edits.
## Rollback acceptance
Rollback passes when:
```textxihq-vana is no longer loaded,existing XIV mods remain in their previous state,existing visuals remain unchanged,existing controller behavior remains unchanged.```
If the existing setup changes after probe rollback, stop and record the exact observed change before making any further modification.

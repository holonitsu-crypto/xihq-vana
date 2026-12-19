# XIHQ Vana — Probe 1 installation
## Preconditions
- Use the existing newest Vana Client installation.- Do not replace the APK.- Do not disable existing XIV mods.- Do not change existing shortcuts, controller settings, layouts, or saved data.- Keep the original working setup intact.- Install only the new `xihq-vana` package.
## Build the archive
From the repository root:
```shsh port/phase-0b/tools/package_probe1.sh```
Expected output:
```textdist/xihq-vana-0.1.0-probe1.zip```
The script runs the offline validator before creating the archive.
## Android transfer
1. Copy `dist/xihq-vana-0.1.0-probe1.zip` to the Android device's `Download` folder.2. Open Vana Client.3. Open the existing Mods window.4. Choose `Get mods`.5. Choose `Install from File...`.6. Select `xihq-vana-0.1.0-probe1.zip`.7. Confirm installation.8. In the Installed list, enable only `XIHQ Vana — Source Integration Probe`.9. Do not change any existing mod's enabled state or permissions.10. Load the mod using the Mods window or:   ```text   /lua load xihq-vana   ```11. If the client reports that the mod has no permissions, this is expected. The package requests none.12. Open the dashboard:   ```text   /xihqprobe   ```
## Minimal device test
Perform the tests in `TEST-PLAN.md` in order.
Do not execute:
```text//buffs```
The `buffs` collision is an audit item. It must be observed from declarations and runtime metadata, not tested by executing the command.
Do not press Start, Back, LT, RT, LB, RB, or D-pad as a probe command sequence. Those controls remain owned by the existing setup. The probe passively watches delivery without claiming input.
## Expected first result
The dashboard should show:
```textCore ownership:   PASSIVERecovery:         AVAILABLE```
The installed/loaded rows may show `not found`, `installed`, `enabled/not loaded`, or `loaded` depending on the actual runtime IDs. These values are observations, not assumptions.
## No Android file editing
Do not manually edit Lua files on Android. If the archive must be changed, rebuild it on the development machine and install the replacement archive as a new reversible probe build.

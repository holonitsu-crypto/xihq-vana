# Phase 0D Installation

## Safety

Do not:

- uninstall an existing mod;
- disable an existing XIV mod;
- change existing shortcuts;
- change existing settings;
- replace the APK;
- regenerate bundles;
- edit Lua files on Android;
- alter B01-B05;
- change Pad Bars RB behavior;
- change Enemy Info Start behavior;
- change HUD Toggles Back behavior.

## Install

1. Build or copy the directory:

   ```text
   port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/
   ```

   into the Vana Client mods directory as the mod folder for `xihq-vana`.

2. Enable only the new `XIHQ Vana` package.

3. Leave every existing XIV mod and its current settings unchanged.

4. Enter the world with the physical controller connected.

5. Do not change the APK or Vana Client release.

## Rollback

Disable only `XIHQ Vana`.

Do not uninstall or change any existing XIV mod.

On unload, the package:

- removes its controller filter;
- removes its frame handler;
- removes its own HUD elements;
- returns to gameplay state;
- does not change native window state;
- does not change existing mod settings.

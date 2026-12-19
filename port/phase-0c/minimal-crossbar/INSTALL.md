# Phase 0C Installation

## Preconditions

- Phase 0B probe acceptance remains intact.
- Existing XIV mods remain enabled as currently configured.
- Existing shortcuts and settings remain unchanged.
- No existing mod is uninstalled or disabled.
- The installed Vana Client remains unchanged.
- The package is installed as an additional mod.

## Package layout

The archive must contain the mod folder at its root:

```text
xihq-vana/
  mod.toml
  init.lua
  actions.lua
  crossbar.lua
  recovery.lua
  router.lua
```

The archive must not contain:

```text
xihq-vana/port/
xihq-vana/chat history/
xihq-vana/.git/
```

## Installation

1. Build the archive with:

   ```sh
   sh port/phase-0c/tools/package_phase0c.sh
   ```

2. Install the generated archive using the normal Vana Client Mods workflow.

3. Leave all existing XIV mods and settings unchanged.

4. Enable only `XIHQ Vana` in the normal Mods window.

5. Grant only the permissions requested by the package:

   ```text
   actions
   input.capture
   ```

6. Do not grant `automation`.

7. Reload only `xihq-vana` if the client requires a reload.

8. Log into the existing test character and zone.

## No typing requirement for normal validation

The test can be performed from the controller after installation.

The optional commands are:

```text
/xihqcrossbar
/xihqcrossbar_status
```

They are diagnostic only.

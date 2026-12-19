# Phase 0C Rollback

## Normal rollback

1. Open the normal Vana Client Mods window.
2. Disable only `XIHQ Vana`.
3. Do not disable Pad Bars, Enemy Info, HUD Toggles, or any other existing mod.
4. Return to gameplay.
5. Confirm that existing visuals, shortcuts, settings, and controller behavior resume.

## If the mod does not unload immediately

Use the normal client reload control for only `XIHQ Vana`.

Do not:

- reload the entire client;
- replace the APK;
- uninstall existing mods;
- reset controller settings;
- change existing shortcuts.

## Package removal

After disabling the mod, remove only the installed `xihq-vana` package if desired.

The proof stores only its own data under:

```text
storage.account.xihq_vana_crossbar
```

It does not write to Pad Bars storage and does not migrate existing settings.

## Recovery gesture

If the proof remains active but stops responding:

```text
Hold Start + Back for two seconds.
```

This suspends proof dispatch and clears its local chord state.

If Android or the client does not deliver both buttons to the proof, use the Mods window to disable only `XIHQ Vana`.

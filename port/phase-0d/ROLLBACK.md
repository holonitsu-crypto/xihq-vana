# Phase 0D Rollback

## Normal rollback

1. Open the Vana mod manager.
2. Disable only:

   ```text
   XIHQ Vana
   ```

3. Do not uninstall or disable another mod.
4. Return to gameplay.
5. Confirm the prior XIV setup resumes.

## Expected cleanup

On unload, XIHQ Vana removes:

```text
input.on_pad filter
frame event handler
XIHQ launcher HUD elements
XIHQ HUD Focus HUD elements
internal proof state
```

It does not remove:

```text
existing XIV HUD elements
native windows
existing mod settings
existing controller bindings
B01-B05 bundles
APK files
```

## If input remains captured

1. Disable only XIHQ Vana.
2. Leave the Vana Client running for one frame if possible.
3. Re-enter the world.
4. Confirm normal controller input.
5. Record the event as a Phase 0D failure.

Do not reset settings or change another mod to recover.

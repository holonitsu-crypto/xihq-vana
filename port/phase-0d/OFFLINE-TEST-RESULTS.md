# Phase 0D Offline Test Results

## Static review

Performed against the package contents:

```text
Package paths are explicit.
No placeholder ellipses are used.
No existing-mod disable operation is present.
No APK operation is present.
No bundle regeneration operation is present.
No B01-B05 file is referenced for modification.
Unload cleanup is present.
Blocked Start and Back events are not force-consumed.
```

## Tests requiring Lua

Run:

```sh
sh port/phase-0d/tests/run-model-tests.sh
```

Expected model results:

```text
PASS initial screen is gameplay
PASS launcher opens
PASS launcher first item is HUD Focus
PASS launcher navigation moves
PASS launcher navigation remains bounded
PASS focus opens
PASS focus first item is Player Bars
PASS focus navigation moves
PASS last result is retained
PASS native window snapshot is retained
PASS close returns to gameplay
11 passed, 0 failed
```

## Not tested in this chat

The following require the actual Vana Client Android runtime:

```text
mod.toml acceptance by the installed Vana release
HUD rendering
input.on_pad ownership order
Enemy Info Start interference
HUD Toggles Back interference
Spell Groups window opening
XIV Config provider behavior
Aggro details reachability
native inventory opening
actual Android performance
physical rollback
```

All of those remain `VERIFY` until device testing is completed.

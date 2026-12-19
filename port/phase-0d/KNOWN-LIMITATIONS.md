# Phase 0D Known Limitations

## Start and Back ownership

Vana's controller filters form a chain. An earlier filter may claim a button while later filters still observe it as `blocked`. The XIHQ proof package refuses already-blocked Start and Back events instead of force-consuming them.

Therefore:

```text
blocked Start = ownership conflict VERIFY
blocked Back = ownership conflict VERIFY
```

The package does not assume load order is a valid ownership solution.

The project plan identifies:

```text
Start owner conflict: xiv-enemy-info
Back owner conflict: xiv-hud-toggles
```

The companion settings required for production ownership are documented by the project plan but are not changed automatically in this Phase 0D proof.

## Existing component opening

The pinned project source confirms that `xiv-config` provides an `xiv_config` provider and an `info` operation. The exact operation for opening a configuration window is not confirmed by the pinned source excerpt and is not invented here.

Spell Groups has a confirmed `//buffs` command path. The proof uses that existing command rather than copying Spell Groups functionality.

Player Bars, Target Bar, Enemy Info, and Aggro remain visual owners. XIHQ probes their presence/startup state but does not render replacements.

## Native inventory

The Vana API provides native-window observation and keyboard handoff, but no generic documented `open_window("items")` function. Native inventory is therefore tested through the existing native menu/controller path.

## RB

RB single-owner investigation remains a non-blocking Phase 0C VERIFY item. This package does not add an RB callback, does not force-dispatch blocked RB, and does not promote frame polling to production ownership.

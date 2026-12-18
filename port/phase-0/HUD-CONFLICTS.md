# XIHQ Vana — HUD and native ownership audit

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: IN PROGRESS

## Purpose

Identify overlapping visual responsibilities and native replacement
behavior without changing the existing Android setup.

## Visual baseline

The two existing reference screenshots establish the preferred
relationship between the lower-center controller diamonds and the
player gauges.

The controller diamonds are above the player gauges.

The conceptual region diagram in the engineering specification is not
a mandatory replacement layout.

The lower-left chat region and lower-right maintenance region must
remain usable.

## Inspected native ownership

### Focus and Last Target

Package: focus-target-xiv

Entry: init.lua

Native component: focus

The entry requests visibility management for the native focus
component.

The inspected embedded helper uses immediate native fallback when
its active renderer is incomplete.

The loose helper contains different stall timing.

The drawing path also includes direct HUD mutations.

Do not introduce another native focus owner.

### Target Bar

Package: target-bar-xiv

Entry: init.lua

Native component: target

The package manages native target visibility during startup,
presentation and relevant state transitions.

Its custom renderer manages staged presentation and recovery behavior.

The embedded native helper and loose native helper differ.

Do not add an independent target renderer or target visibility owner.

### Party List

Package: xiv-party-list

Entry: init.lua

Native component: party

The inspected presentation path conditions native suppression on
presentation completeness and member availability.

The existing implementation also registers detail refresh and frame
processing.

Preserve the existing fallback model.

Do not suppress native party presentation from XIHQ Core.

## Future ownership boundaries

| Component | Intended owner |
|---|---|
| Player gauges | player-bars-xiv |
| Player casting | xiv-cast-bar |
| Target | target-bar-xiv |
| Focus and last target | focus-target-xiv |
| Party and alliance | xiv-party-list |
| Status artwork | xiv-status-art |
| Global skin | xiv-ui-skin |
| Chat visibility | xiv-hud-toggles |
| Enemy details | xiv-enemy-info |
| Crossbar | Future integrated xihq-vana |
| HUD navigation | Future integrated xihq-vana |
| Protected interactive windows | Vana Client |

This table records architecture, not a completed source-verification
claim for every owner.

## Protected native windows

Do not use global interface hiding to implement custom navigation.

Do not use zero-opacity placement to simulate closing an interactive
native window.

Preserve native interaction ownership for inventory, equipment,
dialogs, confirmations, trade, shops, event choices and related
workflows.

Native controller handoff must be independently verified later.

## Open checks

- [ ] Complete native hide and reveal enumeration.
- [ ] Complete native placement enumeration.
- [ ] Complete native resource replacement enumeration.
- [ ] Complete native palette replacement enumeration.
- [ ] Complete custom HUD identifier inventory.
- [ ] Duplicate visibility-owner detection.
- [ ] Startup-failure behavior.
- [ ] Unload restoration.
- [ ] Zone-transition restoration.
- [ ] Missing-provider fallback.
- [ ] Chat reservation interactions.
- [ ] Crossbar label reservation.
- [ ] Alliance and minimap collision checks.
- [ ] Controller-accessible details.
- [ ] Native focus restoration.

## Current implementation impact

This document introduces no runtime code.

No existing mod, setting, native window, resource or shortcut is changed.

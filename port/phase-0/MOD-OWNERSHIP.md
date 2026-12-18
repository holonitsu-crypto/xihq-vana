# XIHQ Vana — Mod ownership

Date: 2026-12-18
Phase: 0A
Specification: Plan v1.0

## Purpose

This describes future architecture, not instructions to change the
currently installed configuration.

## Integrated core

xihq-vana owns future central gameplay routing, crossbar behavior,
target selection, launcher, HUD focus and controller recovery.

Only the following packages are full integration candidates:

- pad-bars
- target-cycle-xiv

Preserve the original packages, configuration and visual references.

## Preserve independently

- player-bars-xiv
- target-bar-xiv
- xiv-cast-bar
- xiv-exp-bar
- xiv-notify
- xiv-skillchain
- xiv-status-art
- xiv-ui-skin

## Adapt independently

- focus-target-xiv
- timers
- xiv-aggro
- xiv-buff-bar
- xiv-config
- xiv-enemy-info
- xiv-hud-toggles
- xiv-party-list
- xiv-spell-groups

## Optional components

- pending-actions-xiv
- suggestions
- xiv-parser
- xiv-rdm-buffs, after specialist interaction rework

## Additional hotbars

hotbars-xiv is excluded from the intended default production profile
only after binding preservation, replacement validation and rollback
verification.

## Ownership invariants

1. One gameplay owner per input.
2. One owner per visual component.
3. One owner per requested action.
4. One owner per native override.
5. Existing configuration architecture is retained.
6. Existing interactive windows retain their focused navigation.
7. Missing optional providers must not break ordinary gameplay.
8. Ordinary crossbar actions must not inherit automation.
9. Native interactive windows remain protected.
10. No current installation change is authorized by this document.

## Visual baseline

Reference files:

../reference-screenshots/2026-12-18-current-setup-commands.jpg
../reference-screenshots/2026-12-18-current-setup-chat.jpg

Preserve the demonstrated placement of the crossbar above player
gauges, with chat on the lower-left and maintenance information on
the lower-right.

The conceptual layout in plan section 14 is not a mandated replacement.

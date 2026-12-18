# XIHQ Vana — Dependency audit

Date: 2026-12-18
Phase: 0A
Status: IN PROGRESS

## Confirmed relationships

| Consumer | Provider | Contract |
|---|---|---|
| xiv-config | catalogue owners | xiv_config |
| xiv-config | pad-bars-expanded | historical layout identity |
| xiv-skillchain | pad-bars-expanded | editing |
| suggestions | skillchain | rules |
| xiv-enemy-info | target-bar-xiv | layout |
| xiv-spell-groups | groups | local definitions |
| xiv-spell-groups | window | local window management |
| pad-bars icon picker | src.builder | local builder data |
| pad-bars icon picker | src.icon_map | local artwork mapping |

## Confirmed provider

xiv-skillchain provides:

- facts
- rules
- busy

## C08 — historical Pad Bars identity

The pinned pad-bars manifest omits an explicit ID.

The client derives the package ID from its containing folder.

The repository folder therefore derives pad-bars, while remaining
consumers explicitly reference pad-bars-expanded.

Installed directory identity and available historical providers
remain VERIFY.

## C09 — Skillchain identity

Battle Suggestions requests skillchain/rules.

The repository package derives xiv-skillchain and supplies rules.

The two identifiers are distinct.

The existence of another bundled provider and exact compatibility
remain VERIFY.

## M18 catalogue

xiv-config/init.lua loads _m18_00 and installs embedded module sources.

The effective catalogue name is src.catalog.

The custom loader resolves embedded sources before falling back to
its original loader.

Changing a loose catalogue alone does not prove a runtime change.

## Optional external catalogue entries

- xiv-observations
- xiv-ranged-session

These are not part of the expected 24-package inventory.

## Startup

Staggered initialization is present.

A missing initial provider response must not immediately be classified
as permanent absence.

## Future architecture

Reuse existing supported owner services.

Do not introduce a generic competing bridge.

Discover capabilities conservatively and avoid repeated per-frame
cross-mod discovery.

## Outstanding audit

Complete the full provider, consumer, event, embedded-module and
asset dependency graph.

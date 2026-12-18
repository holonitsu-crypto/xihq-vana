# XIHQ Vana — Mod inventory

Date: 2026-12-18
Phase: 0A
Status: IN PROGRESS
Reference: vana-xiv-mods e698ed5

## Coverage

All 24 expected package manifests were located through individual
pinned raw-source paths.

The version and requested-permission baseline is maintained in:

tests/regression/mod-identities.json

The fixture is the machine-readable authority for this audit installment.

Executable-module, effective bundled-source and asset enumeration
are not yet complete.

## Expected inventory

| Folder | Version |
|---|---|
| focus-target-xiv | 1.2.8 |
| hotbars-xiv | 1.0.5 |
| pad-bars | 2.0.1+icons.4.shadow.3 |
| pending-actions-xiv | 0.1.0 |
| player-bars-xiv | 1.2.8 |
| suggestions | 2.0.2 |
| target-bar-xiv | 1.2.16 |
| target-cycle-xiv | 0.1.0 |
| timers | 2.0.7 |
| xiv-aggro | 1.2.11 |
| xiv-buff-bar | 0.1.9 |
| xiv-cast-bar | 1.2.8 |
| xiv-config | 1.0.3 |
| xiv-enemy-info | 1.0.8 |
| xiv-exp-bar | 1.1.9 |
| xiv-hud-toggles | 0.1.8 |
| xiv-notify | 1.2.8 |
| xiv-parser | 1.1.10 |
| xiv-party-list | 1.2.19 |
| xiv-rdm-buffs | 1.2.0 |
| xiv-skillchain | 1.1.8 |
| xiv-spell-groups | 0.4.3 |
| xiv-status-art | 0.1.0 |
| xiv-ui-skin | 1.1.7 |

## Manifest semantics

Pinned Vana implementation:

crates/vana-client/src/client/lua/manifest.rs

The package manifest is mod.toml.
The default entry is init.lua.
An omitted or empty ID derives from the containing folder.

Spell Groups explicitly uses main.lua.

The repository-folder identity is not automatically evidence of
the installed directory name or loaded runtime identity.

## Permission summary

- ui.native: 11
- actions: 10
- input.capture: 4
- automation: 1
- packets.read: 1
- empty requested permission list: 5

Permission requests are not evidence of grants.

## Outstanding verification

- Initial mechanical Git tree inventory completed; independent Part 2 reconciliation pending.
- Initial manifest TOML inventory completed; full client-schema compatibility review pending.
- Confirm effective entry and module-loading paths.
- Identify loaded runtime IDs through later passive diagnostics.
- Review all physical and embedded Lua source relationships.
- Complete asset integrity and packaging validation.
- Verify settings schemas and independent persistent-data ownership.

## Part 2 correction

The original prose reported 12 ui.native permission requests.

The regression fixture and executed collector establish 11.

The requesting packages are focus-target-xiv, hotbars-xiv, suggestions,
target-bar-xiv, xiv-buff-bar, xiv-cast-bar, xiv-exp-bar,
xiv-hud-toggles, xiv-party-list, xiv-status-art and xiv-ui-skin.

Permission requests do not establish actual grants.

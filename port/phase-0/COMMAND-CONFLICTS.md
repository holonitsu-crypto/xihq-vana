# XIHQ Vana — Command conflicts

Date: 2026-12-18
Phase: 0A
Status: IN PROGRESS

## C07 — buffs

Confirmed conflicting registrations:

- xiv-spell-groups/main.lua
- xiv-spell-groups/groups.lua
- xiv-rdm-buffs/init.lua

Spell Groups dynamically registers its group commands.

RDM Buffs independently registers buffs and routes its ordinary
eligible invocation to the multi-action casting workflow.

## Vana resolution

Pinned implementation:

crates/vana-client/src/client/lua/mod.rs

Host::command_list deduplicates by first eligible registered owner.

The typed-command dispatch path selects the first unsuspended loaded
instance registering the requested name.

Actual installed owner order remains VERIFY.

## Risk

A legacy macro intended to open a selection window can reach the
specialist RDM execution path.

Do not determine ownership by executing the ambiguous command.

## Intended namespace

- Spell Groups retains buffs.
- Adapted RDM Buffs uses rdmbuffs.

Neither installed component is changed during Phase 0A.

## Migration rules

Flag all legacy single-slash and double-slash buffs invocations.

Preserve arguments and original lines exactly as data.

Do not infer the intended provider solely from the command name.

Do not silently execute imported commands.

Unknown and ambiguous commands require explicit review.

## Outstanding audit

- Enumerate every declared manifest command.
- Enumerate every runtime registration.
- Resolve dynamically generated commands.
- Identify collisions across all 24 packages.
- Check native reserved command restrictions.
- Inspect command-bearing saved bindings when available.

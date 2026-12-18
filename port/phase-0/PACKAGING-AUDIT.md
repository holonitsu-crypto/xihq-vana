# XIHQ Vana — Packaging audit

Date: 2026-12-18
Phase: 0A
Installment: Part 2
Status: IN PROGRESS

## Source references

XIV:

e698ed53f7feb0cad7ebc08cda7871ea42eb88fd

Vana:

de46e1bda5281aa517f2bc3fcc7e24f96da3c668

Vana manifest implementation:

crates/vana-client/src/client/lua/manifest.rs

## Existing source inventory

Existing mechanical collection reported:

- 4201 tracked objects.
- 24 manifests.
- 230 physical Lua files.
- 3937 asset candidates.
- 125 embedded-module candidates.
- Five bundle-versus-loose source differences.
- No reported mechanical errors.

These are inventory results, not package acceptance results.

## Manifest baseline

Package manifest: mod.toml

Default entry: init.lua

Default manifest API: 1

The inspected client manifest implementation supports declared
permissions, settings and command descriptions.

An omitted mod identity can depend on the containing directory.

Repository-derived identity must not be confused with confirmed Android
installation identity.

Spell Groups uses main.lua as its recorded non-default entry.

All effective manifest paths require validation against the pinned Git
tree and the actual installer behavior.

## M18 packages

The inspected Focus, Target Bar and Party List entry points install
embedded logical modules before executing their main body.

Logical module resolution is not equivalent to reading the loose file
with the same module-derived path.

Important cases:

- Embedded module overrides loose implementation.
- Module cache can avoid repeated loading.
- A module may be loaded transitively.
- Startup imports need not list every reachable module.
- Missing embedded sources may reach the original module loader.
- Chunk installation precedes normal startup completion.

See BUNDLE-DIVERGENCES.md for the five known differences.

## Baseline preservation

Do not automatically rebuild the existing packages.

Do not remove loose sources after finding an embedded equivalent.

Do not remove bundled sources merely because a loose equivalent exists.

Do not discard dormant assets without reviewing generated mappings,
dynamic references, fallback behavior and redistribution rights.

## Required static checks

- [x] Existing mechanical collector executed.
- [x] Existing manifest count recorded.
- [x] Existing physical Lua inventory generated.
- [x] Existing generated-module candidates recorded.
- [x] Five reported differences identified.
- [x] Behavioral examples established for all five differences.
- [ ] Independent Part 2 validator executed.
- [ ] Every tracked blob reconciled against the pinned tree.
- [ ] Every asset candidate content hash recorded.
- [ ] PNG structural validation reviewed.
- [ ] Every physical Lua file syntax checked with Lua 5.4.
- [ ] Every extracted logical module syntax checked with Lua 5.4.
- [ ] Chunk lists reconciled.
- [ ] Dynamic imports reviewed.
- [ ] All required assets resolved.
- [ ] Manifest setting types verified against the client.
- [ ] Installer archive-root behavior inspected.
- [ ] Installed-directory identity behavior verified.
- [ ] Package attribution and redistribution rights reviewed.

## Development package acceptance

A future development archive must pass:

1. Manifest and API compatibility.
2. Correct identity.
3. Correct entry.
4. Permission review.
5. Lua 5.4 syntax.
6. Module resolution.
7. Effective bundled-source comparison.
8. Asset coverage.
9. Case-sensitive path validation.
10. Archive-root validation.
11. No unexpected executable or development files.
12. Settings migration safety.
13. Source revision identification.
14. Attribution.
15. Clean install and upgrade testing.
16. Rollback verification.

## Archive naming

The first intended development archive remains:

xihq-vana-0.1.0-probe1.zip

It belongs to the passive integration probe milestone.

No installable archive is produced during this audit installment.

## Unverified installer behavior

The precise Android ZIP importer implementation has not been fully
verified in this installment.

Do not infer the accepted ZIP root from a generic modding convention.

The archive layout must be verified before distribution.

## Execution and rollback

The Part 2 validator runs outside Android.

It reads Git objects and existing report files.

It does not modify the source repository or installed mods.

Generated validation output must be written to a new directory.

Rollback consists of deleting that newly generated validation directory.

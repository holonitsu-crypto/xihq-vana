# XIHQ Vana — Phase 0A Part 3B closure

Date: 2026-12-19  
Status: STATIC REVIEW SUBSTANTIALLY COMPLETE; PHASE 0A REMAINS OPEN  
Specification: `chat history/xihq-vana-port-plan-v1.0.md`

## Scope

This document reviews the executed Part 3 evidence and closes supported static findings for:

- Effective embedded-module resolution.
- Deferred-module conditions.
- Shadowed loose-source handling.
- Asset reconciliation.
- Manifest settings.
- Saved-data preservation.
- Provider aliases and contracts.
- Controller, keyboard, synthetic, and pointer ownership.
- Native visibility and skin ownership.
- Recurring timers and frame callbacks.
- Pinned Vana installer behavior.

No runtime implementation, installation change, migration write, archive build, bundle regeneration, or Android test is authorized by this document.

## Evidence baseline

| Source | Revision |
|---|---|
| `xihq-vana` | `9364695fc3fb01051738a37e64498593d2ef0f0b` |
| `vana-xiv-mods` | `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd` |
| `vana-client` | `de46e1bda5281aa517f2bc3fcc7e24f96da3c668` |

## Executed collection

| Measurement | Result |
|---|---:|
| Manifests | 24 |
| Physical Lua files | 230 |
| Embedded module candidates | 125 |
| Bundle containers | 49 |
| Asset occurrences | 87 |
| Pad Bars fragment occurrences | 52 |
| Status-background occurrences | 34 |
| Player Bars fill templates | 1 |
| Player Bars fill paths | 600/600 |
| Player Bars track paths | 4/4 |
| Declared command names | 41 |
| Declared command collisions | 1: `buffs` |
| Settings | 158 |
| Provider candidates | 65 |
| Consumer candidates | 71 |
| Frame callback candidates | 15 |
| Recurring timer candidates | 47 |
| Review queue | 75 |
| Validator errors | 0 |

## Effective-module resolution

Embedded M18 loaders remain the protected effective-source candidates.

Loose files are classified as:

- Matching corroborating sources.
- Shadowed loose copies.
- Divergent loose copies requiring preservation of embedded behavior.

No loose file may replace a divergent embedded module automatically.

B01–B05 remain protected baselines.

Runtime activation is not proven by static source inspection. `effective_runtime_execution_confirmed` remains false.

Disposition:

```text
EFFECTIVE_SOURCE_STATICALLY_RECONCILED_WITH_RUNTIME_VERIFY_REMAINING
```

## Asset reconciliation

All 87 occurrences have supported dispositions:

| Disposition | Count |
|---|---:|
| `SCANNER_FRAGMENT_RESOLVED` | 52 |
| `GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK` | 34 |
| `DYNAMIC_FAMILY_COMPLETE` | 1 |

No artwork is added or replaced.

Apostrophes, capitalization, and punctuation in image filenames remain unchanged.

## Settings and saved data

Preserve:

- Configured values independently from manifest defaults.
- Unknown fields.
- Empty, absent, and populated values distinctly.
- Exact command and macro text.
- Ordering where behavior depends on ordering.
- Historical identities and aliases.
- Pad Bars active bars separately from saved snapshots.
- Legacy `lt` and `rt` trigger keys.
- Generated-slot provenance.

The Vana settings UI may not enumerate every value in a mathematically declared range. Stored values must not be clamped merely because the UI has a bounded choice list.

No migration data is written.

## Provider contracts

Historical aliases remain protected:

| Alias | Service |
|---|---|
| `pad-bars-expanded` | editing |
| `skillchain` | rules |
| `xiv_config` | configuration |
| `busy` | request/notification coordination |

Dynamic or unknown provider identities remain review items. They are not treated as proven runtime failures.

## Input ownership

The one-controller-input/one-owner rule remains mandatory.

Existing XIV visual and controller behavior is preserved. The future integrated router must not claim an existing shortcut without an explicit ownership transfer.

Keyboard and synthetic input are not interchangeable with physical gamepad input.

The existing Pad Bars editor's synthetic Escape behavior must not be transplanted into the future XIHQ launcher.

Pointer-only operations must not be automatically emulated by controller input. Existing non-pointer command routes should be preferred where available.

No router is implemented here.

## Native visibility and skins

Ownership:

| Surface | Owner |
|---|---|
| Existing XIV HUD visuals | Existing XIV mods |
| Existing native Vana windows | Vana Client |
| Existing mod settings | Vana Client settings/mod manager |
| Future XIHQ launcher | `xihq-vana` |
| Existing mod skins | Existing owning mod |
| New XIHQ-specific visual assets | `xihq-vana` |

The future launcher must not close or restyle unrelated native windows as a side effect.

## Recurring work

The static report contains 15 frame-callback candidates and 47 recurring-timer candidates.

Static candidates are not runtime measurements.

Future implementation must:

- Avoid duplicating existing callbacks.
- Prefer events over frame polling.
- Keep inactive features out of recurring work where possible.
- Preserve existing mod callback behavior.
- Measure runtime cost only after a passive probe is authorized.

## Pinned Android installer behavior

The pinned source confirms:

- Android shared storage root: `/storage/emulated/0`.
- Downloads candidates: `Download`, then `Downloads`.
- Recognized archive extensions: `.zip`, `.7z`, `.rar`.
- Lua mods require `mod.toml`.
- The manifest `id` determines installed identity when present.
- A folder-derived identity is used when `id` is absent.
- Hidden and traversal paths are excluded.
- Installation stages into `<slug>.partial`.
- Completed installs are renamed into place.
- Existing Lua mods are replaced with rollback-on-rename-failure behavior.
- Installed archives record their original filename in `.source`.
- Existing game-file packs are not silently overwritten.

The exact future release archive root has not been runtime-tested against Android.

Disposition:

```text
SOURCE_BEHAVIOR_REVIEWED; ZIP_ACCEPTANCE_RUNTIME_VERIFY
```

## Phase 0A closure decision

Phase 0A remains open because:

1. Runtime execution of effective modules is not confirmed.
2. Dynamic provider identities remain partially unresolved.
3. Runtime archive-root acceptance remains unverified.
4. Runtime recurring-work cost remains unmeasured.
5. The project still has avoidable source-review and later passive-probe distinctions to preserve.

This does not authorize Phase 0B.

## Protected rules

- Do not regenerate B01–B05.
- Do not modify installed mods.
- Do not disable existing mods.
- Do not change existing shortcuts.
- Do not replace the working APK.
- Do not write migrated account data.
- Do not create a runtime archive before Phase 0A closes.
- Do not begin Phase 0B.

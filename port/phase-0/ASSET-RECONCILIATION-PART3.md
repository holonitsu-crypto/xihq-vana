# Asset reconciliation — Phase 0A Part 3

Date: 2026-12-19
Status: CLASSIFIED; OFFLINE RECONCILIATION PENDING

## Input report

phase-0a-e698ed5-part2-report/unresolved-assets.json

Expected occurrences: 87.

## Classification

| Group | Occurrences |
|---|---:|
| PAD_ICON_FRAGMENT | 52 |
| STATUS_BACKGROUND | 34 |
| PLAYER_FILL_TEMPLATE | 1 |
| Total | 87 |

Each input occurrence retains its original path, line and candidate.

Do not deduplicate the input before reconciliation.

## Group 1 — Pad Bars icon fragments

Location:

pad-bars/src/icon_map.lua

Known unresolved suffix forms:

- s_snack.png
- s_paeon.png
- s_tour.png
- _thrust.png
- s_egress.png
- s_ingress.png
- s_Bite.png
- s_Coil.png
- s_Den.png
- s_Sting.png
- s_voice.png
- s_scythe.png
- s_slice.png
- s_ballad.png
- s_minne.png
- s_Ire.png
- s_Tail.png
- s_minuet.png
- s_paean.png
- s_length.png
- s_path.png
- s_eye.png

The inspected source demonstrates that an apostrophe inside a
double-quoted path can produce a suffix-only scanner candidate.

Required resolution:

1. Locate the original physical source line.
2. Tokenize the Lua string using its actual opening delimiter.
3. Recover the complete image path.
4. Require a unique matching image token.
5. Compare the exact full path with the pinned Git tree.
6. Record case-only mismatches separately.
7. Record true missing paths separately.

Accepted disposition for recovered and existing paths:

SCANNER_FRAGMENT_RESOLVED

Do not alter the icon map.

Do not replace apostrophes.

Do not shorten or normalize filenames.

## Group 2 — Conditional status background

Path:

img/debuff_icons/icon_bg.png

### Occurrence counts

| Folder | Embedded | Loose | Total |
|---|---:|---:|---:|
| focus-target-xiv | 2 | 2 | 4 |
| player-bars-xiv | 2 | 2 | 4 |
| xiv-aggro | 2 | 2 | 4 |
| xiv-cast-bar | 2 | 2 | 4 |
| xiv-enemy-info | 0 | 2 | 2 |
| xiv-exp-bar | 2 | 2 | 4 |
| xiv-notify | 2 | 2 | 4 |
| xiv-parser | 2 | 2 | 4 |
| xiv-skillchain | 2 | 2 | 4 |
| Total | 16 | 18 | 34 |

Nine folders and 17 source representations are involved.

A repeated background literal can represent both:

- An existence check.
- A conditional image request.

The inspected variants contain a native-status-icon fallback.

Required resolution:

1. Locate the corresponding effective or loose renderer.
2. Confirm the background existence guard.
3. Confirm its conditional image call.
4. Confirm a native status-icon fallback branch.
5. Record whether the exact background file exists locally.
6. Retain effective and shadowed source distinctions.

The absence of optional background art must not trigger automatic
asset creation or cross-package copying.

Accepted static disposition:

GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK

This disposition does not claim Android rendering success.

## Group 3 — Player Bars dynamic fills

Location:

player-bars-xiv/init.lua

Template:

img/m5_fills/%s_%s_%03d.png

Expansion domain:

styles = normal, compact

gauges = hp, mp, tp

percent = 1 through 100 inclusive

Expected fill members: 600.

Zero-percent behavior:

No fill-image request in the inspected drawing branch.

Additional track images:

- img/m5_normal_2.png
- img/m5_normal_3.png
- img/m5_compact_2.png
- img/m5_compact_3.png

Expected track members: 4.

The offline audit must compare all 604 complete paths with the pinned
Git tree.

Accepted template disposition:

DYNAMIC_FAMILY_COMPLETE

Missing members must be reported individually.

## Duplicates

The existing supplementary report records 612 duplicate asset groups.

Identical content is not sufficient justification for removal.

Package-local paths, distribution rights, embedded references,
renderer caching and independent package operation must be considered.

No asset deduplication is authorized during Phase 0A.

## Existing structural validation

The previous PNG structural validation is accepted.

This audit does not repeat that validation.

Successful PNG structure validation does not establish GPU decoding,
rendering correctness, transparency fidelity or Android memory usage.

## Protected presentation

Preserve:

- Pad Bars action artwork.
- Current action-name positioning.
- Current shadow treatment.
- Existing player gauges.
- Existing target artwork.
- Existing party presentation.
- Existing Status Art.
- Existing UI Skin.
- Existing minimap presentation.

No image files are produced or modified by this audit.

## Runtime questions

VERIFY:

- Actual Android case-sensitive resolution.
- Native fallback appearance for unrecognized statuses.
- Pixel decoding and texture behavior.
- Existing renderer preference when optional artwork is absent.
- Actual loaded package identities.

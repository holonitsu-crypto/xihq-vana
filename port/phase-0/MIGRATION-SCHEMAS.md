# XIHQ Vana — Migration schemas

Date: 2026-12-19
Phase: 0A Part 3A
Status: PARTIAL SOURCE SCHEMA; NO MIGRATION AUTHORIZED

## Purpose

Record the legacy data that must survive future integration.

This document defines preservation requirements.

It does not authorize modifying account data, installed settings,
existing mod files or Android storage.

## 1. General migration rules

1. Preserve original source data unchanged.
2. Preserve original package identity separately from target identity.
3. Distinguish configured values from manifest defaults.
4. Preserve unknown fields.
5. Preserve order where order affects behavior.
6. Preserve exact command and macro text.
7. Preserve capitalization and punctuation.
8. Preserve empty, absent and populated values as distinct states.
9. Do not execute imported commands.
10. Do not generate replacement bindings automatically.
11. Require a reversible migration preview.
12. Reject overwriting changed data after preview.
13. Keep incompatible records in a review queue.
14. Do not use the original storage namespace for the new core.
15. Do not assume access to another package's private storage.

## 2. Identity model

The following identities must remain separate:

- Source repository folder.
- Declared manifest identity.
- Folder-derived identity.
- Observed installed identity.
- Observed loaded identity.
- Legacy requested provider identity.
- Future destination identity.

Known compatibility cases:

| Folder | Historical request |
|---|---|
| pad-bars | pad-bars-expanded |
| xiv-skillchain | skillchain |

The new core identity is xihq-vana.

Runtime identity confirmation remains VERIFY.

## 3. Pad Bars active bindings

Source:

pad-bars/init.lua

Account-level logical path:

storage.account.bars[job][side][button]

This is a logical Lua storage path.

It is not a claim about an Android filesystem location.

### 3.1 Job

The inspected implementation resolves the current main job through
the client resource interface.

Retain the exact source job key.

Do not substitute numeric identifiers without a verified mapping.

### 3.2 Legacy side keys

| Side | Display |
|---|---|
| l1 | L1 |
| r1 | R1 |
| lt | L2 |
| rt | R2 |
| l1r1 | L1+R1 |
| l2r2 | L2+R2 |

The legacy stores lt and rt are intentional.

Do not rewrite them in the source data.

### 3.3 Button keys

Ordered positions:

1. up
2. right
3. down
4. left
5. y
6. b
7. a
8. x

Six legacy sides and eight buttons provide 48 legacy positions per job.

The existence of 48 legacy positions does not establish the final
mapping to an XIHQ logical layer.

### 3.4 Slot fields

| Field | Observed role | Preservation |
|---|---|---|
| name | User-facing slot name | Exact |
| lines | Ordered macro content | Exact |
| icon_style | Display selection | Exact |
| pbe_icon | Explicit icon metadata | Deep copy |
| pbe_generated | Legacy generation provenance | Exact |
| Other fields | Unknown or version-specific metadata | Deep copy |

Observed icon_style values:

- auto
- native
- text

Do not discard unknown icon-style values.

The original editor limits must not be used to truncate imported data.

### 3.5 Occupancy

The existing profile model considers a slot occupied when its lines
table exists and is nonempty.

A malformed or partially populated slot requires preservation and
review rather than deletion.

### 3.6 Generation marker

A generated slot may be refreshable in the legacy model only when its
stored marker agrees with its current content signature.

Manual editing clears generation provenance in the inspected editor.

Importing a generated slot does not authorize future automatic
regeneration.

### 3.7 Empty slots and absent sides

Preserve distinctions among:

- Absent job.
- Absent side.
- Empty side table.
- Absent button.
- Empty slot table.
- Slot with empty lines.
- Slot with populated lines.
- Slot with unknown fields.

Do not fill empty positions automatically.

## 4. Pad Bars saved snapshots

Source:

pad-bars/src/profile_ui.lua
pad-bars/src/profiles.lua

Logical storage:

storage.account.pbe_snapshots[job][snapshot_id]

Observed snapshot fields:

| Field | Role |
|---|---|
| name | Snapshot label |
| bars | Copied legacy job bars |

Snapshot identifiers are stored as numeric-looking strings.

Preserve original keys exactly.

The existing implementation sorts these keys numerically for
presentation.

Do not convert identifiers to array positions.

Do not compact gaps.

Do not use a snapshot as a new active job set without an approved
mapping.

### 4.1 Snapshot preservation

Preserve:

- All jobs.
- All snapshot identifiers.
- All labels.
- All recognized sides and buttons.
- All unknown side and job fields.
- All nested slot metadata.

### 4.2 Snapshot behavior

The inspected profile implementation provides preview before
application.

It guards against changed jobs and concurrent edits.

Future migration must offer equivalent protections.

No existing snapshot may be deleted during import.

## 5. Pad Bars settings

The following activation-mask setting keys are confirmed:

- l1_mask
- r1_mask
- l2_mask
- r2_mask
- l1r1_mask
- l2r2_mask

The keys describe configurable behavior and must not be confused with
the six persistent store names.

The following presentation behavior must also be preserved:

- Existing display scale and placement.
- Existing icon choice.
- Existing label behavior.
- Existing shadow selection.
- Existing controller slot order.

The source manifest settings inventory remains authoritative for each
declared key and default.

Actual configured values remain VERIFY until an approved backup or
supported observation is available.

## 6. Commands and macro review

Any imported line containing a potentially ambiguous command requires
review.

The following names are explicitly protected:

- /buffs
- //buffs

Preserve original arguments.

Do not infer whether the intended owner was Spell Groups or RDM Buffs.

Preserve legacy command spelling.

Do not silently rewrite imported lines.

Do not test imported lines through execution.

Keep multi-line sequences as ordered source data.

Deferred macro behavior and automation requirements must not be
inherited by ordinary crossbar actions.

## 7. XIV Config layouts

Status: PARTIAL / VERIFY

Preservation requirements:

- Original owner identity.
- Original catalogue identity.
- Original layout coordinates.
- Original scale.
- Original enabled and visibility values.
- Original per-component settings.
- Original saved layouts.
- Unknown metadata.

A manifest default is not proof of the user's configured layout.

Historical pad-bars-expanded references require explicit compatibility
treatment.

Do not rename catalogue entries in the original installation.

Exact saved-layout table and serialization schema remain VERIFY.

## 8. Numeric setting ranges

The inspected pinned Vana host limits numeric choice generation to
200 increments in one settings presentation path.

Manifest ranges can contain more than 201 possible positions.

Consequently:

- Do not infer legal stored values from visible choices alone.
- Do not silently select the first displayed choice for an imported
  value outside that enumeration.
- Preserve values valid under the original owner schema.
- Report presentation incompatibilities separately.

## 9. Other packages

| Package | Preservation classification |
|---|---|
| focus-target-xiv | Geometry, visibility and component settings |
| hotbars-xiv | Existing bindings and settings; schema VERIFY |
| pad-bars | Active bars and snapshots documented above |
| pending-actions-xiv | Settings and persistent state VERIFY |
| player-bars-xiv | Gauge layout, style and visibility settings |
| suggestions | Rules, configuration and persistent state VERIFY |
| target-bar-xiv | Layout and display settings |
| target-cycle-xiv | Selection configuration; exact schema VERIFY |
| timers | Timer configuration and persistent state VERIFY |
| xiv-aggro | Display and geometry settings |
| xiv-buff-bar | Filtering, priority and display data VERIFY |
| xiv-cast-bar | Layout and visibility settings |
| xiv-config | Saved layouts and catalogue identities VERIFY |
| xiv-enemy-info | Shortcut and presentation settings |
| xiv-exp-bar | Display and geometry settings |
| xiv-hud-toggles | Shortcut and native visibility settings |
| xiv-notify | Notification and layout settings |
| xiv-parser | Parser preferences and saved state VERIFY |
| xiv-party-list | Party and alliance presentation settings |
| xiv-rdm-buffs | Selection and specialist settings VERIFY |
| xiv-skillchain | Display and service-related settings |
| xiv-spell-groups | Group configuration and custom data VERIFY |
| xiv-status-art | Artwork and presentation configuration |
| xiv-ui-skin | Existing skin configuration |

This table is a preservation checklist, not a claim that the individual
schemas have all been reverse-mapped.

## 10. Future migration review record

The following is an offline project review format.

It is not a Vana storage format or proposed runtime save file.

Required properties:

- schema_version
- source_identity
- source_revision
- source_scope
- source_locator
- destination
- disposition
- reasons
- executable

Allowed dispositions:

- PRESERVE
- REVIEW
- UNSUPPORTED
- CONFLICT
- UNMAPPED

The executable property must always be false for migration review
records.

No runtime importer is authorized in Phase 0A.

## 11. Future rollback acceptance

Before any future migration writes are authorized:

1. Establish an approved source backup.
2. Record content identity.
3. Parse without executing data.
4. Produce a preview.
5. Account for every original record.
6. Preserve unknown information.
7. Detect changes since preview.
8. Write only into an approved isolated destination.
9. Re-read and compare the destination.
10. Demonstrate independent restoration.
11. Retain the original unchanged.

No source-side rollback operation is needed for this static audit.

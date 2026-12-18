# XIHQ Vana — Project State

Last updated: 2026-12-18

## Current phase
Phase 0 preparation. Do not progress beyond Phase 0 without Adam's authorization.

## Specification
Plan v1.0 — `chat history/xihq-vana-port-plan-v1.0.md`
(Old plan versions are outdated and not needed; do not ask for them.)

## Target
- Android
- Motorola moto g57 power
- Adreno 710
- CatsEyeXI — permission already obtained; do not ask staff again or gate work on approval
- Vana Client: newest release (confirmed 2026-12-18; do not ask for exact version again)
- Modern UI primary
- Classic Lite fallback
- Physical gamepad only (exact controller model not required; do not request it)

## Source references
- vana-xiv-mods: e698ed5 (`erburnhot4-commits/vana-xiv-mods`)
- xihq branch: android-xi-on-anything (`erburnhot4-commits/xihq`)
- vana-client: de46e1bda5281aa517f2bc3fcc7e24f96da3c668 (`arusiasotto/vana-client`)

## Repository layout
- `chat history/` — plan and AI response markdown files; future response .md files go here too
- `port/` — port work, including `port/reference-screenshots/`
- `other mods/` — other mods

## Current status
- Specification reviewed by GPT-6.3 Astra Thinking on 2026-12-18 (`chat history/xihq-vana-astra-response-2026-12-18.md`)
- Architecture and mod ownership established
- Reference screenshots of current setup provided 2026-12-18 (`port/reference-screenshots/`)
- Full source audit pending
- Probe not yet built; first milestone `xihq-vana-0.1.0-probe1.zip`
- No Android validation yet

## Still needed from Adam
- Confirm whether installed mods match the GitHub XIV collection (enabled mods + versions, e.g. mod-manager screenshots)
- Confirm whether the XIHQ Android branch contains all latest intended changes
- Later: saved Pad Bars bindings/settings, XIV Config layouts, mod config backups, existing build/test utilities if any

## Next task
Complete Phase 0A source and dependency audit.

## Protected setup
Do not disable or replace the existing working configuration
until a verified rollback path exists.

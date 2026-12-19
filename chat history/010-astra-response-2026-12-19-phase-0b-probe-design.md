# XIHQ Vana — Response 010 — Phase 0B probe design and preparation

## Continuing

Continuing **Phase 0B — Passive integration probe**, authorized by Adam's latest message after Phase 0A static acceptance in response 009.

Deliverable: the complete design and source package for the first milestone, `xihq-vana-0.1.0-probe1.zip`.

This reply produces the passive probe code, package metadata, offline validation, install/rollback procedure, device test plan, R01–R15 observation matrix, and exact status updates. Phase 0C and all later phases are not started.

> Conflict noted: the fetched pinned `PROJECT-STATE.md` still says Phase 0A is in progress and Phase 0B requires authorization. That copy is stale under the supplied stale-check rule. The verified current state and Adam's latest message authorize Phase 0B; no Phase 0C work is included.

## Evidence boundary

The probe is deliberately passive:

- no `actions` permission;
- no `automation` permission;
- no `input.capture` permission;
- no `ui.native` permission;
- no packet access;
- no gameplay action dispatch;
- no automatic mod loading or unloading;
- no settings or bindings changes;
- no migration reads or writes;
- no bundle regeneration;
- no texture, skin, or visual replacement;
- no takeover of existing controller input.

The implementation uses only the documented passive Lua facilities: `ui`, `hud`, `events`, `timer`, `mods`, `input.pad`, `input.on_pad`, `ui.native` read functions where available, and `chat`. The Vana Client mod API documents that watching pad events does not require `input.capture`, while taking events does; `mods.list()` and `mods.installed()` expose loaded/installed metadata; and mod windows use the selected Classic or Modern UI without requiring a permission. ([raw.githubusercontent.com](https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1bda5281aa517f2bc3fcc7e24f96da3c668/docs/modding/reference/input.md))

The probe does not claim runtime validation until it is installed and tested on the Android device.

---

# 1. Package layout

Save the following files exactly:

```text
port/phase-0b/probe1/mod.toml
port/phase-0b/probe1/init.lua
port/phase-0b/probe1/README.md
port/phase-0b/probe1/INSTALL.md
port/phase-0b/probe1/TEST-PLAN.md
port/phase-0b/probe1/CURRENT-MOD-INVENTORY.md
port/phase-0b/probe1/MOD-OWNERSHIP.md
port/phase-0b/probe1/CONTROLLER-CONFLICTS.md
port/phase-0b/probe1/HUD-CONFLICTS.md
port/phase-0b/probe1/SOURCE-AUDIT.md
port/phase-0b/probe1/KNOWN-LIMITATIONS.md
port/phase-0b/probe1/OFFLINE-TEST-RESULTS.md
port/phase-0b/probe1/SOURCE-REVISION.txt
port/phase-0b/probe1/CHANGELOG.md
port/phase-0b/probe1/ROLLBACK.md
port/phase-0b/tests/validate_probe1.py
port/phase-0b/tools/package_probe1.sh
port/phase-0b/README.md
port/phase-0b/R01-R15-PASSIVE-OBSERVATION.md
chat history/010-astra-response-2026-12-19-phase-0b-probe-design.md
```

The archive root must contain the mod folder directly:

```text
xihq-vana-0.1.0-probe1.zip
└── xihq-vana/
    ├── mod.toml
    ├── init.lua
    └── ...
```

There must not be an accidental outer directory such as:

```text
xihq-vana-0.1.0-probe1/
└── xihq-vana/
```

The Vana Client documentation states that a mod is a folder containing `mod.toml` and `init.lua`, that the folder name supplies the mod ID unless overridden, and that a ZIP can be installed from the Android Mods window. ([raw.githubusercontent.com](https://raw.githubusercontent.com/arusiasotto/vana-client/de46e1bda5281aa517f2bc3fcc7e24f96da3c668/docs/modding/getting-started.md))

---

# 2. Produced file: `port/phase-0b/probe1/mod.toml`

````toml
name = "XIHQ Vana — Source Integration Probe"
version = "0.1.0-probe1"
description = "Passive diagnostics for XIHQ/Vana integration. Observes controller delivery, loaded mods, providers, conflicts, UI mode, and probe cost without owning gameplay."
authors = ["XIHQ Vana"]
permissions = []

[commands.xihqprobe]
help = "Open or close the passive XIHQ Vana source-integration probe dashboard."
args = ""

---

<!-- Extraction note (2026-12-19): Astra ignored the one-markdown format; this file is the first downloaded block verbatim. Remaining produced files were extracted from the page download and separate code downloads and committed under port/phase-0b/. -->

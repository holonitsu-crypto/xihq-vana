# XIHQ Vana — Passive Integration Probe 1
Version: `0.1.1-probe1`
This is the first Phase 0B development package for `xihq-vana`.
## Purpose
The probe observes the runtime environment without taking over gameplay:
- controller connection state;- passive controller transition delivery;- whether earlier filters marked events blocked;- installed and loaded mod identities;- published mod-provider names;- declared command ownership;- the known `buffs` command collision;- selected XIV mod availability;- selected native-window state;- selected UI mode;- probe-side event counters.
## Safety contract
The probe:
- requests no permissions;- does not take controller input;- does not execute commands;- does not target, cast, attack, move, or use items;- does not open or close native Vana windows;- does not hide or move existing HUD elements;- does not alter controller settings or shortcuts;- does not load or unload another mod;- does not modify existing mod storage;- does not read or migrate legacy settings;- does not regenerate bundles;- does not replace artwork or skins.
The only visible addition is the probe's own dashboard, opened by `/xihqprobe`.
## Open and close
In the Vana Client chat line:
```text/xihqprobe```
This opens the dashboard. Press the dashboard's `Close` button to close it.
The command does not execute gameplay behavior.
## Important interpretation rule
The dashboard distinguishes:
- `STATIC`: known from the pinned source audit;- `loaded`: observed through the runtime mod API;- `installed`: observed as installed but not loaded;- `VERIFY`: not exposed by the passive API or not yet tested on-device.
A successful API call is not treated as proof that a provider performed gameplay work.
## Sources
- XIV collection revision: `e698ed53f7feb0cad7ebc08cda7871ea42eb88fd`- Vana Client revision: `de46e1bda5281aa517f2bc3fcc7e24f96da3c668`- Project specification: `chat history/xihq-vana-port-plan-v1.0.md`- Phase 0A acceptance: `port/phase-0/PHASE-0A-FINAL-ACCEPTANCE.md`- Runtime register: response 009, R01–R15
## Phase boundary
This package is Phase 0B only. It does not begin:
- Phase 0C crossbar implementation;- Phase 0D native integration;- Phase 0E performance comparison;- any Phase 1 work.

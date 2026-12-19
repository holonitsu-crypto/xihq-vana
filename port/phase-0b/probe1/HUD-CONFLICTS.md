# HUD and native-window conflict boundary
## Probe behavior
The probe creates one mod-owned diagnostic window:
```textXIHQ Vana — Passive Probe```
It does not create:
- player bars;- party bars;- target bars;- buff bars;- cast bars;- minimap;- name plates;- status artwork;- crossbars;- launcher panels;- native overlays;- replacement skins.
## Native reads
When available, the probe reads:
- selected UI mode through `ui.native.config("modern_ui")`;- current native window names through `ui.native.windows()`.
If a read is unavailable, the dashboard shows `VERIFY`.
## Native writes
The probe does not call:
- `ui.native.interface`;- `ui.native.hide`;- `ui.native.place`;- `ui.native.set_config`;- any skin mutation function.
## Visual acceptance
The expected visual result is that the existing XIV collection remains unchanged except for the probe's own temporary diagnostic window.

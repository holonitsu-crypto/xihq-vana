# Probe 1 ownership boundary
## Probe-owned
The probe owns only:
- its own `xihq_vana` mod folder;- its own `xihqprobe` command;- its own diagnostic window;- its own passive counters;- its own temporary in-memory observation state.
## Not probe-owned
The probe does not own:
- controller actions;- controller filters;- Start;- Back;- LB/RB;- LT/RT;- D-pad;- target selection;- attack switching;- native Vana windows;- XIV HUD visuals;- Pad Bars rendering;- Pad Bars macro execution;- command dispatch;- existing settings;- existing saved layouts;- existing bundle contents;- migration data;- player, party, target, buff, cast, aggro, or inventory renderers.
## One-input/one-owner rule
`input.on_pad` is used only to observe events. The handler always returns `nil`.
Returning `true` would take the event and would require `input.capture`; the probe never does this.
The probe does not register any key or mouse filter.
## Protected baselines
B01–B05 remain protected. The probe does not read loose source files to regenerate bundles and does not alter any embedded behavior.

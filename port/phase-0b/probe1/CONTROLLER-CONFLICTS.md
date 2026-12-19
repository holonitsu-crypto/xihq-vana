# Controller conflict observation
## Static conflicts retained from Phase 0A
| Control | Existing static owner/risk | Probe behavior ||---|---|---|| Start | Enemy Info may capture Start | Observe only || Back | HUD Toggles may consume configured chat/Back control | Observe only || LB/RB | Existing controller owners may use shoulder buttons | Observe only || LT/RT | Pad Bars may own trigger masks; native client also uses triggers | Observe only || D-pad | Existing native menus, Pad Bars, and target systems may use it | Observe only || Start+Back | Recovery overlap remains Android VERIFY | Observe only || trigger chords | Simultaneous/staggered delivery remains runtime VERIFY | Observe only |
## Event fields recorded
The probe records only aggregate in-memory values:
- total event count;- down count;- up count;- repeat count;- blocked count;- last button and transition type;- per-button count in memory.
No controller event is persisted.
## No ownership transfer
The following are intentionally absent:
- `input.capture` permission;- `return true` from the pad handler;- trigger threshold logic;- double-tap logic;- set selection;- macro dispatch;- key injection;- controller remapping;- shortcut changes.

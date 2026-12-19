# Current mod inventory used by Probe 1
## Static baseline
The Phase 0A audit recorded:
| Item | Static result ||---|---:|| Tracked XIV objects | 4201 || Manifest files | 24 || Physical Lua files | 230 || Embedded module candidates | 125 || Bundle containers | 49 || Lua syntax passes | 355/355 || Asset candidates | 3937 || Duplicate asset groups | 612 || Protected divergent bundles | 5 || Declared commands | 41 || Command-owner relationships | 42 || Declared command collisions | 1 || Provider candidates | 65 || Consumer candidates | 71 || Asset occurrences dispositioned | 87 || Review queue | 75 |
The only declared command collision is `buffs`.
## Runtime probe rows
The probe reports these rows when the runtime API exposes matching IDs:
| Dashboard row | Candidate runtime ID ||---|---|| Player Bars | `player-bars-xiv` || Party List | `party-list-xiv` || Target Bar | `target-bar-xiv` || Enemy Info | `xiv-enemy-info` || Cast Bar | `cast-bar-xiv` || Config | `xiv-config` || Skillchain | `xiv-skillchain` || Aggro | `aggro-xiv` || Spell Groups | `spell-groups` |
A row showing `not found` is not evidence that the source mod is absent. It means the candidate ID was not present in the runtime inventory under that exact ID.
Identity mismatches remain protected observations:
- `pad-bars` historically appears under the folder-derived identity while some static references use `pad-bars-expanded`;- `xiv-skillchain` historically provides a service referenced as `skillchain`.
No runtime identity is rewritten by the probe.

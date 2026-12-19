# Phase 0B — Passive integration probe
## Milestone
```textxihq-vana-0.1.0-probe1.zip```
## Scope
Phase 0B only.
The probe is a reversible, zero-permission diagnostic package for the existing Vana Client installation. It is not the XIHQ gameplay core and does not implement crossbars, targeting, HUD focus, launcher behavior, native handoff, or action dispatch.
## Deliverables
- `probe1/` — package source;- `tests/validate_probe1.py` — offline structural validator;- `tools/package_probe1.sh` — deterministic archive builder;- `R01-R15-PASSIVE-OBSERVATION.md` — runtime observation matrix.
## Build
```shpython3 port/phase-0b/tests/validate_probe1.pysh port/phase-0b/tools/package_probe1.sh```
Output:
```textdist/xihq-vana-0.1.0-probe1.zip```
## Safety
The probe does not request permissions and does not modify the existing working setup. It can be unloaded or removed independently.
## Phase restriction
Do not begin Phase 0C after building this package. Phase 0C requires a separate authorization and a separate deliverable.

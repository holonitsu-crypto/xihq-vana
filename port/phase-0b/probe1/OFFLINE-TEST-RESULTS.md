# Offline validation results
## Intended validation command
From the repository root:
```shpython3 port/phase-0b/tests/validate_probe1.py```
The validator checks:
- required package files exist;- `mod.toml` requests no permissions;- `init.lua` contains the expected passive APIs;- `init.lua` does not contain prohibited action APIs;- the pad handler returns `nil`;- the package version and archive name agree;- documentation files exist;- no migration or bundle-regeneration files are present in the package.
## Current result
```textNOT EXECUTED IN THIS CHAT```
The code and scripts were written here but were not run in an execution environment.
## Required local result
Expected:
```textPASS: xihq-vana probe1 offline validation```
The packaging script must refuse to create the archive if validation fails.
## Not tested here
- Lua 5.4 parser execution;- Vana Client mod loading;- Android ZIP installation;- Motorola moto g57 power runtime;- Adreno 710 rendering;- physical gamepad delivery;- Modern UI dashboard rendering;- Classic Lite dashboard rendering;- existing XIV mod interaction;- controller disconnect/reconnect behavior;- thermal or frame-time cost.
Those remain device/runtime validation items.

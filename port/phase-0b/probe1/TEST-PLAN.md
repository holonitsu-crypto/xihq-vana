# XIHQ Vana — Probe 1 device test plan
## Test rules
- Record the exact date and local time for each test.- Record the Vana Client interface mode: Modern or Classic.- Record whether a physical gamepad is connected.- Do not change existing settings.- Do not disable existing mods.- Do not execute the `buffs` command.- Do not execute gameplay commands from the probe.- Stop immediately if an existing mod behaves differently from the pre-probe baseline.
## Test 0 — pre-install baseline
Before installing the probe:
1. Enter the existing normal gameplay state.2. Confirm the existing XIV visual collection is present.3. Confirm the existing controller shortcuts work as usual.4. Record:   - UI mode;   - connected controller state;   - visible XIV bars and windows;   - whether the game is responsive;   - any existing errors already visible in chat/logs.
Expected result:
```textExisting setup unchanged before probe installation.```
## Test 1 — package installation
1. Install `xihq-vana-0.1.1-probe1.zip`.2. Confirm only the new probe package was added.3. Confirm no permission grant is requested.4. Do not alter any existing mod.
Expected result:
```textProbe installed with zero requested permissions.Existing mod enablement and permissions unchanged.```
## Test 2 — dashboard opening
1. Use:   ```text   /xihqprobe   ```2. Confirm the probe window opens.3. Confirm the dashboard contains:   - UI mode;   - controller status;   - installed client field;   - XIV provider rows;   - conflict rows;   - `buffs` ownership row;   - passive ownership and recovery rows.
Expected result:
```textProbe dashboard opens without changing native windows or existing HUD visuals.```
## Test 3 — controller connection
1. With the dashboard open, observe the Controller row.2. Disconnect and reconnect the physical controller only if this can be done without changing the system's existing controller configuration.3. Do not press a deliberate gameplay shortcut sequence.4. Record:   - connected/disconnected state;   - observed event count;   - blocked event count;   - last observed button if present.
Expected result:
```textThe probe observes connection and event delivery.The probe does not block or consume the event.```
## Test 4 — existing visual preservation
With the dashboard open and then closed:
1. Confirm Player Bars remain visually unchanged.2. Confirm Party List remains visually unchanged.3. Confirm Target Bar remains visually unchanged.4. Confirm Enemy Info remains visually unchanged.5. Confirm Pad Bars artwork remains visually unchanged.6. Confirm status artwork and UI skin remain visually unchanged.
Expected result:
```textNo existing XIV visual changes.```
## Test 5 — existing shortcut preservation
Close the probe dashboard.
1. Use the normal existing shortcut for an ordinary non-destructive window.2. Confirm the existing owner still receives it.3. Do not test Start/Back ownership by forcing conflicts.4. Do not execute `//buffs`.
Expected result:
```textNo shortcut ownership changes.```
## Test 6 — dashboard close and recovery
1. Reopen the dashboard with `/xihqprobe`.2. Select `Close`.3. Confirm normal gameplay resumes.4. Open and close one pre-existing safe window using its normal control.5. Confirm no controller input remains stuck.
Expected result:
```textProbe closes cleanly and normal gameplay resumes.```
## Test 7 — Classic Lite fallback observation
Only if Classic Lite is already part of the planned test matrix and changing the interface is otherwise safe:
1. Record the current interface setting.2. Switch using the normal Vana Client interface setting.3. Reload the probe if required by the client.4. Open `/xihqprobe`.5. Record whether the dashboard renders in Classic Lite.6. Restore the original interface setting.
The probe does not change the interface setting itself.
Expected result:
```textClassic Lite capability is recorded as observation only.No probe-specific fallback implementation is claimed.```
## Stop conditions
Stop and roll back if any of the following occurs:
- existing XIV visuals change;- an existing shortcut no longer works;- controller input becomes stuck;- the client becomes unresponsive;- another mod is disabled or unloaded unexpectedly;- a permission prompt appears for the probe;- the probe reports repeated errors;- the probe dashboard cannot close;- any gameplay action occurs solely because the probe was installed.
## Evidence to return
Provide:
1. screenshots of the probe dashboard in Modern UI;2. screenshots of the dashboard closed with the normal XIV visuals visible;3. the observed controller state and event counters;4. the installed/loaded mod rows;5. the `buffs` row;6. any error text;7. the exact test number at which a failure occurred.
Do not provide account credentials, passwords, private storage dumps, or unrelated personal files.

# Probe 1 source audit
## Pinned revisions
```textvana-xiv-modse698ed53f7feb0cad7ebc08cda7871ea42eb88fd
vana-clientde46e1bda5281aa517f2bc3fcc7e24f96da3c668```
## API surface used
| API | Use | Permission ||---|---|---|| `ui.window` | Define probe dashboard | none || `ui.on` | Handle probe buttons | none || `ui.open` | Open probe dashboard | none || `ui.close` | Close probe dashboard | none || `ui.is_open` | Avoid unnecessary updates | none || `ui.update` | Refresh probe text | none || `commands.register` | Register `/xihqprobe` | none || `input.pad` | Read controller connection | none || `input.on_pad` | Observe pad transitions | none when not taking || `events.on` | Load/login/settings observations | none || `timer.every` | One-second dashboard refresh | none || `mods.list` | Loaded mod metadata | none || `mods.installed` | Installed mod metadata | none || `ui.native.config` | Read UI mode when available | read-only || `ui.native.windows` | Read current native windows | read-only || `print` | Startup notice | none |
## Intentionally unused APIs
The probe does not use:
- `actions`;- `commands.run`;- `input.press`;- `input.send`;- `input.take_sticks`;- packet APIs;- network APIs;- filesystem APIs;- storage APIs;- migration code;- native UI write APIs;- skin APIs;- rendering replacement APIs.
## Static review result
The probe contains no declared permission list and no command that runs another command. It has no code path that calls gameplay actions or changes another mod's state.

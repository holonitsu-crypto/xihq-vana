# Astra message template

Copy everything inside the code block below and paste it to Astra as one message.
It works at any step: Astra reads the current status from the repo and continues
from there. Optionally replace the `[OPTIONAL: ...]` line with a specific task,
or delete it to let Astra continue with the next unfinished step automatically.

```text
You are continuing an existing project: forking/porting the XIHQ mod gameplay
experience into Vana Client Android as a new mod called xihq-vana, preserving
my existing XIV mod collection and its visuals. Scope is Vana Client only.

STEP 1 — READ EVERYTHING FIRST (do not skip, do not work from summaries)
1. Read this file in full — goal, plan summary with step statuses, key
   decisions, reading order, and all important links:
   https://raw.githubusercontent.com/holonitsu-crypto/xihq-vana/main/START-HERE.md
2. Then read, in full, every document START-HERE.md tells you to read, in its
   stated order: PROJECT-STATE.md, the plan v1.0, the Astra response, and the
   reference screenshots README. Also check the repo's chat history/ folder
   for any response .md files newer than the ones START-HERE.md names, and
   read those too:
   https://github.com/holonitsu-crypto/xihq-vana/tree/main/chat%20history
3. Use the GitHub/raw/API links in START-HERE.md to inspect the actual source
   you need (XIV mods pinned at commit e698ed5, Vana Client pinned at
   de46e1bda5281aa517f2bc3fcc7e24f96da3c668, Vana modding API docs).
   If you cannot fetch or read something, say exactly what failed instead of
   guessing its contents.

STEP 2 — WORK OUT WHERE THE PROJECT IS
- The "Plan summary — steps and status" list in START-HERE.md is the source
  of truth: ✅ finished, 🔄 in progress, ⏳ not started, 🔒 not authorized yet.
- Do not redo finished steps. Continue from the first 🔄 step if one exists,
  otherwise the first ⏳ step.
- [OPTIONAL: Instead of the next step, do this specific task: ____]
- At the start of your reply, state in 3-5 lines: which step you are
  continuing, what its deliverable is, and what you will produce in this reply.

STEP 3 — RULES YOU MUST FOLLOW
- Currently authorized scope is Phase 0 only. Do not start Phase 1 or later
  (🔒 steps) unless I explicitly authorize it in this conversation.
- Do not ask me for things already decided: my Vana Client is the newest
  release; exact controller model is not required; I already have CatsEyeXI
  permission (never suggest asking staff or gating work on approval);
  installed mods match the GitHub XIV collection; old plan versions are
  outdated and not needed — current plan is v1.0.
- Protect my existing working setup: never instruct me to uninstall/disable
  mods, change Enemy Info/HUD Toggles shortcuts, reset controller settings,
  or replace the working APK. Every change must be reversible with a
  rollback path.
- No Vana APK modification, no custom client fork, no native injection or
  memory patching, no mandatory DAT pack. Lua 5.4, physical gamepad only,
  Modern UI primary, Classic Lite fallback.
- One controller input should have one owner. Preserve existing XIV visuals
  (Pad Mode artwork/labels/glow, Player/Party/Target bars, status art, UI
  skin) unless the plan explicitly says otherwise.
- Performance matters: target sustained ~60 FPS on Motorola moto g57 power
  (Adreno 710); account for per-frame/timer cost of everything you add.
- Verify claims against the pinned source. Mark anything unverified as
  VERIFY instead of presenting it as fact. Do not invent APIs, file formats,
  settings locations, or mod behavior.

STEP 4 — DO THE WORK, COMPLETELY
- Produce the complete deliverable for the current step in this reply, as far
  as this chat allows: full audit documents, complete Lua code, complete
  patches/diffs, manifests (mod.toml), test scripts/mocks, packaging scripts,
  and exact repo file paths for everything.
- Give complete files, not snippets or "..." placeholders. If a deliverable
  is too large for one reply, split it into clearly numbered parts and tell
  me exactly what remains for the next message.
- For any build/package (e.g. xihq-vana-0.1.0-probe1.zip), specify the exact
  archive name, full file tree, contents of every file, install steps,
  test steps on my device, expected results, and rollback/uninstall steps.
- Include offline tests or validation for what you produce, and state clearly
  what you could not test yourself (e.g. Android runtime) and what I need to
  test on the device, step by step.
- If you cannot commit to GitHub, run code, or build archives from this chat,
  say so once, then still provide everything needed so it can be committed/
  built exactly as specified without further design decisions.

STEP 5 — END YOUR REPLY WITH THESE SECTIONS
1. "Status update" — the updated step list (only the steps whose status
   changed, with old -> new status), plus exact replacement text for the
   status lines in START-HERE.md and PROJECT-STATE.md.
2. "Files produced" — every file with its exact repo path, so it can be
   uploaded as-is. Response documents belong in chat history/ named
   xihq-vana-astra-response-YYYY-MM-DD-<step>.md.
3. "What I need from you" — only genuinely blocking items or device tests,
   each with exact instructions. If nothing is needed, write "Nothing."
4. "Next step" — the single next step after this one, and what triggers it
   (e.g. my device test results, my authorization).

Ask me a question only if it is truly blocking and the answer is not in the
documents. Otherwise make the decision the plan supports, state it, and
continue. Begin now with Step 1.
```

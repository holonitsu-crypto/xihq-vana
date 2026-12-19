#!/usr/bin/env sh
set -eu

if command -v luac >/dev/null 2>&1; then
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/init.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/model.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/launcher.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/focus.lua
    luac -p port/phase-0d/xihq-vana-0.3.0-phase-0d-proof/phase0d/integration.lua
    echo "PASS Lua syntax validation"
else
    echo "VERIFY luac unavailable; syntax validation not run"
fi

if command -v lua >/dev/null 2>&1; then
    lua port/phase-0d/tests/model_test.lua
else
    echo "VERIFY lua unavailable; model tests not run"
fi

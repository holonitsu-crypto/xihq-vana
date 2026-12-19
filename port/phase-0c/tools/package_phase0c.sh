#!/usr/bin/env sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
MOD_DIR="$ROOT/port/phase-0c/minimal-crossbar"
OUT_DIR="$ROOT/port/phase-0c/build"
STAGE="$OUT_DIR/stage"
ARCHIVE="$OUT_DIR/xihq-vana-0.2.0-alpha1.zip"

rm -rf "$OUT_DIR"
mkdir -p "$STAGE/xihq-vana"

cp "$MOD_DIR/mod.toml" "$STAGE/xihq-vana/mod.toml"
cp "$MOD_DIR/init.lua" "$STAGE/xihq-vana/init.lua"
cp "$MOD_DIR/actions.lua" "$STAGE/xihq-vana/actions.lua"
cp "$MOD_DIR/crossbar.lua" "$STAGE/xihq-vana/crossbar.lua"
cp "$MOD_DIR/recovery.lua" "$STAGE/xihq-vana/recovery.lua"
cp "$MOD_DIR/router.lua" "$STAGE/xihq-vana/router.lua"

if command -v lua5.4 >/dev/null 2>&1; then
  LUA=lua5.4
elif command -v lua >/dev/null 2>&1; then
  LUA=lua
else
  echo "VERIFY: Lua executable not found; package was not built." >&2
  exit 2
fi

for file in "$STAGE/xihq-vana"/*.lua; do
  "$LUA" -e 'assert(loadfile(arg[1]))' "$file"
done

if command -v zip >/dev/null 2>&1; then
  (
    cd "$STAGE"
    zip -qr "$ARCHIVE" xihq-vana
  )
else
  echo "FAIL: zip executable not found." >&2
  exit 1
fi

echo "Built: $ARCHIVE"
unzip -l "$ARCHIVE"

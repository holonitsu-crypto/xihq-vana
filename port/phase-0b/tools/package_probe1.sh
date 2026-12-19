#!/usr/bin/env bash
set -euo pipefail

ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)"
PACKAGE="$ROOT/phase-0b/probe1"
DIST="$ROOT/../dist"
ARCHIVE="$DIST/xihq-vana-0.1.0-probe1.zip"
VALIDATOR="$ROOT/phase-0b/tests/validate_probe1.py"
STAGING="$(mktemp -d)"

cleanup() {
  rm -rf "$STAGING"
}
trap cleanup EXIT

if [ ! -d "$PACKAGE" ]; then
  echo "ERROR: package directory not found: $PACKAGE" >&2
  exit 1
fi

python3 "$VALIDATOR"

mkdir -p "$DIST"
rm -f "$ARCHIVE"

mkdir -p "$STAGING/xihq-vana"
cp -a "$PACKAGE/." "$STAGING/xihq-vana/"

(
  cd "$STAGING"
  zip -qr "$ARCHIVE" "xihq-vana"
)

python3 - "$ARCHIVE" <<'PY'
import pathlib
import sys
import zipfile

archive = pathlib.Path(sys.argv[1])

with zipfile.ZipFile(archive) as zf:
    names = [name.rstrip("/") for name in zf.namelist()]

required = {
    "xihq-vana/mod.toml",
    "xihq-vana/init.lua",
}

missing = sorted(required - set(names))
if missing:
    raise SystemExit("archive layout missing: " + ", ".join(missing))

for name in names:
    if name.startswith("/") or ".." in pathlib.PurePosixPath(name).parts:
        raise SystemExit("unsafe archive path: " + name)

if any(name.startswith("probe1/") for name in names):
    raise SystemExit("accidental probe1 root directory present")

print("PASS: archive layout")
PY

echo "PASS: created $ARCHIVE"

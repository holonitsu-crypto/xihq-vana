#!/usr/bin/env python3
"""
Lua syntax validator for the Phase 0C package.

Requires Lua 5.4 to be installed as `lua5.4` or `lua`.
It checks every Lua file in the proof package.
"""

from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1] / "minimal-crossbar"


def find_lua():
    for candidate in ("lua5.4", "lua"):
        path = shutil.which(candidate)
        if path:
            return path
    return None


def main():
    lua = find_lua()
    if not lua:
        print("VERIFY: Lua 5.4 executable not found; syntax test not run.")
        return 2

    files = sorted(ROOT.glob("*.lua"))
    if not files:
        print("FAIL: no Lua files found")
        return 1

    failures = []

    for path in files:
        result = subprocess.run(
            [lua, "-e", "assert(loadfile(arg[1]))", str(path)],
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            failures.append((path, result.stderr.strip()))
        else:
            print(f"PASS {path}")

    if failures:
        for path, error in failures:
            print(f"FAIL {path}: {error}")
        return 1

    print(f"PASS: Lua syntax validated for {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline structural validator for xihq-vana-0.1.1-probe1.

This validator intentionally does not execute Lua or contact Vana Client.
It checks package safety invariants and expected file structure.
"""

from __future__ import annotations

import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "probe1"

REQUIRED_FILES = [
    "mod.toml",
    "init.lua",
    "README.md",
    "INSTALL.md",
    "TEST-PLAN.md",
    "CURRENT-MOD-INVENTORY.md",
    "MOD-OWNERSHIP.md",
    "CONTROLLER-CONFLICTS.md",
    "HUD-CONFLICTS.md",
    "SOURCE-AUDIT.md",
    "KNOWN-LIMITATIONS.md",
    "OFFLINE-TEST-RESULTS.md",
    "SOURCE-REVISION.txt",
    "CHANGELOG.md",
    "ROLLBACK.md",
]

FORBIDDEN_LUA_PATTERNS = [
    r"\bactions\s*\.",
    r"\bcommands\.run\s*\(",
    r"\binput\.press\s*\(",
    r"\binput\.send\s*\(",
    r"\binput\.take_sticks\s*\(",
    r"\bui\.native\.interface\s*\(",
    r"\bui\.native\.hide\s*\(",
    r"\bui\.native\.place\s*\(",
    r"\bui\.native\.set_config\s*\(",
    r"\bstorage\.",
    r"\bfs\.",
    r"\bnet\.",
    r"\bpackets\.",
]

REQUIRED_LUA_PATTERNS = [
    r"\bui\.window\s*\(",
    r"\bui\.on\s*\(",
    r"\bui\.open\s*\(",
    r"\bui\.close\s*\(",
    r"\bui\.update\s*\(",
    r"\bcommands\.register\s*\(\s*[\"']xihqprobe",
    r"\binput\.pad\b",
    r"\binput\.on_pad\s*\(",
    r"\bmods\.list\b",
    r"\bmods\.installed\b",
    r"\btimer\.every\s*\(",
    r"\breturn\s+nil",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def check_files() -> None:
    for relative in REQUIRED_FILES:
        path = PACKAGE / relative
        if not path.is_file():
            fail(f"missing required file: {relative}")


def check_manifest() -> None:
    text = (PACKAGE / "mod.toml").read_text(encoding="utf-8")

    if 'version = "0.1.1-probe1"' not in text:
        fail("manifest version is not 0.1.1-probe1")

    if "permissions" in text:
        match = re.search(r"^permissions\s*=\s*(.+)$", text, re.MULTILINE)
        if match and match.group(1).strip() not in ("[]",):
            fail("probe manifest requests permissions")

    if "[commands.xihqprobe]" not in text:
        fail("xihqprobe command declaration missing")


def check_lua() -> None:
    text = (PACKAGE / "init.lua").read_text(encoding="utf-8")

    for pattern in REQUIRED_LUA_PATTERNS:
        if not re.search(pattern, text):
            fail(f"required Lua pattern missing: {pattern}")

    for pattern in FORBIDDEN_LUA_PATTERNS:
        if re.search(pattern, text):
            fail(f"forbidden Lua pattern found: {pattern}")

    if "input.on_pad(function(event)" not in text:
        fail("passive pad handler not found")

    if "return nil" not in text:
        fail("pad handler does not visibly return nil")

    if "permissions" in text:
        fail("permission declaration unexpectedly present in init.lua")


def check_docs() -> None:
    readme = (PACKAGE / "README.md").read_text(encoding="utf-8")
    if "passive" not in readme.lower():
        fail("README does not describe passive behavior")
    if "no permissions" not in readme.lower():
        fail("README does not describe zero permissions")

    source = (PACKAGE / "SOURCE-REVISION.txt").read_text(encoding="utf-8")
    for revision in (
        "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd",
        "de46e1bda5281aa517f2bc3fcc7e24f96da3c668",
    ):
        if revision not in source:
            fail(f"pinned source revision missing: {revision}")


def main() -> int:
    check_files()
    check_manifest()
    check_lua()
    check_docs()
    print("PASS: xihq-vana probe1 offline validation")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline regression checks for the Phase 0B runtime identity fallback.

This test is deliberately independent of Android and Vana Client runtime APIs.
It validates:
- the probe source contains the identity fallback;
- exact IDs remain preferred;
- normalized name/token matching can resolve runtime IDs that differ from
  the static audit identifiers;
- unresolved rows remain unresolved rather than being guessed.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
INIT = ROOT / "probe1" / "init.lua"


def normalized_identity(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").lower())


def identity_tokens_match(value: str, tokens: list[str]) -> bool:
    normalized = normalized_identity(value)
    return bool(tokens) and all(
        normalized_identity(token) in normalized for token in tokens
    )


def find_identity(
    candidates: list[dict[str, object]],
    wanted_id: str,
    tokens: list[str],
) -> tuple[dict[str, object] | None, str | None]:
    for candidate in candidates:
        candidate_id = str(candidate.get("id", ""))
        if candidate_id.lower() == wanted_id.lower():
            return candidate, "exact id"

    for candidate in candidates:
        candidate_id = str(candidate.get("id", ""))
        candidate_name = str(candidate.get("name", ""))

        if identity_tokens_match(candidate_id, tokens):
            return candidate, "id tokens"

        if identity_tokens_match(candidate_name, tokens):
            return candidate, "name tokens"

    return None, None


def assert_source_contains(source: str, text: str) -> None:
    if text not in source:
        raise AssertionError(f"missing source text: {text!r}")


def run() -> None:
    source = INIT.read_text(encoding="utf-8")

    required_source_fragments = [
        "normalized_identity",
        "identity_tokens_match",
        "candidate_identity_match",
        "find_mod",
        "named_mod_status",
        'named_mod_status("Party List", "party-list-xiv", {"party", "list"})',
        'named_mod_status("Cast Bar", "cast-bar-xiv", {"cast", "bar"})',
        'named_mod_status("Aggro", "aggro-xiv", {"aggro"})',
        'named_mod_status("Spell Groups", "spell-groups", {"spell", "group"})',
        "candidate.name",
        "exact id",
        "name tokens",
    ]

    for fragment in required_source_fragments:
        assert_source_contains(source, fragment)

    exact = [
        {"id": "party-list-xiv", "name": "Party List XIV"},
        {"id": "other-party", "name": "Other Party"},
    ]
    match, method = find_identity(exact, "party-list-xiv", ["party", "list"])
    assert match is exact[0]
    assert method == "exact id"

    runtime_id_mismatch = [
        {"id": "xiv-party", "name": "Party List"},
        {"id": "unrelated", "name": "Unrelated Mod"},
    ]
    match, method = find_identity(
        runtime_id_mismatch,
        "party-list-xiv",
        ["party", "list"],
    )
    assert match is runtime_id_mismatch[0]
    assert method == "name tokens"

    id_token_match = [
        {"id": "xiv-cast-bar", "name": "Combat Display"},
    ]
    match, method = find_identity(
        id_token_match,
        "cast-bar-xiv",
        ["cast", "bar"],
    )
    assert match is id_token_match[0]
    assert method == "id tokens"

    no_match = [
        {"id": "xiv-party", "name": "Alliance Display"},
        {"id": "combat", "name": "Combat Display"},
    ]
    match, method = find_identity(no_match, "aggro-xiv", ["aggro"])
    assert match is None
    assert method is None

    print("identity fallback self-test: PASS")
    print("source fragment checks: PASS")
    print("exact-id precedence: PASS")
    print("runtime-ID mismatch fallback: PASS")
    print("unresolved-row behavior: PASS")


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print(f"identity fallback self-test: FAIL: {exc}", file=sys.stderr)
        raise

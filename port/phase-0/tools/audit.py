#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A static source collector.

Requires:
    Python 3.11 or newer
    Git

Reads the pinned XIV Git commit without executing Lua.
Writes reports only to a new output directory.

This is an evidence collector, not a complete Lua semantic analyzer.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath


PIN = "e698ed5"

ROOT = Path(__file__).resolve().parents[1]

FIXTURE = ROOT / "tests" / "regression" / "mod-identities.json"
INPUT_FIXTURE = ROOT / "tests" / "regression" / "controller-inputs.json"

PATTERNS = {
    "gamepad_filter": r"\bon_pad\b",
    "gamepad_snapshot": r"\binput\s*\.\s*pad\b",
    "keyboard_candidate": (
        r"\bon_key\b|\bon_keyboard\b|\bbind_key\b|"
        r"\binput\s*\.\s*bind\b|\bkeybind\b"
    ),
    "pointer_candidate": (
        r"\bon_mouse\b|\bhud\s*\.\s*on\b|"
        r"\bhover\b|\bdrag\b|\bwheel\b|\bclick\b"
    ),
    "frame_candidate": (
        r"""['"]frame['"]|\bon_frame\b"""
    ),
    "recurring_timer": r"\btimer\s*\.\s*every\b",
    "deferred_timer": r"\btimer\s*\.\s*after\b",
    "command_registration": r"\bcommands\s*\.\s*register\b",
    "provider_registration": r"\bmods\s*\.\s*provide\b",
    "provider_consumer": (
        r"\bmods\s*\.\s*call\b|\bX\s*\.\s*call\b"
    ),
    "intermod_event": r"\bmods\s*\.\s*(?:emit|on)\b",
    "native_ui": r"\bui\s*\.\s*native\b",
    "native_skin": r"\bui\s*\.\s*skin\b",
    "action_candidate": r"\bactions\s*\.",
    "settings_candidate": r"\bsettings\s*\.",
    "storage_candidate": (
        r"\bstorage\s*\.|\bfiles\s*\.|\bjson\s*\."
    ),
    "module_load": r"\brequire\b|\bnative_require\b",
    "dynamic_lua": r"\bload\s*\(",
    "hud_candidate": r"\bhud\s*\.",
    "asset_candidate": (
        r"\.(?:png|jpg|jpeg|webp|bmp|ttf|otf|dds|wav|ogg)\b"
    ),
}

COMPILED = {
    name: re.compile(pattern, re.IGNORECASE)
    for name, pattern in PATTERNS.items()
}

EMBEDDED = re.compile(
    r"""\[\s*["']([^"']+)["']\s*\]\s*=\s*"""
    r"""\[(=*)\[(.*?)\]\2\]""",
    re.DOTALL,
)

LITERAL_COMMAND = re.compile(
    r"""\bcommands\s*\.\s*register\s*\(\s*["']([^"']+)["']"""
)

LITERAL_PROVIDER = re.compile(
    r"""\bmods\s*\.\s*provide\s*\(\s*["']([^"']+)["']"""
)

LITERAL_CONSUMER = re.compile(
    r"""\b(?:mods|X)\s*\.\s*call\s*\(\s*"""
    r"""["']([^"']+)["']\s*,\s*["']([^"']+)["']"""
)

PCALL_CONSUMER = re.compile(
    r"""\bpcall\s*\(\s*mods\s*\.\s*call\s*,\s*"""
    r"""["']([^"']+)["']\s*,\s*["']([^"']+)["']"""
)

GROUP_COMMAND = re.compile(
    r"""\bcommand\s*=\s*["']([^"']+)["']"""
)

LITERAL_REQUIRE = re.compile(
    r"""\brequire\s*(?:\(\s*)?["']([^"']+)["']"""
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: Path, *args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Git failed: {' '.join(args)}\n{message}"
        )

    return result.stdout


def write_json(path: Path, value: object) -> None:
    data = json.dumps(
        value,
        ensure_ascii=False,
        indent=2,
        sort_keys=True,
        default=str,
    )
    path.write_text(data + "\n", encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def normalized_source(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def embedded_source(text: str) -> str:
    value = normalized_source(text)

    if value.startswith("\n"):
        value = value[1:]

    return value


def scan_source(
    name: str,
    source: str,
    candidates: list,
    registrations: list,
    providers: list,
    consumers: list,
    imports: list,
) -> None:
    for number, line in enumerate(source.splitlines(), start=1):
        stripped = line.strip()

        if not stripped or stripped.startswith("--"):
            continue

        for category, pattern in COMPILED.items():
            if pattern.search(line):
                candidates.append(
                    {
                        "path": name,
                        "line": number,
                        "category": category,
                    }
                )

        for match in LITERAL_COMMAND.finditer(line):
            registrations.append(
                {
                    "path": name,
                    "line": number,
                    "name": match.group(1).lower(),
                    "kind": "literal_registration",
                }
            )

        if name.endswith("xiv-spell-groups/groups.lua"):
            for match in GROUP_COMMAND.finditer(line):
                registrations.append(
                    {
                        "path": name,
                        "line": number,
                        "name": match.group(1).lower(),
                        "kind": "dynamic_group_candidate",
                    }
                )

        for match in LITERAL_PROVIDER.finditer(line):
            providers.append(
                {
                    "path": name,
                    "line": number,
                    "service": match.group(1),
                }
            )

        for pattern in (LITERAL_CONSUMER, PCALL_CONSUMER):
            for match in pattern.finditer(line):
                consumers.append(
                    {
                        "path": name,
                        "line": number,
                        "provider": match.group(1),
                        "service": match.group(2),
                    }
                )

        for match in LITERAL_REQUIRE.finditer(line):
            imports.append(
                {
                    "path": name,
                    "line": number,
                    "module": match.group(1),
                }
            )


def validate_fixture(fixture: dict, input_fixture: dict) -> None:
    if fixture["revision"] != PIN:
        raise ValueError("Unexpected inventory fixture revision")

    if input_fixture["revision"] != PIN:
        raise ValueError("Unexpected input fixture revision")

    mods = fixture["mods"]
    folders = {item["folder"] for item in mods}

    if len(mods) != 24 or len(folders) != 24:
        raise ValueError("Expected 24 unique mod folders")

    if fixture["expected_count"] != len(mods):
        raise ValueError("Invalid expected_count")

    capture = {
        item["folder"]
        for item in mods
        if "input.capture" in item["permissions"]
    }

    if capture != set(input_fixture["expected_capture_manifests"]):
        raise ValueError("Capture fixture disagreement")


def self_test() -> None:
    fixture = read_json(FIXTURE)
    inputs = read_json(INPUT_FIXTURE)
    validate_fixture(fixture, inputs)

    sample = (
        'return {\n'
        '["src.catalog"]=[=[\n'
        'return {1,2,3}\n'
        ']=]\n'
        '}\n'
    )

    matches = list(EMBEDDED.finditer(sample))

    if len(matches) != 1:
        raise AssertionError("M18 sample not recognized")

    if matches[0].group(1) != "src.catalog":
        raise AssertionError("M18 module name mismatch")

    if embedded_source(matches[0].group(3)) != "return {1,2,3}\n":
        raise AssertionError("M18 source mismatch")

    candidates = []
    commands = []
    providers = []
    consumers = []
    imports = []

    source = (
        'commands.register("buffs", function() end)\n'
        'mods.provide("rules", function() end)\n'
        'pcall(mods.call, "skillchain", "rules")\n'
        'input.on_pad(function(e) return nil end)\n'
        'timer.every(0.5, refresh)\n'
        'local x = require("src.catalog")\n'
    )

    scan_source(
        "fixture/init.lua",
        source,
        candidates,
        commands,
        providers,
        consumers,
        imports,
    )

    if commands[0]["name"] != "buffs":
        raise AssertionError("Command detection failed")

    if providers[0]["service"] != "rules":
        raise AssertionError("Provider detection failed")

    if consumers[0]["provider"] != "skillchain":
        raise AssertionError("Consumer detection failed")

    if imports[0]["module"] != "src.catalog":
        raise AssertionError("Import detection failed")

    categories = {item["category"] for item in candidates}

    if "gamepad_filter" not in categories:
        raise AssertionError("Gamepad detection failed")

    if "recurring_timer" not in categories:
        raise AssertionError("Timer detection failed")

    print("PASS: fixture and collector self-tests")


def audit(repo: Path, output: Path) -> int:
    fixture = read_json(FIXTURE)
    input_fixture = read_json(INPUT_FIXTURE)
    validate_fixture(fixture, input_fixture)

    expected = {
        item["folder"]: item
        for item in fixture["mods"]
    }

    commit = git(
        repo, "rev-parse", "--verify", f"{PIN}^{{commit}}"
    ).decode().strip()

    if not commit.startswith(PIN):
        raise RuntimeError("Resolved commit does not match pin")

    if output.exists():
        raise RuntimeError(
            "Output directory already exists; choose a new directory"
        )

    if output.is_relative_to(repo):
        raise RuntimeError("Output must be outside the source checkout")

    tree_data = git(repo, "ls-tree", "-r", "-z", "-l", commit)

    tree = []
    errors = []
    warnings = []

    for record in tree_data.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()
        path = raw_path.decode("utf-8")

        tree.append(
            {
                "path": path,
                "mode": mode.decode(),
                "kind": kind.decode(),
                "git_oid": oid.decode(),
                "bytes": int(size) if size != b"-" else None,
            }
        )

    regular = {
        item["path"]: item
        for item in tree
        if item["kind"] == "blob"
        and item["mode"] in {"100644", "100755"}
    }

    for item in tree:
        if item["path"] not in regular:
            warnings.append(
                f"Non-regular tracked object: {item['path']}"
            )

    def read_blob(path: str) -> bytes:
        return git(repo, "cat-file", "blob", regular[path]["git_oid"])

    manifests = sorted(
        path for path in regular
        if PurePosixPath(path).name == "mod.toml"
    )

    expected_manifests = {
        f"{folder}/mod.toml"
        for folder in expected
    }

    for path in sorted(expected_manifests - set(manifests)):
        errors.append(f"Missing expected manifest: {path}")

    for path in sorted(set(manifests) - expected_manifests):
        errors.append(f"Unexpected manifest: {path}")

    inventory = []
    permission_counts = Counter()
    capture_folders = set()
    runtime_ids = defaultdict(list)

    for path in manifests:
        raw = read_blob(path)

        try:
            manifest = tomllib.loads(raw.decode("utf-8-sig"))
        except (UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            errors.append(f"Manifest parse failed: {path}: {exc}")
            continue

        folder = str(PurePosixPath(path).parent)
        name = PurePosixPath(folder).name
        mod_id = manifest.get("id") or name
        entry = manifest.get("entry", "init.lua")
        permissions = manifest.get("permissions", [])
        version = manifest.get("version", "0.0.0")

        if not isinstance(mod_id, str):
            errors.append(f"Invalid mod ID type: {path}")
            continue

        if not re.fullmatch(r"[A-Za-z0-9_-]+", mod_id):
            errors.append(f"Invalid mod ID: {mod_id}")

        if not isinstance(entry, str):
            errors.append(f"Invalid entry type: {path}")
            continue

        entry_path = PurePosixPath(entry)

        if entry_path.is_absolute() or ".." in entry_path.parts:
            errors.append(f"Invalid entry path: {path}: {entry}")
            continue

        resolved_entry = str(PurePosixPath(folder) / entry_path)

        if resolved_entry not in regular:
            errors.append(f"Missing entry: {resolved_entry}")

        if not isinstance(permissions, list) or not all(
            isinstance(value, str) for value in permissions
        ):
            errors.append(f"Invalid permissions: {path}")
            continue

        permission_counts.update(permissions)
        runtime_ids[mod_id].append(folder)

        if "input.capture" in permissions:
            capture_folders.add(folder)

        baseline = expected.get(folder)

        if baseline:
            if version != baseline["version"]:
                errors.append(
                    f"Version mismatch: {folder}: {version}"
                )

            if sorted(permissions) != sorted(baseline["permissions"]):
                errors.append(
                    f"Permission mismatch: {folder}: {permissions}"
                )

        inventory.append(
            {
                "folder": folder,
                "manifest": path,
                "manifest_sha256": sha256(raw),
                "derived_id": mod_id,
                "explicit_id": bool(manifest.get("id")),
                "entry": resolved_entry,
                "version": version,
                "permissions": permissions,
                "settings": manifest.get("settings", {}),
                "commands": manifest.get("commands", {}),
                "api": manifest.get("api", 1),
                "lobby": manifest.get("lobby", False),
                "decision": baseline["decision"] if baseline else None,
            }
        )

    for mod_id, folders in runtime_ids.items():
        if len(folders) > 1:
            errors.append(
                f"Duplicate derived identity: {mod_id}: {folders}"
            )

    if capture_folders != set(
        input_fixture["expected_capture_manifests"]
    ):
        errors.append("Controller-capture manifest set changed")

    if len(inventory) != fixture["expected_count"]:
        errors.append("Parsed manifest count is not 24")

    lua_files = []
    assets = []
    bundles = []
    candidates = []
    registrations = []
    providers = []
    consumers = []
    imports = []

    folded = defaultdict(list)

    for path in sorted(regular):
        folded[path.casefold()].append(path)

        suffix = PurePosixPath(path).suffix.lower()

        if suffix != ".lua":
            if suffix not in {".toml", ".md", ".txt"}:
                assets.append(regular[path])
            continue

        raw = read_blob(path)

        try:
            source = raw.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            errors.append(f"Lua decode failed: {path}: {exc}")
            continue

        basename = PurePosixPath(path).name
        is_bundle = basename.startswith("_m18_")

        lua_files.append(
            {
                "path": path,
                "bytes": len(raw),
                "sha256": sha256(raw),
                "bundle_candidate": is_bundle,
                "lines": len(source.splitlines()),
            }
        )

        if not is_bundle:
            scan_source(
                path,
                source,
                candidates,
                registrations,
                providers,
                consumers,
                imports,
            )
            continue

        matches = list(EMBEDDED.finditer(source))

        if not matches:
            warnings.append(
                f"Bundle requires manual parsing: {path}"
            )

        for match in matches:
            module = match.group(1)
            body = embedded_source(match.group(3))
            owner = PurePosixPath(path).parts[0]

            loose = str(
                PurePosixPath(owner)
                / (module.replace(".", "/") + ".lua")
            )

            comparison = "NO_MATCHING_LOOSE_FILE"

            if loose in regular:
                try:
                    loose_text = normalized_source(
                        read_blob(loose).decode("utf-8-sig")
                    )
                except UnicodeDecodeError:
                    comparison = "LOOSE_DECODE_FAILED"
                else:
                    comparison = (
                        "MATCH"
                        if loose_text == body
                        else "DIFFERENT"
                    )

            if comparison != "MATCH":
                warnings.append(
                    f"Bundle comparison {comparison}: {path}:{module}"
                )

            virtual_path = f"{path}::{module}"

            bundles.append(
                {
                    "bundle": path,
                    "module": module,
                    "loose_candidate": loose,
                    "comparison": comparison,
                    "sha256": sha256(body.encode("utf-8")),
                    "lines": len(body.splitlines()),
                }
            )

            scan_source(
                virtual_path,
                body,
                candidates,
                registrations,
                providers,
                consumers,
                imports,
            )

    for paths in folded.values():
        if len(paths) > 1:
            warnings.append(f"Case-fold collision: {paths}")

    declared = defaultdict(set)

    for mod in inventory:
        for command in mod["commands"]:
            declared[command.lower()].add(mod["folder"])

    registered = defaultdict(set)

    for item in registrations:
        owner = item["path"].split("/", 1)[0]
        registered[item["name"]].add(owner)

    command_report = {}

    for command in sorted(set(declared) | set(registered)):
        owners = declared[command] | registered[command]

        command_report[command] = {
            "manifest_owners": sorted(declared[command]),
            "source_candidates": sorted(registered[command]),
            "collision_candidate": len(owners) > 1,
        }

    for handler in input_fixture["verified_handlers"]:
        path = handler["path"]

        if path not in regular:
            errors.append(f"Missing known handler file: {path}")
            continue

        if not any(
            item["path"] == path
            and item["category"] == "gamepad_filter"
            for item in candidates
        ):
            errors.append(f"Known gamepad filter not detected: {path}")

    buffs = command_report.get("buffs", {})

    if not buffs.get("collision_candidate"):
        errors.append("Expected buffs collision was not detected")

    summary = {
        "schema": 1,
        "revision": commit,
        "expected_pin": PIN,
        "tracked_objects": len(tree),
        "manifest_count": len(inventory),
        "lua_file_count": len(lua_files),
        "asset_candidate_count": len(assets),
        "embedded_module_candidates": len(bundles),
        "requested_permission_counts": dict(permission_counts),
        "capture_folders": sorted(capture_folders),
        "candidate_counts": dict(
            Counter(item["category"] for item in candidates)
        ),
        "errors": errors,
        "warnings": warnings,
        "mechanical_checks_passed": not errors,
        "semantic_audit_complete": False,
        "lua_executed": False,
        "android_tested": False,
    }

    output.mkdir(parents=True, exist_ok=False)

    reports = {
        "summary.json": summary,
        "tree.json": tree,
        "manifests.json": inventory,
        "lua-files.json": lua_files,
        "assets.json": assets,
        "bundles.json": bundles,
        "source-candidates.json": candidates,
        "command-registrations.json": registrations,
        "commands.json": command_report,
        "providers.json": providers,
        "consumers.json": consumers,
        "imports.json": imports,
    }

    for filename, content in reports.items():
        write_json(output / filename, content)

    print(json.dumps(summary, indent=2, ensure_ascii=False))

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="XIHQ Vana Phase 0A static source collector"
    )

    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--xiv", type=Path)
    parser.add_argument("--out", type=Path)

    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0

    if args.xiv is None or args.out is None:
        parser.error("Supply --xiv and --out, or use --self-test")

    return audit(args.xiv.resolve(), args.out.resolve())


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, AssertionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)

#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A supplementary inventory verifier.

Requirements:
    Python 3.11+
    Git
    Existing Phase 0A generated report
    Existing Phase 0A regression fixtures

Optional:
    Lua 5.4 compiler executable for syntax validation.

The program does not execute any XIV mod Lua code.
It does not modify the XIV source repository.
It does not replace or modify the original collector report.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import tomllib
import zlib

from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath


PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

ROOT = Path(__file__).resolve().parents[1]

DEFAULT_REPORT = ROOT / "phase-0a-e698ed5-report"

FIXTURE = ROOT / "tests" / "regression" / "mod-identities.json"

INPUT_FIXTURE = (
    ROOT / "tests" / "regression" / "controller-inputs.json"
)

REPORT_FILES = (
    "summary.json",
    "tree.json",
    "manifests.json",
    "lua-files.json",
    "assets.json",
    "bundles.json",
    "source-candidates.json",
    "command-registrations.json",
    "commands.json",
    "providers.json",
    "consumers.json",
    "imports.json",
)

EXPECTED_COUNTS = {
    "tracked_objects": 4201,
    "manifest_count": 24,
    "lua_file_count": 230,
    "asset_candidate_count": 3937,
    "embedded_module_candidates": 125,
}

EXPECTED_PERMISSIONS = {
    "ui.native": 11,
    "actions": 10,
    "input.capture": 4,
    "automation": 1,
    "packets.read": 1,
}

EXPECTED_DIFFERENCES = {
    ("focus-target-xiv/_m18_01.lua", "src.xiv"),
    ("target-bar-xiv/_m18_10.lua", "src.xiv"),
    ("target-bar-xiv/_m18_11.lua", "src.combat"),
    ("target-bar-xiv/_m18_12.lua", "src.status_png"),
    ("xiv-party-list/_m18_02.lua", "src.status_png"),
}

EMBEDDED = re.compile(
    r"""\[\s*["']([^"']+)["']\s*\]\s*=\s*"""
    r"""\[(=*)\[(.*?)\]\2\]""",
    re.DOTALL,
)

STATUS_TABLE = re.compile(
    r"\blocal\s+ids\s*=\s*\{(.*?)\}",
    re.DOTALL,
)

STATUS_PAIR = re.compile(
    r"\[\s*(\d+)\s*\]\s*=\s*(\d+)"
)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj) -> None:
    path.write_text(
        json.dumps(
            obj,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            default=str,
        ) + "\n",
        encoding="utf-8",
    )


def git(repo: Path, *args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.decode("utf-8", errors="replace")
        )

    return result.stdout


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def embedded_body(text: str) -> str:
    text = normalize(text)

    if text.startswith("\n"):
        text = text[1:]

    return text


def parse_tree(repo: Path) -> list[dict]:
    raw = git(repo, "ls-tree", "-r", "-z", "-l", PIN)
    tree = []

    for record in raw.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()

        tree.append(
            {
                "path": raw_path.decode("utf-8"),
                "mode": mode.decode("ascii"),
                "kind": kind.decode("ascii"),
                "git_oid": oid.decode("ascii"),
                "bytes": (
                    int(size)
                    if size != b"-"
                    else None
                ),
            }
        )

    return tree


def indexed(
    rows: list[dict],
    key: str,
    description: str,
) -> dict[str, dict]:
    result = {}

    for row in rows:
        value = row[key]

        if value in result:
            raise ValueError(
                f"Duplicate {description}: {value}"
            )

        result[value] = row

    return result


def parse_status_table(source: str) -> dict[int, int]:
    match = STATUS_TABLE.search(source)

    if not match:
        raise ValueError("No supported local ids table")

    body = match.group(1)

    body = re.sub(r"--[^\n]*", "", body)

    result = {}

    for item in STATUS_PAIR.finditer(body):
        key = int(item.group(1))
        value = int(item.group(2))

        if key in result:
            raise ValueError(
                f"Duplicate status ID: {key}"
            )

        result[key] = value

    remainder = STATUS_PAIR.sub("", body)

    if remainder.strip(" \r\n\t,;"):
        raise ValueError(
            "Unsupported status table syntax"
        )

    if not result:
        raise ValueError("Empty status table")

    return result


def status_delta(
    embedded: dict[int, int],
    loose: dict[int, int],
) -> list[dict]:
    return [
        {
            "status": key,
            "embedded": embedded.get(key),
            "loose": loose.get(key),
        }
        for key in sorted(set(embedded) | set(loose))
        if embedded.get(key) != loose.get(key)
    ]


def png_structure(data: bytes) -> dict:
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("Invalid PNG signature")

    pos = len(PNG_SIGNATURE)
    width = None
    height = None
    chunks = 0
    idat_count = 0
    got_end = False

    while pos < len(data):
        if pos + 12 > len(data):
            raise ValueError("Truncated PNG chunk header")

        length = struct.unpack_from(">I", data, pos)[0]
        kind = data[pos + 4:pos + 8]

        end = pos + 12 + length

        if end > len(data):
            raise ValueError("Truncated PNG chunk body")

        payload = data[pos + 8:pos + 8 + length]

        expected_crc = struct.unpack_from(
            ">I",
            data,
            pos + 8 + length,
        )[0]

        actual_crc = zlib.crc32(kind)
        actual_crc = zlib.crc32(payload, actual_crc)
        actual_crc &= 0xFFFFFFFF

        if expected_crc != actual_crc:
            raise ValueError(
                f"PNG CRC failure: {kind!r}"
            )

        if chunks == 0 and kind != b"IHDR":
            raise ValueError("PNG first chunk is not IHDR")

        if kind == b"IHDR":
            if chunks != 0 or length != 13:
                raise ValueError("Invalid PNG IHDR")

            width, height = struct.unpack_from(
                ">II", payload, 0
            )

            if not width or not height:
                raise ValueError("Zero PNG dimension")

            if width > 0x7FFFFFFF or height > 0x7FFFFFFF:
                raise ValueError("Invalid PNG dimension")

        if kind == b"IDAT":
            idat_count += 1

        chunks += 1
        pos = end

        if kind == b"IEND":
            if length != 0:
                raise ValueError("Invalid PNG IEND")

            got_end = True
            break

    if not got_end:
        raise ValueError("PNG has no IEND")

    if not idat_count:
        raise ValueError("PNG has no IDAT")

    if pos != len(data):
        raise ValueError("Unexpected trailing PNG data")

    return {
        "width": width,
        "height": height,
        "chunks": chunks,
        "idat_chunks": idat_count,
        "structural_crc_pass": True,
        "pixel_decode_tested": False,
    }


def png_chunk(kind: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(kind + payload) & 0xFFFFFFFF

    return (
        struct.pack(">I", len(payload))
        + kind
        + payload
        + struct.pack(">I", crc)
    )


def self_test() -> None:
    source = (
        'return {\n'
        '["src.test"]=[=[\n'
        'return 42\n'
        ']=]\n'
        '}\n'
    )

    matches = list(EMBEDDED.finditer(source))

    if len(matches) != 1:
        raise AssertionError("Bundle extraction failure")

    if matches[0].group(1) != "src.test":
        raise AssertionError("Incorrect module name")

    if embedded_body(matches[0].group(3)) != "return 42\n":
        raise AssertionError("Incorrect embedded body")

    if embedded_body("\r\nabc\r\n") != "abc\n":
        raise AssertionError("Newline normalization failure")

    first = parse_status_table(
        "local ids = {[110]=215567,[111]=123}\n"
    )

    second = parse_status_table(
        "local ids = {[110]=214833,[111]=123,[294]=229047}\n"
    )

    expected = [
        {
            "status": 110,
            "embedded": 215567,
            "loose": 214833,
        },
        {
            "status": 294,
            "embedded": None,
            "loose": 229047,
        },
    ]

    if status_delta(first, second) != expected:
        raise AssertionError("Status-map delta failure")

    try:
        parse_status_table(
            "local ids = {[1]=100,[1]=200}"
        )
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Duplicate status ID was accepted"
        )

    png = (
        PNG_SIGNATURE
        + png_chunk(
            b"IHDR",
            struct.pack(
                ">IIBBBBB",
                1, 1, 8, 6, 0, 0, 0,
            ),
        )
        + png_chunk(
            b"IDAT",
            zlib.compress(b"\x00\x00\x00\x00\x00"),
        )
        + png_chunk(b"IEND", b"")
    )

    result = png_structure(png)

    if result["width"] != 1 or result["height"] != 1:
        raise AssertionError("PNG dimension failure")

    corrupted = bytearray(png)
    corrupted[-1] ^= 1

    try:
        png_structure(bytes(corrupted))
    except ValueError:
        pass
    else:
        raise AssertionError("Corrupt PNG was accepted")

    try:
        indexed(
            [{"path": "a"}, {"path": "a"}],
            "path",
            "test",
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate index accepted")

    print("PASS: supplementary verifier self-tests")


def load_reports(report: Path) -> dict:
    result = {}

    for filename in REPORT_FILES:
        path = report / filename

        if not path.is_file():
            raise ValueError(
                f"Missing generated report: {path}"
            )

        result[filename] = read_json(path)

    return result


def resolve_luac(command: str | None) -> str | None:
    if command is None:
        return None

    executable = shutil.which(command)

    if executable is None:
        raise ValueError(
            f"Lua compiler not found: {command}"
        )

    result = subprocess.run(
        [executable, "-v"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    version = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace")

    if result.returncode != 0:
        raise ValueError(
            f"Lua compiler version check failed: {version}"
        )

    if not re.search(r"\bLua 5\.4(?:\.|\s|$)", version):
        raise ValueError(
            f"Expected Lua 5.4 compiler, got: {version}"
        )

    return executable


def syntax_check(
    executable: str,
    source: bytes,
    label: str,
    temp: Path,
) -> dict:
    test_file = temp / "input.lua"
    test_file.write_bytes(source)

    result = subprocess.run(
        [executable, "-p", str(test_file)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    message = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace")

    message = message.replace(
        str(test_file), label
    )

    return {
        "path": label,
        "passed": result.returncode == 0,
        "message": message.strip(),
    }


def verify(
    repo: Path,
    report: Path,
    output: Path,
    luac_command: str | None,
) -> int:
    if output.exists():
        raise ValueError(
            "Output exists; select a new directory"
        )

    if output.is_relative_to(repo):
        raise ValueError(
            "Output cannot be inside the XIV repository"
        )

    if output.is_relative_to(report):
        raise ValueError(
            "Output cannot be inside the original report"
        )

    commit = git(
        repo,
        "rev-parse",
        "--verify",
        f"{PIN}^{{commit}}",
    ).decode("ascii").strip()

    if commit != PIN:
        raise ValueError(
            f"Wrong commit: {commit}"
        )

    reports = load_reports(report)
    primary = reports["summary.json"]

    if primary["revision"] != PIN:
        raise ValueError(
            "Original report revision mismatch"
        )

    if primary["schema"] != 1:
        raise ValueError(
            "Unsupported original report schema"
        )

    fixture = read_json(FIXTURE)
    input_fixture = read_json(INPUT_FIXTURE)

    if fixture["revision"] != PIN[:7]:
        raise ValueError(
            "Manifest fixture pin mismatch"
        )

    if input_fixture["revision"] != PIN[:7]:
        raise ValueError(
            "Controller fixture pin mismatch"
        )

    compiler = resolve_luac(luac_command)

    errors = []
    warnings = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    check(
        primary["mechanical_checks_passed"] is True,
        "Original collector did not pass",
    )

    check(
        primary["errors"] == [],
        "Original collector contains errors",
    )

    for key, value in EXPECTED_COUNTS.items():
        check(
            primary[key] == value,
            f"Unexpected original count: {key}",
        )

    actual_tree = parse_tree(repo)
    original_tree = reports["tree.json"]

    check(
        actual_tree == original_tree,
        "Original tree differs from full pinned Git tree",
    )

    check(
        len(actual_tree) == EXPECTED_COUNTS["tracked_objects"],
        "Tracked-object count mismatch",
    )

    tree = indexed(
        actual_tree,
        "path",
        "tracked path",
    )

    regular = {
        path: row
        for path, row in tree.items()
        if row["kind"] == "blob"
        and row["mode"] in {"100644", "100755"}
    }

    for path in sorted(set(tree) - set(regular)):
        errors.append(
            f"Non-regular tracked object: {path}"
        )

    blob_cache = {}

    def blob(path: str) -> bytes:
        record = regular[path]
        oid = record["git_oid"]

        if oid not in blob_cache:
            data = git(repo, "cat-file", "blob", oid)

            if len(data) != record["bytes"]:
                raise ValueError(
                    f"Blob size mismatch: {path}"
                )

            if len(oid) == 40:
                header = (
                    f"blob {len(data)}\0"
                ).encode("ascii")

                calculated = hashlib.sha1(
                    header + data
                ).hexdigest()

                if calculated != oid:
                    raise ValueError(
                        f"Git blob hash mismatch: {path}"
                    )

            blob_cache[oid] = data

        return blob_cache[oid]

    folded = defaultdict(list)

    for path in regular:
        folded[path.casefold()].append(path)

        parts = path.split("/")

        check(
            "\\" not in path,
            f"Backslash in tracked path: {path}",
        )

        check(
            not path.startswith("/")
            and all(
                part not in {"", ".", ".."}
                for part in parts
            ),
            f"Unsafe tracked path: {path}",
        )

    case_collisions = [
        sorted(paths)
        for paths in folded.values()
        if len(paths) > 1
    ]

    check(
        not case_collisions,
        "Case-folded tracked-path collision",
    )

    manifest_rows = indexed(
        reports["manifests.json"],
        "folder",
        "manifest folder",
    )

    fixture_rows = indexed(
        fixture["mods"],
        "folder",
        "fixture folder",
    )

    expected_manifest_paths = {
        f"{folder}/mod.toml"
        for folder in fixture_rows
    }

    actual_manifest_paths = {
        path
        for path in regular
        if PurePosixPath(path).name == "mod.toml"
    }

    check(
        actual_manifest_paths == expected_manifest_paths,
        "Pinned manifest set differs from fixture",
    )

    check(
        set(manifest_rows) == set(fixture_rows),
        "Generated manifest set differs from fixture",
    )

    permission_counts = Counter()
    empty_permissions = []
    capture = []
    command_owners = defaultdict(list)
    settings = {}
    packages = {}

    for folder, baseline in sorted(fixture_rows.items()):
        manifest_path = f"{folder}/mod.toml"

        if manifest_path not in regular:
            errors.append(
                f"Missing manifest: {manifest_path}"
            )
            continue

        source = blob(manifest_path)
        manifest = tomllib.loads(
            source.decode("utf-8-sig")
        )

        original = manifest_rows.get(folder)

        if original is None:
            errors.append(
                f"No report manifest for {folder}"
            )
            continue

        permissions = manifest.get("permissions", [])

        if (
            not isinstance(permissions, list)
            or not all(
                isinstance(item, str)
                for item in permissions
            )
        ):
            errors.append(
                f"Invalid permission list: {folder}"
            )
            continue

        check(
            len(permissions) == len(set(permissions)),
            f"Duplicate permission: {folder}",
        )

        permission_counts.update(permissions)

        if not permissions:
            empty_permissions.append(folder)

        if "input.capture" in permissions:
            capture.append(folder)

        check(
            sorted(permissions)
            == sorted(baseline["permissions"]),
            f"Fixture permission mismatch: {folder}",
        )

        check(
            original["permissions"] == permissions,
            f"Report permission mismatch: {folder}",
        )

        check(
            original["manifest_sha256"] == sha256(source),
            f"Manifest SHA-256 mismatch: {folder}",
        )

        version = manifest.get("version", "0.0.0")

        check(
            version == baseline["version"]
            and version == original["version"],
            f"Manifest version mismatch: {folder}",
        )

        mod_id = manifest.get("id") or folder

        check(
            mod_id == original["derived_id"],
            f"Derived ID mismatch: {folder}",
        )

        entry = manifest.get("entry", "init.lua")

        if not isinstance(entry, str):
            errors.append(
                f"Non-string entry point: {folder}"
            )
            continue

        entry_path = f"{folder}/{entry}"

        check(
            entry_path in regular,
            f"Missing entry point: {entry_path}",
        )

        check(
            entry_path == original["entry"],
            f"Entry point mismatch: {folder}",
        )

        declared_settings = manifest.get("settings", {})
        declared_commands = manifest.get("commands", {})

        check(
            declared_settings == original["settings"],
            f"Settings mismatch: {folder}",
        )

        check(
            declared_commands == original["commands"],
            f"Command declaration mismatch: {folder}",
        )

        settings[folder] = declared_settings

        for command in declared_commands:
            command_owners[command.lower()].append(folder)

        packages[folder] = {
            "id_from_repository": mod_id,
            "explicit_id": bool(manifest.get("id")),
            "version": version,
            "entry": entry_path,
            "permission_requests": permissions,
            "declared_settings": len(declared_settings),
            "declared_commands": len(declared_commands),
            "physical_lua": 0,
            "bundle_containers": 0,
            "embedded_bodies": 0,
            "shadowed_loose_candidates": 0,
            "asset_candidates": 0,
            "asset_bytes": 0,
            "runtime_identity_verified": False,
        }

    check(
        dict(permission_counts) == EXPECTED_PERMISSIONS,
        "Permission totals differ from corrected baseline",
    )

    check(
        dict(permission_counts)
        == primary["requested_permission_counts"],
        "Original permission total mismatch",
    )

    check(
        len(empty_permissions) == 5,
        "Expected five empty permission lists",
    )

    check(
        sorted(capture)
        == sorted(input_fixture["expected_capture_manifests"]),
        "Capture-permission ownership mismatch",
    )

    actual_lua = {
        path
        for path in regular
        if PurePosixPath(path).suffix.lower() == ".lua"
    }

    lua_report = indexed(
        reports["lua-files.json"],
        "path",
        "Lua report path",
    )

    check(
        actual_lua == set(lua_report),
        "Physical Lua inventory mismatch",
    )

    embedded = {}
    embedded_records = []
    source_text = {}
    syntax_results = []
    differences = []
    shadowed = set()
    bundle_containers = set()

    output.mkdir(parents=True, exist_ok=False)

    diff_dir = output / "bundle-diffs"
    diff_dir.mkdir()

    with tempfile.TemporaryDirectory(
        prefix="xihq-audit-"
    ) as directory:
        temporary = Path(directory)

        for path in sorted(actual_lua):
            raw = blob(path)
            source = raw.decode("utf-8-sig")
            source_text[path] = source

            folder = path.split("/", 1)[0]

            if folder in packages:
                packages[folder]["physical_lua"] += 1

            if path not in lua_report:
                errors.append(
                    f"Lua report missing: {path}"
                )
                continue

            record = lua_report[path]

            check(
                sha256(raw) == record["sha256"],
                f"Lua SHA-256 mismatch: {path}",
            )

            check(
                len(raw) == record["bytes"],
                f"Lua byte count mismatch: {path}",
            )

            check(
                len(source.splitlines()) == record["lines"],
                f"Lua line count mismatch: {path}",
            )

            if compiler:
                syntax_results.append(
                    syntax_check(
                        compiler,
                        raw,
                        path,
                        temporary,
                    )
                )

            if not PurePosixPath(path).name.startswith(
                "_m18_"
            ):
                continue

            bundle_containers.add(path)

            if folder in packages:
                packages[folder]["bundle_containers"] += 1

            matches = list(EMBEDDED.finditer(source))

            check(
                bool(matches),
                f"Unparsed M18 container: {path}",
            )

            for match in matches:
                module = match.group(1)
                body = embedded_body(match.group(3))

                if not re.fullmatch(
                    r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*",
                    module,
                ):
                    errors.append(
                        f"Unsupported module name: {module}"
                    )
                    continue

                key = (folder, module)

                if key in embedded:
                    errors.append(
                        f"Duplicate embedded module: {key}"
                    )
                    continue

                loose_path = (
                    f"{folder}/"
                    f"{module.replace('.', '/')}.lua"
                )

                virtual = f"{path}::{module}"

                embedded[key] = {
                    "body": body,
                    "bundle": path,
                    "loose": loose_path,
                    "virtual": virtual,
                }

                if folder in packages:
                    packages[folder]["embedded_bodies"] += 1

                if compiler:
                    syntax_results.append(
                        syntax_check(
                            compiler,
                            body.encode("utf-8"),
                            virtual,
                            temporary,
                        )
                    )

                comparison = "NO_MATCHING_LOOSE_FILE"
                loose_text = None

                if loose_path in regular:
                    shadowed.add(loose_path)

                    loose_text = normalize(
                        blob(loose_path).decode("utf-8-sig")
                    )

                    comparison = (
                        "MATCH"
                        if body == loose_text
                        else "DIFFERENT"
                    )

                row = {
                    "bundle": path,
                    "module": module,
                    "loose_candidate": loose_path,
                    "comparison": comparison,
                    "sha256": sha256(body.encode("utf-8")),
                    "lines": len(body.splitlines()),
                }

                embedded_records.append(row)

                if comparison == "DIFFERENT":
                    name = (
                        path.replace("/", "__")
                        + "__"
                        + module
                        + ".diff"
                    )

                    diff_path = diff_dir / name

                    unified = difflib.unified_diff(
                        body.splitlines(keepends=True),
                        loose_text.splitlines(keepends=True),
                        fromfile=virtual,
                        tofile=loose_path,
                    )

                    diff_path.write_text(
                        "".join(unified),
                        encoding="utf-8",
                    )

                    differences.append(
                        {
                            **row,
                            "loose_sha256": sha256(
                                loose_text.encode("utf-8")
                            ),
                            "diff": (
                                "bundle-diffs/" + name
                            ),
                            "automatic_repair_allowed": False,
                        }
                    )

                elif comparison != "MATCH":
                    errors.append(
                        f"Missing loose mapping: {virtual}"
                    )

    for path in shadowed:
        folder = path.split("/", 1)[0]

        if folder in packages:
            packages[folder][
                "shadowed_loose_candidates"
            ] += 1

    check(
        embedded_records == reports["bundles.json"],
        "Embedded inventory differs from original report",
    )

    check(
        len(embedded_records)
        == EXPECTED_COUNTS["embedded_module_candidates"],
        "Embedded module count mismatch",
    )

    actual_differences = {
        (row["bundle"], row["module"])
        for row in differences
    }

    check(
        actual_differences == EXPECTED_DIFFERENCES,
        "Unexpected M18 discrepancy set",
    )

    if compiler:
        for result in syntax_results:
            if not result["passed"]:
                errors.append(
                    f"Lua syntax failed: {result['path']}"
                )
    else:
        warnings.append(
            "Lua syntax not checked; supply --luac"
        )

    actual_assets = {
        path
        for path in regular
        if PurePosixPath(path).suffix.lower()
        not in {".lua", ".toml", ".md", ".txt"}
    }

    original_assets = indexed(
        reports["assets.json"],
        "path",
        "asset report path",
    )

    check(
        actual_assets == set(original_assets),
        "Asset candidate inventory mismatch",
    )

    asset_records = []
    duplicate_assets = defaultdict(list)
    extension_counts = Counter()
    extension_bytes = Counter()
    png_dimensions = Counter()
    png_failures = []

    for path in sorted(actual_assets):
        row = regular[path]

        check(
            original_assets.get(path) == row,
            f"Asset metadata mismatch: {path}",
        )

        data = blob(path)
        extension = PurePosixPath(path).suffix.lower()
        folder = path.split("/", 1)[0]

        extension_counts[extension] += 1
        extension_bytes[extension] += len(data)

        if folder in packages:
            packages[folder]["asset_candidates"] += 1
            packages[folder]["asset_bytes"] += len(data)

        digest = sha256(data)
        duplicate_assets[digest].append(path)

        item = {
            "path": path,
            "bytes": len(data),
            "git_oid": row["git_oid"],
            "sha256": digest,
            "extension": extension,
        }

        if len(data) == 0:
            errors.append(f"Empty asset candidate: {path}")

        if data.startswith(
            b"version https://git-lfs.github.com/spec/v1"
        ):
            errors.append(
                f"Unresolved Git LFS pointer: {path}"
            )

        if extension == ".png":
            try:
                info = png_structure(data)

                item["png"] = info

                dimension = (
                    f"{info['width']}x{info['height']}"
                )

                png_dimensions[dimension] += 1

            except ValueError as exc:
                png_failures.append(
                    {
                        "path": path,
                        "error": str(exc),
                    }
                )

                errors.append(
                    f"PNG validation failure: {path}: {exc}"
                )

        asset_records.append(item)

    duplicate_groups = [
        {
            "sha256": digest,
            "paths": sorted(paths),
            "copies": len(paths),
            "bytes_per_copy": regular[paths[0]]["bytes"],
        }
        for digest, paths in sorted(
            duplicate_assets.items()
        )
        if len(paths) > 1
    ]

    status_reports = []

    for key, item in sorted(embedded.items()):
        folder, module = key

        if module != "src.status_png":
            continue

        loose_path = item["loose"]

        if loose_path not in source_text:
            errors.append(
                f"Missing status source: {loose_path}"
            )
            continue

        try:
            embedded_map = parse_status_table(
                item["body"]
            )

            loose_map = parse_status_table(
                source_text[loose_path]
            )

        except ValueError as exc:
            warnings.append(
                f"Status mapping needs manual review: "
                f"{folder}: {exc}"
            )
            continue

        delta = status_delta(
            embedded_map, loose_map
        )

        missing_embedded = []
        missing_loose = []

        for icon in sorted(set(embedded_map.values())):
            path = f"{folder}/img/status/{icon}.png"

            if path not in actual_assets:
                missing_embedded.append(path)

        for icon in sorted(set(loose_map.values())):
            path = f"{folder}/img/status/{icon}.png"

            if path not in actual_assets:
                missing_loose.append(path)

        if missing_embedded:
            errors.append(
                f"Missing embedded status assets: {folder}"
            )

        if missing_loose:
            warnings.append(
                f"Missing loose status assets: {folder}"
            )

        if folder == "xiv-party-list":
            expected = [
                {
                    "status": 110,
                    "embedded": 215567,
                    "loose": 214833,
                },
                {
                    "status": 294,
                    "embedded": None,
                    "loose": 229047,
                },
            ]

            for expected_row in expected:
                check(
                    expected_row in delta,
                    "Party status discrepancy not reproduced: "
                    + str(expected_row["status"]),
                )

        if folder == "target-bar-xiv":
            check(
                embedded_map.get(217) == 215431,
                "Target status 217 baseline mismatch",
            )

        status_reports.append(
            {
                "folder": folder,
                "bundle": item["bundle"],
                "loose": loose_path,
                "embedded_map_entries": len(embedded_map),
                "loose_map_entries": len(loose_map),
                "differences": delta,
                "missing_embedded_assets": missing_embedded,
                "missing_loose_assets": missing_loose,
                "dynamic_lookup_audited": False,
            }
        )

    status_folders = {
        row["folder"] for row in status_reports
    }

    check(
        {"target-bar-xiv", "xiv-party-list"}
        <= status_folders,
        "Required status-map comparisons incomplete",
    )

    known_virtual = {
        item["virtual"]
        for item in embedded.values()
    }

    candidate_groups = defaultdict(Counter)
    grouped_candidates = []

    candidates = reports["source-candidates.json"]

    for item in candidates:
        path = item["path"]

        if path in known_virtual:
            classification = "EMBEDDED_BODY"

        elif path in shadowed:
            classification = "SHADOWED_LOOSE_CANDIDATE"

        elif path in bundle_containers:
            classification = "BUNDLE_CONTAINER"

        elif path in actual_lua:
            classification = "ORDINARY_PHYSICAL_LUA"

        else:
            classification = "UNKNOWN_SOURCE"
            errors.append(
                f"Unknown candidate source: {path}"
            )

        candidate_groups[classification][
            item["category"]
        ] += 1

        grouped_candidates.append(
            {
                **item,
                "source_class": classification,
                "runtime_registration_verified": False,
            }
        )

    check(
        dict(Counter(
            item["category"]
            for item in candidates
        )) == primary["candidate_counts"],
        "Original candidate category counts mismatch",
    )

    allowed_source_paths = (
        actual_lua | known_virtual
    )

    for filename in (
        "command-registrations.json",
        "providers.json",
        "consumers.json",
        "imports.json",
    ):
        for row in reports[filename]:
            check(
                row["path"] in allowed_source_paths,
                f"Unknown source in {filename}: "
                f"{row['path']}",
            )

    declared = {
        name: sorted(owners)
        for name, owners in sorted(command_owners.items())
    }

    for name, owners in declared.items():
        original = reports["commands.json"].get(name)

        check(
            original is not None
            and original["manifest_owners"] == owners,
            f"Declared command ownership mismatch: {name}",
        )

    command_collision = reports["commands.json"].get(
        "buffs", {}
    )

    check(
        set(command_collision.get("manifest_owners", []))
        == {"xiv-spell-groups", "xiv-rdm-buffs"},
        "Expected buffs manifest collision missing",
    )

    check(
        set(command_collision.get("source_candidates", []))
        == {"xiv-spell-groups", "xiv-rdm-buffs"},
        "Expected buffs source collision missing",
    )

    report_hashes = {
        name: sha256((report / name).read_bytes())
        for name in REPORT_FILES
    }

    summary = {
        "schema": 1,
        "project": "xihq-vana",
        "phase": "0A",
        "part": "2A",
        "revision": PIN,
        "reports_parsed": len(reports),
        "tracked_objects": len(tree),
        "manifest_count": len(manifest_rows),
        "physical_lua_files": len(actual_lua),
        "bundle_containers": len(bundle_containers),
        "embedded_module_candidates": len(embedded),
        "shadowed_loose_candidates": len(shadowed),
        "bundle_differences": len(differences),
        "asset_candidates": len(actual_assets),
        "asset_bytes": sum(extension_bytes.values()),
        "asset_extension_counts": dict(extension_counts),
        "asset_extension_bytes": dict(extension_bytes),
        "png_dimensions": dict(png_dimensions),
        "png_structural_failures": len(png_failures),
        "duplicate_asset_groups": len(duplicate_groups),
        "permission_counts": dict(permission_counts),
        "empty_permission_folders": empty_permissions,
        "capture_folders": sorted(capture),
        "candidate_source_classes": {
            key: dict(value)
            for key, value in candidate_groups.items()
        },
        "lua_compiler": compiler,
        "lua_syntax_checks": len(syntax_results),
        "lua_syntax_passed": (
            all(row["passed"] for row in syntax_results)
            if compiler
            else None
        ),
        "mechanical_checks_passed": not errors,
        "semantic_audit_complete": False,
        "lua_mod_code_executed": False,
        "android_tested": False,
        "archive_created": False,
        "errors": errors,
        "warnings": warnings,
    }

    write_json(output / "summary.json", summary)

    write_json(
        output / "original-report-sha256.json",
        report_hashes,
    )

    write_json(
        output / "package-inventory.json",
        packages,
    )

    write_json(
        output / "manifest-settings.json",
        settings,
    )

    write_json(
        output / "declared-commands.json",
        declared,
    )

    write_json(
        output / "bundle-comparisons.json",
        embedded_records,
    )

    write_json(
        output / "bundle-differences.json",
        differences,
    )

    write_json(
        output / "status-map-differences.json",
        status_reports,
    )

    write_json(
        output / "asset-integrity.json",
        asset_records,
    )

    write_json(
        output / "duplicate-assets.json",
        duplicate_groups,
    )

    write_json(
        output / "png-failures.json",
        png_failures,
    )

    write_json(
        output / "case-collisions.json",
        case_collisions,
    )

    write_json(
        output / "classified-candidates.json",
        grouped_candidates,
    )

    write_json(
        output / "lua-syntax.json",
        syntax_results,
    )

    print(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
            sort_keys=True,
        )
    )

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Supplementary XIHQ Vana Phase 0A verifier"
        )
    )

    parser.add_argument(
        "--self-test",
        action="store_true",
    )

    parser.add_argument(
        "--xiv",
        type=Path,
        help="Local Git clone of the XIV collection",
    )

    parser.add_argument(
        "--report",
        type=Path,
        default=DEFAULT_REPORT,
        help="Original Phase 0A collector report",
    )

    parser.add_argument(
        "--out",
        type=Path,
        help="New output directory",
    )

    parser.add_argument(
        "--luac",
        help="Optional Lua 5.4 compiler executable",
    )

    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0

    if args.xiv is None or args.out is None:
        parser.error(
            "Supply --xiv and --out, or --self-test"
        )

    return verify(
        args.xiv.resolve(),
        args.report.resolve(),
        args.out.resolve(),
        args.luac,
    )


if __name__ == "__main__":
    try:
        sys.exit(main())

    except (
        OSError,
        ValueError,
        RuntimeError,
        AssertionError,
        KeyError,
        TypeError,
        UnicodeError,
    ) as exc:
        print(
            f"ERROR: {exc}",
            file=sys.stderr,
        )
        sys.exit(2)

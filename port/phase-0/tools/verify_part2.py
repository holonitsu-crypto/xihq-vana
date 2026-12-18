#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A Part 2 offline verification.

Requirements:
    Python 3.11+
    Git
    Existing audit.py beside this file
    Existing Part 1 report
    Existing regression fixtures

Optional:
    Lua 5.4 compiler, supplied with --luac

This program never executes the mod Lua sources.
It never writes into the XIV source repository.
It refuses to overwrite an existing output directory.

A successful run establishes only the implemented mechanical checks.
It does not certify semantic completeness or Android compatibility.
"""

from __future__ import annotations

import argparse
import binascii
import collections
import difflib
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
import tomllib
import unicodedata

import audit


ROOT = Path(__file__).resolve().parents[1]

PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

DEFAULT_REPORT = ROOT / "phase-0a-e698ed5-report"

DIVERGENCES = (
    ROOT / "tests" / "regression" / "bundle-divergences.json"
)

IDENTITIES = ROOT / "tests" / "regression" / "mod-identities.json"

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

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"

STATUS_IDS = re.compile(
    r"\blocal\s+ids\s*=\s*\{(.*?)\}",
    re.DOTALL,
)

STATUS_PAIR = re.compile(
    r"\[\s*(\d+)\s*\]\s*=\s*(\d+)"
)

LIST_PATTERN = {
    name: re.compile(
        rf"\blocal\s+{name}\s*=\s*\{{(.*?)\}}",
        re.DOTALL,
    )
    for name in ("chunks", "imports")
}

QUOTED_VALUE = re.compile(
    r"""["']([^"']+)["']"""
)

REQUIRE_LITERAL = re.compile(
    r"""\brequire\s*(?:\(\s*)?["']([^"']+)["']"""
)

ASSET_LITERAL = re.compile(
    r"""["']([^"'\r\n]+\.(?:png|jpg|jpeg|webp|bmp|dds|ttf|otf|wav|ogg))["']""",
    re.IGNORECASE,
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json(path: Path, value) -> None:
    path.write_text(
        json.dumps(
            value,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            default=str,
        ) + "\n",
        encoding="utf-8",
    )


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(repo: Path, *args: str) -> bytes:
    environment = os.environ.copy()
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    environment["GIT_OPTIONAL_LOCKS"] = "0"

    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=environment,
        check=False,
    )

    if result.returncode:
        raise RuntimeError(
            result.stderr.decode("utf-8", errors="replace")
        )

    return result.stdout


def git_tree(repo: Path) -> list[dict]:
    resolved = git(
        repo,
        "rev-parse",
        "--verify",
        PIN + "^{commit}",
    ).decode("ascii").strip()

    require(resolved == PIN, "Pinned commit mismatch")

    raw = git(repo, "ls-tree", "-r", "-z", "-l", PIN)
    result = []

    for record in raw.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()

        result.append({
            "path": raw_path.decode("utf-8"),
            "mode": mode.decode("ascii"),
            "kind": kind.decode("ascii"),
            "git_oid": oid.decode("ascii"),
            "bytes": int(size) if size != b"-" else None,
        })

    return result


def read_git_blobs(repo: Path, entries: list[dict]):
    environment = os.environ.copy()
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    environment["GIT_OPTIONAL_LOCKS"] = "0"

    process = subprocess.Popen(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        env=environment,
    )

    if process.stdin is None or process.stdout is None:
        process.kill()
        process.wait()
        raise RuntimeError("Unable to initialize Git blob reader")

    try:
        for item in entries:
            oid = item["git_oid"]

            process.stdin.write(oid.encode("ascii") + b"\n")
            process.stdin.flush()

            response = process.stdout.readline().strip().split()

            require(
                len(response) == 3,
                f"Invalid Git blob response for {item['path']}",
            )

            actual_oid, kind, size = response

            require(
                actual_oid.decode("ascii") == oid,
                f"Git object ID mismatch for {item['path']}",
            )

            require(
                kind == b"blob",
                f"Expected blob for {item['path']}",
            )

            length = int(size)
            payload = process.stdout.read(length)
            terminator = process.stdout.read(1)

            require(
                len(payload) == length and terminator == b"\n",
                f"Truncated Git blob: {item['path']}",
            )

            require(
                length == item["bytes"],
                f"Git size mismatch: {item['path']}",
            )

            git_header = b"blob " + str(length).encode("ascii") + b"\0"

            actual_hash = hashlib.sha1(
                git_header + payload
            ).hexdigest()

            require(
                actual_hash == oid,
                f"Git content hash mismatch: {item['path']}",
            )

            yield item["path"], payload

        process.stdin.close()
        return_code = process.wait(timeout=30)

        require(
            return_code == 0,
            f"Git batch reader exited with {return_code}",
        )

    finally:
        if process.poll() is None:
            process.kill()
            process.wait()

        if not process.stdin.closed:
            process.stdin.close()

        process.stdout.close()


def safe_path(path: str) -> bool:
    if not path:
        return False

    if "\\" in path or "\0" in path:
        return False

    if path.startswith("/") or re.match(r"^[A-Za-z]:", path):
        return False

    parts = path.split("/")

    if any(part in {"", ".", ".."} for part in parts):
        return False

    if any(any(ord(c) < 32 for c in part) for part in parts):
        return False

    return True


def png_structure(data: bytes) -> dict:
    require(
        data.startswith(PNG_SIGNATURE),
        "Invalid PNG signature",
    )

    offset = len(PNG_SIGNATURE)
    chunks = 0
    header = None
    saw_idat = False
    saw_iend = False

    while offset < len(data):
        require(
            offset + 12 <= len(data),
            "Truncated PNG chunk header",
        )

        length = struct.unpack_from(">I", data, offset)[0]
        chunk_type = data[offset + 4:offset + 8]

        start = offset + 8
        end = start + length

        require(
            end + 4 <= len(data),
            "Truncated PNG chunk payload",
        )

        payload = data[start:end]
        expected_crc = struct.unpack_from(">I", data, end)[0]

        calculated_crc = binascii.crc32(chunk_type)
        calculated_crc = binascii.crc32(
            payload,
            calculated_crc,
        ) & 0xFFFFFFFF

        require(
            expected_crc == calculated_crc,
            f"PNG CRC mismatch in {chunk_type!r}",
        )

        if chunks == 0:
            require(
                chunk_type == b"IHDR",
                "PNG does not begin with IHDR",
            )

        if chunk_type == b"IHDR":
            require(header is None, "Duplicate PNG IHDR")
            require(length == 13, "Invalid PNG IHDR size")

            (
                width,
                height,
                bit_depth,
                colour_type,
                compression,
                filtering,
                interlace,
            ) = struct.unpack(">IIBBBBB", payload)

            require(
                0 < width <= 2147483647,
                "Invalid PNG width",
            )

            require(
                0 < height <= 2147483647,
                "Invalid PNG height",
            )

            allowed_depths = {
                0: {1, 2, 4, 8, 16},
                2: {8, 16},
                3: {1, 2, 4, 8},
                4: {8, 16},
                6: {8, 16},
            }

            require(
                colour_type in allowed_depths
                and bit_depth in allowed_depths[colour_type],
                "Invalid PNG colour/depth combination",
            )

            require(
                compression == 0
                and filtering == 0
                and interlace in {0, 1},
                "Invalid PNG header options",
            )

            header = {
                "width": width,
                "height": height,
                "bit_depth": bit_depth,
                "colour_type": colour_type,
                "interlace": interlace,
                "rgba8_estimate_bytes": width * height * 4,
            }

        elif chunk_type == b"IDAT":
            saw_idat = True

        elif chunk_type == b"IEND":
            require(length == 0, "Invalid PNG IEND length")
            saw_iend = True

        chunks += 1
        offset = end + 4

        if saw_iend:
            break

    require(header is not None, "Missing PNG IHDR")
    require(saw_idat, "Missing PNG IDAT")
    require(saw_iend, "Missing PNG IEND")
    require(offset == len(data), "Unexpected bytes after PNG IEND")

    header["chunk_count"] = chunks
    header["structure_checked"] = True
    header["pixels_decoded"] = False

    return header


def parse_status_ids(text: str) -> dict[int, int]:
    match = STATUS_IDS.search(text)

    require(
        match is not None,
        "Missing status ID table",
    )

    result = {}

    for key, value in STATUS_PAIR.findall(match.group(1)):
        identifier = int(key)

        require(
            identifier not in result,
            f"Duplicate status ID {identifier}",
        )

        result[identifier] = int(value)

    require(bool(result), "Empty status ID table")

    return result


def parse_string_list(text: str, name: str):
    match = LIST_PATTERN[name].search(text)

    if match is None:
        return None

    return QUOTED_VALUE.findall(match.group(1))


def check_luac(executable: str) -> str:
    result = subprocess.run(
        [executable, "-v"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    version = (
        result.stdout + result.stderr
    ).decode("utf-8", errors="replace").strip()

    require(
        result.returncode == 0
        and re.search(r"\bLua 5\.4(?:\.|\s|$)", version) is not None,
        f"Expected a Lua 5.4 compiler, received: {version}",
    )

    return version


def lua_syntax(executable: str, source: bytes) -> dict:
    result = subprocess.run(
        [executable, "-p", "-"],
        input=source,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=30,
    )

    return {
        "passed": result.returncode == 0,
        "stderr": result.stderr.decode(
            "utf-8",
            errors="replace",
        ).strip(),
    }


def unique_index(rows: list[dict], key: str) -> dict:
    result = {}

    for row in rows:
        value = row[key]

        require(
            value not in result,
            f"Duplicate report key {key}: {value}",
        )

        result[value] = row

    return result


def synthetic_png_chunk(name: bytes, payload: bytes) -> bytes:
    crc = binascii.crc32(name)
    crc = binascii.crc32(payload, crc) & 0xFFFFFFFF

    return (
        struct.pack(">I", len(payload))
        + name
        + payload
        + struct.pack(">I", crc)
    )


def self_test() -> None:
    import zlib

    require(safe_path("example/img/a.png"), "Safe path rejected")
    require(not safe_path("../a.png"), "Traversal accepted")
    require(not safe_path("/a.png"), "Absolute path accepted")
    require(not safe_path("C:/a.png"), "Drive path accepted")
    require(not safe_path("a\\b.png"), "Backslash accepted")

    test_png = (
        PNG_SIGNATURE
        + synthetic_png_chunk(
            b"IHDR",
            struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
        )
        + synthetic_png_chunk(
            b"IDAT",
            zlib.compress(b"\x00\x00\x00\x00\x00"),
        )
        + synthetic_png_chunk(b"IEND", b"")
    )

    info = png_structure(test_png)

    require(
        info["width"] == 1 and info["height"] == 1,
        "PNG dimensions incorrect",
    )

    invalid_png = bytearray(test_png)
    invalid_png[-1] ^= 1

    try:
        png_structure(bytes(invalid_png))
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid PNG CRC accepted")

    status = parse_status_ids(
        "local ids = { [110]=215567, [217]=215431 }"
    )

    require(
        status == {110: 215567, 217: 215431},
        "Status mapping parser failed",
    )

    sample = (
        'return {\n'
        '["src.sample"]=[=[\n'
        'return true\n'
        ']=]\n'
        '}\n'
    )

    matches = list(audit.EMBEDDED.finditer(sample))

    require(len(matches) == 1, "Module extraction failed")

    require(
        audit.embedded_source(matches[0].group(3))
        == "return true\n",
        "Embedded normalization failed",
    )

    require(
        parse_string_list(
            'local chunks={"_m18_00","_m18_01"}',
            "chunks",
        ) == ["_m18_00", "_m18_01"],
        "Chunk-list parser failed",
    )

    baseline = load_json(DIVERGENCES)

    require(
        baseline["revision"] == PIN,
        "Unexpected divergence fixture revision",
    )

    require(
        len(baseline["differences"]) == 5,
        "Expected exactly five protected divergences",
    )

    identities = load_json(IDENTITIES)

    permissions = collections.Counter(
        permission
        for mod in identities["mods"]
        for permission in mod["permissions"]
    )

    require(
        dict(permissions) == EXPECTED_PERMISSIONS,
        "Permission baseline changed",
    )

    print("PASS: Part 2 validator self-tests")


def verify(
    repo: Path,
    existing: Path,
    output: Path,
    luac: str | None,
) -> int:
    require(repo.is_dir(), "Source repository not found")
    require(existing.is_dir(), "Part 1 report not found")

    require(
        not output.exists(),
        "Output directory already exists",
    )

    for protected in (repo, existing, ROOT):
        require(
            not output.is_relative_to(protected),
            f"Output must be outside {protected}",
        )

    baseline = load_json(DIVERGENCES)
    fixture = load_json(IDENTITIES)

    require(
        baseline["revision"] == PIN,
        "Wrong divergence fixture revision",
    )

    require(
        fixture["revision"] == PIN[:7],
        "Wrong identity fixture revision",
    )

    reports = {}

    for filename in REPORT_FILES:
        path = existing / filename

        require(
            path.is_file(),
            f"Missing Part 1 report: {filename}",
        )

        reports[filename] = load_json(path)

    previous = reports["summary.json"]

    require(
        previous["revision"] == PIN,
        "Part 1 report revision mismatch",
    )

    require(
        previous["mechanical_checks_passed"] is True,
        "Part 1 collector reported failure",
    )

    for key, value in EXPECTED_COUNTS.items():
        require(
            previous[key] == value,
            f"Unexpected Part 1 {key}: {previous[key]}",
        )

    require(
        previous["requested_permission_counts"]
        == EXPECTED_PERMISSIONS,
        "Part 1 permission counts changed",
    )

    compiler_version = check_luac(luac) if luac else None

    tree = git_tree(repo)

    require(
        tree == reports["tree.json"],
        "Pinned Git tree differs from Part 1 tree.json",
    )

    output.mkdir(parents=True, exist_ok=False)
    diffs_dir = output / "diffs"
    diffs_dir.mkdir()

    errors = []
    warnings = []

    regular = {
        item["path"]: item
        for item in tree
        if item["kind"] == "blob"
        and item["mode"] in {"100644", "100755"}
    }

    for item in tree:
        if item["path"] not in regular:
            errors.append(
                f"Non-regular tracked object: {item['path']}"
            )

    report_assets = unique_index(
        reports["assets.json"],
        "path",
    )

    report_lua = unique_index(
        reports["lua-files.json"],
        "path",
    )

    report_manifests = unique_index(
        reports["manifests.json"],
        "folder",
    )

    expected_mods = unique_index(
        fixture["mods"],
        "folder",
    )

    folded = collections.defaultdict(list)

    for path in regular:
        if not safe_path(path):
            errors.append(f"Unsafe tracked path: {path}")

        normalized = unicodedata.normalize("NFC", path).casefold()
        folded[normalized].append(path)

    collisions = [
        paths for paths in folded.values() if len(paths) > 1
    ]

    for paths in collisions:
        errors.append(f"Normalized path collision: {paths}")

    all_files = []
    asset_rows = []
    remaining = []
    physical_sources = {}
    manifests = {}
    syntax_results = []
    owner_totals = collections.defaultdict(
        lambda: {
            "files": 0,
            "bytes": 0,
            "lua": 0,
            "assets": 0,
            "png": 0,
            "asset_bytes": 0,
        }
    )

    for path, raw in read_git_blobs(
        repo,
        list(regular.values()),
    ):
        owner = path.split("/", 1)[0] if "/" in path else "(root)"
        suffix = PurePosixPath(path).suffix.lower()

        record = {
            "path": path,
            "bytes": len(raw),
            "sha256": sha256(raw),
            "git_oid": regular[path]["git_oid"],
            "extension": suffix,
        }

        all_files.append(record)

        totals = owner_totals[owner]
        totals["files"] += 1
        totals["bytes"] += len(raw)

        if raw.startswith(LFS_PREFIX):
            errors.append(f"Git LFS pointer payload: {path}")

        if path.endswith("/mod.toml") or path == "mod.toml":
            try:
                manifest = tomllib.loads(
                    raw.decode("utf-8-sig")
                )
            except (UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
                errors.append(f"Manifest decode: {path}: {exc}")
                continue

            folder = str(PurePosixPath(path).parent)
            entry = manifest.get("entry", "init.lua")
            mod_id = manifest.get("id") or PurePosixPath(folder).name

            if folder in manifests:
                errors.append(f"Duplicate manifest: {folder}")

            manifests[folder] = {
                "folder": folder,
                "id": mod_id,
                "explicit_id": bool(manifest.get("id")),
                "entry": entry,
                "version": manifest.get("version", "0.0.0"),
                "api": manifest.get("api", 1),
                "permissions": manifest.get("permissions", []),
                "settings": manifest.get("settings", {}),
                "commands": manifest.get("commands", {}),
                "lobby": manifest.get("lobby", False),
                "sha256": record["sha256"],
            }

            if not isinstance(entry, str) or not safe_path(entry):
                errors.append(f"Unsafe entry: {path}: {entry!r}")
                continue

            full_entry = f"{folder}/{entry}"

            if full_entry not in regular:
                errors.append(f"Missing entry file: {full_entry}")

            if folder not in report_manifests:
                errors.append(f"Unreported manifest: {folder}")
                continue

            old = report_manifests[folder]

            comparisons = {
                "manifest_sha256": record["sha256"],
                "derived_id": mod_id,
                "entry": full_entry,
                "permissions": manifest.get("permissions", []),
                "settings": manifest.get("settings", {}),
                "commands": manifest.get("commands", {}),
                "version": manifest.get("version", "0.0.0"),
                "api": manifest.get("api", 1),
                "lobby": manifest.get("lobby", False),
            }

            for key, value in comparisons.items():
                if old.get(key) != value:
                    errors.append(
                        f"Manifest report mismatch: {folder}:{key}"
                    )

            if folder not in expected_mods:
                errors.append(f"Unexpected mod folder: {folder}")
                continue

            expected = expected_mods[folder]

            if manifest.get("version", "0.0.0") != expected["version"]:
                errors.append(f"Version changed: {folder}")

            if sorted(manifest.get("permissions", [])) != sorted(
                expected["permissions"]
            ):
                errors.append(f"Permissions changed: {folder}")

            api_version = manifest.get("api", 1)

            if type(api_version) is not int or not 0 <= api_version <= 1:
                errors.append(
                    f"Unsupported manifest API: {folder}:{api_version}"
                )

        elif suffix == ".lua":
            totals["lua"] += 1

            if path not in report_lua:
                errors.append(f"Unreported Lua file: {path}")
            else:
                old = report_lua[path]

                if (
                    old["sha256"] != record["sha256"]
                    or old["bytes"] != len(raw)
                ):
                    errors.append(f"Lua report mismatch: {path}")

            try:
                physical_sources[path] = raw.decode("utf-8-sig")
            except UnicodeDecodeError as exc:
                errors.append(f"Lua source decode: {path}: {exc}")
                continue

            if luac:
                check = lua_syntax(luac, raw)
                check["path"] = path
                check["representation"] = "physical"
                syntax_results.append(check)

                if not check["passed"]:
                    errors.append(f"Lua syntax failure: {path}")

        elif suffix not in {".toml", ".md", ".txt"}:
            totals["assets"] += 1
            totals["asset_bytes"] += len(raw)

            asset_record = dict(record)

            if path not in report_assets:
                errors.append(f"Unreported asset: {path}")
            elif report_assets[path] != regular[path]:
                errors.append(f"Asset report mismatch: {path}")

            if not raw:
                errors.append(f"Empty asset candidate: {path}")

            if suffix == ".png":
                totals["png"] += 1

                try:
                    asset_record["png"] = png_structure(raw)
                except ValueError as exc:
                    errors.append(f"PNG structure: {path}: {exc}")
                    asset_record["png_error"] = str(exc)
            else:
                asset_record["content_validation"] = "VERIFY"

            asset_rows.append(asset_record)

        else:
            remaining.append(record)

    if set(report_lua) != set(physical_sources):
        errors.append("Physical Lua inventory disagreement")

    if set(report_assets) != {
        row["path"] for row in asset_rows
    }:
        errors.append("Asset inventory disagreement")

    if set(manifests) != set(expected_mods):
        errors.append("Expected mod-folder inventory disagreement")

    if set(manifests) != set(report_manifests):
        errors.append("Manifest report inventory disagreement")

    permissions = collections.Counter(
        permission
        for manifest in manifests.values()
        for permission in manifest["permissions"]
    )

    if dict(permissions) != EXPECTED_PERMISSIONS:
        errors.append("Permission count disagreement")

    no_permissions = sorted(
        owner
        for owner, manifest in manifests.items()
        if not manifest["permissions"]
    )

    if len(no_permissions) != 5:
        errors.append("Expected five unprivileged manifests")

    embedded_rows = []
    embedded_sources = {}
    by_owner = collections.defaultdict(dict)
    actual_differences = set()

    expected_differences = {
        (item["bundle"], item["module"]): item
        for item in baseline["differences"]
    }

    previous_bundles = {
        (item["bundle"], item["module"]): item
        for item in reports["bundles.json"]
    }

    if len(previous_bundles) != len(reports["bundles.json"]):
        errors.append("Duplicate Part 1 bundle-module keys")

    for path, source in sorted(physical_sources.items()):
        if not PurePosixPath(path).name.startswith("_m18_"):
            continue

        matches = list(audit.EMBEDDED.finditer(source))

        if not matches:
            errors.append(f"No extracted modules in bundle: {path}")
            continue

        owner = path.split("/", 1)[0]

        for match in matches:
            name = match.group(1)
            body = audit.embedded_source(match.group(3))
            key = (path, name)

            if key in embedded_sources:
                errors.append(f"Duplicate embedded key: {key}")
                continue

            embedded_sources[key] = body

            if name in by_owner[owner]:
                errors.append(
                    f"Multiple chunks define {owner}:{name}"
                )
            else:
                by_owner[owner][name] = path

            loose_path = (
                owner + "/" + name.replace(".", "/") + ".lua"
            )

            digest = sha256(body.encode("utf-8"))

            if loose_path not in physical_sources:
                comparison = "NO_MATCHING_LOOSE_FILE"
                loose = None
                errors.append(
                    f"Missing loose comparison source: {loose_path}"
                )
            else:
                loose = audit.normalized_source(
                    physical_sources[loose_path]
                )

                comparison = (
                    "MATCH" if loose == body else "DIFFERENT"
                )

            row = {
                "owner": owner,
                "bundle": path,
                "module": name,
                "loose": loose_path,
                "embedded_sha256": digest,
                "loose_normalized_sha256": (
                    sha256(loose.encode("utf-8"))
                    if loose is not None
                    else None
                ),
                "comparison": comparison,
            }

            embedded_rows.append(row)

            previous_row = previous_bundles.get(key)

            if previous_row is None:
                errors.append(f"Unreported embedded module: {key}")
            else:
                if (
                    previous_row["sha256"] != digest
                    or previous_row["comparison"] != comparison
                    or previous_row["loose_candidate"] != loose_path
                ):
                    errors.append(
                        f"Embedded report mismatch: {key}"
                    )

            if comparison == "DIFFERENT":
                actual_differences.add(key)
                expected = expected_differences.get(key)

                if expected is None:
                    errors.append(f"Unexpected bundle difference: {key}")
                else:
                    if expected["embedded_sha256"] != digest:
                        errors.append(
                            f"Protected bundle hash changed: {key}"
                        )

                    if expected["loose"] != loose_path:
                        errors.append(
                            f"Protected loose path changed: {key}"
                        )

                    diff = difflib.unified_diff(
                        loose.splitlines(keepends=True),
                        body.splitlines(keepends=True),
                        fromfile=loose_path,
                        tofile=f"{path}::{name}",
                        n=3,
                    )

                    (diffs_dir / (expected["id"] + ".diff")).write_text(
                        "".join(diff),
                        encoding="utf-8",
                    )

                    for field, variant in (
                        ("embedded_status_map", body),
                        ("loose_status_map", loose),
                    ):
                        if field not in expected:
                            continue

                        table = parse_status_ids(variant)

                        for status, icon in expected[field].items():
                            identifier = int(status)

                            if icon is None:
                                if identifier in table:
                                    errors.append(
                                        f"Unexpected status mapping "
                                        f"{key}:{identifier}:{field}"
                                    )
                            elif table.get(identifier) != icon:
                                errors.append(
                                    f"Status mapping changed "
                                    f"{key}:{identifier}:{field}"
                                )

            if luac:
                check = lua_syntax(
                    luac,
                    body.encode("utf-8"),
                )

                check["path"] = f"{path}::{name}"
                check["representation"] = "embedded"
                syntax_results.append(check)

                if not check["passed"]:
                    errors.append(
                        f"Embedded Lua syntax failure: {key}"
                    )

    if actual_differences != set(expected_differences):
        errors.append(
            "Protected bundle divergence set is not exactly B01-B05"
        )

    if set(embedded_sources) != set(previous_bundles):
        errors.append("Embedded module inventory disagreement")

    loader_rows = []

    for owner, modules in sorted(by_owner.items()):
        manifest = manifests.get(owner)

        if manifest is None:
            errors.append(f"No manifest for embedded owner: {owner}")
            continue

        entry = owner + "/" + manifest["entry"]

        if entry not in physical_sources:
            errors.append(f"No readable entry source: {entry}")
            continue

        source = physical_sources[entry]
        chunks = parse_string_list(source, "chunks")
        imports = parse_string_list(source, "imports")

        discovered = sorted({
            PurePosixPath(path).stem
            for path in modules.values()
        })

        loader = {
            "owner": owner,
            "entry": entry,
            "declared_chunks": chunks,
            "discovered_chunks": discovered,
            "startup_imports": imports,
            "embedded_modules": sorted(modules),
            "loader_semantics": "VERIFY",
        }

        if chunks is None:
            warnings.append(
                f"Chunk declaration requires manual review: {owner}"
            )
        else:
            missing = sorted(set(chunks) - set(discovered))
            extra = sorted(set(discovered) - set(chunks))

            loader["missing_chunks"] = missing
            loader["unlisted_chunks"] = extra

            if missing:
                errors.append(
                    f"Missing declared chunk: {owner}:{missing}"
                )

            if extra:
                warnings.append(
                    f"Unlisted bundle chunk: {owner}:{extra}"
                )

            if len(chunks) != len(set(chunks)):
                errors.append(
                    f"Repeated chunk declaration: {owner}"
                )

        if imports is None:
            warnings.append(
                f"Startup import declaration requires review: {owner}"
            )
        else:
            outside = sorted(set(imports) - set(modules))

            loader["startup_imports_outside_bundle"] = outside

            if outside:
                warnings.append(
                    f"Startup imports outside bundle: {owner}:{outside}"
                )

            loader["not_directly_preloaded"] = sorted(
                set(modules) - set(imports)
            )

        loader_rows.append(loader)

    for path in baseline["protected_assets"]:
        if path not in report_assets or path not in regular:
            errors.append(f"Missing protected asset: {path}")

    alternative_assets = []

    for identifier in baseline["alternative_target_artwork"]:
        path = f"target-bar-xiv/img/status/{identifier}.png"

        alternative_assets.append({
            "path": path,
            "tracked": path in regular,
            "asset_inventory": path in report_assets,
        })

        if path not in regular:
            warnings.append(
                f"Alternative loose artwork missing: {path}"
            )

    all_sources = {}

    for path, source in physical_sources.items():
        if not PurePosixPath(path).name.startswith("_m18_"):
            all_sources[path] = source

    for (path, name), source in embedded_sources.items():
        all_sources[f"{path}::{name}"] = source

    import_rows = []
    literal_asset_rows = []

    for path, source in sorted(all_sources.items()):
        owner = path.split("/", 1)[0]

        for line_number, line in enumerate(
            source.splitlines(),
            start=1,
        ):
            if line.lstrip().startswith("--"):
                continue

            for match in REQUIRE_LITERAL.finditer(line):
                module = match.group(1)

                loose_path = (
                    owner + "/" + module.replace(".", "/") + ".lua"
                )

                package_init = (
                    owner + "/" + module.replace(".", "/") + "/init.lua"
                )

                embedded_path = by_owner.get(owner, {}).get(module)

                if embedded_path:
                    classification = "EMBEDDED_CANDIDATE"
                elif loose_path in physical_sources:
                    classification = "LOOSE_CANDIDATE"
                elif package_init in physical_sources:
                    classification = "PACKAGE_INIT_VERIFY"
                else:
                    classification = "UNRESOLVED_VERIFY"

                import_rows.append({
                    "path": path,
                    "line": line_number,
                    "module": module,
                    "classification": classification,
                    "embedded": embedded_path,
                    "loose": loose_path,
                })

            for match in ASSET_LITERAL.finditer(line):
                literal = match.group(1)
                full = owner + "/" + literal

                if not safe_path(literal):
                    classification = "NONLOCAL_OR_DYNAMIC_VERIFY"
                elif full in report_assets:
                    classification = "TRACKED"
                else:
                    classification = "UNRESOLVED_VERIFY"

                literal_asset_rows.append({
                    "path": path,
                    "line": line_number,
                    "literal": literal,
                    "candidate": full,
                    "classification": classification,
                })

    candidate_counts = collections.Counter()
    candidate_coverage = collections.defaultdict(
        lambda: collections.Counter()
    )

    for candidate in reports["source-candidates.json"]:
        path = candidate["path"]
        line = candidate["line"]
        category = candidate["category"]

        candidate_counts[category] += 1
        candidate_coverage[path.split("/", 1)[0]][category] += 1

        if path not in all_sources:
            errors.append(f"Unknown candidate source: {path}")
            continue

        if not 1 <= line <= len(all_sources[path].splitlines()):
            errors.append(
                f"Invalid source candidate line: {path}:{line}"
            )

    if dict(candidate_counts) != previous["candidate_counts"]:
        errors.append("Candidate count disagreement")

    for filename in (
        "command-registrations.json",
        "providers.json",
        "consumers.json",
        "imports.json",
    ):
        for record in reports[filename]:
            path = record["path"]
            line = record["line"]

            if path not in all_sources:
                errors.append(
                    f"Unknown evidence source in {filename}: {path}"
                )
                continue

            if not 1 <= line <= len(all_sources[path].splitlines()):
                errors.append(
                    f"Invalid evidence line in {filename}: "
                    f"{path}:{line}"
                )

    command_collisions = {
        name: row
        for name, row in reports["commands.json"].items()
        if row["collision_candidate"]
    }

    if "buffs" not in command_collisions:
        errors.append("Expected buffs collision missing")

    status_assets = []

    for (bundle, module), text in sorted(embedded_sources.items()):
        if module != "src.status_png":
            continue

        owner = bundle.split("/", 1)[0]

        try:
            mapping = parse_status_ids(text)
        except ValueError as exc:
            warnings.append(
                f"Status map requires manual review: {bundle}: {exc}"
            )
            continue

        for identifier, icon in sorted(mapping.items()):
            path = f"{owner}/img/status/{icon}.png"

            row = {
                "owner": owner,
                "bundle": bundle,
                "status": identifier,
                "icon": icon,
                "path": path,
                "tracked": path in report_assets,
            }

            status_assets.append(row)

            if path not in report_assets:
                errors.append(
                    f"Missing embedded status artwork: "
                    f"{owner}:{identifier}:{path}"
                )

    actual_counts = {
        "tracked_objects": len(tree),
        "manifest_count": len(manifests),
        "lua_file_count": len(physical_sources),
        "asset_candidate_count": len(asset_rows),
        "embedded_module_candidates": len(embedded_rows),
    }

    if actual_counts != EXPECTED_COUNTS:
        errors.append(
            f"Inventory counts changed: {actual_counts}"
        )

    if not luac:
        warnings.append("Lua 5.4 syntax validation not requested")

    unresolved_imports = [
        row for row in import_rows
        if row["classification"] == "UNRESOLVED_VERIFY"
    ]

    unresolved_assets = [
        row for row in literal_asset_rows
        if row["classification"] != "TRACKED"
    ]

    summary = {
        "schema": 1,
        "project": "xihq-vana",
        "phase": "0A",
        "audit_part": 2,
        "revision": PIN,
        "counts": actual_counts,
        "permission_counts": dict(permissions),
        "no_permission_manifests": no_permissions,
        "remaining_nonasset_objects": len(remaining),
        "bundle_differences": len(actual_differences),
        "png_structure_checks": sum(
            1 for item in asset_rows if "png" in item
        ),
        "png_pixel_decode_performed": False,
        "non_png_asset_candidates": sum(
            1 for item in asset_rows if item["extension"] != ".png"
        ),
        "loader_candidates": len(loader_rows),
        "literal_import_candidates": len(import_rows),
        "unresolved_literal_import_candidates": len(unresolved_imports),
        "literal_asset_candidates": len(literal_asset_rows),
        "unresolved_literal_asset_candidates": len(unresolved_assets),
        "embedded_status_references": len(status_assets),
        "reported_command_collisions": sorted(command_collisions),
        "compiler": compiler_version,
        "lua_syntax_requested": bool(luac),
        "lua_syntax_checks": len(syntax_results),
        "lua_syntax_failures": sum(
            1 for result in syntax_results
            if not result["passed"]
        ),
        "mechanical_checks_passed": not errors,
        "semantic_audit_complete": False,
        "lua_mod_code_executed": False,
        "android_tested": False,
        "errors": errors,
        "warnings": warnings,
    }

    outputs = {
        "summary.json": summary,
        "files.json": all_files,
        "owners.json": dict(owner_totals),
        "assets.json": asset_rows,
        "remaining-files.json": remaining,
        "manifests.json": manifests,
        "embedded-modules.json": embedded_rows,
        "loaders.json": loader_rows,
        "imports.json": import_rows,
        "unresolved-imports.json": unresolved_imports,
        "literal-assets.json": literal_asset_rows,
        "unresolved-assets.json": unresolved_assets,
        "status-assets.json": status_assets,
        "alternative-target-artwork.json": alternative_assets,
        "source-category-counts.json": {
            owner: dict(counts)
            for owner, counts in candidate_coverage.items()
        },
        "command-collisions.json": command_collisions,
        "lua-syntax.json": syntax_results,
        "path-collisions.json": collisions,
    }

    for filename, value in outputs.items():
        save_json(output / filename, value)

    print(json.dumps(summary, indent=2, ensure_ascii=False))

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="XIHQ Vana Phase 0A Part 2 verification"
    )

    parser.add_argument(
        "--self-test",
        action="store_true",
    )

    parser.add_argument(
        "--xiv",
        type=Path,
    )

    parser.add_argument(
        "--report",
        type=Path,
        default=DEFAULT_REPORT,
    )

    parser.add_argument(
        "--out",
        type=Path,
    )

    parser.add_argument(
        "--luac",
        type=str,
    )

    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0

    if args.xiv is None or args.out is None:
        parser.error("Provide --xiv and --out, or --self-test")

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
        subprocess.SubprocessError,
    ) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)

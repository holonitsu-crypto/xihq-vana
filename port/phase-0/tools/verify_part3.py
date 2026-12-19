#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A Part 3A offline semantic evidence collector.

Requirements:
    Python 3.11+
    Git
    Local XIV repository containing the pinned revision
    Existing Phase 0A reports

Optional:
    Local Vana repository containing the pinned revision

This program:
    - Reads pinned Git objects.
    - Never executes Lua.
    - Never writes into source repositories.
    - Never regenerates bundles.
    - Never reads installed Android data.
    - Never builds a mod package.
    - Never emits Lua source bodies or source-containing diffs.

Exit codes:
    0: Mechanical collection completed without blocking errors.
    1: Baseline mismatch or unresolved mechanical evidence.
    2: Invocation, repository or input failure.

Exit code 0 is NOT a declaration that Phase 0A is complete.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import subprocess
import sys
import tomllib
import unittest
from dataclasses import dataclass
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]

FIXTURE = ROOT / "tests" / "regression" / "part3-baseline.json"

PART2 = ROOT / "phase-0a-e698ed5-part2-report"

PART2A = ROOT / "phase-0a-e698ed5-verification-01"

XIV_PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"

VANA_PIN = "de46e1bda5281aa517f2bc3fcc7e24f96da3c668"

BACKGROUND = "img/debuff_icons/icon_bg.png"

FILL_TEMPLATE = "img/m5_fills/%s_%s_%03d.png"

PAD_MAP = "pad-bars/src/icon_map.lua"

LONG_OPEN = re.compile(r"\[(=*)\[")

IDENTIFIER = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")

NUMBER = re.compile(
    r"(?:0[xX][0-9A-Fa-f]+|"
    r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)"
    r"(?:[eE][+-]?[0-9]+)?)"
)

M18_FILE = re.compile(r"(?:^|/)_m18_\d+\.lua$")


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    line: int


def sha256(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(directory, name, value):
    path = directory / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(
            value,
            stream,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            allow_nan=False
        )
        stream.write("\n")


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False
    )

    if result.returncode != 0:
        message = result.stderr.decode("utf-8", "replace").strip()
        raise RuntimeError(message or "Git command failed")

    return result.stdout


def require_revision(repo, pin):
    actual = git(
        repo,
        "rev-parse",
        "--verify",
        pin + "^{commit}"
    ).decode("ascii").strip()

    if actual != pin:
        raise RuntimeError(
            f"Revision mismatch: expected {pin}; obtained {actual}"
        )


def tree_paths(repo, pin):
    data = git(repo, "ls-tree", "-r", "-z", "--name-only", pin)
    return {
        item.decode("utf-8", "strict")
        for item in data.split(b"\0")
        if item
    }


def blob(repo, pin, path):
    return git(repo, "show", pin + ":" + path)


def text_blob(repo, pin, path):
    return blob(repo, pin, path).decode("utf-8-sig", "strict")


def is_inside(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def check_output_location(output, repositories):
    output = output.resolve()

    if output.exists():
        raise ValueError(
            "Output directory already exists; choose a new directory"
        )

    for repo in repositories:
        if repo is None:
            continue

        repo = repo.resolve()

        if is_inside(output, repo):
            raise ValueError(
                f"Output directory must be outside {repo}"
            )

    if not output.parent.is_dir():
        raise ValueError("Output parent directory does not exist")

    return output


def long_bracket(source, start):
    match = LONG_OPEN.match(source, start)

    if not match:
        return None

    end_marker = "]" + match.group(1) + "]"
    end = source.find(end_marker, match.end())

    if end < 0:
        raise ValueError("Unterminated Lua long-bracket token")

    value = source[match.end():end]

    if value.startswith("\r\n"):
        value = value[2:]
    elif value.startswith("\n") or value.startswith("\r"):
        value = value[1:]

    return end + len(end_marker), value


def tokenize(source):
    tokens = []
    index = 0
    line = 1
    length = len(source)

    while index < length:
        char = source[index]

        if char.isspace():
            if char == "\n":
                line += 1

            index += 1
            continue

        if source.startswith("--", index):
            start = index
            index += 2

            bracket = long_bracket(source, index)

            if bracket is not None:
                index, _ = bracket
                line += source[start:index].count("\n")
            else:
                end = source.find("\n", index)
                index = length if end < 0 else end

            continue

        if char in ("'", '"'):
            delimiter = char
            start_line = line
            index += 1
            value = []
            closed = False

            while index < length:
                current = source[index]

                if current == delimiter:
                    index += 1
                    closed = True
                    break

                if current == "\\":
                    if index + 1 >= length:
                        raise ValueError("Unterminated Lua escape")

                    following = source[index + 1]

                    if following in ("'", '"', "\\"):
                        value.append(following)
                    elif following == "\n":
                        value.append("\n")
                        line += 1
                    else:
                        value.append("\\")
                        value.append(following)

                    index += 2
                    continue

                if current == "\n":
                    line += 1

                value.append(current)
                index += 1

            if not closed:
                raise ValueError("Unterminated Lua quoted token")

            tokens.append(Token("string", "".join(value), start_line))
            continue

        if char == "[":
            bracket = long_bracket(source, index)

            if bracket is not None:
                end, value = bracket
                tokens.append(Token("long", value, line))
                line += source[index:end].count("\n")
                index = end
                continue

        match = IDENTIFIER.match(source, index)

        if match:
            tokens.append(Token("id", match.group(), line))
            index = match.end()
            continue

        match = NUMBER.match(source, index)

        if match:
            tokens.append(Token("number", match.group(), line))
            index = match.end()
            continue

        tokens.append(Token("symbol", char, line))
        index += 1

    return tokens


def extract_embedded(source):
    tokens = tokenize(source)
    result = {}

    for index in range(len(tokens) - 4):
        current = tokens[index:index + 5]

        if (
            current[0].value == "["
            and current[1].kind == "string"
            and current[2].value == "]"
            and current[3].value == "="
            and current[4].kind == "long"
        ):
            key = current[1].value

            if key in result:
                raise ValueError(f"Duplicate embedded module: {key}")

            result[key] = current[4].value

    return result


def literal_table(tokens, variable):
    for index in range(len(tokens) - 2):
        if (
            tokens[index].kind == "id"
            and tokens[index].value == variable
            and tokens[index + 1].value == "="
            and tokens[index + 2].value == "{"
        ):
            values = []
            depth = 1
            cursor = index + 3

            while cursor < len(tokens):
                token = tokens[cursor]

                if token.kind == "symbol" and token.value == "{":
                    depth += 1

                if token.kind == "symbol" and token.value == "}":
                    depth -= 1

                    if depth == 0:
                        return values

                if depth == 1 and token.kind == "string":
                    values.append(token.value)

                cursor += 1

    return []


def token_value(tokens, index):
    if 0 <= index < len(tokens):
        return tokens[index].value

    return None


def literal_argument(tokens, index):
    if 0 <= index < len(tokens):
        token = tokens[index]

        if token.kind == "string":
            return token.value

    return None


def dotted_name(tokens, index):
    if index >= len(tokens) or tokens[index].kind != "id":
        return None, index

    parts = [tokens[index].value]
    cursor = index + 1

    while cursor + 1 < len(tokens):
        if (
            tokens[cursor].value in (".", ":")
            and tokens[cursor + 1].kind == "id"
        ):
            parts.append(tokens[cursor + 1].value)
            cursor += 2
        else:
            break

    return ".".join(parts), cursor


def calls(tokens):
    for index, token in enumerate(tokens):
        if token.kind != "id":
            continue

        if index > 0 and tokens[index - 1].value in (".", ":"):
            continue

        name, cursor = dotted_name(tokens, index)

        if not name:
            continue

        if token_value(tokens, cursor) == "(":
            yield name, cursor + 1, token.line

        elif (
            name in ("require", "native_require")
            and cursor < len(tokens)
            and tokens[cursor].kind == "string"
        ):
            yield name, cursor, token.line


def source_record(path, source_class, line, category, **extra):
    return {
        "path": path,
        "source_class": source_class,
        "line": line,
        "category": category,
        **extra
    }


def scan_source(path, source_class, source):
    tokens = tokenize(source)
    records = []

    for name, first, line in calls(tokens):
        arg1 = literal_argument(tokens, first)

        arg2 = None

        if token_value(tokens, first + 1) == ",":
            arg2 = literal_argument(tokens, first + 2)

        def add(category, **extra):
            records.append(
                source_record(
                    path,
                    source_class,
                    line,
                    category,
                    **extra
                )
            )

        if name in ("require", "native_require"):
            add(
                "literal_import" if arg1 else "dynamic_import",
                module=arg1
            )

        if name == "mods.provide":
            add("provider", service=arg1)

        if name in ("mods.call", "X.call"):
            add(
                "consumer",
                requested_provider=arg1,
                service=arg2,
                wrapper=name
            )

        if name == "pcall":
            target, cursor = dotted_name(tokens, first)

            if token_value(tokens, cursor) == ",":
                first_arg = literal_argument(tokens, cursor + 1)
                second_arg = None

                if token_value(tokens, cursor + 2) == ",":
                    second_arg = literal_argument(tokens, cursor + 3)

                if target == "mods.call":
                    add(
                        "consumer",
                        requested_provider=first_arg,
                        service=second_arg,
                        wrapper="pcall"
                    )

                if target in ("require", "native_require"):
                    add(
                        "literal_import" if first_arg else "dynamic_import",
                        module=first_arg
                    )

                if target and target.startswith("ui.native."):
                    add(
                        "native_call",
                        operation=target,
                        protected_call=True
                    )

                if target and target.startswith("ui.skin."):
                    add(
                        "skin_call",
                        operation=target,
                        protected_call=True
                    )

        if name == "commands.register":
            add(
                "command_registration",
                command=arg1,
                dynamic=arg1 is None
            )

        if name == "events.on":
            if arg1 == "frame":
                add("frame_callback")
            else:
                add("event_registration", event=arg1)

        if name == "timer.every":
            interval = None

            if first < len(tokens) and tokens[first].kind == "number":
                try:
                    number = float(tokens[first].value)

                    if math.isfinite(number) and number > 0:
                        interval = number
                except ValueError:
                    pass

            add(
                "recurring_timer",
                interval_seconds=interval,
                nominal_hz=(
                    round(1.0 / interval, 6)
                    if interval is not None else None
                )
            )

        if name in ("timer.after", "timer.defer", "sleep"):
            add("deferred_work", operation=name)

        if name == "input.on_pad":
            add("gamepad_filter")

        if name == "input.pad":
            add("gamepad_snapshot")

        if name in (
            "input.on_key",
            "input.on_keyboard",
            "input.bind",
            "input.bind_key"
        ):
            add("keyboard_binding_candidate", operation=name)

        if name == "input.press":
            add("synthetic_key", key=arg1)

        if name in ("hud.on", "input.on_mouse"):
            add("pointer_registration", operation=name)

        if name.endswith(".grip"):
            add("hud_grip_candidate", operation=name)

        if name == "ui.on":
            add("window_handler", window=arg1)

        if name == "ui.window":
            add("window_registration", window=arg1)

        if name.startswith("ui.native."):
            add("native_call", operation=name)

        if name.startswith("ui.skin."):
            add("skin_call", operation=name)

        if name.startswith("settings."):
            add("settings_access", operation=name, key=arg1)

        if name == "storage.save":
            add("storage_save")

        if name.startswith("actions."):
            add("action_candidate", operation=name)

    for index, token in enumerate(tokens):
        if token.kind == "string" and token.value in (
            "click",
            "drag",
            "hover",
            "wheel",
            "right_click",
            "double_click"
        ):
            records.append(
                source_record(
                    path,
                    source_class,
                    token.line,
                    "pointer_event_candidate",
                    event=token.value
                )
            )

        if token.kind != "id" or token.value != "storage":
            continue

        if index > 0 and tokens[index - 1].value in (".", ":"):
            continue

        name, _ = dotted_name(tokens, index)

        if name and name != "storage.save":
            records.append(
                source_record(
                    path,
                    source_class,
                    token.line,
                    "storage_access",
                    expression=name
                )
            )

    return records


def classify_asset(row):
    if row["path"] == PAD_MAP:
        return "PAD_ICON_FRAGMENT"

    if row["literal"] == BACKGROUND:
        return "STATUS_BACKGROUND"

    if (
        row["path"] == "player-bars-xiv/init.lua"
        and row["literal"] == FILL_TEMPLATE
    ):
        return "PLAYER_FILL_TEMPLATE"

    return "UNKNOWN"


def full_image_tokens(source, line):
    return [
        token.value
        for token in tokenize(source)
        if token.line == line
        and token.kind == "string"
        and token.value.lower().endswith(".png")
    ]


def check_path(path, paths, folded):
    if path in paths:
        return "EXACT"

    if path.casefold() in folded:
        return "CASE_MISMATCH"

    return "MISSING"


def recover_pad_fragment(row, source, paths, folded):
    candidates = [
        value
        for value in full_image_tokens(source, row["line"])
        if value.endswith(row["literal"])
        and "/" in value
        and value != row["literal"]
    ]

    if len(candidates) != 1:
        return {
            "disposition": "VERIFY_FRAGMENT",
            "matching_tokens": len(candidates)
        }

    full_path = "pad-bars/" + candidates[0]

    state = check_path(full_path, paths, folded)

    return {
        "disposition": (
            "SCANNER_FRAGMENT_RESOLVED"
            if state == "EXACT" else "VERIFY_RECOVERED_PATH"
        ),
        "recovered_path": full_path,
        "path_state": state
    }


def background_behavior(source):
    tokens = tokenize(source)

    guard = False
    image = False
    native = False
    status_function = False

    for index, token in enumerate(tokens):
        if token.value == "status" and index >= 2:
            if tokens[index - 1].value in (":", "."):
                status_function = True

        if token.kind == "string" and token.value == BACKGROUND:
            preceding = [
                item.value
                for item in tokens[max(0, index - 12):index]
            ]

            if "exists" in preceding:
                guard = True

            if "image" in preceding:
                image = True

        if token.kind == "string" and token.value == "status":
            preceding = [
                item.value
                for item in tokens[max(0, index - 30):index]
            ]

            if (
                "kind" in preceding
                and "icon" in preceding
                and "else" in preceding
            ):
                native = True

    return {
        "status_renderer_candidate": status_function,
        "existence_guard_candidate": guard,
        "conditional_image_candidate": image,
        "native_fallback_candidate": native,
        "matching_pattern": (
            status_function and guard and image and native
        )
    }


def dynamic_player_art(paths):
    fills = [
        f"player-bars-xiv/img/m5_fills/{style}_{kind}_{pct:03d}.png"
        for style in ("normal", "compact")
        for kind in ("hp", "mp", "tp")
        for pct in range(1, 101)
    ]

    tracks = [
        f"player-bars-xiv/img/m5_{style}_{count}.png"
        for style in ("normal", "compact")
        for count in (2, 3)
    ]

    missing_fills = [path for path in fills if path not in paths]
    missing_tracks = [path for path in tracks if path not in paths]

    return {
        "expected_fills": len(fills),
        "expected_tracks": len(tracks),
        "present_fills": len(fills) - len(missing_fills),
        "present_tracks": len(tracks) - len(missing_tracks),
        "missing_fills": missing_fills,
        "missing_tracks": missing_tracks,
        "complete": not missing_fills and not missing_tracks
    }


def settings_review(settings):
    rows = []

    for package, declarations in sorted(settings.items()):
        if not isinstance(declarations, dict):
            continue

        for key, spec in sorted(declarations.items()):
            if not isinstance(spec, dict):
                continue

            kind = spec.get("type")

            row = {
                "package": package,
                "key": key,
                "type": kind,
                "default_present": "default" in spec,
                "declared_default": spec.get("default"),
                "review": []
            }

            if kind in ("int", "number"):
                low = spec.get("min", 0)
                high = spec.get("max", 100)

                numeric_bounds = (
                    type(low) in (int, float)
                    and type(high) in (int, float)
                )

                if numeric_bounds:
                    default_step = (
                        1 if kind == "int" else (high - low) / 20
                    )

                    step = spec.get("step", default_step)

                    if (
                        type(step) in (int, float)
                        and math.isfinite(float(step))
                        and step > 0
                        and high >= low
                    ):
                        increments = math.floor((high - low) / step)

                        row.update({
                            "minimum": low,
                            "maximum": high,
                            "step": step,
                            "mathematical_choices": increments + 1,
                            "host_choice_count": min(increments, 200) + 1,
                            "host_last_choice": (
                                low + min(increments, 200) * step
                            )
                        })

                        if increments > 200:
                            row["review"].append(
                                "HOST_NUMERIC_CHOICE_LIMIT"
                            )
                    else:
                        row["review"].append(
                            "VERIFY_NUMERIC_DECLARATION"
                        )
                else:
                    row["review"].append(
                        "VERIFY_NUMERIC_BOUNDS"
                    )

            if kind == "key":
                row["review"].append("KEY_SETTING")

            rows.append(row)

    return rows


def load_sources(repo, paths):
    sources = {}
    physical = {}
    embedded = {}
    manifest_data = {}
    containers = {}
    errors = []

    for path in sorted(paths):
        if path.endswith("/mod.toml"):
            try:
                manifest_data[path] = tomllib.loads(
                    text_blob(repo, XIV_PIN, path)
                )
            except (ValueError, UnicodeError) as exc:
                errors.append({
                    "path": path,
                    "error": type(exc).__name__
                })

        if not path.lower().endswith(".lua"):
            continue

        source = text_blob(repo, XIV_PIN, path)

        physical[path] = source
        sources[path] = source

        if not M18_FILE.search(path):
            continue

        try:
            modules = extract_embedded(source)
        except ValueError as exc:
            errors.append({
                "path": path,
                "error": str(exc)
            })
            continue

        containers[path] = sorted(modules)

        for name, body in modules.items():
            virtual_path = path + "::" + name
            embedded[virtual_path] = body
            sources[virtual_path] = body

    return (
        sources,
        physical,
        embedded,
        manifest_data,
        containers,
        errors
    )


def manifest_fields(data):
    if isinstance(data.get("mod"), dict):
        return data["mod"]

    return data


def normalized_hash(source):
    value = source.replace("\r\n", "\n").replace("\r", "\n")
    return sha256(value.strip("\n"))


def resolve_modules(physical, embedded, manifests, containers):
    packages = []
    source_classes = {}
    queue = []

    for path in physical:
        source_classes[path] = (
            "BUNDLE_CONTAINER"
            if path in containers
            else "PHYSICAL_CANDIDATE"
        )

    for path in embedded:
        source_classes[path] = "EMBEDDED_UNCONFIRMED"

    for manifest_path, data in sorted(manifests.items()):
        folder = str(PurePosixPath(manifest_path).parent)
        metadata = manifest_fields(data)

        declared = metadata.get("id")

        derived = (
            declared
            if isinstance(declared, str) and declared.strip()
            else PurePosixPath(folder).name
        )

        entry_name = metadata.get("entry") or "init.lua"

        if not isinstance(entry_name, str):
            entry_name = "init.lua"
            queue.append({
                "category": "VERIFY_MANIFEST_ENTRY",
                "package": folder
            })

        entry = folder + "/" + entry_name
        entry_source = physical.get(entry)

        package = {
            "folder": folder,
            "declared_id": declared,
            "repository_derived_id": derived,
            "entry": entry,
            "entry_present": entry_source is not None,
            "runtime_identity_confirmed": False,
            "chunk_order": [],
            "startup_imports": [],
            "embedded_modules": [],
            "physical_modules": []
        }

        if entry_source is None:
            queue.append({
                "category": "MISSING_ENTRY",
                "path": entry
            })
            packages.append(package)
            continue

        source_classes[entry] = "MANIFEST_ENTRY"

        tokens = tokenize(entry_source)
        chunks = literal_table(tokens, "chunks")
        imports = literal_table(tokens, "imports")

        package["chunk_order"] = chunks
        package["startup_imports"] = imports

        names = {token.value for token in tokens if token.kind == "id"}

        recognized_loader = (
            "module_sources" in names
            and "native_require" in names
            and "install" in names
            and bool(chunks)
        )

        package["recognized_m18_loader"] = recognized_loader

        installed = {}

        for chunk in chunks:
            filename = chunk if chunk.endswith(".lua") else chunk + ".lua"
            container = folder + "/" + filename

            if container not in containers:
                queue.append({
                    "category": "UNRESOLVED_CHUNK",
                    "package": folder,
                    "chunk": chunk
                })
                continue

            for module in containers[container]:
                virtual = container + "::" + module

                if module in installed:
                    queue.append({
                        "category": "REPEATED_EMBEDDED_NAME",
                        "package": folder,
                        "module": module
                    })

                installed[module] = virtual

        for name, virtual in sorted(installed.items()):
            loose = folder + "/" + name.replace(".", "/") + ".lua"
            loose_source = physical.get(loose)
            body = embedded[virtual]

            record = {
                "module": name,
                "virtual_path": virtual,
                "loose_path": loose,
                "loose_present": loose_source is not None,
                "embedded_sha256": sha256(body),
                "startup_import_candidate": name in imports,
                "recognized_precedence": recognized_loader,
                "runtime_execution_confirmed": False
            }

            if loose_source is not None:
                record["loose_sha256"] = sha256(loose_source)
                record["normalized_equal"] = (
                    normalized_hash(body) ==
                    normalized_hash(loose_source)
                )

            if recognized_loader:
                source_classes[virtual] = (
                    "EMBEDDED_STARTUP_CANDIDATE"
                    if name in imports
                    else "EMBEDDED_INSTALLED_CANDIDATE"
                )

                if loose_source is not None:
                    source_classes[loose] = "SHADOWED_LOOSE_CANDIDATE"

            package["embedded_modules"].append(record)

        for module in imports:
            if module not in installed:
                loose = folder + "/" + module.replace(".", "/") + ".lua"

                if loose not in physical:
                    queue.append({
                        "category": "UNRESOLVED_STARTUP_IMPORT",
                        "package": folder,
                        "module": module
                    })

        for path in sorted(physical):
            if path.startswith(folder + "/"):
                package["physical_modules"].append(path)

        packages.append(package)

    for virtual, source_class in source_classes.items():
        if source_class == "EMBEDDED_UNCONFIRMED":
            queue.append({
                "category": "VERIFY_EMBEDDED_INSTALLATION",
                "path": virtual
            })

    return packages, source_classes, queue


def reconcile_assets(rows, sources, paths):
    folded = {path.casefold() for path in paths}
    dynamic = dynamic_player_art(paths)
    output = []
    status_cache = {}

    for number, row in enumerate(rows, start=1):
        group = classify_asset(row)

        record = {
            "occurrence": number,
            "group": group,
            "original": row
        }

        source = sources.get(row["path"])

        if source is None:
            record["disposition"] = "VERIFY_SOURCE_NOT_FOUND"

        elif group == "PAD_ICON_FRAGMENT":
            record.update(
                recover_pad_fragment(row, source, paths, folded)
            )

        elif group == "STATUS_BACKGROUND":
            path = row["path"]

            if path not in status_cache:
                status_cache[path] = background_behavior(source)

            behavior = status_cache[path]
            record["behavior"] = behavior

            record["path_state"] = check_path(
                row["candidate"],
                paths,
                folded
            )

            actual_lines = [
                token.line
                for token in tokenize(source)
                if token.kind == "string"
                and token.value == BACKGROUND
            ]

            record["matching_literal_lines"] = actual_lines

            record["disposition"] = (
                "GUARDED_BACKGROUND_WITH_NATIVE_FALLBACK"
                if behavior["matching_pattern"]
                and row["line"] in actual_lines
                else "VERIFY_BACKGROUND_BRANCH"
            )

        elif group == "PLAYER_FILL_TEMPLATE":
            actual = full_image_tokens(source, row["line"])

            record["template_present"] = FILL_TEMPLATE in actual
            record["disposition"] = (
                "DYNAMIC_FAMILY_COMPLETE"
                if dynamic["complete"] and FILL_TEMPLATE in actual
                else "VERIFY_DYNAMIC_FAMILY"
            )

        else:
            record["disposition"] = "VERIFY_UNKNOWN_GROUP"

        output.append(record)

    return output, dynamic


def filter_categories(records, categories):
    return [
        record
        for record in records
        if record["category"] in categories
    ]


def provider_registry(records, packages):
    providers = []
    consumers = []
    declared = collections.defaultdict(set)

    folders = {
        item["folder"]: item["repository_derived_id"]
        for item in packages
    }

    for record in records:
        if record["category"] != "provider":
            continue

        owner_folder = record["path"].split("/", 1)[0]
        owner = folders.get(owner_folder, owner_folder)
        service = record.get("service")

        providers.append({
            **record,
            "repository_owner": owner
        })

        if (
            service
            and record["source_class"] not in (
                "SHADOWED_LOOSE_CANDIDATE",
                "BUNDLE_CONTAINER",
                "EMBEDDED_UNCONFIRMED"
            )
        ):
            declared[owner].add(service)

    for record in records:
        if record["category"] != "consumer":
            continue

        identity = record.get("requested_provider")
        service = record.get("service")

        if not identity or not service:
            status = "DYNAMIC_OR_UNKNOWN"
        elif service in declared.get(identity, set()):
            status = "STATIC_SERVICE_CANDIDATE"
        else:
            status = "NO_EXACT_STATIC_MATCH_VERIFY"

        consumers.append({
            **record,
            "resolution": status
        })

    return {
        "providers": providers,
        "consumers": consumers,
        "runtime_providers_confirmed": False
    }


def command_registry(records, declared):
    collisions = {
        name: sorted(owners)
        for name, owners in declared.items()
        if len(owners) > 1
    }

    static = filter_categories(
        records,
        {"command_registration"}
    )

    return {
        "distinct_declared_names": len(declared),
        "declaration_owner_relationships": sum(
            len(owners) for owners in declared.values()
        ),
        "declared": declared,
        "declared_collisions": collisions,
        "registration_candidates": static,
        "runtime_owner_confirmed": False,
        "commands_executed": False
    }


def installer_locations(repo):
    if repo is None:
        return {
            "status": "VERIFY_VANA_REPOSITORY_NOT_SUPPLIED",
            "revision": VANA_PIN,
            "candidates": []
        }

    require_revision(repo, VANA_PIN)

    paths = tree_paths(repo, VANA_PIN)

    patterns = {
        "archive_reader": re.compile(
            r"\bZipArchive\b|\bzip::|SevenZ|unrar",
            re.IGNORECASE
        ),
        "manifest": re.compile(
            r"mod\.toml",
            re.IGNORECASE
        ),
        "local_installer": re.compile(
            r"install[_a-z]*mod|mod[_a-z]*install|"
            r"install[_a-z]*archive|archive[_a-z]*install",
            re.IGNORECASE
        ),
        "archive_extension": re.compile(
            r'["\'](?:zip|7z|rar)["\']',
            re.IGNORECASE
        ),
        "download_location": re.compile(
            r"emulated/0/Download|downloads_dir|download_dir",
            re.IGNORECASE
        )
    }

    candidates = []

    for path in sorted(paths):
        if PurePosixPath(path).suffix.lower() not in {
            ".rs", ".kt", ".java"
        }:
            continue

        try:
            source = text_blob(repo, VANA_PIN, path)
        except UnicodeError:
            continue

        hits = collections.defaultdict(list)

        for number, line in enumerate(source.splitlines(), start=1):
            for category, pattern in patterns.items():
                if pattern.search(line):
                    hits[category].append(number)

        if not hits:
            continue

        if (
            "local_installer" in hits
            or "download_location" in hits
            or (
                "archive_reader" in hits
                and "manifest" in hits
            )
            or (
                "archive_extension" in hits
                and "manifest" in hits
            )
            or (
                "archive_reader" in hits
                and "mod" in path.lower()
            )
        ):
            candidates.append({
                "path": path,
                "sha256": sha256(source),
                "matching_line_numbers": dict(hits)
            })

    return {
        "status": (
            "SOURCE_LOCATIONS_FOUND_REVIEW_REQUIRED"
            if candidates
            else "VERIFY_INSTALLER_NOT_LOCATED"
        ),
        "revision": VANA_PIN,
        "candidates": candidates,
        "archive_layout_confirmed": False
    }


def run(args):
    fixture = load_json(FIXTURE)

    if fixture["xiv_revision"] != XIV_PIN:
        raise ValueError("Fixture XIV revision mismatch")

    if fixture["vana_revision"] != VANA_PIN:
        raise ValueError("Fixture Vana revision mismatch")

    xiv = args.xiv.resolve()
    vana = args.vana.resolve() if args.vana else None
    project = ROOT.parents[1]

    output = check_output_location(
        args.out,
        [project, xiv, vana]
    )

    require_revision(xiv, XIV_PIN)
    paths = tree_paths(xiv, XIV_PIN)

    unresolved = load_json(PART2 / "unresolved-assets.json")
    previous = load_json(PART2 / "summary.json")
    supplementary = load_json(PART2A / "summary.json")
    settings = load_json(PART2A / "manifest-settings.json")
    declared = load_json(PART2A / "declared-commands.json")

    errors = []
    queue = []

    def check(condition, label, actual=None):
        if not condition:
            errors.append({
                "check": label,
                "actual": actual
            })

    check(
        previous.get("mechanical_checks_passed") is True,
        "PART2_PREVIOUS_MECHANICAL_RESULT"
    )

    check(
        previous.get("lua_syntax_failures") == 0,
        "PART2_PREVIOUS_SYNTAX_RESULT"
    )

    check(
        previous.get("bundle_differences")
        == fixture["protected_bundle_differences"],
        "PART2_PROTECTED_DIVERGENCES"
    )

    check(
        supplementary.get("bundle_differences")
        == fixture["protected_bundle_differences"],
        "PART2A_PROTECTED_DIVERGENCES"
    )

    check(
        len(unresolved) == fixture["asset_occurrences"],
        "UNRESOLVED_OCCURRENCE_COUNT",
        len(unresolved)
    )

    groups = collections.Counter(
        classify_asset(row) for row in unresolved
    )

    check(
        dict(groups) == fixture["asset_groups"],
        "ASSET_GROUP_COUNTS",
        dict(groups)
    )

    status_packages = collections.Counter(
        row["path"].split("/", 1)[0]
        for row in unresolved
        if classify_asset(row) == "STATUS_BACKGROUND"
    )

    check(
        dict(status_packages)
        == fixture["status_background_packages"],
        "STATUS_BACKGROUND_PACKAGE_COUNTS",
        dict(status_packages)
    )

    (
        sources,
        physical,
        embedded,
        manifests,
        containers,
        extraction_errors
    ) = load_sources(xiv, paths)

    errors.extend(extraction_errors)

    check(
        len(physical) == fixture["physical_lua"],
        "PHYSICAL_LUA_COUNT",
        len(physical)
    )

    check(
        len(manifests) == fixture["manifest_count"],
        "MANIFEST_COUNT",
        len(manifests)
    )

    check(
        len(embedded) == fixture["embedded_candidates"],
        "EMBEDDED_MODULE_COUNT",
        len(embedded)
    )

    check(
        len(containers) == fixture["bundle_containers"],
        "BUNDLE_CONTAINER_COUNT",
        len(containers)
    )

    packages, source_classes, module_queue = resolve_modules(
        physical,
        embedded,
        manifests,
        containers
    )

    queue.extend(module_queue)

    records = []

    for path in sorted(sources):
        source_class = source_classes.get(
            path,
            "UNCLASSIFIED_SOURCE"
        )

        if source_class == "BUNDLE_CONTAINER":
            continue

        try:
            records.extend(
                scan_source(path, source_class, sources[path])
            )
        except ValueError as exc:
            errors.append({
                "path": path,
                "error": str(exc)
            })

    assets, dynamic = reconcile_assets(
        unresolved,
        sources,
        paths
    )

    asset_dispositions = collections.Counter(
        row["disposition"] for row in assets
    )

    for row in assets:
        if row["disposition"].startswith("VERIFY"):
            queue.append({
                "category": "ASSET_REVIEW",
                "occurrence": row["occurrence"],
                "disposition": row["disposition"]
            })

    check(
        dynamic["expected_fills"] == 600,
        "DYNAMIC_FILL_DOMAIN"
    )

    check(
        dynamic["expected_tracks"] == 4,
        "DYNAMIC_TRACK_DOMAIN"
    )

    check(
        dynamic["complete"],
        "DYNAMIC_PLAYER_ART_COMPLETENESS",
        {
            "missing_fills": len(dynamic["missing_fills"]),
            "missing_tracks": len(dynamic["missing_tracks"])
        }
    )

    unresolved_assets = sum(
        count
        for name, count in asset_dispositions.items()
        if name.startswith("VERIFY")
    )

    check(
        unresolved_assets == 0,
        "ASSET_DISPOSITIONS_REQUIRING_REVIEW",
        unresolved_assets
    )

    settings_rows = settings_review(settings)

    commands = command_registry(records, declared)

    check(
        commands["distinct_declared_names"]
        == fixture["declared_command_names"],
        "DECLARED_COMMAND_NAMES",
        commands["distinct_declared_names"]
    )

    check(
        commands["declaration_owner_relationships"]
        == fixture["declaration_owner_relationships"],
        "DECLARATION_RELATIONSHIPS",
        commands["declaration_owner_relationships"]
    )

    check(
        commands["declared_collisions"]
        == fixture["declared_collisions"],
        "DECLARED_COLLISIONS",
        commands["declared_collisions"]
    )

    providers = provider_registry(records, packages)

    recurring = filter_categories(
        records,
        {
            "frame_callback",
            "recurring_timer",
            "deferred_work"
        }
    )

    input_rows = filter_categories(
        records,
        {
            "gamepad_filter",
            "gamepad_snapshot",
            "keyboard_binding_candidate",
            "synthetic_key",
            "pointer_registration",
            "pointer_event_candidate",
            "hud_grip_candidate",
            "window_handler",
            "window_registration"
        }
    )

    native = filter_categories(
        records,
        {
            "native_call",
            "skin_call"
        }
    )

    storage = filter_categories(
        records,
        {
            "storage_access",
            "storage_save",
            "settings_access"
        }
    )

    installer = installer_locations(vana)

    for row in settings_rows:
        if row["review"]:
            queue.append({
                "category": "SETTING_REVIEW",
                "package": row["package"],
                "key": row["key"],
                "reasons": row["review"]
            })

    for row in providers["consumers"]:
        if row["resolution"] != "STATIC_SERVICE_CANDIDATE":
            queue.append({
                "category": "PROVIDER_REVIEW",
                "path": row["path"],
                "line": row["line"],
                "provider": row.get("requested_provider"),
                "service": row.get("service"),
                "resolution": row["resolution"]
            })

    queue.append({
        "category": "ANDROID_INSTALLER_REVIEW",
        "status": installer["status"]
    })

    queue.append({
        "category": "MANUAL_EFFECTIVE_SOURCE_REVIEW",
        "status": "REQUIRED"
    })

    counts_by_class = collections.Counter(
        source_classes.values()
    )

    counts_by_category = collections.Counter(
        record["category"] for record in records
    )

    summary = {
        "schema_version": 1,
        "phase": "0A",
        "part": "3A",
        "xiv_revision": XIV_PIN,
        "vana_revision": VANA_PIN,
        "manifest_count": len(manifests),
        "physical_lua": len(physical),
        "embedded_candidates": len(embedded),
        "bundle_containers": len(containers),
        "source_class_counts": dict(counts_by_class),
        "source_candidate_counts": dict(counts_by_category),
        "asset_occurrences": len(assets),
        "asset_groups": dict(groups),
        "asset_dispositions": dict(asset_dispositions),
        "asset_verify_count": unresolved_assets,
        "dynamic_player_art_complete": dynamic["complete"],
        "settings_count": len(settings_rows),
        "numeric_limit_candidates": sum(
            "HOST_NUMERIC_CHOICE_LIMIT" in row["review"]
            for row in settings_rows
        ),
        "declared_command_names": commands[
            "distinct_declared_names"
        ],
        "declared_collisions": commands[
            "declared_collisions"
        ],
        "provider_candidates": len(providers["providers"]),
        "consumer_candidates": len(providers["consumers"]),
        "installer_status": installer["status"],
        "review_queue_count": len(queue),
        "errors": errors,
        "mechanical_collection_passed": not errors,
        "semantic_audit_complete": False,
        "effective_runtime_execution_confirmed": False,
        "lua_executed": False,
        "android_tested": False,
        "source_diffs_emitted": False,
        "bundles_regenerated": False,
        "migration_written": False,
        "archive_created": False,
        "phase_0b_started": False
    }

    reports = {
        "summary.json": summary,
        "module-resolution.json": {
            "packages": packages,
            "source_classes": source_classes,
            "runtime_execution_confirmed": False
        },
        "source-candidates.json": records,
        "asset-reconciliation.json": assets,
        "dynamic-player-art.json": dynamic,
        "manifest-settings-review.json": settings_rows,
        "command-registry.json": commands,
        "provider-registry.json": providers,
        "recurring-work.json": recurring,
        "input-review.json": input_rows,
        "native-review.json": native,
        "storage-review.json": storage,
        "installer-locations.json": installer,
        "review-queue.json": queue
    }

    output.mkdir()

    for name, value in reports.items():
        write_json(output, name, value)

    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"Reports written: {output}")

    return 0 if not errors else 1


class Part3Tests(unittest.TestCase):

    def test_apostrophe_inside_double_quote(self):
        source = (
            'local path = "img/actions/example/owner'
            "'"
            's_icon.png"'
        )

        self.assertEqual(
            full_image_tokens(source, 1),
            ["img/actions/example/owner's_icon.png"]
        )

    def test_double_quote_inside_single_quote(self):
        source = """local value = 'a"b.png'"""

        self.assertEqual(
            full_image_tokens(source, 1),
            ['a"b.png']
        )

    def test_ignore_line_comment(self):
        source = '-- commands.register("bad", function() end)\n'

        self.assertEqual(scan_source("x", "test", source), [])

    def test_ignore_long_comment(self):
        source = (
            '--[=[\n'
            'timer.every(0.1, callback)\n'
            ']=]\n'
        )

        self.assertEqual(scan_source("x", "test", source), [])

    def test_long_string(self):
        tokens = tokenize("return [==[\nabc\n]==]")

        self.assertEqual(tokens[-1].kind, "long")
        self.assertEqual(tokens[-1].value, "abc\n")

    def test_embedded_module(self):
        source = (
            'return {["src.example"]=[=[\n'
            'return 1\n'
            ']=]}'
        )

        self.assertEqual(
            extract_embedded(source),
            {"src.example": "return 1\n"}
        )

    def test_duplicate_embedded_module_rejected(self):
        source = (
            'return {["a"]=[[one]],["a"]=[[two]]}'
        )

        with self.assertRaises(ValueError):
            extract_embedded(source)

    def test_literal_chunk_order(self):
        source = 'local chunks={"_m18_01","_m18_00"}'

        self.assertEqual(
            literal_table(tokenize(source), "chunks"),
            ["_m18_01", "_m18_00"]
        )

    def test_pad_fragment_resolution(self):
        source = """local value = "img/example/owner's_icon.png" """

        row = {
            "line": 1,
            "literal": "s_icon.png"
        }

        paths = {"pad-bars/img/example/owner's_icon.png"}

        result = recover_pad_fragment(
            row,
            source,
            paths,
            {item.casefold() for item in paths}
        )

        self.assertEqual(
            result["disposition"],
            "SCANNER_FRAGMENT_RESOLVED"
        )

    def test_case_sensitive_path(self):
        self.assertEqual(
            check_path("A.png", {"a.png"}, {"a.png"}),
            "CASE_MISMATCH"
        )

    def test_dynamic_fill_count(self):
        result = dynamic_player_art(set())

        self.assertEqual(result["expected_fills"], 600)
        self.assertEqual(result["expected_tracks"], 4)
        self.assertEqual(len(result["missing_fills"]), 600)

    def test_dynamic_fill_zero_excluded(self):
        result = dynamic_player_art(set())

        self.assertFalse(
            any(
                path.endswith("_000.png")
                for path in result["missing_fills"]
            )
        )

    def test_complete_dynamic_family(self):
        empty = dynamic_player_art(set())

        paths = set(
            empty["missing_fills"] + empty["missing_tracks"]
        )

        self.assertTrue(dynamic_player_art(paths)["complete"])

    def test_settings_limit(self):
        settings = {
            "example": {
                "offset": {
                    "type": "int",
                    "min": -1200,
                    "max": 1200,
                    "step": 4
                }
            }
        }

        row = settings_review(settings)[0]

        self.assertEqual(row["mathematical_choices"], 601)
        self.assertEqual(row["host_choice_count"], 201)
        self.assertEqual(row["host_last_choice"], -400)

    def test_settings_no_limit(self):
        settings = {
            "example": {
                "scale": {
                    "type": "int",
                    "min": 50,
                    "max": 200,
                    "step": 1
                }
            }
        }

        self.assertEqual(settings_review(settings)[0]["review"], [])

    def test_provider_call(self):
        source = "pcall(mods.call,'legacy','editing')"

        rows = scan_source("x", "test", source)

        consumers = filter_categories(rows, {"consumer"})

        self.assertEqual(len(consumers), 1)
        self.assertEqual(
            consumers[0]["requested_provider"],
            "legacy"
        )
        self.assertEqual(consumers[0]["service"], "editing")

    def test_dynamic_command(self):
        rows = scan_source(
            "x",
            "test",
            "commands.register(name, callback)"
        )

        self.assertTrue(rows[0]["dynamic"])

    def test_frame_timer_separation(self):
        rows = scan_source(
            "x",
            "test",
            "events.on('frame', draw);timer.every(0.25, refresh)"
        )

        self.assertEqual(rows[0]["category"], "frame_callback")
        self.assertEqual(rows[1]["category"], "recurring_timer")
        self.assertEqual(rows[1]["nominal_hz"], 4.0)

    def test_synthetic_keyboard(self):
        rows = scan_source(
            "x",
            "test",
            'input.press("escape")'
        )

        self.assertEqual(rows[0]["category"], "synthetic_key")
        self.assertEqual(rows[0]["key"], "escape")

    def test_storage_inventory(self):
        rows = scan_source(
            "x",
            "test",
            "local x=storage.account.bars;storage.save()"
        )

        categories = {item["category"] for item in rows}

        self.assertEqual(
            categories,
            {"storage_access", "storage_save"}
        )

    def test_command_collision(self):
        declared = {
            "buffs": ["xiv-rdm-buffs", "xiv-spell-groups"],
            "xpb": ["player-bars-xiv"]
        }

        result = command_registry([], declared)

        self.assertEqual(result["distinct_declared_names"], 2)
        self.assertEqual(
            result["declaration_owner_relationships"],
            3
        )
        self.assertIn("buffs", result["declared_collisions"])

    def test_embedded_precedence(self):
        physical = {
            "example/init.lua": (
                'local module_sources={};'
                'local native_require=require;'
                'local function install() end;'
                'local chunks={"_m18_00"};'
                'local imports={"src.model"}'
            ),
            "example/_m18_00.lua": "",
            "example/src/model.lua": "return 1"
        }

        embedded = {
            "example/_m18_00.lua::src.model": "return 2"
        }

        manifests = {
            "example/mod.toml": {"name": "Example"}
        }

        containers = {
            "example/_m18_00.lua": ["src.model"]
        }

        packages, classes, queue = resolve_modules(
            physical,
            embedded,
            manifests,
            containers
        )

        self.assertEqual(
            classes["example/src/model.lua"],
            "SHADOWED_LOOSE_CANDIDATE"
        )

        self.assertEqual(
            classes["example/_m18_00.lua::src.model"],
            "EMBEDDED_STARTUP_CANDIDATE"
        )

        self.assertFalse(
            packages[0]["embedded_modules"][0]["normalized_equal"]
        )

        self.assertEqual(queue, [])

    def test_background_guard_pattern(self):
        source = """
        function R:status()
          if X.exists("img/debuff_icons/icon_bg.png") then
            self:image(id, "img/debuff_icons/icon_bg.png")
          else
            self:put("icon", id, {kind="status"})
          end
        end
        """

        self.assertTrue(
            background_behavior(source)["matching_pattern"]
        )

    def test_unprotected_background_not_accepted(self):
        source = """
        function R:status()
          self:image(id, "img/debuff_icons/icon_bg.png")
        end
        """

        self.assertFalse(
            background_behavior(source)["matching_pattern"]
        )


def main():
    parser = argparse.ArgumentParser(
        description="XIHQ Vana Phase 0A Part 3A semantic collection"
    )

    parser.add_argument(
        "--self-test",
        action="store_true"
    )

    parser.add_argument(
        "--xiv",
        type=Path
    )

    parser.add_argument(
        "--vana",
        type=Path
    )

    parser.add_argument(
        "--out",
        type=Path
    )

    args = parser.parse_args()

    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            Part3Tests
        )

        result = unittest.TextTestRunner(
            verbosity=2
        ).run(suite)

        return 0 if result.wasSuccessful() else 1

    if args.xiv is None or args.out is None:
        parser.error("--xiv and --out are required for collection")

    try:
        return run(args)
    except (
        OSError,
        ValueError,
        RuntimeError,
        KeyError,
        TypeError,
        UnicodeError
    ) as exc:
        print(
            f"Part 3 collection failed: {exc}",
            file=sys.stderr
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())

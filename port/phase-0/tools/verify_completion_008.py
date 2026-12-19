#!/usr/bin/env python3
"""
XIHQ Vana Phase 0A completion-review validator, response 008.

Requirements:
    Python 3.11+
    Git
    Existing Phase 0A Part 3 generated report
    Existing pinned XIV and Vana Git repositories

This program:
    - Reads existing generated evidence.
    - Reads Git objects at explicit revisions.
    - Does not execute Lua.
    - Does not extract or regenerate bundles.
    - Does not access Android.
    - Does not alter any source repository.
    - Does not emit upstream source bodies or diffs.
    - Does not create a mod or archive.
    - Does not declare Phase 0A complete.

Exit codes:
    0: Supplemental evidence checks passed.
    1: Evidence or regression mismatch.
    2: Invocation or input failure.
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

FIXTURE = (
    ROOT
    / "tests"
    / "regression"
    / "phase-0a-completion-008.json"
)

REPORT = ROOT / "phase-0a-e698ed5-part3-report"

XIV_PIN = "e698ed53f7feb0cad7ebc08cda7871ea42eb88fd"
VANA_PIN = "de46e1bda5281aa517f2bc3fcc7e24f96da3c668"

WORK_CATEGORIES = (
    "frame_callback",
    "recurring_timer",
    "deferred_work",
)

SHADOWED = "SHADOWED_LOOSE_CANDIDATE"

GAMEPAD_REGISTRATION = re.compile(
    r"\b(?:input|pin|pad_input)\s*\.\s*on_pad\s*\("
    r"|\bpcall\s*\(\s*(?:input|pin|pad_input)"
    r"\s*\.\s*on_pad\s*,"
)

KEYBOARD_REGISTRATION = re.compile(
    r"\bbinds\s*\.\s*(?:set|unset)\b"
    r"|\b(?:input|pin|pad_input)\s*\.\s*on_key\b"
)

STORAGE_PATTERN = re.compile(
    r"\bstorage\s*\.\s*(account|character)"
    r"(?:\s*\.\s*([A-Za-z_][A-Za-z0-9_]*))?"
)

FILE_PERSISTENCE = re.compile(
    r"\b(?:fs|deps)\s*\.\s*"
    r"(read|write|append|remove|rename)\b"
)

SERVICE_CALL = re.compile(
    r"\b(?:X\.call|mods\.call|call)"
    r"\s*\(\s*['\"]([^'\"]+)['\"]"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
)

SERVICE_PCALL = re.compile(
    r"\bpcall\s*\(\s*mods\.call"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
    r"\s*,\s*['\"]([^'\"]+)['\"]"
)

SERVICE_PROVIDER = re.compile(
    r"\bmods\s*\.\s*provide"
    r"\s*\(\s*['\"]([^'\"]+)['\"]"
)

NATIVE_OPERATION = re.compile(
    r"\bui\s*\.\s*(native|skin)\s*\."
    r"\s*([A-Za-z_][A-Za-z0-9_]*)"
)

POINTER_SITE = re.compile(
    r"\bhud\s*\.\s*on\b"
    r"|\binput\s*\.\s*on_mouse\b"
    r"|\bR\s*:\s*grip\b"
)

IMPORT_PATTERN = re.compile(
    r"\brequire\s*(?:\(\s*)?"
    r"['\"]([A-Za-z0-9_.-]+)['\"]"
)


class InputError(Exception):
    """Unavailable or structurally invalid evidence."""


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise InputError(f"Cannot read {path}: {exc}") from exc


def git(repo: Path, *args: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        reason = proc.stderr.decode(
            "utf-8", errors="replace"
        ).strip()
        raise InputError(
            f"Git operation failed in {repo}: {reason}"
        )
    return proc.stdout


def check_revision(repo: Path, pin: str) -> None:
    resolved = git(
        repo, "rev-parse", "--verify", f"{pin}^{{commit}}"
    ).decode("ascii").strip()

    if resolved != pin:
        raise InputError(
            f"Revision mismatch: expected {pin}, got {resolved}"
        )


def git_paths(repo: Path, pin: str) -> list[str]:
    raw = git(
        repo,
        "ls-tree",
        "-r",
        "-z",
        "--name-only",
        pin,
    )
    return [
        item.decode("utf-8")
        for item in raw.split(b"\0")
        if item
    ]


def git_text(repo: Path, pin: str, path: str) -> str:
    raw = git(repo, "show", f"{pin}:{path}")
    return raw.decode("utf-8-sig", errors="replace")


def counts_dict(counter, categories):
    return {
        key: int(counter.get(key, 0))
        for key in categories
    }


def check_equal(errors, label, actual, expected):
    if actual != expected:
        errors.append(
            {
                "check": label,
                "expected": expected,
                "actual": actual,
            }
        )


def provider_group(row):
    path = row.get("path", "")
    provider = row.get("provider")
    service = row.get("service")

    if (
        provider == "pad-bars-expanded"
        and service == "editing"
    ):
        return "PAD_EDITING"

    if provider == "skillchain" and service == "rules":
        return "SKILLCHAIN_RULES"

    if path == "suggestions/facts.lua":
        return "SUGGESTIONS_FACTS_WRAPPER"

    if path == "xiv-config/init.lua":
        return "CONFIG_DYNAMIC"

    if (
        path.startswith("xiv-notify/")
        and service == "busy"
    ):
        return "NOTIFY_BUSY"

    if (
        path == "xiv-party-list/init.lua"
        and provider == "target-bar-xiv"
    ):
        return "PARTY_CAST"

    if (
        path.endswith("::src.xiv")
        or path.endswith("/src/xiv.lua")
    ) and provider is None and service is None:
        return "SHARED_XIV_WRAPPER"

    return "UNCLASSIFIED"


def review_queue(rows):
    if not isinstance(rows, list):
        raise InputError("review-queue.json must be an array")

    categories = collections.Counter()
    groups = collections.Counter()
    numeric = collections.defaultdict(list)
    unclassified = []

    for row in rows:
        category = row["category"]
        categories[category] += 1

        if category == "SETTING_REVIEW":
            numeric[row["package"]].append(row["key"])

        if category == "PROVIDER_REVIEW":
            group = provider_group(row)
            groups[group] += 1
            if group == "UNCLASSIFIED":
                unclassified.append(row)

    return {
        "categories": dict(sorted(categories.items())),
        "provider_groups": dict(sorted(groups.items())),
        "numeric_settings": {
            name: sorted(keys)
            for name, keys in sorted(numeric.items())
        },
        "unclassified": unclassified,
    }


def recurring_inventory(rows, package_names):
    if not isinstance(rows, list):
        raise InputError("recurring-work.json must be an array")

    raw = collections.Counter()
    shadowed = collections.Counter()
    retained = collections.Counter()

    by_package = {
        name: collections.Counter()
        for name in package_names
    }

    unresolved_intervals = []
    retained_sites = []
    unknown_classes = []

    accepted_classes = {
        "MANIFEST_ENTRY",
        "PHYSICAL_CANDIDATE",
        "EMBEDDED_STARTUP_CANDIDATE",
        "EMBEDDED_INSTALLED_CANDIDATE",
        "SHADOWED_LOOSE_CANDIDATE",
        "BUNDLE_CONTAINER",
    }

    for row in rows:
        category = row["category"]

        if category not in WORK_CATEGORIES:
            raise InputError(
                f"Unexpected work category: {category}"
            )

        source_class = row["source_class"]
        package = row["path"].split("/", 1)[0]

        raw[category] += 1

        if source_class not in accepted_classes:
            unknown_classes.append(
                {
                    "path": row["path"],
                    "source_class": source_class,
                }
            )

        if source_class == SHADOWED:
            shadowed[category] += 1
            continue

        retained[category] += 1
        by_package.setdefault(
            package, collections.Counter()
        )[category] += 1

        site = {
            "package": package,
            "path": row["path"],
            "line": row["line"],
            "category": category,
            "source_class": source_class,
        }

        if category == "recurring_timer":
            interval = row.get("interval_seconds")
            site["reported_interval_seconds"] = interval

            if interval is None:
                unresolved_intervals.append(
                    {
                        "path": row["path"],
                        "line": row["line"],
                    }
                )

        retained_sites.append(site)

    return {
        "raw": counts_dict(raw, WORK_CATEGORIES),
        "shadowed": counts_dict(
            shadowed, WORK_CATEGORIES
        ),
        "non_shadowed": counts_dict(
            retained, WORK_CATEGORIES
        ),
        "by_package": {
            package: [
                int(counter.get(category, 0))
                for category in WORK_CATEGORIES
            ]
            for package, counter in sorted(
                by_package.items()
            )
        },
        "unresolved_intervals": unresolved_intervals,
        "unknown_classes": unknown_classes,
        "retained_sites": retained_sites,
    }


def module_inventory(report):
    packages = report.get("packages")
    if not isinstance(packages, list):
        raise InputError(
            "Missing module-resolution packages"
        )

    modules = []
    divergent = []
    indirect = []
    shadows = set()
    unconfirmed_precedence = []
    invalid_hashes = []

    for package in packages:
        for module in package.get("embedded_modules", []):
            name = module["virtual_path"]
            modules.append(name)

            if module.get("normalized_equal") is False:
                divergent.append(name)

            if module.get("startup_import_candidate") is False:
                indirect.append(name)

            if (
                module.get("recognized_precedence") is True
                and module.get("loose_present") is True
            ):
                shadows.add(module["loose_path"])
            else:
                unconfirmed_precedence.append(name)

            for field in (
                "embedded_sha256",
                "loose_sha256",
            ):
                value = module.get(field)
                if not isinstance(value, str) or not re.fullmatch(
                    r"[0-9a-f]{64}", value
                ):
                    invalid_hashes.append(
                        {"path": name, "field": field}
                    )

    return {
        "package_count": len(packages),
        "embedded_count": len(modules),
        "unique_embedded_count": len(set(modules)),
        "divergent": sorted(divergent),
        "indirect": sorted(indirect),
        "shadowed_loose_paths": sorted(shadows),
        "unconfirmed_precedence": sorted(
            unconfirmed_precedence
        ),
        "invalid_hashes": invalid_hashes,
    }


def check_summary(summary, fixture, errors):
    for field in (
        "xiv_revision",
        "vana_revision",
        "physical_lua",
        "embedded_candidates",
        "bundle_containers",
        "settings_count",
        "numeric_limit_candidates",
        "declared_command_names",
        "declared_collisions",
        "asset_occurrences",
        "asset_dispositions",
    ):
        check_equal(
            errors, field, summary.get(field), fixture[field]
        )

    check_equal(
        errors,
        "manifest_count",
        summary.get("manifest_count"),
        fixture["manifests"],
    )

    for field in (
        "android_tested",
        "archive_created",
        "bundles_regenerated",
        "effective_runtime_execution_confirmed",
        "lua_executed",
        "migration_written",
        "phase_0b_started",
        "semantic_audit_complete",
    ):
        check_equal(
            errors, field, summary.get(field), False
        )

    check_equal(
        errors,
        "mechanical_collection_passed",
        summary.get("mechanical_collection_passed"),
        True,
    )

    check_equal(
        errors,
        "dynamic_player_art_complete",
        summary.get("dynamic_player_art_complete"),
        True,
    )

    check_equal(
        errors,
        "asset_verify_count",
        summary.get("asset_verify_count"),
        0,
    )

    check_equal(
        errors,
        "review_queue_count",
        summary.get("review_queue_count"),
        sum(fixture["review_queue"].values()),
    )

    check_equal(
        errors,
        "errors",
        summary.get("errors"),
        [],
    )


def source_sites(text, path):
    records = []

    for number, raw_line in enumerate(
        text.splitlines(), start=1
    ):
        line = raw_line.strip()

        if not line or line.startswith("--"):
            continue

        def add(kind, **fields):
            records.append(
                {
                    "path": path,
                    "line": number,
                    "kind": kind,
                    **fields,
                }
            )

        if GAMEPAD_REGISTRATION.search(line):
            add("gamepad_registration_candidate")

        if KEYBOARD_REGISTRATION.search(line):
            add("keyboard_binding_candidate")

        if POINTER_SITE.search(line):
            add("pointer_registration_candidate")

        for match in STORAGE_PATTERN.finditer(line):
            add(
                "storage_root_candidate",
                scope=match.group(1),
                field=match.group(2),
            )

        for match in FILE_PERSISTENCE.finditer(line):
            add(
                "file_operation_candidate",
                operation=match.group(1),
            )

        for regex in (SERVICE_CALL, SERVICE_PCALL):
            for match in regex.finditer(line):
                add(
                    "literal_service_call_candidate",
                    provider=match.group(1),
                    service=match.group(2),
                )

        for match in SERVICE_PROVIDER.finditer(line):
            add(
                "service_registration_candidate",
                service=match.group(1),
            )

        for match in NATIVE_OPERATION.finditer(line):
            add(
                "native_operation_candidate",
                namespace=match.group(1),
                operation=match.group(2),
            )

        for match in IMPORT_PATTERN.finditer(line):
            add(
                "literal_import_candidate",
                module=match.group(1),
            )

    return records


def supplementary_xiv_scan(repo, pin, shadow_paths):
    paths = [
        path for path in git_paths(repo, pin)
        if path.endswith(".lua")
    ]

    records = []
    for path in sorted(paths):
        text = git_text(repo, pin, path)

        if path in shadow_paths:
            representation = "SHADOWED_LOOSE"
        elif re.search(r"/_m18_\d+\.lua$", path):
            representation = "BUNDLE_CONTAINER_TEXT"
        else:
            representation = "PHYSICAL_SOURCE"

        for record in source_sites(text, path):
            record["representation"] = representation
            records.append(record)

    return {
        "physical_lua_count": len(paths),
        "candidate_counts": dict(
            sorted(
                collections.Counter(
                    row["kind"] for row in records
                ).items()
            )
        ),
        "records": records,
        "limitations": [
            "Supplementary lexical search, not a Lua parser.",
            "Aliases outside recognized patterns remain reviewable.",
            "Bundle container text is not a second runtime instance.",
            "Reported source sites are not activation evidence.",
            "File operations include reads and possible non-save data.",
        ],
    }


def find_client_candidates(repo, pin):
    paths = git_paths(repo, pin)

    candidates = [
        path
        for path in paths
        if "skillchain" in path.lower()
        and path.lower().endswith(
            (".lua", ".toml", ".rs", ".json")
        )
    ]

    declarations = []

    for path in candidates:
        if not path.endswith(".lua"):
            continue

        text = git_text(repo, pin, path)

        for row in source_sites(text, path):
            if row["kind"] == "service_registration_candidate":
                declarations.append(row)

    return {
        "candidate_paths": sorted(candidates),
        "service_declaration_candidates": declarations,
        "runtime_availability_confirmed": False,
        "absence_proven": False,
    }


def required_source_check(
    repo, pin, path, patterns, errors
):
    text = git_text(repo, pin, path)
    result = {}

    for label, pattern in patterns.items():
        found = re.search(pattern, text, re.MULTILINE)
        result[label] = bool(found)

        if not found:
            errors.append(
                {
                    "check": "source_marker",
                    "path": path,
                    "marker": label,
                    "expected": True,
                    "actual": False,
                }
            )

    return result


def verify_source_markers(xiv, vana, errors):
    result = {}

    xiv_checks = {
        "xiv-enemy-info/init.lua": {
            "aliased_pad_registration":
                r"pcall\s*\(\s*pad_input\.on_pad\s*,",
            "blocked_guard":
                r"\be\.blocked\b",
        },
        "xiv-hud-toggles/init.lua": {
            "aliased_pad_registration":
                r"pcall\s*\(\s*pin\.on_pad\s*,",
            "chat_restoration":
                r"\bxht_chat\b",
        },
        "hotbars-xiv/src/keys.lua": {
            "binds_set":
                r"\bbinds\.set\b",
            "binds_unset":
                r"\bbinds\.unset\b",
        },
        "hotbars-xiv/src/data.lua": {
            "macros_file":
                r"""['"]macros\.json['"]""",
            "last_member":
                r"\bhbx_last\b",
        },
        "xiv-config/init.lua": {
            "named_layouts":
                r"storage\.account\.layouts",
            "owners":
                r"\bowners\s*=\s*plan\b",
        },
        "xiv-spell-groups/sort.lua": {
            "character_scope":
                r"storage\.character",
            "orders":
                r"\.orders\b",
        },
        "xiv-spell-groups/prune.lua": {
            "character_scope":
                r"storage\.character",
            "off_table":
                r"\.off\b",
        },
        "xiv-spell-groups/window.lua": {
            "follow_interval":
                r"\bFOLLOW\s*=\s*0\.05\b",
            "follow_timer":
                r"timer\.every\s*\(\s*FOLLOW\s*,",
        },
        "xiv-buff-bar/src/bar.lua": {
            "drag_delta":
                r"storage\.account\.xbb",
        },
        "xiv-party-list/init.lua": {
            "batch_cast":
                r"""cast_call\s*\(\s*['"]casts_for['"]""",
            "individual_cast":
                r"""cast_call\s*\(\s*['"]cast['"]""",
            "status_order":
                r"storage\.account\.status_order",
            "status_hidden":
                r"storage\.account\.status_hidden",
        },
        "suggestions/facts.lua": {
            "skillchain_weapon_skills":
                r"""call\s*\(\s*['"]skillchain['"]"""
                r"""\s*,\s*['"]weapon_skills['"]""",
            "skillchain_facts":
                r"""call\s*\(\s*['"]skillchain['"]"""
                r"""\s*,\s*['"]facts['"]""",
            "timer_effects":
                r"""call\s*\(\s*['"]timers['"]"""
                r"""\s*,\s*['"]effects_on['"]""",
        },
        "target-bar-xiv/init.lua": {
            "provides_cast":
                r"""mods\.provide\s*\(\s*['"]cast['"]""",
            "provides_casts_for":
                r"""mods\.provide\s*\(\s*['"]casts_for['"]""",
        },
        "timers/init.lua": {
            "provides_effects":
                r"""mods\.provide\s*\(\s*['"]effects_on['"]""",
        },
    }

    for path, patterns in xiv_checks.items():
        result["xiv:" + path] = required_source_check(
            xiv, XIV_PIN, path, patterns, errors
        )

    vana_checks = {
        "crates/vana-client/src/client/lua/input.rs": {
            "pad_filter":
                r"\bfn\s+pad_filter\s*\(",
            "filter_list":
                r"\bfn\s+filter_list\s*\(",
            "blocked_release":
                r"\bwas\s*&&\s*!down\b",
            "taken_mask":
                r"\bpad_taken\b",
        },
        "crates/vana-client/src/modpack.rs": {
            "lua_prefix":
                r"\bfn\s+lua_prefix\s*\(",
            "lua_target":
                r"\bfn\s+lua_target\s*\(",
            "lua_manifest":
                r"\bfn\s+lua_manifest\s*\(",
            "lua_pack":
                r"\bfn\s+lua_pack\s*\(",
            "archive_test":
                r"\bfn\s+lua_mod_archives\s*\(",
        },
    }

    for path, patterns in vana_checks.items():
        result["vana:" + path] = required_source_check(
            vana, VANA_PIN, path, patterns, errors
        )

    return result


def ensure_output_allowed(out, repositories):
    resolved = out.resolve()

    if out.exists():
        raise InputError(
            f"Output directory already exists: {out}"
        )

    for repo in repositories:
        repo = repo.resolve()
        if resolved == repo or repo in resolved.parents:
            raise InputError(
                f"Output must be outside repository: {repo}"
            )


def write_json(directory, name, value):
    path = directory / name
    path.write_text(
        json.dumps(
            value,
            indent=2,
            ensure_ascii=False,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )


def run(args):
    fixture = read_json(FIXTURE)

    if fixture["xiv_revision"] != XIV_PIN:
        raise InputError("Unexpected XIV fixture revision")

    if fixture["vana_revision"] != VANA_PIN:
        raise InputError("Unexpected Vana fixture revision")

    project_root = ROOT.parents[1]

    ensure_output_allowed(
        args.out,
        [project_root, args.xiv, args.vana],
    )

    check_revision(args.xiv, XIV_PIN)
    check_revision(args.vana, VANA_PIN)

    summary = read_json(REPORT / "summary.json")
    queue = review_queue(
        read_json(REPORT / "review-queue.json")
    )

    recurring = recurring_inventory(
        read_json(REPORT / "recurring-work.json"),
        fixture["recurring_by_package"],
    )

    modules = module_inventory(
        read_json(REPORT / "module-resolution.json")
    )

    errors = []
    check_summary(summary, fixture, errors)

    check_equal(
        errors,
        "review_queue_categories",
        queue["categories"],
        fixture["review_queue"],
    )

    check_equal(
        errors,
        "review_provider_groups",
        queue["provider_groups"],
        fixture["provider_review_groups"],
    )

    check_equal(
        errors,
        "review_numeric_settings",
        queue["numeric_settings"],
        {
            name: sorted(keys)
            for name, keys in fixture[
                "numeric_settings"
            ].items()
        },
    )

    check_equal(
        errors,
        "unclassified_provider_rows",
        queue["unclassified"],
        [],
    )

    for actual_name, fixture_name in (
        ("raw", "recurring_raw"),
        ("shadowed", "recurring_shadowed"),
        ("non_shadowed", "recurring_non_shadowed"),
        ("by_package", "recurring_by_package"),
    ):
        check_equal(
            errors,
            fixture_name,
            recurring[actual_name],
            fixture[fixture_name],
        )

    check_equal(
        errors,
        "recurring_unknown_classes",
        recurring["unknown_classes"],
        [],
    )

    check_equal(
        errors,
        "module_package_count",
        modules["package_count"],
        fixture["manifests"],
    )

    check_equal(
        errors,
        "module_embedded_count",
        modules["embedded_count"],
        fixture["embedded_candidates"],
    )

    check_equal(
        errors,
        "module_unique_embedded_count",
        modules["unique_embedded_count"],
        fixture["embedded_candidates"],
    )

    check_equal(
        errors,
        "protected_divergences",
        modules["divergent"],
        sorted(
            fixture["protected_divergences"].values()
        ),
    )

    check_equal(
        errors,
        "indirect_status_modules",
        modules["indirect"],
        sorted(
            [
                fixture["protected_divergences"]["B04"],
                fixture["protected_divergences"]["B05"],
            ]
        ),
    )

    check_equal(
        errors,
        "module_invalid_hashes",
        modules["invalid_hashes"],
        [],
    )

    markers = verify_source_markers(
        args.xiv, args.vana, errors
    )

    scan = supplementary_xiv_scan(
        args.xiv,
        XIV_PIN,
        set(modules["shadowed_loose_paths"]),
    )

    check_equal(
        errors,
        "physical_source_count",
        scan["physical_lua_count"],
        fixture["physical_lua"],
    )

    expected_sites = set(
        fixture["identified_registration_sites"]
    )

    observed_sites = {
        row["path"]
        for row in scan["records"]
        if row["kind"] == "gamepad_registration_candidate"
        and row["representation"] != "SHADOWED_LOOSE"
    }

    missing_sites = sorted(
        expected_sites - observed_sites
    )

    check_equal(
        errors,
        "missing_identified_gamepad_sites",
        missing_sites,
        [],
    )

    extra_sites = sorted(
        observed_sites - expected_sites
    )

    client_candidates = find_client_candidates(
        args.vana, VANA_PIN
    )

    result = {
        "schema_version": 1,
        "response": "008",
        "phase": "0A",
        "xiv_revision": XIV_PIN,
        "vana_revision": VANA_PIN,
        "supplementary_checks_passed": not errors,
        "errors": errors,
        "new_gamepad_candidate_paths": extra_sites,
        "unconfirmed_module_precedence": (
            modules["unconfirmed_precedence"]
        ),
        "review_queue_count": sum(
            queue["categories"].values()
        ),
        "remaining_static": fixture["remaining_static"],
        "runtime_verify": fixture["runtime_verify"],
        "semantic_audit_complete": False,
        "phase_0b_started": False,
        "lua_executed": False,
        "android_tested": False,
        "migration_written": False,
        "archive_created": False,
        "bundles_regenerated": False,
        "source_bodies_emitted": False,
        "source_diffs_emitted": False,
    }

    args.out.mkdir(parents=True, exist_ok=False)

    write_json(args.out, "summary.json", result)
    write_json(args.out, "queue-groups.json", queue)
    write_json(
        args.out, "recurring-reconciliation.json", recurring
    )
    write_json(
        args.out, "module-reconciliation.json", modules
    )
    write_json(args.out, "source-markers.json", markers)
    write_json(
        args.out, "supplementary-source-sites.json", scan
    )
    write_json(
        args.out,
        "vana-skillchain-candidates.json",
        client_candidates,
    )

    print(json.dumps(result, indent=2, sort_keys=True))

    if errors:
        print(
            "FAIL: supplemental evidence mismatch.",
            file=sys.stderr,
        )
        return 1

    print(
        "PASS: supplemental evidence checks only. "
        "Phase 0A semantic closure remains a manual decision."
    )
    return 0


class CompletionTests(unittest.TestCase):
    def test_pad_alias_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-parser/init.lua",
                    "provider": "pad-bars-expanded",
                    "service": "editing",
                }
            ),
            "PAD_EDITING",
        )

    def test_wrapper_embedded(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "focus-target-xiv/"
                            "_m18_01.lua::src.xiv",
                    "provider": None,
                    "service": None,
                }
            ),
            "SHARED_XIV_WRAPPER",
        )

    def test_wrapper_loose(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-enemy-info/src/xiv.lua",
                    "provider": None,
                    "service": None,
                }
            ),
            "SHARED_XIV_WRAPPER",
        )

    def test_unknown_is_not_silently_accepted(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "unknown/init.lua",
                    "provider": "unknown",
                    "service": "unknown",
                }
            ),
            "UNCLASSIFIED",
        )

    def test_suggestions_group(self):
        self.assertEqual(
            provider_group(
                {"path": "suggestions/facts.lua"}
            ),
            "SUGGESTIONS_FACTS_WRAPPER",
        )

    def test_notify_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-notify/src/requests.lua",
                    "service": "busy",
                }
            ),
            "NOTIFY_BUSY",
        )

    def test_party_group(self):
        self.assertEqual(
            provider_group(
                {
                    "path": "xiv-party-list/init.lua",
                    "provider": "target-bar-xiv",
                    "service": None,
                }
            ),
            "PARTY_CAST",
        )

    def test_numeric_records_not_collapsed(self):
        result = review_queue(
            [
                {
                    "category": "SETTING_REVIEW",
                    "package": "example",
                    "key": "x",
                },
                {
                    "category": "SETTING_REVIEW",
                    "package": "example",
                    "key": "y",
                },
            ]
        )
        self.assertEqual(
            result["numeric_settings"],
            {"example": ["x", "y"]},
        )

    def test_shadowed_timer_removed(self):
        rows = [
            {
                "category": "recurring_timer",
                "path": "example/init.lua",
                "source_class": "MANIFEST_ENTRY",
                "interval_seconds": 0.25,
                "line": 1,
            },
            {
                "category": "recurring_timer",
                "path": "example/src/test.lua",
                "source_class": SHADOWED,
                "interval_seconds": 0.25,
                "line": 2,
            },
        ]
        result = recurring_inventory(rows, ["example"])

        self.assertEqual(
            result["raw"]["recurring_timer"], 2
        )
        self.assertEqual(
            result["shadowed"]["recurring_timer"], 1
        )
        self.assertEqual(
            result["non_shadowed"]["recurring_timer"], 1
        )

    def test_unknown_timer_period_preserved(self):
        result = recurring_inventory(
            [
                {
                    "category": "recurring_timer",
                    "path": "example/window.lua",
                    "source_class": "PHYSICAL_CANDIDATE",
                    "interval_seconds": None,
                    "line": 4,
                }
            ],
            ["example"],
        )
        self.assertEqual(
            len(result["unresolved_intervals"]), 1
        )

    def test_empty_package_retained(self):
        result = recurring_inventory([], ["example"])
        self.assertEqual(
            result["by_package"]["example"], [0, 0, 0]
        )

    def test_gamepad_alias_detection(self):
        text = (
            "pcall(pin.on_pad, function(e)\n"
            "pcall(pad_input.on_pad, function(e)\n"
            "input.on_pad(function(e)\n"
        )

        found = [
            row for row in source_sites(text, "fixture.lua")
            if row["kind"] == "gamepad_registration_candidate"
        ]
        self.assertEqual(len(found), 3)

    def test_keyboard_detection(self):
        text = (
            "pcall(binds.set, combo, handler)\n"
            "pcall(binds.unset, combo)\n"
        )
        found = [
            row for row in source_sites(text, "fixture.lua")
            if row["kind"] == "keyboard_binding_candidate"
        ]
        self.assertEqual(len(found), 2)

    def test_service_call_detection(self):
        text = (
            'local x = call("skillchain", "facts")\n'
            'local y = X.call("foo", "layout")\n'
            'local ok = pcall(mods.call, "bar", "busy")\n'
        )

        found = {
            (row["provider"], row["service"])
            for row in source_sites(text, "fixture.lua")
            if row["kind"] == "literal_service_call_candidate"
        }

        self.assertEqual(
            found,
            {
                ("skillchain", "facts"),
                ("foo", "layout"),
                ("bar", "busy"),
            },
        )

    def test_comments_ignored(self):
        found = source_sites(
            "-- input.on_pad(function(e)\n",
            "fixture.lua",
        )
        self.assertEqual(found, [])

    def test_storage_scopes(self):
        found = source_sites(
            "local a = storage.account.keys\n"
            "local b = storage.character.sg\n",
            "fixture.lua",
        )

        scopes = {
            (row["scope"], row["field"])
            for row in found
            if row["kind"] == "storage_root_candidate"
        }

        self.assertEqual(
            scopes,
            {
                ("account", "keys"),
                ("character", "sg"),
            },
        )

    def test_divergence_detection(self):
        obj = {
            "packages": [
                {
                    "embedded_modules": [
                        {
                            "virtual_path": "p/m.lua::src.a",
                            "loose_path": "p/src/a.lua",
                            "normalized_equal": False,
                            "recognized_precedence": True,
                            "loose_present": True,
                            "startup_import_candidate": False,
                            "embedded_sha256": "a" * 64,
                            "loose_sha256": "b" * 64,
                        }
                    ]
                }
            ]
        }

        result = module_inventory(obj)

        self.assertEqual(
            result["divergent"], ["p/m.lua::src.a"]
        )
        self.assertEqual(
            result["indirect"], ["p/m.lua::src.a"]
        )
        self.assertEqual(
            result["shadowed_loose_paths"], ["p/src/a.lua"]
        )

    def test_baseline_arithmetic(self):
        fixture = read_json(FIXTURE)

        self.assertEqual(
            sum(fixture["review_queue"].values()),
            75,
        )

        self.assertEqual(
            sum(fixture["provider_review_groups"].values()),
            59,
        )

        rows = list(
            fixture["recurring_by_package"].values()
        )

        self.assertEqual(len(rows), 24)

        totals = [
            sum(row[i] for row in rows)
            for i in range(3)
        ]

        expected = [
            fixture["recurring_non_shadowed"][category]
            for category in WORK_CATEGORIES
        ]

        self.assertEqual(totals, expected)

        for category in WORK_CATEGORIES:
            self.assertEqual(
                fixture["recurring_raw"][category],
                fixture["recurring_shadowed"][category]
                + fixture["recurring_non_shadowed"][category],
            )


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Phase 0A response 008 completion-review checks"
        )
    )

    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--xiv", type=Path)
    parser.add_argument("--vana", type=Path)
    parser.add_argument("--out", type=Path)

    args = parser.parse_args()

    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            CompletionTests
        )

        result = unittest.TextTestRunner(
            verbosity=2
        ).run(suite)

        return 0 if result.wasSuccessful() else 1

    if not args.xiv or not args.vana or not args.out:
        parser.error(
            "--xiv, --vana and --out are required "
            "unless --self-test is specified"
        )

    try:
        return run(args)
    except (
        InputError,
        OSError,
        KeyError,
        TypeError,
        ValueError,
        UnicodeError,
    ) as exc:
        print(
            f"INPUT ERROR: {exc}",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

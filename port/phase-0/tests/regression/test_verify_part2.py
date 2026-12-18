#!/usr/bin/env python3
"""
Offline regression tests for verify_part2.py.

Run with Python 3.11 or newer.

No Vana or Android installation is required.
No mod Lua code is executed.
"""

from __future__ import annotations

import json
from pathlib import Path
import struct
import sys
import unittest
import zlib


ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "tools"))

import verify_part2 as validator


class PathTests(unittest.TestCase):
    def test_valid_paths(self):
        for path in (
            "mod.toml",
            "init.lua",
            "example/src/actions.lua",
            "example/img/status/215431.png",
        ):
            with self.subTest(path=path):
                self.assertTrue(validator.safe_path(path))

    def test_unsafe_paths(self):
        for path in (
            "",
            "/absolute.lua",
            "../escape.lua",
            "a/../escape.lua",
            "a/./b.lua",
            "a//b.lua",
            "C:/windows.lua",
            "a\\b.lua",
            "a/\x00.lua",
            "a/\n.lua",
        ):
            with self.subTest(path=path):
                self.assertFalse(validator.safe_path(path))


class PngTests(unittest.TestCase):
    def make_png(self):
        return (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(
                b"IDAT",
                zlib.compress(b"\x00\x00\x00\x00\x00"),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

    def test_valid_png(self):
        result = validator.png_structure(self.make_png())

        self.assertEqual(result["width"], 1)
        self.assertEqual(result["height"], 1)
        self.assertEqual(result["rgba8_estimate_bytes"], 4)
        self.assertFalse(result["pixels_decoded"])

    def test_invalid_signature(self):
        with self.assertRaises(ValueError):
            validator.png_structure(b"not a PNG")

    def test_invalid_crc(self):
        data = bytearray(self.make_png())
        data[-1] ^= 1

        with self.assertRaises(ValueError):
            validator.png_structure(bytes(data))

    def test_truncated_png(self):
        with self.assertRaises(ValueError):
            validator.png_structure(self.make_png()[:-5])

    def test_trailing_bytes(self):
        with self.assertRaises(ValueError):
            validator.png_structure(self.make_png() + b"extra")

    def test_missing_idat(self):
        data = (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

        with self.assertRaises(ValueError):
            validator.png_structure(data)

    def test_zero_width(self):
        data = (
            validator.PNG_SIGNATURE
            + validator.synthetic_png_chunk(
                b"IHDR",
                struct.pack(">IIBBBBB", 0, 1, 8, 6, 0, 0, 0),
            )
            + validator.synthetic_png_chunk(
                b"IDAT",
                zlib.compress(b"\x00\x00\x00\x00\x00"),
            )
            + validator.synthetic_png_chunk(b"IEND", b"")
        )

        with self.assertRaises(ValueError):
            validator.png_structure(data)


class StatusTests(unittest.TestCase):
    def test_status_map(self):
        data = """
        local ids = {
            [110] = 215567,
            [217] = 215431,
        }
        local square = {
            [159] = true,
        }
        """

        result = validator.parse_status_ids(data)

        self.assertEqual(
            result,
            {110: 215567, 217: 215431},
        )

        self.assertNotIn(294, result)

    def test_duplicate_status(self):
        with self.assertRaises(ValueError):
            validator.parse_status_ids(
                "local ids = {[110]=1,[110]=2}"
            )

    def test_missing_table(self):
        with self.assertRaises(ValueError):
            validator.parse_status_ids("return {}")


class ModuleTests(unittest.TestCase):
    def test_chunk_list(self):
        text = 'local chunks={"_m18_00","_m18_01"}'

        self.assertEqual(
            validator.parse_string_list(text, "chunks"),
            ["_m18_00", "_m18_01"],
        )

    def test_import_list(self):
        text = "local imports={'src.xiv','src.catalog'}"

        self.assertEqual(
            validator.parse_string_list(text, "imports"),
            ["src.xiv", "src.catalog"],
        )

    def test_absent_list(self):
        self.assertIsNone(
            validator.parse_string_list(
                "return true",
                "chunks",
            )
        )

    def test_embedded_source(self):
        text = (
            'return {\n'
            '["src.xiv"]=[==[\n'
            'return {version=7}\n'
            ']==]\n'
            '}\n'
        )

        matches = list(
            validator.audit.EMBEDDED.finditer(text)
        )

        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].group(1), "src.xiv")

        self.assertEqual(
            validator.audit.embedded_source(
                matches[0].group(3)
            ),
            "return {version=7}\n",
        )

    def test_duplicate_index_rejected(self):
        with self.assertRaises(ValueError):
            validator.unique_index(
                [{"path": "a"}, {"path": "a"}],
                "path",
            )


class BaselineTests(unittest.TestCase):
    def test_baseline_revision(self):
        fixture = json.loads(
            validator.DIVERGENCES.read_text(
                encoding="utf-8"
            )
        )

        self.assertEqual(
            fixture["revision"],
            validator.PIN,
        )

        self.assertFalse(
            fixture["automatic_reconciliation_allowed"]
        )

        self.assertEqual(
            fixture["expected_differences"],
            5,
        )

    def test_known_difference_ids(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        identifiers = {
            row["id"] for row in fixture["differences"]
        }

        self.assertEqual(
            identifiers,
            {"B01", "B02", "B03", "B04", "B05"},
        )

    def test_bundle_hash_format(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        for row in fixture["differences"]:
            with self.subTest(identifier=row["id"]):
                self.assertRegex(
                    row["embedded_sha256"],
                    r"^[0-9a-f]{64}$",
                )

    def test_permission_count(self):
        fixture = validator.load_json(
            validator.IDENTITIES
        )

        owners = {
            row["folder"]
            for row in fixture["mods"]
            if "ui.native" in row["permissions"]
        }

        self.assertEqual(len(owners), 11)

    def test_empty_permission_count(self):
        fixture = validator.load_json(
            validator.IDENTITIES
        )

        owners = {
            row["folder"]
            for row in fixture["mods"]
            if not row["permissions"]
        }

        self.assertEqual(
            owners,
            {
                "player-bars-xiv",
                "timers",
                "xiv-config",
                "xiv-parser",
                "xiv-skillchain",
            },
        )

    def test_existing_report_summary(self):
        summary = validator.load_json(
            validator.DEFAULT_REPORT / "summary.json"
        )

        self.assertEqual(
            summary["revision"],
            validator.PIN,
        )

        for key, expected in validator.EXPECTED_COUNTS.items():
            with self.subTest(key=key):
                self.assertEqual(summary[key], expected)

        self.assertTrue(
            summary["mechanical_checks_passed"]
        )

        self.assertFalse(
            summary["semantic_audit_complete"]
        )

        self.assertFalse(summary["lua_executed"])
        self.assertFalse(summary["android_tested"])

    def test_registered_divergences_match_existing_report(self):
        fixture = validator.load_json(
            validator.DIVERGENCES
        )

        report = validator.load_json(
            validator.DEFAULT_REPORT / "bundles.json"
        )

        actual = {
            (row["bundle"], row["module"]): row["sha256"]
            for row in report
            if row["comparison"] == "DIFFERENT"
        }

        expected = {
            (row["bundle"], row["module"]):
                row["embedded_sha256"]
            for row in fixture["differences"]
        }

        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)

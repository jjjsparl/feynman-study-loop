#!/usr/bin/env python3
"""Unit tests for feynman-study-loop CLI."""

from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path

from feynman_study_loop.cli import main

ROOT = Path(__file__).resolve().parent.parent
SAMPLE_MD = ROOT / "examples" / "01_http_and_api_fundamentals.md"


class TestFeynmanLoopCLI(unittest.TestCase):
    def test_validate_sample_courseware(self) -> None:
        rc = main(["validate", str(SAMPLE_MD)])
        self.assertEqual(rc, 0)

    def test_init_and_export_sheets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pack_dir = tmp_path / "pack"
            rc_init = main(["init", str(pack_dir), "--track", "Demo Track"])
            self.assertEqual(rc_init, 0)
            self.assertTrue((pack_dir / "01_course_module.md").is_file())
            self.assertTrue((pack_dir / "99_COLD_START_REVIEW_LOG.md").is_file())

            sheets_dir = tmp_path / "sheets"
            rc_exp = main(["export-sheets", "--track", "HTTP Demo", str(sheets_dir), str(SAMPLE_MD)])
            self.assertEqual(rc_exp, 0)

            progress = sheets_dir / "01_progress_dashboard.csv"
            library = sheets_dir / "03_courseware_library.csv"
            self.assertTrue(progress.is_file())
            self.assertTrue(library.is_file())

            with progress.open("r", encoding="utf-8-sig") as f:
                rows = list(csv.reader(f))
            self.assertEqual(len(rows), 4)  # header + 3 nodes
            self.assertEqual(rows[1][0], "HTTP Demo")
            self.assertEqual(rows[1][3], "1.1")

            with library.open("r", encoding="utf-8-sig") as f:
                lib_rows = list(csv.reader(f))
            self.assertEqual(len(lib_rows), 4)
            self.assertIn("HTTP Request", lib_rows[1][7])

    def test_install_custom_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rc = main(["install", "--target", tmp])
            self.assertEqual(rc, 0)
            installed = Path(tmp) / "feynman-study-loop" / "SKILL.md"
            self.assertTrue(installed.is_file())
            content = installed.read_text(encoding="utf-8")
            self.assertIn("name: feynman-study-loop", content)


if __name__ == "__main__":
    unittest.main()

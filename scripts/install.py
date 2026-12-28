#!/usr/bin/env python3
"""Standalone cross-platform installer for feynman-study-loop SKILL.md."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from feynman_study_loop.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main(["install", *sys.argv[1:]]))

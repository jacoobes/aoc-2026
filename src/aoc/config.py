"""Shared paths and constants for the project."""

from __future__ import annotations

from pathlib import Path

YEAR = 2026

# .../src/aoc  (this file's directory)
PACKAGE_DIR = Path(__file__).resolve().parent
# Project root (contains solutions/, inputs/, examples/)
PROJECT_ROOT = PACKAGE_DIR.parent.parent

SOLUTIONS_DIR = PROJECT_ROOT / "solutions"
INPUTS_DIR = PROJECT_ROOT / "inputs"
EXAMPLES_DIR = PROJECT_ROOT / "examples"

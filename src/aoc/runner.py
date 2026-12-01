"""Load and execute solution modules."""

from __future__ import annotations

import importlib
import sys
import time
from pathlib import Path
from typing import Any, Callable

from aoc.config import EXAMPLES_DIR, INPUTS_DIR, PROJECT_ROOT


def _ensure_project_on_path() -> None:
    """Make the `solutions` package importable regardless of cwd."""
    root = str(PROJECT_ROOT)
    if root not in sys.path:
        sys.path.insert(0, root)


def solution_module(day: int):
    _ensure_project_on_path()
    return importlib.import_module(f"solutions.day{day:02d}")


def input_text(day: int, example: bool = False, custom: Path | None = None) -> str:
    """Return the raw input text for a day."""
    if custom is not None:
        path = Path(custom)
    elif example:
        path = EXAMPLES_DIR / f"day{day:02d}.txt"
    else:
        path = INPUTS_DIR / f"day{day:02d}.txt"

    if not path.exists():
        raise FileNotFoundError(
            f"Input file not found: {path}\n"
            f"Run `aoc fetch {day}` to download it, or create it manually."
        )
    return path.read_text(encoding="utf-8")


def _maybe_parse(module, data: str) -> Any:
    """Call the optional `parse` hook, falling back to the raw string."""
    parse = getattr(module, "parse", None)
    return parse(data) if parse is not None else data


def run_part(module, part: int, parsed: Any) -> tuple[Any, float]:
    func: Callable = getattr(module, f"part{part}")
    start = time.perf_counter()
    result = func(parsed)
    elapsed = time.perf_counter() - start
    return result, elapsed


def run_day(
    day: int,
    example: bool = False,
    custom: Path | None = None,
    part: int | None = None,
) -> dict[int, tuple[Any, float]]:
    """Run a single day and return {part: (result, elapsed_seconds)}."""
    module = solution_module(day)
    data = input_text(day, example, custom)
    parsed = _maybe_parse(module, data)

    results: dict[int, tuple[Any, float]] = {}
    parts = [part] if part is not None else [1, 2]
    for p in parts:
        if not hasattr(module, f"part{p}"):
            results[p] = ("(not implemented)", 0.0)
            continue
        results[p] = run_part(module, p, parsed)

    return results

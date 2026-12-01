"""Command-line interface for the Advent of Code template."""

from __future__ import annotations

import argparse
import sys
import urllib.error
from pathlib import Path

from aoc import __version__
from aoc.config import EXAMPLES_DIR, INPUTS_DIR, SOLUTIONS_DIR, YEAR
from aoc.downloader import fetch_input
from aoc.runner import run_day
from aoc.template import SOLUTION_TEMPLATE


def discover_days() -> list[int]:
    """Return the day numbers that already have solution files."""
    days = [int(p.stem[3:]) for p in SOLUTIONS_DIR.glob("day[0-9][0-9].py")]
    return sorted(days)


def cmd_run(args: argparse.Namespace) -> int:
    days = [args.day] if args.day is not None else discover_days()
    if not days:
        print("No solutions found. Create one with `aoc new <day>`.")
        return 0

    for day in days:
        try:
            results = run_day(day, example=args.example, custom=args.input, part=args.part)
        except FileNotFoundError as exc:
            print(f"Day {day:02d} - error: {exc}", file=sys.stderr)
            continue
        except ModuleNotFoundError:
            print(
                f"Day {day:02d} - no solution module at solutions/day{day:02d}.py",
                file=sys.stderr,
            )
            continue

        label = f"Day {day:02d}"
        if args.example:
            label += " (example)"
        if args.input is not None:
            label += f" [{args.input}]"
        print(label)
        for part, (value, elapsed) in results.items():
            print(f"  Part {part}: {value}   ({elapsed * 1000:.2f} ms)")
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    day = args.day
    if not 1 <= day <= 25:
        print("Day must be between 1 and 25.", file=sys.stderr)
        return 1

    sol_path = SOLUTIONS_DIR / f"day{day:02d}.py"
    if sol_path.exists() and not args.force:
        print(f"{sol_path} already exists (use --force to overwrite).", file=sys.stderr)
        return 1

    SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)
    INPUTS_DIR.mkdir(parents=True, exist_ok=True)
    EXAMPLES_DIR.mkdir(parents=True, exist_ok=True)

    sol_path.write_text(SOLUTION_TEMPLATE.format(year=YEAR, day=day), encoding="utf-8")
    (INPUTS_DIR / f"day{day:02d}.txt").touch()
    (EXAMPLES_DIR / f"day{day:02d}.txt").touch()

    print(f"Created solutions/day{day:02d}.py")
    print(f"Created inputs/day{day:02d}.txt")
    print(f"Created examples/day{day:02d}.txt")
    return 0


def cmd_fetch(args: argparse.Namespace) -> int:
    try:
        dest = fetch_input(args.day, session=args.session)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except urllib.error.HTTPError as exc:
        print(f"error: download failed ({exc.code} {exc.reason}).", file=sys.stderr)
        if exc.code in (400, 403):
            print("        Check that your session cookie is valid.", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"error: network error: {exc.reason}", file=sys.stderr)
        return 1

    print(f"Downloaded input for day {args.day:02d} -> {dest}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    days = discover_days()
    if not days:
        print("No solutions yet. Create one with `aoc new <day>`.")
        return 0
    print("Solutions:")
    for day in days:
        status = "input ready" if (INPUTS_DIR / f"day{day:02d}.txt").exists() else "no input"
        print(f"  day{day:02d}  ({status})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aoc",
        description=f"Advent of Code {YEAR} CLI runner.",
    )
    parser.add_argument("--version", action="version", version=f"aoc {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Run a solution (all days if none given).")
    p_run.add_argument("day", nargs="?", type=int, help="Day to run (1-25).")
    p_run.add_argument("--part", type=int, choices=[1, 2], help="Run a single part.")
    p_run.add_argument("--example", action="store_true", help="Use examples/dayXX.txt.")
    p_run.add_argument("--input", type=Path, help="Use a custom input file.")
    p_run.set_defaults(func=cmd_run)

    p_new = sub.add_parser("new", help="Scaffold a new day.")
    p_new.add_argument("day", type=int, help="Day to create (1-25).")
    p_new.add_argument("--force", action="store_true", help="Overwrite existing files.")
    p_new.set_defaults(func=cmd_new)

    p_fetch = sub.add_parser("fetch", help="Download a puzzle input.")
    p_fetch.add_argument("day", type=int, help="Day to download (1-25).")
    p_fetch.add_argument("--session", help="Session cookie (or use AOC_SESSION).")
    p_fetch.set_defaults(func=cmd_fetch)

    p_list = sub.add_parser("list", help="List existing solutions.")
    p_list.set_defaults(func=cmd_list)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

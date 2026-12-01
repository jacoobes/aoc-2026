# Advent of Code 2026

A Python template for [Advent of Code](https://adventofcode.com/2026) with a
command-line runner and virtual environment support.

## Features

- **CLI** — scaffold, run, list, and fetch puzzle inputs.
- **Virtual environment** — isolated dependencies via `venv`.
- **Zero runtime dependencies** — the CLI uses only the Python standard library
  (input downloading included).
- **Per-day solution files** with a simple `parse` / `part1` / `part2` contract.
- **Timing** — each part is timed automatically.

## Project structure

```
aoc-2026/
├── src/aoc/          # CLI package (runner, downloader, templates)
├── solutions/        # one dayNN.py per puzzle
├── inputs/           # your personal puzzle inputs (gitignored)
├── examples/         # example inputs from the problem statements
├── tests/            # pytest sanity tests
└── pyproject.toml    # package metadata + `aoc` console script
```

## Setup

### 1. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (cmd):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install the package (editable) and dev tools

```bash
pip install -e ".[dev]"
```

This installs the `aoc`. The project itself has no runtime
dependencies.

## Usage

```bash
aoc new 1          # scaffold day 01 (solution + empty input + example)
aoc run 1          # run both parts of day 01
aoc run 1 --part 2 # run only part 2
aoc run 1 --example  # run against examples/day01.txt
aoc run            # run every day that has a solution file
aoc list           # show existing solutions and their input status
aoc fetch 1        # download day 01 input (requires a session cookie)
```


## Downloading inputs

`aoc fetch` needs your Advent of Code session cookie. Provide it any of three
ways (in priority order):

1. `aoc fetch 1 --session <cookie>`
2. Environment variable: `AOC_SESSION` (PowerShell: `$env:AOC_SESSION = "..."`)
3. A `session.txt` file in the project root

To find your cookie: log in to adventofcode.com, open your browser's dev tools,
and copy the `session` cookie value.

> ⚠️ **Never commit your session cookie or personal inputs.** Both are already
> gitignored.

## Writing solutions

Each `solutions/dayNN.py` exposes two functions that receive the parsed input
and return the answer:

```python
def parse(data: str):
    """Optional: transform raw input once before solving."""
    return data.splitlines()

def part1(data) -> int:
    ...

def part2(data) -> int:
    ...
```

- `parse` is optional; if omitted, `part1`/`part2` receive the raw string.
- The return value can be any type (int, str, list, ...).

## Changing the year

Update `YEAR` in `src/aoc/config.py` (defaults to `2026`).

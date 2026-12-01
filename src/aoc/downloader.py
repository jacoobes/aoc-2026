"""Download puzzle inputs from adventofcode.com."""

from __future__ import annotations

import os
import urllib.request
from pathlib import Path

from aoc.config import INPUTS_DIR, YEAR

USER_AGENT = "aoc-2026 template (https://github.com/yourname/aoc-2026)"


def get_session(session: str | None = None) -> str:
    """Resolve the session cookie from flag, env var, or session.txt."""
    if session:
        return session.strip()
    env = os.environ.get("AOC_SESSION")
    if env:
        return env.strip()
    session_file = Path("session.txt")
    if session_file.exists():
        return session_file.read_text(encoding="utf-8").strip()
    raise ValueError(
        "No session cookie found. Provide one with --session, the AOC_SESSION "
        "environment variable, or a session.txt file in the project root."
    )


def fetch_input(day: int, session: str | None = None, year: int = YEAR) -> Path:
    """Download the input for `day` and save it to inputs/dayXX.txt."""
    cookie = get_session(session)
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    request = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={cookie}",
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(request) as response:
        text = response.read().decode("utf-8")

    INPUTS_DIR.mkdir(parents=True, exist_ok=True)
    dest = INPUTS_DIR / f"day{day:02d}.txt"
    dest.write_text(text, encoding="utf-8")
    return dest

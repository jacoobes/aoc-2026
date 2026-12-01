"""Advent of Code 2026 - Day 01."""

from __future__ import annotations


def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [int(x) for x in data.splitlines()]


def part1(data) -> int:
    """Solve part 1."""
    from collections import Counter
    ctr = Counter(data)

    res = ctr.most_common(3)
    
    return res[0][0] * res[1][0] * res[2][0]


def part2(data) -> int:
    """Solve part 2."""
    from collections import Counter
    ctr = Counter(data)

    res = ctr.most_common()

    res.reverse()
    
    return res[0][0] * res[1][0] * res[2][0]

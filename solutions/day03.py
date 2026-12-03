"""Advent of Code 2026 - Day 3."""

from __future__ import annotations
from typing import List


def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [list(line) for line in data.strip().splitlines()]

def get_possible_squares(grid: List[List[str]], row: int, col: int):
    max_search = len(grid)

    c1=grid[row][col]
    if c1 != '#':
        return 0

    num_squares = 0
    # from a given position, from 0 to max_search, find three other '#'
    for i in range(1, max_search+1):
        try:
            c2 = grid[row+i][col]
            c3  = grid[row+i][col+i]
            c4= grid[row][col+i]
            if c2 =='#' and c3 == '#' and c4 == '#':
                        num_squares+=1;
        except: 
            ...
    return num_squares

# properties of square 
# a square has 4 equals sides
# max size of square = len(data) x len(data)
def part1(data) -> int:
    """Solve part 1."""
    squares = 0
    for i, _ in enumerate(data):
        for j, _ in enumerate(data[i]):
            squares+=get_possible_squares(data, i, j)
    return squares

def part2(data) -> int:
    """Solve part 2."""
    return 0

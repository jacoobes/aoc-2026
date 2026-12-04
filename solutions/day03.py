"""Advent of Code 2026 - Day 3."""

from __future__ import annotations
from typing import Dict, List, Tuple
import math


def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [list(line) for line in data.strip().splitlines()]

def get_possible_gridsquares(grid: List[List[str]], row: int, col: int):
    max_search = len(grid)

    c1=grid[row][col]
    if c1 != '#':
        return None

    gridsquares = []
    # from a given position, from 0 to max_search, find three other '#'
    for i in range(1, max_search+1):
        try:
            c2 = grid[row+i][col]
            c3  = grid[row+i][col+i]
            c4= grid[row][col+i]
            if c2 =='#' and c3 == '#' and c4 == '#':
                gridsquares.append((c1,c2,c3,c4))
        except: 
            ...
    return gridsquares

# properties of square 
# a square has 4 equals sides
# max size of square = len(data) x len(data)
def part1(data) -> int:
    """Solve part 1."""
    squares = 0
    for i, _ in enumerate(data):
        for j, _ in enumerate(data[i]):
            grid_squares = get_possible_gridsquares(data, i, j)
            if grid_squares is not None:
                squares+=len(grid_squares)

    return squares

def distance(p1: Tuple[int, int], p2: Tuple[int, int]):
    return math.sqrt((p2[0] - p1[0]) ** 2  + (p2[1] - p1[1]) ** 2)

def rotate(point: Tuple[int,int]):
    return (point[1], -1 * point[0])

def get_possible_rotations(grid: List[List[str]], row: int, col: int):
    c1=grid[row][col]
    if c1 != '#':
        return None

    count = 0
    # find 3 other points
        
    return count

# for a given point i,j, gather all other points
# find distance
# sides must be equal via distance
def part2(data) -> int:
    """Solve part 2."""
    rotations_from_point = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            rotations = get_possible_rotations(data, i, j)
            if rotations is not None:
                rotations_from_point+=rotations

    return rotations_from_point

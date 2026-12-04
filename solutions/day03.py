"""Advent of Code 2026 - Day 3."""

from __future__ import annotations
from typing import Dict, List, Tuple
from itertools import combinations, product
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



def rotate(point: Tuple[int,int]):
    return (point[1], -1 * point[0])

    
# i couldn't solve this :(
# for all combinations of trees 
# you'll need the displacement between two.
# the displacements rotate them clockwise an counterclockwise
# from the displacements calculate if the other two points are in the set of trees
# i copied this form  https://github.com/DuroCodes/advent-of-code/tree/main/2026
def part2(data) -> int:
    """Solve part 2."""
    trees = [(i, j) for i, row in enumerate(data) for j, col in enumerate(row) if col == '#']
    hashtrees = set(trees)
    combi =  combinations(trees, 2)
    sum = 0
    for p1, p2 in combi:
        r1, c1 = p1
        r2, c2 = p2
        # displacement
        dr,dc= (r2 - r1), (c2 - c1)

        for pr, pc in [(-dc, dr), (dc, -dr)]:
            if (r1+pr, c1+pc) in hashtrees and (r2+pr, c2+pc) in hashtrees:  
                sum += 1

    # the sum() was returning the number of sides that closed into being squares
    # so we need to divide by 4
    return int(sum / 4)

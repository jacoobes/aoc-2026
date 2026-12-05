"""Advent of Code 2026 - Day 4."""

from __future__ import annotations
import itertools

rainbow = ['r', 'o', 'y', 'g', 'b', 'v']
def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [list(x) for x in data.splitlines()]

def trans(M):
    return [[M[j][i] for j in range(len(M))] 
                        for i in range(len(M[0]))]

def part1(data) -> int:
    """Solve part 1."""
    instructions = data[0]
    if len(set(instructions)) == 1:
        return 1
    i = 0
    while i < len(instructions):
        rows = list(itertools.batched(instructions, i+1))
        for row in rows:
            print(row)
        print('--')
        i+=1
        
    # shortest sequence 
    return 0


def part2(data) -> int:
    """Solve part 2."""
    return 0




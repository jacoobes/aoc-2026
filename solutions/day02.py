"""Advent of Code 2026 - Day 2."""

from __future__ import annotations
from typing import List


rainbow = ['r', 'o', 'y', 'g', 'b', 'v']
def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [x for x in list(data) if x in rainbow]

def part1(data: List[str]) -> int:
    """Solve part 1."""

    distance=0
    for instruction in data:
        if rainbow[distance % 6] == instruction:
            distance+=6 
            continue

        while(rainbow[distance % 6] != instruction):
            distance+=1;
    return distance;

    
def part2(data: List[str]) -> int:
    """Solve part 2."""
    distance=0
    instructions = data 

    new_instructions = [instructions[0]]
    
    # sort by distance of each other probably
    
        
    if len(new_instructions) != len(instructions):
        print("naj")
        exit(1)

    for instruction in instructions:
        if rainbow[distance % 6] == instruction:
            distance+=6 
            continue

        while(rainbow[distance % 6] != instruction):
            distance+=1;
    return distance;

"""Advent of Code 2026 - Day 2."""

from __future__ import annotations
from typing import List
from functools import cmp_to_key, reduce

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

def distance_from(a, b):
    a = rainbow.index(a)
    b = rainbow.index(b)
    if a == b:
        return 6
    return b - a;

    

def part2(data: List[str]) -> int:
    """Solve part 2."""
    distance=0
    instructions = data 
    start, rest = [x for x in instructions if x == 'r'], [x for x in instructions if x != 'r']
    
    root = start[0] # red
    new_instructions = []
    canid = sorted([(x, distance_from(root, x)) for x in rest], key=lambda x : x[1], reverse=True)

    for x in canid:
        canid = sorted([(s, distance_from(root, s)) for s, i in canid], key=lambda x : x[1], reverse=True)
        root, canid = canid[0][0], canid[1:]
        new_instructions.append(root)
        
    new_instructions = start + new_instructions
    #print(new_instructions)
    if len(new_instructions) != len(instructions):
        exit(1)

    for instruction in new_instructions:
        if rainbow[distance % 6] == instruction:
            distance+=6 
            continue

        while(rainbow[distance % 6] != instruction):
            distance+=1;
    return distance;

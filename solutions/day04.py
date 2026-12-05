"""Advent of Code 2026 - Day 4."""
from __future__ import annotations
import itertools

def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [list(x) for x in data.splitlines()]

def trans(M):
    return [[M[j][i]  for j in range(len(M))] 
                            for i in range(len(M[0]))]

rainbow = ['r', 'o', 'y', 'g', 'b', 'v']
def part1(data) -> int:
    """Solve part 1."""

    count = 0
    for instructions in data:
        if len(set(instructions)) == 1:
            count += 1
            continue 

        i = 0
        while i < len(instructions):
            rows = list(itertools.batched(instructions, i+1))

            m = len(rows[0])
            rows = [list(x) if len(x) == m else list(x) + (['?']*(m-len(x))) for x in rows]
            rows_t = trans(rows)

            uniques = []
            for row in rows_t: 
                colors_in_seq =  set([x for x in row if x != '?'])
                uniques.append(colors_in_seq)
            
            if(all([len(x) < 2 for x in uniques])): 
                count += i+1
                break 
            else:
                i+=1
        
    # shortest sequence 
    return count


def part2(data) -> int:
    """Solve part 2."""
    count = 0
    instructions = list(itertools.chain(*data))
    if len(set(instructions)) == 1:
        count += 1
        return count
    i = 0
    while i < len(instructions):
        rows = list(itertools.batched(instructions, i+1))

        m = len(rows[0])
        rows = [list(x) if len(x) == m else list(x) + (['?']*(m-len(x))) for x in rows]
        rows_t = trans(rows)

        uniques = []
        for row in rows_t: 
            colors_in_seq =  set([x for x in row if x != '?'])
            uniques.append(colors_in_seq)
        
        if(all([len(x) < 2 for x in uniques])): 
            return i+1
        else:
            i+=1
        
    return 0




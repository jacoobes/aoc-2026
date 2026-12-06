"""Advent of Code 2026 - Day 5."""

from __future__ import annotations
import itertools
import re
import typing
import functools
import math


def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    return [typing.cast(re.Match, re.search('\\[(.+)\\]', x)).group(1) 
                for x in data.strip().split(" ")]

def keep_roots(instruct: tuple[str, ...]): 
    return '0->' in instruct[0] or str.isdigit(instruct[0]) 


@functools.lru_cache(maxsize=None)
def compute_instruction(res, instruction):
    if instruction == 'oct':
        return int(f"{res:o}")
    elif instruction == 'bksp':
        resstr = str(res)
        if len(resstr) == 1: 
            return 0 
        return int(resstr[:-1])
    elif instruction[0] == '*':
        num = int(instruction[1])
        return num * res
    elif instruction[0] == '/':
        num = int(instruction[1])
        return math.floor(res / num)
    elif '->' in instruction:
            resstr = str(res)
            return int(re.sub(f'{instruction[0]}', instruction[3], resstr))
    else:
        digit = int(instruction)
        concat=str(res)+str(digit)
        return int(concat)


def gt4_digits(n: int): 
    if n == 0:
        return False
    return int(math.log10(n))+1 > 4

@functools.lru_cache(maxsize=None)
def compute_instruction2(res, instruction):
    if instruction == 'oct':
        octal = f"{res:o}"
        if len(octal) > 4:
            return res
        return int(octal) 
    elif instruction == 'bksp':
        resstr = str(res)
        if len(resstr) == 1: 
            return 0 
        return int(resstr[:-1])
    elif instruction[0] == '*':
        num = int(instruction[1])
        mulres= num*res
        if gt4_digits(mulres):
            return res    
        return mulres
    elif instruction[0] == '/':
        num = int(instruction[1])
        return math.floor(res / num)
    elif '->' in instruction:
            resstr = str(res)
            return int(re.sub(f'{instruction[0]}', instruction[3], resstr))
    else:
        digit = int(instruction)
        concat=str(res)+str(digit)
        if len(concat) > 4: 
            return res
        return int(concat)


def evaluate (acc: dict[int, tuple[str, ...]], cur: tuple[str, ...]): 
    result = functools.reduce(compute_instruction, cur, 0)
    if acc.get(result) is None:
        acc[result] = cur
    return acc


def part1(data) -> int:
    """Solve part 1."""
    chained = itertools.chain(*map(lambda i: itertools.product(data, repeat=i),range(1,4)))
    chained = filter(keep_roots,  chained)
    results = functools.reduce(evaluate, chained, {})
    return sum(results.keys())



def evaluate2(acc: dict[int, tuple[str, ...]], cur: tuple[str, ...]): 
    result = functools.reduce(compute_instruction2, cur, 0)
    if acc.get(result) is None:
        acc[result] = cur
    return acc

def part2(data) -> int:
    """Solve part 2."""
    chained = itertools.chain(*map(lambda i: itertools.product(data, repeat=i),range(1, len(data)+1)))
    chained = filter(keep_roots,  chained)
    results = functools.reduce(evaluate2, chained, {})
    return sum(results.keys())

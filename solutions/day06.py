"""Advent of Code 2026 - Day 6."""

from __future__ import annotations
import itertools
import networkx as nx


def parse(data: str):
    """Parse the puzzle input into a convenient structure."""
    li= [line.split('-') for line in data.splitlines()]
    return { k[0]: k[1].split(',') for k in li } 

def find_nodes(graph: dict[str, list[str]]) -> set[str]:
    return set(graph.keys()) | set(itertools.chain(*graph.values()))

def create_graph(data: dict[str, list[str]]): 
    expanded_adjlist = { k: set(data[k]) if data.get(k) else set()  for k in find_nodes(data) }
    
    for k,v in expanded_adjlist.items():
        for ok, ov in data.items(): # go thru all the values of original list
            if k in ov: # if the k is in the original value list
               expanded_adjlist[k].add(ok) 
            ...
        ...
    G = nx.from_dict_of_lists(expanded_adjlist) 
    return G

def part1(data: dict[str,list[str]]) -> int:
    """Solve part 1."""
    G = create_graph(data)
    final = nx.center(G)
    return int(final[0])

def part2(data) -> int:
    """Solve part 2."""
    G = create_graph(data)
    
    #since this graph is a square, a corner will always have 2
    corners = [node for node, deg in G.degree() if deg == 2] 

    # choose one corner to start our imaginary grid

    start_corner = corners[0]

    return 0

from collections import Counter
from functools import reduce
from math import prod
from operator import add, itemgetter, mul, sub
from sys import stdin

__all__ = [
    "Counter",
    "add",
    "fst",
    "inputs",
    "mul",
    "prod",
    "reduce",
    "snd",
    "sub",
]

fst = itemgetter(0)
snd = itemgetter(1)
inc = lambda x: x+1

def inputs() -> list[str]:
    return stdin.read().splitlines()

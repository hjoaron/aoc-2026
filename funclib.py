from collections import Counter, deque
from functools import cache, partial, reduce
from itertools import chain, pairwise, permutations, product
from math import prod
from operator import add, itemgetter, mul, sub
from sys import stdin

import numpy as np

__all__ = [
    "Counter",
    "add",
    "cache",
    "cgrid",
    "chain",
    "dec",
    "deque",
    "fst",
    "grid",
    "grid2d",
    "inc",
    "inputs",
    "itemgetter",
    "mul",
    "np",
    "pairwise",
    "partial",
    "permutations",
    "prod",
    "product",
    "reduce",
    "snd",
    "sub"
]

fst = itemgetter(0)
snd = itemgetter(1)
inc = partial(add, 1)
dec = partial(add, -1)


@cache
def _raw() -> str:
    return stdin.read()


def inputs() -> list[str]:
    return _raw().splitlines()

def grid() -> tuple[int, int, str]:
    content = _raw()
    column_size = content.find("\n")
    row_size = content.count("\n")
    return (row_size, column_size, content.replace("\n", ""))

def grid2d() -> tuple[int, int, list[str]]:
    content = inputs()
    row_size = len(content)
    column_size = len(content[0])
    return (row_size, column_size, content)

def cgrid():
    return {
        r+c*1j: ch
        for r, row in enumerate(inputs())
        for c, ch in enumerate(row)
    }

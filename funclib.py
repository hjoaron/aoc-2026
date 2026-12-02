from collections import Counter, deque
from functools import cache, partial, reduce
from itertools import chain, pairwise
from math import prod
from operator import add, itemgetter, mul, sub
from sys import stdin

__all__ = [
    "Counter",
    "add",
    "cache",
    "chain",
    "dec",
    "deque",
    "fst",
    "inc",
    "inputs",
    "itemgetter",
    "mul",
    "pairwise",
    "partial",
    "prod",
    "reduce",
    "snd",
    "sub",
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

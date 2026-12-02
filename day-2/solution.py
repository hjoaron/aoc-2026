from itertools import chain, pairwise

from funclib import *

p = (s := input()), sorted(s, key="rvbgyo".index)

s = lambda p: sum(
    1 + (c - p - 1) % 6 
    for p, c in pairwise(map("roygbv".index, chain("r", p)))
)

print(f"p1: {s(p[0])}\np2: {s(p[1])}")

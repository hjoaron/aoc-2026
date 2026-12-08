from funclib import *

cs, xys = zip(*[
    ({a: 1 + (b:=op == "between")} | {k: -1 for k in (r[::2] if b else r[1:])},
    "0,0" if b else r[0] if op == "at" else op)
    for a, _, op, *r in map(str.split, inputs())
])

y = dict(zip(keys:=set().union(*cs), np.linalg.lstsq(
    [[c.get(k, 0) for k in keys] for c in cs],
    [[*map(int, xy.split(","))] for xy in xys]
)[0].round()))

print(f"p1: {y["SHOVEL"]}\np2: {y["X"]}")



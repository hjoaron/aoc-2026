from funclib import *

P = {p for p, c in cgrid().items() if c == "#"}
print(f"p1: {sum(s := [not d.imag for p in P for q in P if ((d := p - q).real > 0 <= d.imag) if {p + (r := d * 1j), q + r} <= P])}, p2: {len(s)}")


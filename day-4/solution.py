from funclib import *

print(next(k for bc in ["".join(inputs())] for k in range(1, len(bc) + 1) if all(len({c for c in bc[j::k] if c != "?"}) <= 1 for j in range(k))))

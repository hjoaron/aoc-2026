from funclib import *


def act(s):
    if s == "oct": return lambda k: f"{int(k):o}"
    if s == "bksp": return lambda k: k[:-1] or "0"
    if "->" in s: return lambda k: k.replace(*s.split("->"))
    if s[0] == "*": return lambda k: v if len(v := str(int(k) * int(s[1:]))) < 5 else k
    if s[0] == "/": return lambda k: str(int(k) // int(s[1:]))
    return lambda k: k + s if k != "0" and len(k + s) < 5 else s

a = [act(b.strip("[]")) for b in input().split()]
q, v = ["0"], {"0"}
[v.add(n) or q.append(n) for k in q for f in a if len(n := f(k)) < 5 and n not in v]

print(sum(map(int, v)))

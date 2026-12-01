from funclib import *

nums = [*map(fst, Counter(map(int, inputs())).most_common())]

print(f"p1: {prod(nums[:3])}\np2: {prod(nums[-3:])}")

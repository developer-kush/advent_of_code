
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

from functools import cache
from collections import defaultdict, Counter

SIZE = 8
SIZE = 824
ins = [input() for _ in range(SIZE)]

positions = {}

def convert(s):
    return list(map(int, s.split(",")))

# mp = {}
# for i in ins:
#     parts = i.split()
#     mp[parts[0]] = i

# @cache
# def locate(target):
#     if target in positions: return positions[target]
#     if target not in mp: return None
#     parts = mp[target].split()

#     if parts[2] == "at":
#         return convert(parts[3])
#     elif parts[2] == "between":
#         a, b = locate(parts[3]), locate(parts[5])
#         if (a is None) or (b is None): return None
#         ax, ay = a
#         bx, by = b
#         ans = [(ax+bx)//2, (ay+by)//2]
#         positions[target] = ans
#         return ans
#     else:
#         a = locate(parts[4])
#         if a is None: return None
#         ax, ay = a
#         dx, dy = convert(parts[2])
#         ans = [ax+dx, ay+dy]
#         positions[target] = ans
#         return ans


# print("Part 1:", ",".join(map(str, locate("SHOVEL"))))

import numpy as np

names, seen = [], set()
for line in ins:
    parts = line.split()
    refs = [parts[0]]
    if parts[2] == "between":
        refs += [parts[3], parts[5]]
    elif parts[2] != "at":
        refs.append(parts[4])
    for name in refs:
        if name not in seen:
            seen.add(name)
            names.append(name)

idx = {name: i for i, name in enumerate(names)}
rows, bx, by = [], [], []

for line in ins:
    parts = line.split()
    row = [0] * len(names)
    if parts[2] == "at":
        x, y = convert(parts[3])
        row[idx[parts[0]]] = 1
        rhs = (x, y)
    elif parts[2] == "between":
        row[idx[parts[0]]] = 2
        row[idx[parts[3]]] = row[idx[parts[5]]] = -1
        rhs = (0, 0)
    else:
        dx, dy = convert(parts[2])
        row[idx[parts[0]]] = 1
        row[idx[parts[4]]] = -1
        rhs = (dx, dy)
    rows.append(row)
    bx.append(rhs[0])
    by.append(rhs[1])

A = np.asarray(rows, dtype=float)

def solve(b):
    sol, *_ = np.linalg.lstsq(A, b, rcond=None)
    _, s, vt = np.linalg.svd(A, full_matrices=True)
    rank = int((s > 1e-8).sum())
    free = np.zeros(len(names), dtype=bool)
    if rank < vt.shape[0]:
        free = np.any(np.abs(vt[rank:]) > 1e-8, axis=0)
    return {names[i]: int(round(sol[i])) for i in range(len(names)) if not free[i]}

xpos, ypos = solve(bx), solve(by)

PART1, PART2 = "SHOVEL", "X"
print("Part 1:", f"{xpos[PART1]},{ypos[PART1]}")
print("Part 2:", f"{xpos[PART2]},{ypos[PART2]}")

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
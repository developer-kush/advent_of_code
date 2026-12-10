
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

from collections import deque
from heapq import *

class Node:
    def __init__(self, positions):
        self.positions = tuple(positions)

    def move(self, board, dx, dy):
        newpos = []
        for x, y in self.positions:
            if board[x+dx][y+dy] == "#": newpos.append((x, y))
            else: newpos.append((x+dx, y+dy))
        return Node(newpos)

    def __hash__(self): return hash(self.positions)
    def __eq__(self, other): return self.positions == other.positions
    def __lt__(self, other): return self.positions < other.positions

SIZE = 95
# SIZE = 25

regions = []
region = []

for _ in range(SIZE):
    inp = input()
    if inp == "":
        regions.append(region)
        region = []
    else: region.append(inp)
regions.append(region)

def getDims(region): return len(region), len(region[0])

def getItems(region, item):
    items = []
    r, c = getDims(region)
    for i in range(r):
        for j in range(c):
            if region[i][j] == item:
                items.append((i, j))
    return items
def getShelters(region): return getItems(region, "S")
def getRobots(region): return getItems(region, "@")

def calcCost(region):
    tot = 0

    shelters = getShelters(region)
    r, c = getDims(region)
    q = deque(((x, y, 0) for x, y in shelters))
    vis = set(shelters)

    while q:
        x, y, d = q.popleft()
        for dx, dy in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if not (0 <= dx < r and 0 <= dy < c): continue
            if region[dx][dy] == "#": continue
            if (dx, dy) in vis: continue
            if region[dx][dy] == "@": tot += d+1
            vis.add((dx, dy))
            q.append((dx, dy, d+1))
    
    return tot

res = 1
for region in regions: 
    res *= calcCost(region)
print("Part 1:", res)

def getMaxDist(region, robots, shelters):
    mx = 0
    r, c = getDims(region)
    robots = set(robots.positions)
    vis = set(shelters.positions)
    q = deque(((x, y, 0) for x, y in shelters.positions))
    while q:
        x, y, d = q.popleft()
        for dx, dy in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if not (0 <= dx < r and 0 <= dy < c): continue
            if region[dx][dy] == "#": continue
            if (dx, dy) in vis: continue
            if (dx, dy) in robots: mx = max(mx, d+1)
            vis.add((dx, dy))
            q.append((dx, dy, d+1))
    return mx

def calcCost2(region, withHeuristic=False):
    shelters = Node(getShelters(region))
    robots = Node(getRobots(region))
    r, c = getDims(region)

    q = []
    if withHeuristic: 
        heur = getMaxDist(region, robots, shelters)
        q = [(heur, 0, robots)]
    else: q = deque([(0, robots)])

    vis = set(robots.positions)
    while q:
        if withHeuristic: heur, d, node = heappop(q)
        else: d, node = q.popleft()

        for ne in [ 
            node.move(region, 1, 0), 
            node.move(region, -1, 0), 
            node.move(region, 0, -1), 
            node.move(region, 0, 1),
        ]:
            if ne == shelters: return d+1
            if ne in vis: continue
            vis.add(ne)

            if withHeuristic: 
                heur = getMaxDist(region, ne, shelters) + d + 1
                heappush(q, (heur, d+1, ne))
            else: q.append((d+1, ne))
    return d

res = 1
for i, region in enumerate(regions):
    withHeuristic = (i in [1, 2]) # only region 2 needs heuristic as its too slow without it because of the large number of robots
    cost = calcCost2(region, withHeuristic = withHeuristic)
    # print(f"Region {i+1}: {cost}")
    res *= cost
print("Part 2:", res)



#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
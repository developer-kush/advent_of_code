
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

from collections import defaultdict, deque, Counter
from functools import cache
from heapq import *

SIZE = 1546

class Room:
    def __init__(self, room):
        self.room = room
        self.recursive = []
        self.mundane = []
        self.dists = defaultdict(dict)
        self.paths = {}

    def add_recursive(self, row): self.recursive.append(row)
    def add_mundane(self, row): self.mundane.append(row)

    def __compute_dists(self):
        self.__compute_dists()

    def precompute(self):
        arr = self.mundane
        r, c = len(arr), len(arr[0])
        LEFT, RIGHT, UP, DOWN = (r>>1, 0), (r>>1, c-1), (0, c>>1), (r-1, c>>1)
        names = {LEFT: "L", RIGHT: "R", UP: "U", DOWN: "D"}
        pts = [LEFT, RIGHT, UP, DOWN]
        for pt in pts:
            vis = set(pt)
            q = deque([(pt, 1)])
            while q:
                (x, y), d = q.popleft()
                for dx, dy in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                    if not (0 <= dx < r and 0 <= dy < c): continue
                    if arr[dx][dy] == "#": continue
                    newpt = (dx, dy)
                    if newpt in vis: continue
                    if newpt in pts and newpt != pt:
                        self.dists[names[pt]][names[newpt]] = d+1
                    vis.add(newpt)
                    q.append((newpt, d+1))
    
    @cache
    def get_path(self, source_dir, target_dir):
        if (source_dir, target_dir) in self.paths: return self.paths[(source_dir, target_dir)]
        opposites = {"D": "U", "U": "D", "R": "L", "L": "R"}
        room = self.recursive
        r, c = len(room), len(room[0])
        
        start = 0, 0
        if source_dir == "L": start = r>>1, 0, source_dir
        if source_dir == "R": start = r>>1, c-1, source_dir
        if source_dir == "U": start = 0, c>>1, source_dir
        if source_dir == "D": start = r-1, c>>1, source_dir

        target = 0, 0
        if target_dir == "L": target = r>>1, 0, target_dir
        if target_dir == "R": target = r>>1, c-1, target_dir
        if target_dir == "U": target = 0, c>>1, target_dir
        if target_dir == "D": target = r-1, c>>1, target_dir
        
        parent, final = {}, start
        q = [(0, start)]
        vis = {start}
        while q:
            dist, (x, y, d) = heappop(q)
            neighbors = []
            flag = False
            for direction in Rooms[room[x][y]].dists[d]: neighbors.append((x, y, direction))
            if d == "L": neighbors.append((x, y-1, "R"))
            if d == "R": neighbors.append((x, y+1, "L"))
            if d == "U": neighbors.append((x-1, y, "D"))
            if d == "D": neighbors.append((x+1, y, "U"))
            for dx, dy, dd in neighbors:
                if not (0 <= dx < r and 0 <= dy < c): continue
                if (dx, dy, dd) in vis: continue
                if len(Rooms[room[dx][dy]].dists[dd]) == 0: continue
                if (dx, dy, dd) == target: 
                    parent[(dx, dy, dd)] = (x, y, d)
                    final = (dx, dy, dd)
                    flag = True
                    break
                parent[(dx, dy, dd)] = (x, y, d)
                heappush(q, (dist+1, (dx, dy, dd)))
                vis.add((dx, dy, dd))
            if flag: break

        path = [final]
        while path[-1] != start: path.append(parent[path[-1]])
        path.reverse()
        self.paths[(source_dir, target_dir)] = path
        return path
    
    @cache
    def get_cost(self, source_dir, target_dir, factor):
        path = self.get_path(source_dir, target_dir)
        tot = 0 
        for i in range(1, len(path)):
            cx, cy, cd = path[i]
            px, py, pd = path[i-1]
            if (px, py) == (cx, cy):
                room = Rooms[self.recursive[cx][cy]]
                add = 0
                if factor == 0: add = room.dists[pd][cd]
                else: add = room.get_cost(pd, cd, factor-1)
                tot += add
        return tot

Rooms = {}
RecursiveFactor = 8
readmode = "recursive"
room = []
for i in range(SIZE):
    inp = input()
    if inp.startswith("Room"):
        roomId = inp[6]
        room = Room(roomId)
        Rooms[roomId] = room
        readmode = "recursive"
    elif room.recursive and inp == "":
        if readmode == "recursive": readmode = "mundane"
    elif inp:
        if readmode == "recursive": room.add_recursive(inp)
        else: room.add_mundane(inp)

for room in Rooms: Rooms[room].precompute()

print("Part 1:", Rooms["T"].get_cost("L", "R", RecursiveFactor) - 1)

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
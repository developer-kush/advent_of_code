
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

from collections import defaultdict

def isCorner(node): return len(graph[node]) == 2
def isEdge(node): return len(graph[node]) == 3
def isCenter(node): return len(graph[node]) == 4

# SIZE = 7
SIZE = 1572
connections = [input() for _ in range(SIZE)]

graph = defaultdict(set)

for connection in connections:
    a, nodes = connection.split("-")
    nodes = nodes.split(",")
    for node in nodes:
        graph[a].add(node)
        graph[node].add(a)

def isCorner(node): return len(graph[node]) <= 2
def isEdge(node): return len(graph[node]) == 3
def isCenter(node): return len(graph[node]) == 4

corner = [key for key in graph if isCorner(key)]
start = "1075"

gridsize = int(len(graph)**0.5)

grid = [["" for _ in range(gridsize)] for _ in range(gridsize)]

grid[0][0] = start

# fill top row
a, b = sorted(graph[start])

grid[0][1] = a
grid[1][0] = b

graph[a].remove(start)
graph[b].remove(start)
graph[start] = set()

for j in range(2, gridsize):
    for ne in graph[grid[0][j-1]]:
        if len(graph[ne]) > 3: continue
        grid[0][j] = ne
        graph[ne].remove(grid[0][j-1])
        graph[grid[0][j-1]].remove(ne)
        break

for i in range(2, gridsize):
    for ne in graph[grid[i-1][0]]:
        if len(graph[ne]) > 3: continue
        grid[i][0] = ne
        graph[ne].remove(grid[i-1][0])
        graph[grid[i-1][0]].remove(ne)
        break

for i in range(1, gridsize):
    for j in range(1, gridsize):
        
        def up(): return grid[i-1][j]
        def left(): return grid[i][j-1]

        # print(up, left, ":", graph[up()], graph[left()])
        grid[i][j] = list(graph[up()] & graph[left()])[0]

        # print(i, j, ":", grid[i][j])

        graph[up()].remove(grid[i][j])
        graph[left()].remove(grid[i][j])
        for nene in graph[grid[i][j]]:
            if grid[i][j] in graph[nene]: graph[nene].remove(grid[i][j])

def red(x):
    return f"\033[91m{x}\033[0m"

def brightgold(x):
    x = f"{x:^4}"
    return f"\033[1;30;48;2;255;215;0m{x}\033[0m"


idxs = {}

for i in range(gridsize):
    for j in range(gridsize):
        idxs[grid[i][j]] = (i+20,j+26)               # Adding 20 and 26 for my specific input to make it fit the exact offsets
        if grid[i][j] in ["1", "2", "3", "2026"]: 
            grid[i][j] = brightgold(grid[i][j])


for row in grid: print(" ".join(map(lambda x: x.rjust(4, " "), row)))

print("Part 1:", grid[gridsize//2][gridsize//2])
print("Part 2:", ",".join(map(str, idxs["2026"])))

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')

import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

size = 141
grid = [input() for _ in range(size)]

tot = 0

for i in range(size):
    for j in range(size):
        if grid[i][j] == '.': continue
        for d in range(1, size-max(i, j)):
            if grid[i+d][j] == '.': continue
            if grid[i][j+d] == '.': continue
            if grid[i+d][j+d] == '.': continue
            tot += 1

print("Part 1:", tot)

tot = 0
hashes = []
for i in range(size):
    for j in range(size):
        if grid[i][j] == '#': hashes.append((i, j))

for i in range(len(hashes)):
    for j in range(i+1, len(hashes)):
        i1, j1 = hashes[i]
        i2, j2 = hashes[j]

        if i1 > i2: continue
        if j1 >= j2: continue

        dx, dy = j2-j1, i2-i1

        if 0 <= i1+dx < size and 0 <= j1-dy < size and grid[i1+dx][j1-dy] == '#' and \
           0 <= i2+dx < size and 0 <= j2-dy < size and grid[i2+dx][j2-dy] == '#': 
           tot += 1

print("Part 2:", tot)

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
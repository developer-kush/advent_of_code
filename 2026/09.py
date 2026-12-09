
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

# --------------------------------- Input ---------------------------------
import sys
sys.setrecursionlimit(100000)

SIZE = 140
# SIZE = 10
BOARD = [list(input()) for _ in range(SIZE)]

DEBUG = True

# --------------------------------- Utilities ---------------------------------

def cellId(i, j): return i*SIZE+j
def cellPos(id): return divmod(id, SIZE)

def logBoard(board):
    glmap = { "F": "┌", "7":"┐", "L": "└", "J": "┘", ".": "."}
    if not DEBUG: return
    cpy = [list(row) for row in board]
    for row in cpy:
        for i in range(len(row)):
            if row[i] in glmap: row[i] = glmap[row[i]]
    for row in cpy: print(*row)
    print("-"*SIZE*2)

def calcCost(board):
    pCosts = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    tot = 0
    for i in range(SIZE):
        for j in range(SIZE):
            posFac = 1 + i + 1000*j
            tot += pCosts.get(board[i][j], 0)*posFac
    return tot

def empty(i, j, side, board, fixed=False):
    if not (0 <= i < SIZE and 0 <= j < SIZE):
        return False
    if not fixed and board[i][j] == ".": return True
    if board[i][j] in "7J-" and side == LEFT: return True
    if board[i][j] in "FL-" and side == RIGHT: return True
    if board[i][j] in "JL|" and side == UP: return True
    if board[i][j] in "7F|" and side == DOWN: return True
    return False

def required(board, i, j):
    hasToConnect = ""
    if empty(i, j-1, RIGHT, board, fixed=True): hasToConnect += "L"
    if empty(i, j+1, LEFT, board, fixed=True): hasToConnect += "R"
    if empty(i-1, j, DOWN, board, fixed=True): hasToConnect += "U"
    if empty(i+1, j, UP, board, fixed=True): hasToConnect += "D"
    hasToConnect = "".join(sorted(hasToConnect))
    return hasToConnect

def optional(board, i, j):
    emptyPos = ""
    if empty(i, j-1, RIGHT, board, fixed=False): emptyPos += "L"
    if empty(i, j+1, LEFT, board, fixed=False): emptyPos += "R"
    if empty(i-1, j, DOWN, board, fixed=False): emptyPos += "U"
    if empty(i+1, j, UP, board, fixed=False): emptyPos += "D"
    emptyPos = "".join(sorted(emptyPos))
    return emptyPos

def soloCircuit(board):
    vis = set()
    cnt = 0
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == "#": continue
            if board[i][j] == ".": return False
            if (i, j) in vis: continue
            cnt += 1
            if cnt > 1: return False
            vis.add((i, j))
            q = deque([(i, j)])
            while q:
                x, y = q.popleft()
                for dx, dy in adjacents[board[x][y]](x, y):
                    if 0 <= dx < SIZE and 0 <= dy < SIZE:
                        if board[dx][dy] == "." or board[dx][dy] == "#": return False
                        if (dx, dy) in vis: continue
                        vis.add((dx, dy))
                        q.append((dx, dy))
    return True

def hasLoop(board, void):
    vis = set()
    for cell in void:
        i, j = cellPos(cell)
        if (i, j) in vis:
            continue
        is_loop = True
        vis.add((i, j))
        q = deque([(i, j)])
        while q:
            x, y = q.popleft()
            for dx, dy in adjacents[board[x][y]](x, y):
                if not (0 <= dx < SIZE and 0 <= dy < SIZE):
                    continue
                if (dx, dy) in vis:
                    continue
                if board[dx][dy] == "." or board[dx][dy] == "#":
                    is_loop = False
                    continue
                vis.add((dx, dy))
                q.append((dx, dy))
        if is_loop:
            return True
    return False


# --------------------------------- Main ---------------------------------

from collections import deque

board = [list(row) for row in BOARD]

LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3

mp = { "DR": "F", "DL": "7", "RU": "L", "LU": "J", "LR": "-", "DU": "|" }

adjacents ={
    "L": lambda i, j: [(i-1, j), (i, j+1)],
    "7": lambda i, j: [(i+1, j), (i, j-1)],
    "J": lambda i, j: [(i-1, j), (i, j-1)],
    "F": lambda i, j: [(i, j+1), (i+1, j)],
    "|": lambda i, j: [(i-1, j), (i+1, j)],
    "-": lambda i, j: [(i, j-1), (i, j+1)]
}

# logBoard(board)

while True:
    newBoard = [list(row) for row in board]
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] != ".": continue

            req = required(board, i, j)
            if req in mp: newBoard[i][j] = mp[req]; continue

            opt = optional(board, i, j)
            if opt in mp: newBoard[i][j] = mp[opt]; continue

    
    if all(a == b for a, b in zip(board, newBoard)): break
    board = newBoard

# logBoard(board)

print("Part 1:", calcCost(board))

# def backtrack(pos):
#     # print(pos)
#     if pos == len(freeCells): return soloCircuit(board)
#     x, y = divmod(freeCells[pos], SIZE)
#     if board[x][y] != ".": return backtrack(pos+1)

#     def tryChoice(choice):
#         choice = mp["".join(sorted(choice))]
#         curr = board[x][y]
#         BOARD[x][y] = choice
#         board[x][y] = choice
#         ans =  backtrack(pos+1)
#         board[x][y] = curr
#         return ans

#     req = required(board, x, y)
#     opt = optional(board, x, y)
#     opt = sorted(set(opt) - set(req))
#     if len(req) > 2: return False
#     elif len(req) == 2: return tryChoice(req) # no choice
#     elif len(req) == 1:
#         for choice in opt:
#             ans = tryChoice(req+choice)
#             if ans: return True
#     else:
#         for i in range(len(opt)):
#             for j in range(i+1, len(opt)):
#                 ans = tryChoice(opt[i]+opt[j])
#                 if ans: return True
#     return False

def backtrack(void, pos, curr, solutions):
    if pos == len(void):
        solutions.append(list(curr))
        return

    x, y = divmod(void[pos], SIZE)

    def tryChoice(choice):
        ch = mp["".join(sorted(choice))]
        board[x][y] = ch
        curr.append(ch)
        backtrack(void, pos + 1, curr, solutions)
        curr.pop()
        board[x][y] = "."

    req = required(board, x, y)
    opt = sorted(set(optional(board, x, y)) - set(req))

    if len(req) > 2:
        return
    elif len(req) == 2:
        tryChoice(req)
    elif len(req) == 1:
        for choice in opt:
            tryChoice(req + choice)
    else:
        for i in range(len(opt)):
            for j in range(i + 1, len(opt)):
                tryChoice(opt[i] + opt[j])

BOARD = [list(row) for row in board]

freeCells = []
for i in range(SIZE):
    for j in range(SIZE):
        if board[i][j] == ".": freeCells.append(i*SIZE+j)

voids = []
vis = set()
for i in range(SIZE):
    for j in range(SIZE):
        if board[i][j] != ".": continue
        if (i, j) in vis: continue
        grp = []
        q = deque([(i, j)])
        vis.add((i, j))
        grp.append(cellId(i, j))
        while q:
            x, y = q.popleft()
            for dx, dy in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if not (0 <= dx < SIZE and 0 <= dy < SIZE): continue
                if board[dx][dy] != ".": continue
                if (dx, dy) in vis: continue
                vis.add((dx, dy))
                grp.append(cellId(dx, dy))
                q.append((dx, dy))
        voids.append(grp)

sols = []
for idx, void in enumerate(voids):
    solutions = []
    backtrack(void, 0, [], solutions)
    validSolutions = []

    for sol in solutions:
        for cell, val in zip(void, sol):
            x, y = cellPos(cell)
            board[x][y] = val
        if not hasLoop(board, void): validSolutions.append(sol)
    
        for cell in void:
            x, y = cellPos(cell)
            board[x][y] = '.'
    sols.append(validSolutions)

newvoids = []
newsols = []
for void, sol in zip(voids,sols):
    if len(sol) > 1: 
        newvoids.append(void)
        newsols.append(sol)
        continue
    for cell, val in zip(void, sol[0]):
        x, y = cellPos(cell)
        board[x][y] = val

voids = newvoids
sols = newsols

def solveVoids(idx):
    if idx == len(voids):
        return soloCircuit(board)
    void = voids[idx]
    for sol in sols[idx]:
        for cell, val in zip(void, sol):
            x, y = cellPos(cell)
            board[x][y] = val
        if (idx == len(voids) - 1 or not hasLoop(board, void)) and solveVoids(idx + 1):
            return True
    return False

solveVoids(0)
BOARD = [list(row) for row in board]

print("Part 2:", calcCost(BOARD))


#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
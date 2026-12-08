
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

# input for day 8
SEED = "vfdshmpk"
pstart = 1666
pstart2 = 100000000000000 + pstart
plen = 16

# ================================ SOLUTION ================================
# passwd_p1 = SEED

# i = 1
# while len(passwd_p1) < pstart + plen:
#     passwd_p1 += passwd_p1[i-1:2*i-1][::-1]
#     i += 1

# print("Part 1:", passwd_p1[pstart-1:pstart-1+plen])


reqSize = pstart2 + plen

passwd = SEED
max_iters = 14142139 # calculated py creating lengths array 

lns = [len(SEED)]
i = 0
while lns[-1] < reqSize:
    i += 1
    lns.append(lns[-1] + i)

def get_len(x): return len(SEED) + (x * (x+1)) // 2

def find_pos(idx):
    lo = 0
    hi = max_iters
    while lo < hi:
        mid = (lo + hi) // 2
        if get_len(mid) >= idx:
            hi = mid
        else:
            lo = mid + 1
    return lo

def btrack(idx):
    oidx = idx
    pos = find_pos(idx)
    while idx > len(SEED):
        pos = find_pos(idx)
        prevSize = get_len(pos-1)
        offset = idx - prevSize
        idx = 2 * pos - offset
    return SEED[idx-1]

res = [btrack(i) for i in range(pstart, pstart+plen)]
print("Part 1:", ''.join(res))

res = [btrack(i) for i in range(pstart2, pstart2+plen)]
print("Part 2:", ''.join(res))



# 012345678012234345645678

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
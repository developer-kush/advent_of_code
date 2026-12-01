
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

from collections import Counter 

inv = [int(input()) for _ in range(1966)]
ctr = Counter(inv)

keys = list(ctr.keys())
keys.sort(key=lambda x: ctr[x], reverse=True)

print("Part 1:", keys[0]*keys[1]*keys[2])


keys = list(ctr.keys())
keys.sort(key=lambda x: ctr[x])

print("Part 2:", keys[0]*keys[1]*keys[2])

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
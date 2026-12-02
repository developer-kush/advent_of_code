
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

# s = "rybryb"
s = input()

indices = {ch:idx for idx, ch in enumerate('roygbv')}

def dist(program):
    pos = 0
    tot = 0
    for ch in program:
        val = indices[ch] - pos
        val = (val + 6) % 6
        if val == 0: val = 6
        pos = indices[ch]
        tot += val
    return tot


from collections import Counter
ctr = Counter(s)
new_program = ''.join([ch * ctr[ch] for ch in 'rvbgyo'])

print(dist(s))
print(dist(new_program))

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
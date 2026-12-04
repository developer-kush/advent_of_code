
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

size = 4010
codes = [input() for _ in range(size)]

def solve(code):
    ln = len(code)
    for segsize in range(1, ln+1):
        segs = []
        for j in range(0, ln, segsize):
            segs.append(code[j:j+segsize])
        
        # check seg
        found = True
        for j in range(segsize):
            st = set()
            for iidx in range(len(segs)):
                if j < len(segs[iidx]): st.add(segs[iidx][j])
            if "?" in st: st.remove("?")
            if len(st) > 1:
                found = False
                break
        
        if found: return segsize


print("Part 1:", sum(solve(code) for code in codes))


print("Part 2:", solve(''.join(codes)))

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
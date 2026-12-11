
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

SIZE = 164

ins = [input().split() for _ in range(SIZE)]
for i in range(len(ins)):
    if len(ins[i]) == 9:
        ins[i][8] = int(ins[i][8])
    
    if ins[i][2] == "acc": ins[i][4] = int(ins[i][4])
    if ins[i][4] == "acc": ins[i][2] = int(ins[i][2])

def itemToLocation(start):
    acc = start
    for i in ins:
        if len(i) == 9:
            if i[7] == ">" and not acc > i[8]: continue
            if i[7] == "<" and not acc < i[8]: continue
        if i[2] == "acc": acc += i[4]
        if i[4] == "acc": acc = i[2] - acc
    return acc

print("Part 1:",itemToLocation(2026))


def mergeIntervals(intervals):
    intervals.sort()
    merged = [intervals[0]]
    for u, v in intervals:
        if u > merged[-1][1]+1: merged.append((u, v))
        else: merged[-1] = (merged[-1][0], max(merged[-1][1], v))
    return merged

def itemToLocations(end):
    possibles = [(end, end)]
    for idx, i in enumerate(ins[::-1]):
        nset = []
        
        for lo, hi in possibles:
            i2, i4 = i[2], i[4]
            if len(i) == 9:
                i7, i8 = i[7], i[8]
                if i7 == ">" and lo <= i8: nset.append((lo, min(hi, i8)))
                if i7 == "<" and hi >= i8: nset.append((max(lo, i8), hi))
                
                newlo, newhi = 0, 0
                if i2 == "acc": newlo, newhi = lo - i4, hi - i4
                else: newlo, newhi = i2 - hi, i2 - lo

                if i7 == ">" and newhi > i8: nset.append((max(newlo, i8+1), newhi))
                if i7 == "<" and newlo < i8: nset.append((newlo, min(newhi, i8-1)))

            elif i2 == "acc": nset.append((lo - i4, hi - i4))
            elif i4 == "acc": nset.append((i2 - hi, i2 - lo))

        nset = mergeIntervals(sorted(nset))
        possibles = nset
    return possibles

res = itemToLocations(2026)
tot = sum(hi - lo + 1 for lo, hi in res)

print("Part 2:", tot)

#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
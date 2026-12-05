
import sys, time
stdin = sys.stdin
sys.stdin = open('_in.txt', 'r')
start_time = time.perf_counter()
#-----------------------------------------------------------------------

# Sample : [9] [*9] [/2] [1->9] [oct] [bksp]

# Input  : [0->4] [/2] [oct] [8] [*7] [1->9] [*6] [bksp] [9]

buttons = [
    lambda x: int(str(x).replace('0', '4')),
    lambda x: x // 2,
    lambda x: int(oct(x)[2:]),
    lambda x: x * 10 + 8,
    lambda x: x * 7,
    lambda x: int(str(x).replace('1', '9')),
    lambda x: x * 6,
    lambda x: x // 10,
    lambda x: x * 10 + 9,
]

original = 0
possibles = {0}
for _ in range(3):
    new = set()
    for item in list(possibles):
        for button in buttons:
            val = button(item)
            if val > 9999: continue
            new.add(val)
    possibles = new

print("Part 1:",sum(possibles))

original = 0
possibles = {0}
while True:
    new = set()
    for item in list(possibles):
        for button in buttons:
            val = button(item)
            if val > 9999: continue
            new.add(val)
    if new == possibles: break
    possibles = new

print("Part 2:",sum(possibles))


#-----------------------------------------------------------------------
print(f'\n{"-"*50}\n\033[92mTook {(time.perf_counter()-start_time)*1000:.2f} ms to run')
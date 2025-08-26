import cProfile
import math

from collections import defaultdict

def blink(stones):
    i = 0
    while i < len(stones):
        if stones[i] == 0:
            stones[i] = 1
        else:
            log = math.log10(stones[i])
            if log % 2 >= 1:
                mid = pow(10,(int(log)+1)//2)
                stones[i:i+1] = [stones[i] // mid, stones[i] % mid]
                i += 1
            else:
                stones[i] *= 2024
        i += 1

with open('input') as f:
    stones = list(map(int,f.readline().strip().split()))

print(stones)

def do_blinks(count=25):
    values = defaultdict(int)
    for n in range(1,count+1):
        blink(stones)
        print(n,len(stones),len(values))
        for s in stones:
            values[s] += 1
    return values

#cProfile.run('do_blinks()')
values = do_blinks()

#for v,c in values.items():
#    print(v,c)

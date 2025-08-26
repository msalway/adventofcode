import sys

from collections import defaultdict

def prog(A):
    B = (A%8)^3
    C = A >> B
    B = B^5
    return B^C % 8

inst = [2, 4, 1, 3, 7, 5, 0, 3, 1, 5, 4, 4, 5, 5, 3, 0]
ic = len(inst)

revprog = defaultdict(list)

for i in range(16384):
    revprog[prog(i)].append(i)

prev = [0]

#for i in [0,3]:
for i in reversed(inst):
    possible = list()
    for A in revprog[i]:
        for p in filter(lambda x: x&2047 == A>>3,prev):
            possible.append((p << 3) | A)

    print(possible)

    prev = possible

for p in possible:
    print(p)

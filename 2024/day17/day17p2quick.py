import sys

from collections import defaultdict

def prog(A):
    B = (A%8)^3
    C = A >> B
    B = B^5
    return B^C % 8

inst = [2, 4, 1, 3, 7, 5, 0, 3, 1, 5, 4, 4, 5, 5, 3, 0]
ic = len(inst)

m = 0
i = 236539226447469
while m < ic:
    n = 0
    for op,shft in zip(inst,range(0,100,3)):
        if prog(i>>shft) != op:
            break
        n+=1
    if n > m:
        print('\nSUCCESS',i,n)
        m = n
    if i % 1000 == 0:
        sys.stdout.write("\r"+str(i)+"...")
    i += 1


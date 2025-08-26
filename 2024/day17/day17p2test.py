import sys

def prog(A):
    B = (A%8)^3
    C = A >> B
    B = B^5
    return B^C % 8

inst = [2, 4, 1, 3, 7, 5, 0, 3, 1, 5, 4, 4, 5, 5, 3, 0]
ic = len(inst)


for i in range(16):
    print(i,prog(i))

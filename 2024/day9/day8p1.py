import sys

from collections import namedtuple
from itertools import zip_longest

Block = namedtuple('Block',['pos','length'])

def print_blocks(blocks):
    print(''.join(map(lambda x: '.' if x is None else str(x % 10),blocks)))

def checksum(blocks):
    return sum([i * blocks[i] for i in range(len(blocks)) if blocks[i] is not None])
         

with open('input') as f:
    files = list()
    free = list()
    p = 0
    fb = True
    while True:
        r = f.read(1)
        if r == '\n':
            break
        l = int(r)
        if fb:
            files.append(Block(p,l))
        else:
            free.append(Block(p,l))
        p += l
        fb = not fb

blocks = list()
i = 0
for file,free in zip_longest(files,free):
    blocks += [i for x in range(file.length)]
    if free:
        blocks += [None for x in range(free.length)]
    i += 1

print_blocks(blocks)

i = 0
last = len(blocks)-1
while i < last:
    while blocks[last] is None:
        last -= 1
    if blocks[i] is None:
        blocks[i] = blocks[last]
        blocks[last] = None
        last -= 1
    i += 1
    #print_blocks(blocks)

print(checksum(blocks))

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
    frees = list()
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
            frees.append(Block(p,l))
        p += l
        fb = not fb

blocks = list()
i = 0
for file,free in zip_longest(files,frees):
    blocks += [i for x in range(file.length)]
    if free:
        blocks += [None for x in range(free.length)]
    i += 1

print_blocks(blocks)

for file in reversed(files):
    for free in frees:
        if free.pos > file.pos:
            break
        if free.length >= file.length:
            print(free.pos,file.pos)
            blocks[free.pos:free.pos+file.length] = blocks[file.pos:file.pos+file.length]
            blocks[file.pos:file.pos+file.length] = [None for x in range(file.length)]
            frees[frees.index(free)] = Block(free.pos+file.length,free.length-file.length)
            #print_blocks(blocks)
            break

print_blocks(blocks)
print(checksum(blocks))

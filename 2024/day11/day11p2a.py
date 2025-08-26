import cProfile
import math

from collections import defaultdict,Counter
from itertools import chain

class Stone(object):
    all_stones = dict()

    def __init__(self,v):
        self.value = v
        self.next = None
        self.fork = None
        self.splitin = None
    
    @classmethod
    def get_stone(cls,v):
        if v not in cls.all_stones:
            cls.all_stones[v] = Stone(v)
        return cls.all_stones[v]

    def split(self,maxi=25,splitfork=True):
        if maxi <= 0 or self.splitin:
            return
        if self.value == 0:
            self.next = self.get_stone(1)
            self.next.split(maxi-1)
            self.splitin = self.next.splitin + 1
            self.fork = self.next.fork
        else:
            log = math.log10(self.value)
            if log % 2 >= 1:
                self.splitin = 1
                mid = pow(10,(int(log)+1)//2)
                self.next = (self.get_stone(self.value // mid), self.get_stone(self.value % mid))
                self.fork = self.next
            else:
                self.next = self.get_stone(self.value * 2024)
                self.next.split(maxi-1)
                if self.next.fork:
                    self.splitin = self.next.splitin + 1
                    self.fork = self.next.fork
        if splitfork and self.fork:
            self.fork[0].split(maxi-self.splitin)
            self.fork[1].split(maxi-self.splitin)

    def __repr__(self):
        if self.next:
            return str(self.value) + '->' + str(self.next)
        else:
            return str(self.value)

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
#values = do_blinks()

#for v,c in values.items():
#    print(v,c)

Stone.get_stone(0).split()

stones = [Stone.get_stone(s) for s in stones]
for s in stones:
    s.split(50)

def count_stone(stone,n):
    if stone.splitin is None:
        #print(s,s.splitin,n)
        stone.split(10,False)
        if stone.splitin is None:
            raise Exception('Not enought depth')
    if stone.splitin > n:
        return 1
    else:
        return count_stones(stone.fork,n-stone.splitin)
 
def count_stones(stones,n):
    if n == 0:
        return len(stones) 
    c = 0
    for s in stones:
        c += count_stone(s,n)
    return c

def iterate_stone(stone,n):
    if n == 0:
        yield stone
        return
    if stone.splitin is None:
        #print(s,s.splitin,n)
        stone.split(10,False)
        if stone.splitin is None:
            raise Exception('Not enought depth')
    if stone.splitin > n:
        s = stone
        for _ in range(n):
            s = s.next
        yield s
    else:
        for f in stone.fork:
            for s in iterate_stone(f,n-stone.splitin):
                yield s

def get_stones_for_blinks(stones,n):
    if n == 0:
        for s in stones:
            yield s
        return
    for s in stones:
        if s.splitin is None:
            #print(s,s.splitin,n)
            s.split(10,False)
            if s.splitin is None:
                raise Exception('Not enought depth')
        if s.splitin > n:
            fs = s
            for _ in range(n):
                fs = fs.next
            yield fs
        else:
            for fs in get_stones_for_blinks(s.fork,n-s.splitin):
                yield fs

def dedup_stones(stones):
    stone_dict = Counter()
    for s in stones:
        stone_dict[s.value] += 1
    return stone_dict

for n in range(1,26):
    print(n,count_stones(stones,n),len([i.value for s in stones for i in iterate_stone(s,n)]))


d = dedup_stones(get_stones_for_blinks(stones,5))
print("Dedup done")
for n in range(1,16):
    print(n*5,d.total())
    nd = Counter()
    for s,ns in map(lambda s: (s,dedup_stones(iterate_stone(s,5))),map(Stone.get_stone,d.keys())):
        for i in ns:
            ns[i] *= d[s.value]
        nd += ns
    d = nd

import cProfile
import math

class Stone(object):
    def __init__(self,value):
        self.value = value
        self.next = None
    
    def __iter__(self):
        return StoneIterator(self)
    
    def __repr__(self):
        return str(self.value)

class StoneIterator:
    def __init__(self,stone):
        self.cur = stone

    def __next__(self):
        if self.cur is None:
            raise StopIteration
        ret = self.cur
        self.cur = self.cur.next
        return ret

def blink(fstone):
    c = 0
    for stone in fstone:
        if stone.value == 0:
            stone.value = 1
        else:
            log = math.log10(stone.value)
            if log % 2 >= 1:
                mid = pow(10,(int(log)+1)//2)
                new = Stone(stone.value % mid)
                new.next = stone.next
                stone.next = new
                stone.value = stone.value // mid
                c += 1
            else:
                stone.value *= 2024
        c += 1
    return c

def count_stones(stone,blinks,i=0):
    if i == blinks:
        return 1
    i += 1
    if stone == 0:
        return count_stones(1,blinks,i)
    else:
        #log = math.log10(stone)
        #if log % 2 >= 1:
        #    mid = pow(10,(int(log)+1)//2)
        #    return count_stones(stone % mid,blinks,i) + count_stones(stone // mid,blinks,i)
        s = str(stone)
        l = len(s)
        if l % 2 == 0:
            return count_stones(int(s[:l//2]),blinks,i) + count_stones(int(s[l//2:]),blinks,i)
        else:
            return count_stones(stone * 2024,blinks,i)

with open('input') as f:
    stones = list(map(int,f.readline().strip().split()))

print(stones)

def do_count():
    t = 0
    for s in stones:
        c = count_stones(s,50)
        print("%10d %10d" % (s,c))
        t += c

    print(t)

#cProfile.run('do_count()')
#do_count()

print(count_stones(0,75))

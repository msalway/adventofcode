import sys

from collections import namedtuple
from functools import reduce
from operator import mul

Vector = namedtuple('Vector',['x','y'])

class Robot(object):
    def __init__(self,p,v):
        self.pos = p
        self.vel = v

    def __repr__(self):
        return 'Robot['+str(self.pos)+','+str(self.vel)+']'

    def move(self,w,h):
        self.pos = Vector(
            (self.pos.x + self.vel.x) % w,
            (self.pos.y + self.vel.y) % h
            )

    @staticmethod
    def parse(line):
        return Robot(**dict(map(Robot.str2vec,line.split(' ',1))))

    @staticmethod
    def str2vec(s):
        label, value = s.split('=',1)
        return label,Vector(*map(int,value.split(',',1)))

class Grid(object):
    def __init__(self,w,h):
        self.grid = [[0 for _ in range(w)] for _ in range(h)]
        self.width = w
        self.height = h
        self.mid = Vector(w // 2,h // 2)

    def __getitem__(self,p):
        return self.grid[p.y][p.x]

    def __setitem__(self,p,v):
        self.grid[p.y][p.x] = v

    def __repr__(self):
        return "\n".join(''.join(map(lambda x: '.' if x == 0 else '*' if x > 9 else str(x),row)) for row in self.grid)

    def add_robots(self,robots):
        for r in robots:
            self[r.pos] += 1
        
    def reset(self):
        for row in self.grid:
            for x in range(self.width):
                row[x] = 0

    def count_quadrants(self):
        return (
            sum(sum(x for x in row[0:self.mid.x]) for row in self.grid[0:self.mid.y]),
            sum(sum(x for x in row[self.mid.x+1:]) for row in self.grid[0:self.mid.y]),
            sum(sum(x for x in row[0:self.mid.x]) for row in self.grid[self.mid.y+1:]),
            sum(sum(x for x in row[self.mid.x+1:]) for row in self.grid[self.mid.y+1:]),
        )

    @property
    def safety(self):
        return reduce(mul,self.count_quadrants(),1)

grid = Grid(101,103)

robots = list()
with open('input') as f:
    for line in f:
        r = Robot.parse(line.strip())
        robots.append(r)
        print(r)

grid.add_robots(robots)

print(grid)

grid.reset()

a = grid.mid.y // 2
b = grid.mid.y + a
i = 0
m = 0
while True:
    i += 1
    c = 0
    for r in robots:
        r.move(grid.width,grid.height)
        if r.pos.x == grid.mid.x and r.pos.y >= a and r.pos.y < b:
            c += 1
    m = max(m,c)
    sys.stdout.write("\r"+','.join((str(i),str(b-a),str(m),str(c))))
    if c == 26:
        break
print()

grid.add_robots(robots)

print(grid)

print(grid.count_quadrants(),grid.safety,i)

from collections import namedtuple

Point = namedtuple('Point',['x','y'])

grid = list()

with open('input') as f:
    for line in f:
        line = line.strip()
        grid.append(list(map(int,line)))

trailheads = list()

y = 0
for row in grid:
    print(row)
    x = 0
    for col in row:
        if col == 0:
            trailheads.append(Point(x,y))
        x += 1
    y += 1

def find_trail(grid,start):
    n = grid[start.y][start.x]
    if n == 9:
        yield [start]
        return
    w = len(grid[0])
    h = len(grid)
    
    for step in filter(lambda p: p.x >= 0 and p.y >= 0 and p.x < w and p.y < h,[
        Point(start.x+1,start.y),
        Point(start.x,start.y+1),
        Point(start.x-1,start.y),
        Point(start.x,start.y-1),
        ]):
        if grid[step.y][step.x] == n+1:
            for trail in find_trail(grid,step):
                trail.insert(0,step)
                yield trail

ts = 0
tr = 0
for th in trailheads:
    trails = list(find_trail(grid,th))
    score = len(set(t[-1] for t in trails))
    print(th,len(trails),score)
    ts += score
    tr += len(trails)

print(ts,tr)

from collections import namedtuple,defaultdict

Point = namedtuple('Point',['x','y'])

antennas = defaultdict(list)

grid = list()

with open('input') as f:
    y = 0
    for line in f:
        line = line.strip()
        print(line)
        grid.append(list(line))
        x = 0
        for c in line:
            if c != '.':
                antennas[c].append(Point(x,y))
            x += 1
        y += 1

print(antennas)

all_nodes = list()
for ant,pts in antennas.items():
    nodes = list()
    for p in pts:
        for op in pts:
            if p == op:
                continue
            for n in range(2,100):
                ap = Point(p.x + (op.x - p.x)*n,p.y + (op.y - p.y)*n)
                if ap.x >= 0 and ap.y >= 0 and ap.x < len(grid[0]) and ap.y < len(grid):
                    nodes.append(ap) 
                else:
                    break
        if len(pts) > 1:
            nodes.append(p) 
    all_nodes += nodes
    print(ant,nodes)
    for p in nodes:
        grid[p.y][p.x] = '#'

for line in grid:
    print(''.join(line))

print(len(set(all_nodes)))

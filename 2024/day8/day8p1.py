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
            nodes.append(Point(p.x + (op.x - p.x)*2,p.y + (op.y - p.y)*2)) 
    nodes = list(filter(lambda p: p.x >= 0 and p.y >= 0 and p.x < len(grid[0]) and p.y < len(grid),nodes))
    all_nodes += nodes
    print(ant,nodes)
    for p in nodes:
        grid[p.y][p.x] = '#'

for line in grid:
    print(''.join(line))

print(len(set(all_nodes)))

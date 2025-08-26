from collections import namedtuple

Point = namedtuple('Point',['x','y'])

class Grid(object):
    def __init__(self,width,height,grid = None):
        self.width = width
        self.height = height
        if grid:
            self.grid = [list(row) for row in grid.grid]
        else:
            self.grid = [['.' for _ in range(width)] for _ in range(height)]

    def __getitem__(self,pos):
        return self.grid[pos.y][pos.x]

    def __setitem__(self,pos,value):
        self.grid[pos.y][pos.x] = value

    def print(self):
        for row in self.grid:
            print(''.join(row))

    def drop_bytes(self,filename,count):
        with open(filename) as f:
            lines = map(lambda x: Point(*map(int,x.strip().split(','))),f)
            for _ in range(count):
                last = next(lines)
                self[last] = '#'
        return last
    
    def write_steps(self,steps):
        for step in steps:
            self[step] = 'O'

    def print_steps(self,steps):
        pgrid = Grid(self.width,self.height,self)
        pgrid.write_steps(steps)
        pgrid.print()

    def is_valid_step(self,pos):
        return pos.x >= 0 and pos.x < self.width and pos.y >= 0 and pos.y < self.height and self[pos] == '.'

    def next_steps(self,pos):
        return filter(self.is_valid_step,(
            Point(pos.x-1,pos.y),
            Point(pos.x+1,pos.y),
            Point(pos.x,pos.y-1),
            Point(pos.x,pos.y+1),
        ))

    def flood_search(self,start = Point(0,0),end = None):
        if end is None:
            end = Point(self.width-1,self.height-1)
        positions = dict((p,[p]) for p in self.next_steps(start))
        paths = list(positions.values())
        endpaths = list()
        while paths:
            npaths = list()
            for path in paths:
                for p in grid.next_steps(path[-1]):
                    npath = list(path)
                    npath.append(p)
                    if p == end:
                        endpaths.append(npath)
                    if p not in positions:
                        positions[p] = npath
                        npaths.append(npath)
                    elif len(positions[p]) > len(npath):
                        #if npath.mycost == 1 and positions[r.pos].cost - npath.cost < 1000:
                        #    raise Exception('Small difference',positions[r.pos],npath)
                        #for c in positions[r.pos].children:
                        #    c.new_parent(npath)
                        positions[p] = npath
                        npaths.append(npath)
                   # elif len(npath) == len(positions[p]):
                   #     npaths.append(npath)
                   #     #raise Exception('Small difference',positions[r.pos],npath)
            paths = npaths
        best = min(map(len,endpaths))
        print(best)
        self.write_steps([start])
        self.write_steps(next(filter(lambda e: len(e) == best,endpaths)))
        self.print()



for i in range(1024,4000):
    grid = Grid(71,71)

    lastbyte = grid.drop_bytes('input',i)

    print('BYTES:',i,'LASTBYTE:',lastbyte)
    grid.print()

    grid.flood_search()

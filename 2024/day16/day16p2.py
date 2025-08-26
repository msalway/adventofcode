import sys

from collections import namedtuple,defaultdict

Point = namedtuple('Point',['x','y'])

def score_steps(steps):
    ldir = '>'
    score = 0
    for step in steps:
        score += 1 if step.direction == ldir else 1001
        ldir = step.direction
    return score

class LoopException(Exception):
    def __init__(self,reindeer):
        self.reindeer = reindeer
        self.cost = 0
        self.next = None

    def add_cost(self,value):
        self.cost += value
        if self.next:
            self.next.cost += value

class Path(object):
    def __init__(self,position,cost,parent=None):
        self.pos = position
        self.children = list()
        self.mycost = cost
        if parent:
            self.cost = cost + parent.cost
            parent.children.append(self)
        else:
            self.cost = cost
        self.parent = parent

    def __iter__(self):
        p = self
        while p:
            yield p
            p = p.parent

    def __repr__(self):
        return "%s[%d]" % (self.pos,self.cost)

    def recalc_cost(self):
        movecost = 1 if self.parent.pos.direction == self.pos.direction else 1001
        #if movecost != self.mycost:
        #    raise Exception('Invalid cost',self)
        self.mycost = movecost
        self.cost = self.mycost + self.parent.cost
        for c in self.children:
            c.recalc_cost()

    def check_score(self):
        steps = reversed(list(self))
        ldir = '>'
        score = 0
        for step in steps:
            score += 1 if step.pos.direction == ldir else 1001
            ldir = step.pos.direction
            print(step.pos,step.cost,score,step.mycost)

    def new_parent(self,newp):
        newcost = 1 if newp.pos.direction == self.pos.direction else 1001
        if newcost + newp.cost > self.cost:
            return
        self.parent = newp
        self.recalc_cost()
    
    @property
    def path(self):
        l = list(self)
        return ' '.join(map(str,reversed(l)))
    

class Reindeer(object):
    searches = 0
    dirmap = {'^': 1, 'v': 2, '<': 3, '>': 4}

    def __init__(self,p,d='>'):
        self.pos = p
        self.direction = d
        self.bestscore = None
        self.beststeps = None
        self.loops = None
        self.searched = False

    def __repr__(self):
        return '%s(%d,%d)' % (self.direction,self.pos.x,self.pos.y)

    def __hash__(self):
        return Reindeer.dirmap[self.direction] * 1000000 + self.pos.y * 1000 + self.pos.x

    def __eq__(self,other):
        if isinstance(other,Point):
            return self.pos.x == other.x and self.pos.y == other.y
        return self.pos.x == other.pos.x and self.pos.y == other.pos.y and self.direction == other.direction

    def get_next_steps(self,grid):
        if self.direction == '^':
            nxt = (
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1),
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1001),
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1001),
            )
        if self.direction == '>':
            nxt = (
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1),
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1001),
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1001),
            )
        if self.direction == 'v':
            nxt = (
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1),
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1001),
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1001),
            )
        if self.direction == '<':
            nxt = (
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1),
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1001),
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1001),
            )
        return nxt

    def flood_search(self,grid):
        positions = dict((r.pos,Path(r,cost)) for r,cost in self.get_next_steps(grid) if grid.validate(r.pos))
        paths = list(positions.values())
        endpaths = list()
        while paths:
            print(paths)
            npaths = list()
            for path in paths:
                for r,cost in filter(lambda x: grid.validate(x[0].pos),path.pos.get_next_steps(grid)):
                    npath = Path(r,cost,path)
                    if r.pos == grid.end:
                        endpaths.append(npath)
                    if npath.cost < -1:
                        grid.print_steps(map(lambda p: p.pos,npath))
                        raise Exception('BAD score',npath.path)
                    if r.pos not in positions:
                        positions[r.pos] = npath
                        npaths.append(npath)
                    elif positions[r.pos].cost > npath.cost:
                        #if npath.mycost == 1 and positions[r.pos].cost - npath.cost < 1000:
                        #    raise Exception('Small difference',positions[r.pos],npath)
                        for c in positions[r.pos].children:
                            c.new_parent(npath)
                        positions[r.pos] = npath
                        npaths.append(npath)
                    elif npath.cost - positions[r.pos].cost <= 1000:
                        npaths.append(npath)
                        #raise Exception('Small difference',positions[r.pos],npath)
            paths = npaths
        print(paths)

        print(positions[grid.end])
        grid.print_steps(map(lambda p: p.pos,positions[grid.end]))
        #print(positions[grid.end].path)
        #print(score_steps([p.pos for p in positions[grid.end]]))
        #positions[grid.end].check_score()
        seats = set()
        c = 0
        for path in filter(lambda e: e.cost == positions[grid.end].cost,endpaths):
            seats.update(map(lambda p: p.pos.pos,path))
            c += 1
        print(len(seats),sorted(seats))

        #for r,cost in filter(lambda x: grid.validate(x[0].pos),nxt):


    def search(self,grid,steps=list()):
        if self.searched:
            return (self.bestscore,self.beststeps,None)
        Reindeer.searches += 1
        if self.pos == grid.end:
            grid.print_steps(steps)
            print(score_steps(steps))
            return (0,[self],None)
        if self.direction == '^':
            nxt = (
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1),
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1001),
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1001),
            )
        if self.direction == '>':
            nxt = (
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1),
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1001),
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1001),
            )
        if self.direction == 'v':
            nxt = (
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1),
                (grid.get_reindeer(self.pos.x+1,self.pos.y,'>'),1001),
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1001),
            )
        if self.direction == '<':
            nxt = (
                (grid.get_reindeer(self.pos.x-1,self.pos.y,'<'),1),
                (grid.get_reindeer(self.pos.x,self.pos.y-1,'^'),1001),
                (grid.get_reindeer(self.pos.x,self.pos.y+1,'v'),1001),
            )
        #if self.pos in map(lambda s: s.pos,steps):
        if self.pos in steps:
            #return (None,None,{self})
            raise LoopException(self)
            nxt = tuple(x for x in nxt if x[0] not in steps)
            for n in nxt:
                print('CANDIDATE:',n)
        try:
            steps.append(self)
            loopexc = None
            retry = list()
            for r,cost in filter(lambda x: grid.validate(x[0].pos),nxt):
                print('**',self,self.bestscore,cost,r)
                if self.bestscore is None or self.bestscore > cost:
                    try:
                        scr,pts,loops = r.search(grid,steps)
                    except LoopException as e:
                        print("LOOPEXCEPTION:",e.cost,self.bestscore)
                        grid.print_steps(steps)
                        e.add_cost(cost)
                        if self.pos == e.reindeer.pos:
                            retry.append((r,cost))
                        if loopexc:
                            if e.reindeer.pos == loopexc.reindeer.pos:
                                pass
                            elif steps.index(e.reindeer.pos) > steps.index(loopexc.reindeer.pos):
                                e.next = loopexc
                                loopexc = e
                            else:
                                raise Exception('Too many loops',e,steps.index(e.reindeer.pos),steps.index(loopexc.reindeer.pos))
                        else:
                            loopexc = e
                        scr,pts,loops = (None,None,None)
                    if self.pos.x < 4 and self.pos.y == 5:
                        print(self,self.bestscore,cost,r,scr)
                    if loops:
                        if self.loops and self.loops != loops:
                            self.loops = self.loops.union(loops)
                        else:
                            self.loops = loops
                        self.loops = loops
                    if scr is not None and (self.bestscore is None or scr < self.bestscore):
                        self.bestscore = cost + scr
                        self.beststeps = pts
            while loopexc:
                if self.bestscore is None or loopexc.cost < self.bestscore:
                    if self.pos != loopexc.reindeer.pos:
                        raise loopexc
                    for r,cost in retry:
                        if self.bestscore is None or self.bestscore > cost:
                            try:
                                scr,pts,loops = r.search(grid,steps)
                                if scr is not None and (self.bestscore is None or scr < self.bestscore):
                                    self.bestscore = cost + scr
                                    self.beststeps = pts
                            except LoopException as e:
                                raise Exception("Unresolved loop",e,self.bestscore)                    
                    print("CAUGHT!")
                print("HANDLED",self.bestscore)
                loopexc = loopexc.next
        finally:
            steps.pop()
        if self.beststeps is None:
            if self.loops:
                print(len(self.loops))
                if self.pos in self.loops:
                    self.loops.discard(self.pos)
            if not self.loops:
                self.searched = True
                grid[self.pos] = 'X'
            return (None,None,self.loops)
        self.beststeps = [self] + self.beststeps
        self.searched = not self.loops
        return (self.bestscore,self.beststeps,self.loops)

class Grid(object):
    def __init__(self,existing=None):
        if existing:
            self.rows = list()
            for r in existing.rows:
                self.rows.append(list(r))
            self.start = existing.start
            self.end = existing.end
            self.width = existing.width
            self.height = existing.height
        else:
            self.rows = list()
            self.start = None
            self.end = None
            self.width = None
            self.height = None

    def __getitem__(self,pos):
        return self.rows[pos.y][pos.x]

    def __setitem__(self,pos,value):
        self.rows[pos.y][pos.x] = value

    def get_reindeer(self,x,y,d):
        if d not in self.rcache[y][x]:
            self.rcache[y][x][d] = Reindeer(Point(x,y),d)
        return self.rcache[y][x][d]

    def load(self,filename):
        with open(filename) as f:
            for line in f:
                line = line.strip()
                self.rows.append(list(line))
        self.width = len(self.rows[0])
        self.height = len(self.rows)
        self.rcache = [[dict() for _ in range(self.width)] for _ in range(self.height)]
        y = 0
        for row in self.rows:
            x = 0
            for cell in row:
                if cell == 'S':
                    self.start = Point(x,y)
                if cell == 'E':
                    self.end = Point(x,y)
                x += 1
            y += 1

    def print(self):
        for row in self.rows:
            print(''.join(row))

    def validate(self,pos):
        return pos.x >= 0 and pos.y >= 0 and pos.x < self.width and pos.y < self.height and self[pos] != '#'

    def write_steps(self,steps):
        for step in steps:
            self.rows[step.pos.y][step.pos.x] = step.direction

    def print_steps(self,steps):
        grid = Grid(self)
        grid.write_steps(steps)
        grid.print()

sys.setrecursionlimit(10000)        

grid = Grid()
grid.load('input')

grid.print()

r = Reindeer(grid.start)

r.flood_search(grid)

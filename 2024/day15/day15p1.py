from collections import namedtuple

Point = namedtuple('Point',['x','y'])

class Robot(object):
    def __init__(self,x,y):
        self.pos = Point(x,y)

    @staticmethod
    def target_pos(curpos,direction):
        if direction == '^':
            return Point(curpos.x,curpos.y-1)
        if direction == 'v':
            return Point(curpos.x,curpos.y+1)
        if direction == '>':
            return Point(curpos.x+1,curpos.y)
        if direction == '<':
            return Point(curpos.x-1,curpos.y)
        raise Exception('Invalid move')
            

    def move(self,grid,move):
        tpos = self.target_pos(self.pos,move)
        t = grid[tpos.y][tpos.x]
        if t == '#':
            return False
        if t == '.':
            grid[self.pos.y][self.pos.x] = '.'
            grid[tpos.y][tpos.x] = '@'
            self.pos = tpos
            return True
        if t == 'O' or ((t == '[' or t == ']') and (move == '<' or move == '>')):
            if self.move_box(grid,move,tpos):
                grid[self.pos.y][self.pos.x] = '.'
                grid[tpos.y][tpos.x] = '@'
                self.pos = tpos
                return True
            else:
                return False
        if move == '^' or move == 'v':
            otherhalf = None
            if t == '[':
                otherhalf = Point(tpos.x+1,tpos.y)
            if t == ']': 
                otherhalf = Point(tpos.x-1,tpos.y)
            if otherhalf:
                if self.move_box(grid,move,tpos,True) and self.move_box(grid,move,otherhalf,True):
                    self.move_box(grid,move,tpos)
                    self.move_box(grid,move,otherhalf)
                    grid[self.pos.y][self.pos.x] = '.'
                    grid[tpos.y][tpos.x] = '@'
                    self.pos = tpos
                    return True
                else:
                    return False
        raise Exception('Invalid cell')

    def move_box(self,grid,move,boxpos,noop=False):
        tpos = self.target_pos(boxpos,move)
        t = grid[tpos.y][tpos.x]
        if t == '#':
            return False
        if t == '.':
            if not noop:
                grid[tpos.y][tpos.x] = grid[boxpos.y][boxpos.x]
                grid[boxpos.y][boxpos.x] = '.'
            return True
        if t == 'O' or ((t == '[' or t == ']') and (move == '<' or move == '>')):
            if self.move_box(grid,move,tpos,noop):
                if not noop:
                    grid[tpos.y][tpos.x] = grid[boxpos.y][boxpos.x]
                    grid[boxpos.y][boxpos.x] = '.'
                return True
            else:
                return False
        if move == '^' or move == 'v':
            otherhalf = None
            if t == '[':
                otherhalf = Point(tpos.x+1,tpos.y)
            if t == ']': 
                otherhalf = Point(tpos.x-1,tpos.y)
            if otherhalf:
                if self.move_box(grid,move,tpos,True) and self.move_box(grid,move,otherhalf,True):
                    if not noop:
                        self.move_box(grid,move,tpos)
                        self.move_box(grid,move,otherhalf)
                        grid[tpos.y][tpos.x] = grid[boxpos.y][boxpos.x]
                        grid[boxpos.y][boxpos.x] = '.'
                    return True
                else:
                    return False

def double_cell(row):
    for cell in row:
        if cell == '#':
            yield '#'
            yield '#'
        if cell == '.':
            yield '.'
            yield '.'
        if cell == 'O':
            yield '['
            yield ']'
        if cell == '@':
            yield '@'
            yield '.'

grid = list()
moves = list()

with open('input') as f:
    for line in f:
        line = line.strip()
        if line == '':
            break
        grid.append(list(double_cell(line)))
    for line in f:
        moves += line.strip()

y = 0
for row in grid:
    print(''.join(row))
    x = 0
    for cell in row:
        if cell == '@':
            robot = Robot(x,y)
        x += 1
    y += 1

print(robot)

print(moves)

for move in moves:
    print('Move',move,robot.move(grid,move))
    s = 0
    y = 0
    for row in grid:
        print(''.join(row))
        x = 0
        for cell in row:
            if cell == 'O' or cell == '[':
                s += y * 100 + x
            x += 1
        y += 1
    print('Score',s)

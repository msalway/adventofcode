import collections
import time

UP = (0,-1,'^')
RIGHT = (1,0,'>')
DOWN = (0,1,'v')
LEFT = (-1,0,'<')

Point = collections.namedtuple('Point',['x','y'])

lines = list()

with open('input') as f:
    for line in f:
        lines.append(list(line.strip()))

def find_start(lines):
    pos = None

    y = 0
    for line in lines:
        x = 0
        for c in line:
            if c == '^':
                pos = Point(x,y)
                break
            x += 1
        if pos:
            break
        y += 1
    return pos

def run_map(lines,pos):
    v = UP

    turns = collections.defaultdict(lambda: collections.defaultdict(list))

    n = 0
    while pos.x > 0 and pos.y > 0:
        np = Point(pos.x+v[0],pos.y+v[1])
        try:
            if lines[np.y][np.x] == '#' or lines[np.y][np.x] == 'O':
                if v in turns[pos.x][pos.y]:
                    return None
                turns[pos.x][pos.y].append(v)
                if v == UP:
                    v = RIGHT
                elif v == RIGHT:
                    v = DOWN
                elif v == DOWN:
                    v = LEFT
                elif v == LEFT:
                    v = UP
            else:
                n += 1
                lines[pos.y][pos.x] = 'X'
                pos = np
                lines[pos.y][pos.x] = v[2]
                if n > 100000:
                    print_map(lines)
                    raise Exception('MAX LOOP')
        except IndexError:
            break
    lines[pos.y][pos.x] = 'X'
    return n

def print_map(lines,count=True):
    for line in lines:
        print(''.join(line))
    if count:
        print(sum([line.count('X') for line in lines]))

def reset_map(lines):
    for line in lines:
        for x in range(0,len(line)):
            if line[x] == 'X' or line[x] == 'O':
                line[x] = '.'

start = find_start(lines)
print(start)

n = run_map(lines,start)

try_pos = [Point(x,y) for x in range(0,len(lines[0])) for y in range(0,len(lines)) if lines[y][x] == 'X']
try_pos.remove(start)
print(try_pos)

lc = 0
for p in try_pos:
    reset_map(lines)

    lines[p[1]][p[0]] = 'O'

    loop = run_map(lines,start) is None

    if loop:
        lc += 1
        print_map(lines,False)
        print()

print(lc)

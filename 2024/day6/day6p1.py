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

pos = None

y = 0
for line in lines:
    print(line)
    x = 0
    for c in line:
        if c == '^':
            pos = Point(x,y)
            break
        x += 1
    if pos:
        break
    y += 1

print(pos)

v = UP

n = 0
while pos.x > 0 and pos.y > 0:
    np = Point(pos.x+v[0],pos.y+v[1])
    try:
        if lines[np.y][np.x] == '#':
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
            if n % 100 == 0:
                for line in lines:
                    print(''.join(line))
                print(n,sum([line.count('X') for line in lines]))
                time.sleep(1)
        print(pos)
    except IndexError:
        break

for line in lines:
    print(''.join(line),)
print(n,sum([line.count('X') for line in lines]))

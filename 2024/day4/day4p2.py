import re

def count_mas(strs):
    return sum(map(lambda s: len(re.findall(r'MAS',s))+len(re.findall(r'SAM',s)),strs))

with open('input') as f:
    lines = list(map(lambda x: x.strip(),f))

xmas = list()
for y in range(1,len(lines)-1):
    for x in range(1,len(lines[0])-1):
        if lines[y][x] == 'A' and (
            (lines[y-1][x-1] == 'M' and lines[y+1][x+1] == 'S')
            or (lines[y-1][x-1] == 'S' and lines[y+1][x+1] == 'M')
            ) and (
            (lines[y+1][x-1] == 'M' and lines[y-1][x+1] == 'S')
            or (lines[y+1][x-1] == 'S' and lines[y-1][x+1] == 'M')
            ):
            xmas.append((x,y))

print(len(xmas))

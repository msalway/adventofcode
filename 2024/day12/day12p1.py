from collections import defaultdict
from itertools import chain,zip_longest

class Plot(object):
    def __init__(self,plant):
        self.plant = plant
        self.region = None

    def __str__(self):
        return self.plant

lines = list()
with open('input') as f:
    for line in f:
        lines.append(list(map(Plot,line.strip())))

for line in lines:
    print(line)

hedges = list()
vedges = list()
regions = defaultdict(list)

pline = [None for _ in range(len(lines[0]))]
y = 0
for line in lines:
    ledge = list()
    p = None
    x = 0
    for c,pl in zip(line,pline):
        ledge.append(p is None or p.plant != c.plant)
        if c.region is None:
            if p and p.plant == c.plant:
                c.region = p.region
            else:
                if pl and pl.plant == c.plant:
                    c.region = pl.region
                else:
                    r = list()
                    regions[c.plant].append(r)
                    c.region = r
            c.region.append((x,y))
        if pl and pl.plant == c.plant and pl.region != c.region:
            pl.region += c.region
            r = c.region
            for x,y in c.region:
                lines[y][x].region = pl.region
            regions[c.plant].remove(r)
        p = c
        x += 1
    ledge.append(True)
    vedges.append(ledge)
    if pline:
        hedges.append([p is None or p.plant != c.plant for c,p in zip(line,pline)])
    pline = line
    y += 1
hedges.append([True for _ in range(len(lines[0]))])

print(hedges)

i = 0
for line in lines:
    print(''.join(map(lambda x: ' -' if x else '  ',hedges[i])))
    print(''.join(filter(lambda x: x is not None,chain.from_iterable(zip_longest(map(lambda x: '|' if x else ' ',vedges[i]),map(str,line))))))
    i += 1
print(' -'*len(lines[0]))

tc = 0
for plant,prs in regions.items():
    i = 1
    for r in prs:
        e = list()
        for x,y in r:
            e.append((hedges[y][x],hedges[y+1][x],vedges[y][x],vedges[y][x+1]))
        p = len(r)
        e = sum(1 for _ in filter(lambda x: x,chain.from_iterable(e)))
        c = p * e
        print(plant+str(i),p,e,c,r)
        tc += c
        i += 1

print(tc)

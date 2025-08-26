import collections

class PageRuleset:
    def __init__(self):
        self.before = list()
        self.after = list()

    def __repr__(self):
        return 'before:'+str(self.before)+',after='+str(self.after)

rules = collections.defaultdict(PageRuleset)
updates = list()

with open('input') as f:
    for line in f:
        line = line.strip()
        if line == '':
            break
        s = line.split('|',1)
        rules[int(s[0])].after.append(int(s[1]))
        rules[int(s[1])].before.append(int(s[0]))
    for line in f:
        line = line.strip()
        updates.append(list(map(int,line.split(','))))

mt = 0
for u in updates:
    l = len(u)
    valid = True
    for i in range(0,l):
        for p in rules[u[i]].before:
            if p in u[i+1:]:
                valid = False
        for p in rules[u[i]].after:
            if p in u[0:i]:
                valid = False
    if not valid:
        ou = list()
        for p in u:
            i = 0
            imin = 0
            imax = len(ou)
            for op in ou:
                if op in rules[p].after:
                    imin = max(imin,i+1)
                if op in rules[p].before:
                    imax = min(imax,i)
                i += 1
            ou.insert(imin,p)
            print(imin,imax)
        mt += ou[int(len(ou)/2)]

print(mt)

import sys

from collections import defaultdict

class IndexEntry(object):
    entries = list()

    def __init__(self):
        self.towels = set()
        self.subindex = dict()
        self.entries.append(self)
        self.rootmerge = False

    def __repr__(self):
        return str(self.towels)+','+str(self.subindex.keys())
    
    def merge(self,other):
        print('MERGE',self,other)
        if self.subindex:
            for t in other.subindex:
                if t in self.subindex:
                    if self.subindex[t] == other.subindex[t]:
                        pass
                    else:
                        new = IndexEntry()
                        new.towels = set(self.subindex[t].towels)
                        new.subindex = dict(self.subindex[t].subindex)
                        new.merge(other.subindex[t])
                        self.subindex[t] = new
                        #print('Skip',t,self.subindex[t],other.subindex[t])
                else:
                    self.subindex[t] = other.subindex[t]
        else:
            self.subindex = other.subindex

with open('example') as f:
    lines = map(str.strip,f)
    towels = next(lines).split(', ')
    next(lines)
    designs = list(lines)

print(towels)
print(designs)

towel_index = dict()

def index_towel(index,towel,remainder=None):
    if remainder is None:
        remainder = towel
    first = remainder[0]
    remainder = remainder[1:]
    if first not in index:
        index[first] = IndexEntry()
    if remainder:
        index_towel(index[first].subindex,towel,remainder)
    else:
        index[first].towels.add(towel)
        
root = IndexEntry()
root.subindex = towel_index

for t in towels:
    index_towel(towel_index,t)

#for l in towel_index.values():
#    l.sort(key=len,reverse=True)

for t in towel_index:
    #twls,idx = towel_index[t]
    print(t,towel_index[t])

def merge_index(idx_a,idx_b):
    for t in idx_a:
        if t in idx_b:
            print('Skip',t,idx_b[t],idx_a[t])
        else:
            idx_b[t] = idx_a[t]

for ie in list(IndexEntry.entries):
    print(ie.towels,ie.subindex.keys())
    if ie.towels:
        ie.merge(root)
        #if ie.subindex:
        #    for t in towel_index:
        #        if t in ie.subindex:
        #            print('Skip',t,ie.subindex[t],towel_index[t])
        #        else:
        #            ie.subindex[t] = towel_index[t]
        #else:
        #    ie.subindex = towel_index
    ie.rootmerge = True

print("\nUnmerged round 1")
for ie in list(filter(lambda x: x.rootmerge == False,IndexEntry.entries)):
    print(ie.towels,ie.subindex.keys())
    if ie.towels:
        ie.merge(root)
    ie.rootmerge = True

print("\nUnmerged round 2")
for ie in list(filter(lambda x: x.rootmerge == False,IndexEntry.entries)):
    print(ie.towels,ie.subindex.keys())
    if ie.towels:
        ie.merge(root)
    ie.rootmerge = True

print("\nUnmerged round 3")
for ie in filter(lambda x: x.rootmerge == False,IndexEntry.entries):
    print(ie.towels,ie.subindex.keys())

print()
for ie in IndexEntry.entries:
    print(ie.towels,ie.subindex.keys())


def merge_root(index):
    for t in index:
        twls = index[t].towels
        idx = index[t].subindex
        if twls:
            if idx:
                for t2 in towel_index:
                    if t2 in idx:
                        idx[t2].towels.extend(towel_index[t2].towels)
                        if idx[t2].subindex:
                            for t3 in towel_index[t2].subindex:
                                assert(t3 not in idx[t2].subindex)
                                idx[t2].subindex[t3] = towel_index[t2].subindex[t3]
                        else:
                            #print('Skip',t2,idx[t2][1],dict(towel_index[t2][1]))
                            idx[t2] = (list(idx[t2].towels),dict(towel_index[t2].subindex))
                    else:
                        idx[t2] = towel_index[t2]
        else:
            merge_root(idx)

#merge_root(towel_index)

for t in towel_index:
    print(t,towel_index[t])

searched = dict()

def find_all_towels(design):
    for t in filter(lambda t: design.startswith(t),towel_index[design[0]]):
        remaining = design[len(t):]
        if remaining:
            first = True
            for f in find_towels(remaining):
                if first:
                    yield t
                yield f
                first = False
        else:
            yield [t]

def find_towels(design):
    for t in filter(lambda t: design.startswith(t),towel_index[design[0]]):
        remaining = design[len(t):]
        if remaining:
            found = cached_find(remaining)
            if found:
                return [t] + found
        else:
            return [t]
    return None

def cached_find(design):
    if design not in searched:
        searched['design'] = find_towels(design)
    return searched['design']

def iterate_design(design):
    idx = towel_index
    for t in design:
        try:
            ie = idx[t]
        except KeyError:
            return False
        idx = ie.subindex
    return True 


c = 0
for design in designs:
    dt = iterate_design(design)
    print(dt,design)
    if dt:
        c+=1

print(c)

idx = towel_index
for c in 'brbbrrugubbbuwbrrwbwwggwrgbgbbbwrbbubbrggruggbgrgubgbbwgbubg':
    print(c,idx[c].towels,idx[c].subindex.keys())
    idx = idx[c].subindex

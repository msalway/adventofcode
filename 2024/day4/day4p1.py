import re

def count_xmas(strs):
    return sum(map(lambda s: len(re.findall(r'XMAS',s))+len(re.findall(r'SAMX',s)),strs))

with open('input') as f:
    lines = list(map(lambda x: x.strip(),f))

columns = [''.join([line[x] for line in lines]) for x in range(0,len(lines[0]))]
diags = [''.join([line[x] for line,x in zip(lines[0:len(lines)-c],range(c,len(lines)))]) for c in range(0,len(lines))] + [''.join([line[x] for line,x in zip(lines[r:],range(0,len(lines)-r))]) for r in range(1,len(lines))] + [''.join([line[x] for line,x in zip(lines[0:c+1],range(c,-1,-1))]) for c in range(0,len(lines))] + [''.join([line[x] for line,x in zip(lines[r:],range(len(lines)-1,r-1,-1))]) for r in range(1,len(lines))]

print('LINES:',count_xmas(lines))
print('COLUMNS:',count_xmas(columns))
print('DIAGS:',count_xmas(diags))

print('TOTAL:',count_xmas(lines)+count_xmas(columns)+count_xmas(diags))


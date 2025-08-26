import re

with open('input') as f:
    s = f.read()

print(sum(map(lambda x: int(x[0])*int(x[1]),re.findall(r'mul\((\d{1,3}),(\d{1,3})\)',s))))

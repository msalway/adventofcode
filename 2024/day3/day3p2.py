import re

with open('input') as f:
    s = f.read()

do = True
t = 0
for inst in re.findall(r'(mul\(\d{1,3},\d{1,3}\)|do\(\)|don\'t\(\))',s):
    if inst == "don't()":
        do = False
    if inst == "do()":
        do = True
    m=re.match(r'mul\((\d{1,3}),(\d{1,3})\)',inst)
    if do and m:
        t += (int(m[1])*int(m[2]))

print(t)

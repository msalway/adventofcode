left = list()
right = list()

with open('input') as f:
    for line in f:
        [a,b] = line.split(' ',1)
        a = int(a)
        b = int(b.strip())
        left.append(a)
        right.append(b)

print(sum(map(lambda x: x*right.count(x),left)))

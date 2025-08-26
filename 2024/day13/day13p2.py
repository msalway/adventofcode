
class Machine(object):
    def __init__(self):
        self.button = dict([('A',None),('B',None)])
        self.prize = None

    def __repr__(self):
        return str(self.button) + ',' + str(self.prize)

machines = list()
with open('input') as f:
    m = Machine()
    for line in f:
        line = line.strip()
        if line:
            label, value = line.split(': ',1)
            if label == 'Prize':
                m.prize = tuple(map(lambda x: int(x.split('=',1)[1])+10000000000000,value.split(', ',1)))
            elif label.startswith('Button '):
                m.button[label[7]] = tuple(map(lambda x: int(x.split('+',1)[1]),value.split(', ',1)))
        else:
            machines.append(m)
            m = Machine()
    machines.append(m)

s = 0
for m in machines:
    a = (m.prize[0] * m.button['B'][1] - m.prize[1] * m.button['B'][0]) / (m.button['A'][0] * m.button['B'][1] - m.button['A'][1] * m.button['B'][0])
    b = (m.prize[1] - a * m.button['A'][1]) / m.button['B'][1]
    if a == int(a) and b == int(b):
        t = 3*int(a) + int(b)
        s += t
    else:
        t = 0
    print(m,a,b,t)

print('SUM:',s)

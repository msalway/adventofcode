def get_state(rep):
    rep = iter(rep)
    x = next(rep)
    state = None
    td = 0
    atd = 0
    for y in rep:
        td += x - y
        atd += abs(x - y)
        if y > x:
            newstate = 'Increasing'
        elif x > y:
            newstate = 'Decreasing'
        else:
            newstate = 'Same'
        if state is None:
            state = newstate
        if state != newstate:
            state = 'Unsafe'
        if abs(x-y) > 3:
            state = 'Unsafe'
        x = y
    if state == 'Same':
        state = 'Unsafe'
    if state != 'Unsafe':
        state = 'Safe'
    return state

def check_report(line):
    rep = list(map(int,line.split()))
    state = get_state(rep)
    if state == 'Safe':
        return state
    for i in range(0,len(rep)):
        nrep = list(rep)
        del nrep[i]
        state = get_state(nrep)
        if state == 'Safe':
            print(len(rep)-len(nrep),line,nrep,state)
            return state
    return state

with open('input') as f:
    x = list(map(check_report,f))
    print(x.count('Safe'),x.count('Unsafe'))

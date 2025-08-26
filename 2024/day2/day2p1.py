def get_state(line):
    rep = map(int,line.split())
    x = next(rep)
    state = None
    for y in rep:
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
    if state != 'Unsafe':
        state = 'Safe'
    return state

with open('input') as f:
    x = list(map(get_state,f))
    print(x.count('Safe'),x.count('Unsafe'))

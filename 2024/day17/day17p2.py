import cProfile
import functools
import inspect
import sys

def literal_op(opcode):
    def decorator(func):
        func.opcode = opcode
        return func
    return decorator

def combo_op(opcode):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self,operand):
            if operand == 4:
                operand = self.A
            elif operand == 5:
                operand = self.B
            elif operand == 6:
                operand = self.C
            elif operand > 6:   
                raise Exception('Invalid operand')
            func(self,operand)
        wrapper.opcode = opcode
        return wrapper
    return decorator

class StateMachine(object):
    def __init__(self):
        self.opmap = dict((x[1].opcode,x[1]) for x in filter(lambda x: inspect.ismethod(x[1]) and hasattr(x[1],'opcode'),inspect.getmembers(self)))
        print(self.opmap)
            
    @combo_op(0)
    def adv(self,operand):
         self.A = self.A >> operand

    @literal_op(1)
    def bxl(self,operand):
        self.B = self.B ^ operand 

    @combo_op(2)
    def bst(self,operand):
        self.B = operand & 7

    @literal_op(3)
    def jnz(self,operand):
        if self.A == 0:
            return
        self.PC = operand
        self.incPC = False

    @literal_op(4)
    def bxc(self,operand):
        self.B = self.B ^ self.C

    @combo_op(5)
    def out(self,operand):
        self.output.append(operand & 7)

    @combo_op(6)
    def bdv(self,operand):
         self.B = self.A >> operand

    @combo_op(7)
    def cdv(self,operand):
         self.C = self.A >> operand

    def load(self,filename):
        self.register = dict()
        with open(filename) as f:
            for line in map(str.strip,f):
                if line == '':
                    continue
                label,value = line.split(': ',1)
                if label.startswith('Register '):
                    setattr(self,label[9],int(value))
                if label.startswith('Program'):
                    self.program = list(map(int,value.split(',')))
                    for i in self.program:
                        assert(i >= 0 and i <= 7)
        self.PCmax = len(self.program)

    def step(self):
        self.incPC = True
        op = self.program[self.PC]
        self.opmap[op](self.program[self.PC+1])
        if self.incPC:
            self.PC += 2
        return op == 5

    def run(self):
        self.output = list()
        self.PC = 0
        while self.PC < self.PCmax:
            if self.step():
                l = 0
                for a,b in zip(self.output,self.program):
                    if a != b:
                        return False,l
                    l += 1
                #print(self.PC,self.A,self.B,self.C,','.join(map(str,self.output)))
        return True,l

    def iterate_a(self):
        i = 0
        best = 0
        while i<1000001:
            self.A = i
            self.B = 0
            self.C = 0
            r,l = self.run()
            if l > best:
                best = l
            if r:
                print('\nSUCCESS',i)
                print(self.output,self.program)
                if len(self.output) == len(self.program):
                    break
            if i % 1000 == 0:
                sys.stdout.write("\r"+str(i)+" ["+str(best)+"]...")
            i += 1
        

sm = StateMachine()

sm.load('input')

print(sm.A,sm.B,sm.C,sm.program)

#sm.iterate_a()
cProfile.run('sm.iterate_a()')

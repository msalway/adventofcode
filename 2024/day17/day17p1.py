import functools
import inspect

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
            #assert(operand != 7)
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
         self.A = self.A // pow(2,operand)

    @literal_op(1)
    def bxl(self,operand):
        self.B = self.B ^ operand 

    @combo_op(2)
    def bst(self,operand):
        self.B = operand % 8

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
        self.output.append(operand % 8)

    @combo_op(6)
    def bdv(self,operand):
         self.B = self.A // pow(2,operand)

    @combo_op(7)
    def cdv(self,operand):
         self.C = self.A // pow(2,operand)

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

    def step(self):
        self.incPC = True
        self.opmap[self.program[self.PC]](self.program[self.PC+1])
        if self.incPC:
            self.PC += 2

    def run(self):
        self.output = list()
        i = 0
        self.PC = 0
        while self.PC < len(self.program):
            self.step()
            #self.incPC = True
            #self.opmap[self.program[self.PC]](self.program[self.PC+1])
            #if self.incPC:
            #    self.PC += 2
            print(self.PC,self.A,self.B,self.C,','.join(map(str,self.output)))
            i += 1


sm = StateMachine()

sm.load('input')

print(sm.A,sm.B,sm.C,sm.program)

sm.run()
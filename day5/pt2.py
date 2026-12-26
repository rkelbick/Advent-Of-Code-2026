from enum import Enum
import sys

# Operations
class Op(Enum):
    APP = 0 # append
    MULT = 1 # multiply
    DIV = 2 # divide
    REP = 3 # replace
    OCT = 4 # to octal
    BKSP = 5 # pop last digit
    NO_OP = 6 # do nothing

# Microwave timer
class Timer:
    def __init__(self, operations: dict[Op, list[int]]):
        self.disp: int = 0
        self.app: list[int] = operations.setdefault(Op.APP, [])
        self.mult: list[int] = operations.setdefault(Op.MULT, [])
        self.div: list[int] = operations.setdefault(Op.DIV, [])
        self.rep: list[tuple[int, int]] = [] # placeholder
        self.oct: bool = len(operations.setdefault(Op.OCT, [])) > 0
        self.bksp: bool = len(operations.setdefault(Op.BKSP, [])) > 0

        # populate rep if has operations
        for i in range(0, len(operations.setdefault(Op.REP, [])), 2):
            self.rep.append( (operations.setdefault(Op.REP, [])[i], operations.setdefault(Op.REP, [])[i+1]) )

        self.num_ops = len(self.app) + len(self.mult) + len(self.div) + len(self.rep) + self.oct + self.bksp
        self.results: set[int] = {self.disp}

    def append(self, index: int):
        old_disp = self.disp
        self.disp *= 10
        self.disp += self.app[index]
        if self.exceeds_limit():
            self.disp = old_disp

    def multiply(self, index: int):
        old_disp = self.disp
        self.disp *= self.mult[index]
        if self.exceeds_limit():
            self.disp = old_disp

    def divide(self, index: int):
        old_disp = self.disp
        self.disp = self.disp//self.div[index]
        if self.exceeds_limit():
            self.disp = old_disp

    def replace(self, index: int):
        old_disp = self.disp
        self.disp= int( str(self.disp).replace(str(self.rep[index][0]), str(self.rep[index][1])) )
        if self.exceeds_limit():
            self.disp = old_disp

    def octal(self):
        old_disp = self.disp
        self.disp = int(oct(self.disp)[2:])
        if self.exceeds_limit():
            self.disp = old_disp

    def delete(self):
        old_disp = self.disp
        self.disp = self.disp//10
        if self.exceeds_limit():
            self.disp = old_disp

    def no_op(self):
        # do nothing
        self.disp = self.disp

    def __str__(self):
        return str(self.disp)

    def get_disp(self) -> int:
        return self.disp

    def clear(self):
        self.disp = 0

    def reset(self, time: int):
        self.disp = time
        if self.exceeds_limit():
            print(f"Time reset to {self.disp}, which exceeds the limit")
            sys.exit(1)

    # true if disp uses more than 4 digits
    def exceeds_limit(self):
        return self.disp > 9999

    # returns a list of tuples with implemented operations and their index. For OCT and BKSP the index is irrelevant
    def get_ops(self) -> list[tuple[Op, int]]:
        ops: list[Op] = [Op.APP, Op.MULT, Op.DIV, Op.REP, Op.OCT, Op.BKSP, Op.NO_OP]
        impl_ops: list[tuple[Op, int]] = [] # implemented ops
        for op in ops:
            impl_ops.extend(op_to_list(self, op))
        return impl_ops

    # does the operation as the selected index
    def do_op(self, op: Op, index: int):
        match op:
            case Op.APP:
                self.append(index)
            case Op.MULT:
                self.multiply(index)
            case Op.DIV:
                self.divide(index)
            case Op.REP:
                self.replace(index)
            case Op.OCT:
                self.octal()
            case Op.BKSP:
                self.delete()
            case Op.NO_OP:
                self.no_op()

    # calculates all possible results from the buttons
    def calc_results(self):
        ops: list[tuple[Op, int]] = self.get_ops()
        test_results: set[int] = set({0})
        new_results: set[int] = set()

        # try each op on the current timer and find new results
        while len(test_results) > 0:
            for test in test_results:
                for i in range(len(ops)):
                    self.reset(test)
                    self.do_op(ops[i][0], ops[i][1])

                    # add result to new_results
                    new_results.add(self.get_disp())

            # find what results were actually new
            test_results = new_results - self.results
            self.results.update(test_results)
            new_results = set()

    def sum_results(self):
        # sum results
        sum = 0
        for result in self.results:
            sum += result
        return sum




 # returns a list of indexes of valid ops for a certain op. for OCT and BKSP the index is irrelevant
def op_to_list(timer: Timer, op: Op) -> list[tuple[Op, int]]:
     ls_property: list = []
     bool_property: bool = False
     match op:
         case Op.APP:
             ls_property = timer.app
         case Op.MULT:
             ls_property = timer.mult
         case Op.DIV:
             ls_property = timer.div
         case Op.REP:
             ls_property = timer.rep
         case Op.OCT:
             bool_property = timer.oct
         case Op.BKSP:
             bool_property = timer.bksp
         case Op.NO_OP:
             bool_property = True

     result: list[tuple[Op, int]] = []
     for i in range(len(ls_property)):
         result.append((op, i))
     if bool_property:
         result.append((op, 1))

     return result


# read buttons from .txt file into list[str]
def read_buttons(file_path: str) -> list[str]:
    file = open(file_path)
    buttons: list[str] = file.read().strip().replace('[', '').replace(']', '').split(' ')
    file.close()
    return buttons

# parse list[str] of buttons into a dist[Op, list[int]]
def parse_buttons(buttons: list[str]) -> dict[Op, list[int]]:
    ops: dict[Op, list[int]] = {} # dict of operations and numbers
    for button in buttons:
        if len(button) == 1:
            ops.setdefault(Op.APP, []).append(int(button))
        elif button[0] == '*':
            ops.setdefault(Op.MULT, []).append(int(button[1]))
        elif button[0] == '/':
            ops.setdefault(Op.DIV, []).append(int(button[1]))
        elif button == "oct":
            ops[Op.OCT] = [1]
        elif button == "bksp":
            ops[Op.BKSP] = [1]
        elif button[1:3] == "->":
            ops.setdefault(Op.REP, []).append(int(button[0]))
            ops.setdefault(Op.REP, []).append(int(button[3]))
        else:
            print("Operation parsed incorrectly")
            sys.exit(1)
    return ops

# executable
timer = Timer(parse_buttons(read_buttons("data/data.txt")))
timer.calc_results()
print(f"Sum = {timer.sum_results()}")

def read_file(path) -> list:
    instructions = []
    with open(path, 'r') as file:
        for line in file.readlines():
            parts = line.strip().split(' ')
            if not 'if' in parts:
                if parts[2] == 'acc':
                    instructions.append((1, int(parts[4])))
                else:
                    instructions.append((2, int(parts[2])))
            else:
                if parts[2] == 'acc':
                    instructions.append((3, parts[7], int(parts[8]), 1, int(parts[4])))
                else:
                    instructions.append((3, parts[7], int(parts[8]), 2, int(parts[2])))
    return instructions

class Accumulator:
    def __init__(self, start):
        self.value = start

    def ins1(self, x):
        self.value += x

    def ins2(self, x):
        self.value = x - self.value

    def cmp(self, cmp_symbol, y, ins, x) -> bool:
        do_ins = False
        if cmp_symbol == '<':
            do_ins = self.value < y
        else:
            do_ins = self.value > y

        if do_ins:
            if ins == 1:
                self.ins1(x)
            else:
                self.ins2(x)

def main():
    acc = Accumulator(2026)
    instructions = read_file('inputs_day11.txt')
    for ins in instructions:
        if ins[0] == 1:
            acc.ins1(ins[1])
        elif ins[0] == 2:
            acc.ins2(ins[1])
        else:
            acc.cmp(*ins[1:])
    print(acc.value)

if __name__ == '__main__':
    main()
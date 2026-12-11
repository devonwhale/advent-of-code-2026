class Instruction:
    def __init__(self, instr):
        split_instr = instr.split()

        self.operation = split_instr[3]
        if self.operation == '+':
            self.other_value = int(split_instr[4])
        else:
            self.other_value = int(split_instr[2])

        if len(split_instr) > 5:
            self.comparison = split_instr[7]
            self.comparison_value = int(split_instr[8])
        else:
            self.comparison = None
            self.comparison_value = None

    def has_condition(self):
        return not self.comparison == None

import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

instructions = []
for line in input:
    instruction = Instruction(line)
    instructions.append(instruction)

accumulator = 2026

for instruction in instructions:
    if instruction.has_condition():
        if instruction.comparison == '>':
            if accumulator <= instruction.comparison_value:
                continue
        if instruction.comparison == '<':
            if accumulator >= instruction.comparison_value:
                continue
    if instruction.operation == '+':
        accumulator = accumulator + instruction.other_value
    else:
        accumulator = instruction.other_value - accumulator

print(accumulator)
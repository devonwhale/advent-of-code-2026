def append_value(current_value, new_value):
    if current_value == 0:
        return int(new_value)
    if int(str(current_value) + str(new_value)) >= 10000:
        return current_value
    return int(str(current_value) + str(new_value))

def multiply_value(current_value, multiplication_value):
    if(current_value * multiplication_value >= 10000):
        return current_value
    return current_value * multiplication_value

def divide_value(current_value, division_value):
    return int(current_value / division_value)

def replace_value(current_value, value_to_replace, new_value):
    characters = list(str(current_value))
    for idx, char in enumerate(characters):
        if char == str(value_to_replace):
            characters[idx] = str(new_value)
    return int(''.join(characters))

def oct_value(current_value):
    if int(oct(current_value)[2:]) >= 10000:
        return current_value
    return int(oct(current_value)[2:])

def backspace_value(current_value):
    if len(str(current_value)) == 1:
        return 0
    return int(str(current_value)[:1])

def find_values(starting_value, instructions, final_values):
    for instruction in instructions:
        final_value = starting_value
        if instruction == '[bksp]':
            final_value = backspace_value(final_value)
        elif instruction == '[oct]':
            final_value = oct_value(final_value)
        elif '->' in instruction:
            value_to_replace = instruction.split('->')[0][1:]
            new_value = instruction.split('->')[1][:1]
            final_value = replace_value(final_value, value_to_replace, new_value)
        elif '/' in instruction:
            final_value = divide_value(final_value, int(instruction[2]))
        elif '*' in instruction:
            final_value = multiply_value(final_value, int(instruction[2]))
        else:
            final_value = append_value(final_value, instruction[1])
        
        if final_value not in final_values:
            if starting_value == final_value:
                final_values.append(final_value)
            else:
                final_values.append(final_value)
                final_values = find_values(final_value, instructions, final_values)

    return final_values

import os, sys
sys.setrecursionlimit(10000)
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().split()

final_values = find_values(0, input, [])

print(sum(final_values))

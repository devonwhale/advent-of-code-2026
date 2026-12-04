def corrupted_value_starts_with(solution, target):
    if len(solution) == 0:
        return False
    solution_idx = 0
    for i in range(0, len(target)):
        if solution_idx == len(solution):
            solution_idx = 0
        if target[i] == '?':
            solution_idx += 1
            continue
        if solution[solution_idx] != target[i]:
            return False
        solution_idx += 1
    return True

def simulate_replacement_character(solution, target, indecies):
    if len(indecies) == 0:
        return corrupted_value_starts_with(solution, target)
    for idx in indecies:
        for char in ['r', 'o', 'y', 'g', 'b', 'v']:
            updated_solution = solution[:idx] + char + solution[idx+1:]
            if simulate_replacement_character(updated_solution, target, indecies[1:]):
                return True

import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

output = 0

for line in input:
    chars = list(line)
    solution = ''
    for i in range(1, len(chars) + 1):
        solution = line[:i]
        values_to_replace = [idx for idx, value in enumerate(solution) if value == '?']
        if simulate_replacement_character(solution, line, values_to_replace):
            output += len(solution)
            break

print(output)
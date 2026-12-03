def tree_to_tuple(tree):
    return (tree['x'], tree['y'])

def squared_distance_between(tree1, tree2):
    return (tree2['x'] - tree1['x'])**2 + (tree2['y'] - tree1['y'])**2

import os, itertools, math
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

grid = []
for line in input:
    grid.append(list(line))

trees = []

for y, row in enumerate(grid):
    for x, char in enumerate(row):
        if char == '#':
            trees.append({'x': x, 'y': y})


valid_squares = []
possible_lengths = []
for potential_side in itertools.combinations(trees, 2):
    possible_lengths.append((tree_to_tuple(potential_side[0]), tree_to_tuple(potential_side[1]), squared_distance_between(potential_side[0], potential_side[1])))

sorted_sides = sorted(possible_lengths, key=lambda l : l[2])
side_lengths = set([s[2] for s in sorted_sides if s[2] != 0])

for length in side_lengths:
    for potential_match in itertools.combinations([s for s in sorted_sides if s[2] == length], 2):
        lengths = []
        corners = sorted([potential_match[0][0], potential_match[0][1], potential_match[1][0], potential_match[1][1]])

        for pair in itertools.combinations(corners, 2):
            lengths.append((pair[1][0] - pair[0][0])**2 + (pair[1][1] - pair[0][1])**2)

        if (0 not in lengths and len(set(lengths)) == 2):
            valid_squares.append((corners[0], corners[1], corners[2], corners[3]))

print(len(set(valid_squares)))

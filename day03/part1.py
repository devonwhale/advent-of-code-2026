def tree_to_tuple(tree):
    return (tree['x'], tree['y'])

import os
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

for tree in trees:
    valid_x_matches = [t for t in trees if t['x'] == tree['x'] and t != tree]
    valid_y_matches = [t for t in trees if t['y'] == tree['y'] and t != tree]
    for x_match in valid_x_matches:
        for y_match in valid_y_matches:
            if abs(tree['y'] - x_match['y']) == abs(tree['x'] - y_match['x']) and {'x': y_match['x'], 'y': x_match['y']} in trees:
                trees_in_square = sorted([tree_to_tuple(tree), tree_to_tuple(x_match), tree_to_tuple(y_match), tree_to_tuple({'x': y_match['x'], 'y': x_match['y']})], key=lambda tree: tree)
                valid_squares.append((trees_in_square[0], trees_in_square[1], trees_in_square[2], trees_in_square[3]))

print(len(set(valid_squares)))
def locate_robots(region):
    robots = []
    for y, row in enumerate(region):
        for x, location in enumerate(row):
            if location == '@':
                robots.append((x, y))
    return robots

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from.keys():
        current = came_from[current]
        path.insert(0, current)
    return path

def find_path(region, start_point):
    open_set = [start_point]

    came_from = {}
    g_score = {}
    g_score[start_point] = 0

    for current in open_set:
        if region[current[1]][current[0]] == 'S':
            return reconstruct_path(came_from, current)

        for neighbour in valid_next_location(region, current):
            tentative_g_score = g_score[current] + 1
            current_g_score = 1_000_000_000
            if neighbour in g_score:
                current_g_score = g_score[neighbour]
            if tentative_g_score < current_g_score:
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g_score
                if neighbour not in open_set:
                    open_set.append(neighbour)

def valid_next_location(region, current_location):
    valid_locations = []
    for potential_location in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        potential_x = potential_location[0] + current_location[0]
        potential_y = potential_location[1] + current_location[1]
        if region[potential_y][potential_x] in ['.', 'S', '@']:
            valid_locations.append((potential_x, potential_y))
    return valid_locations

import os, copy
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

maps = []
region = []
for row in input:
    if row == '':
        maps.append(copy.deepcopy(region))
        region = []
    else:
        region.append(list(row))
maps.append(copy.deepcopy(region))

output = 1

for region in maps:
    robot_start_locations = locate_robots(region)
    required_instruction_length = 0
    for robot in robot_start_locations:
        path = find_path(region, robot)
        required_instruction_length += len(path) - 1
    output *= required_instruction_length

print(output)
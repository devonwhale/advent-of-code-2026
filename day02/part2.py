def distance(pos_a, pos_b):
    if pos_a == pos_b:
        return 6
    elif pos_a < pos_b:
        return pos_b - pos_a
    else:
        return 6 + (pos_b - pos_a)

import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

initial_waypoints = list(input[0])

# Always start at r
initial_waypoints.insert(0, 'r')

waypoints = []
for i in range(0, initial_waypoints.count('r')):
    waypoints.append('r')
for i in range(0, initial_waypoints.count('v')):
    waypoints.append('v')
for i in range(0, initial_waypoints.count('b')):
    waypoints.append('b')
for i in range(0, initial_waypoints.count('g')):
    waypoints.append('g')
for i in range(0, initial_waypoints.count('y')):
    waypoints.append('y')
for i in range(0, initial_waypoints.count('o')):
    waypoints.append('o')

waypoint_order = ['r', 'o', 'y', 'g', 'b', 'v']

output = 0

for idx, waypoint in enumerate(waypoints):
    if idx + 1 == len(waypoints):
        break

    next_waypoint = waypoints[idx + 1]
    waypoint_pos = waypoint_order.index(waypoint)

    next_waypoint_pos = waypoint_order.index(next_waypoint)
    output += distance(waypoint_pos, next_waypoint_pos)

print(output)

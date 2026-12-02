import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

waypoints = list(input[0])

# Always start at r
waypoints.insert(0, 'r')

waypoint_order = ['r', 'o', 'y', 'g', 'b', 'v']

output = 0

for idx, waypoint in enumerate(waypoints):
    if idx + 1 == len(waypoints):
        break

    next_waypoint = waypoints[idx + 1]
    waypoint_pos = waypoint_order.index(waypoint)

    next_waypoint_pos = waypoint_order.index(next_waypoint)
    if waypoint_pos == next_waypoint_pos:
        output += 6
    elif waypoint_pos < next_waypoint_pos:
        output += next_waypoint_pos - waypoint_pos
    else:
        output += 6 + (next_waypoint_pos - waypoint_pos)

print(output)

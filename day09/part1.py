import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

mainboard = []

for line in input:
    mainboard.append(list(line))

changed = True

valid_connections_to_the_right = ['-', 'J', '7', '.']
valid_connections_below = ['|', 'L', 'J', '.']
valid_connections_to_the_left = ['-', 'F', 'L', '.']
valid_connections_above = ['|', '7', 'F', '.']

invalid_connections_to_the_right = ['|', 'L', 'F', '#', '.']
invalid_connections_below = ['-', 'F', '7', '#', '.']
invalid_connections_to_the_left = ['|', '7', 'J', '#', '.']
invalid_connections_above = ['-', 'L', 'J', '#', '.']

while changed:
    changed = False
    for y, row in enumerate(mainboard):
        for x, tile in enumerate(row):
            if tile != '.':
                continue

            tile_above = '?'
            if y != 0:
                tile_above = mainboard[y - 1][x]
            else:
                tile_above = '#'

            tile_below = '?'
            if y != len(mainboard) - 1:
                tile_below = mainboard[y + 1][x]
            else:
                tile_below = '#'

            tile_left = '?'
            if x != 0:
                tile_left = mainboard[y][x - 1]
            else:
                tile_left = '#'

            tile_right = '?'
            if x != len(row) - 1:
                tile_right = mainboard[y][x + 1]
            else:
                tile_right = '#'

            # Corners
            potential_tiles = []
            if tile_left in invalid_connections_to_the_left and tile_above in invalid_connections_above and tile_right in valid_connections_to_the_right and tile_below in valid_connections_below:
                potential_tiles.append('F')
            if tile_left in valid_connections_to_the_left and tile_above in valid_connections_above and tile_right in invalid_connections_to_the_right and tile_below in invalid_connections_below:
                potential_tiles.append('J')
            if tile_left in valid_connections_to_the_left and tile_above in invalid_connections_above and tile_right in invalid_connections_to_the_right and tile_below in valid_connections_below:
                potential_tiles.append('7')
            if tile_left in invalid_connections_to_the_left and tile_above in valid_connections_above and tile_right in valid_connections_to_the_right and tile_below in invalid_connections_below:
                potential_tiles.append('L')
            if tile_left in valid_connections_to_the_left and tile_above in invalid_connections_above and tile_right in valid_connections_to_the_right and tile_below in invalid_connections_below:
                potential_tiles.append('-')
            if tile_left in invalid_connections_to_the_left and tile_above in valid_connections_above and tile_right in invalid_connections_to_the_right and tile_below in valid_connections_below:
                potential_tiles.append('|')

            if len(potential_tiles) == 1:
                mainboard[y][x] = potential_tiles[0] 
                changed = True

tile_print_times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

time = 0

for y, row in enumerate(mainboard):
    for x, tile in enumerate(row):
        if tile in ['#', '.']:
            continue
        position_factor = 1 + (1000 * x) + y
        time += tile_print_times[tile] * position_factor

print(time)

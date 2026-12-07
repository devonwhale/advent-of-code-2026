class Location:
    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y

    def __repr__(self):
        return f"{self.id}: {self.x},{self.y}"

import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

location_instructions = []  # (id, x, y)
offset_instructions = []    # (target, x offset, y offset, source)
between_instructions = []   # (target, source 1, source 2)

for instruction in input:
    if 'is at' in instruction:
        location_id = instruction.split()[0]
        x_coord = int(instruction.split()[-1].split(',')[0])
        y_coord = int(instruction.split()[-1].split(',')[1])
        location_instructions.append((location_id, x_coord, y_coord))
    elif 'is' in instruction and 'from' in instruction:
        split_instruction = instruction.split()
        target_location = split_instruction[0]
        source_location = split_instruction[-1]
        split_offset = split_instruction[2].split(',')
        x_offset = split_offset[0]
        y_offset = split_offset[1]
        offset_instructions.append((target_location, x_offset, y_offset, source_location))
    else:
        split_instruction = instruction.split()
        target_location = split_instruction[0]
        source_location_a = split_instruction[3]
        source_location_b = split_instruction[5]
        between_instructions.append((target_location, source_location_a, source_location_b))

locations = {}

for instruction in location_instructions:
    location = Location(instruction[0], instruction[1], instruction[2])
    locations[location.id]= location

while len(offset_instructions) != 0 and len(between_instructions) != 0:
    parsed_offset_instructions = []
    for instruction in offset_instructions:
        if instruction[3] not in locations: 
            continue
        
        source_location = locations[instruction[3]]
        x_offset = int(instruction[1][1:])
        x_offset_direction = instruction[1][:1]
        y_offset = int(instruction[2][1:])
        y_offset_direction = instruction[2][:1]

        target_x, target_y = 0, 0
        if x_offset_direction == '+':
            target_x = source_location.x + x_offset
        else:
            target_x = source_location.x - x_offset
        if y_offset_direction == '+':
            target_y = source_location.y + y_offset
        else:
            target_y = source_location.y - y_offset

        location = Location(instruction[0], target_x, target_y)
        locations[location.id] = location
        parsed_offset_instructions.append(instruction)

    for parsed_instruction in parsed_offset_instructions:
        offset_instructions.remove(parsed_instruction)

    parsed_between_instructions = []
    for instruction in between_instructions:
        if instruction[1] not in locations or instruction[2] not in locations:
            continue

        source_location_a = locations[instruction[1]]
        source_location_b = locations[instruction[2]]

        target_x = int((source_location_a.x + source_location_b.x)/2)
        target_y = int((source_location_a.y + source_location_b.y)/2)

        location = Location(instruction[0], target_x, target_y)
        locations[location.id] = location
        parsed_between_instructions.append(instruction)

    for parsed_instruction in parsed_between_instructions:
        between_instructions.remove(parsed_instruction)

    if len(parsed_offset_instructions) == 0 and len(parsed_between_instructions) == 0:
        break

print(f'{locations['SHOVEL'].x},{locations['SHOVEL'].y}')
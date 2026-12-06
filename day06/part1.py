class Light:
    def __init__(self, id):
        self.id = id
        self.connections = []

    def add_connection(self, target_id):
        self.connections.append(target_id)

    def is_connected_to(self, target_id):
        return target_id in self.connections

    def __repr__(self):
        return f"{self.id}: {self.connections}"

def search_for_centre(values_to_search, searched_values):
    if len(values_to_search) == 1:
        return values_to_search

    for new_value in lights[values_to_search[0]].connections:
        if new_value not in searched_values:
            values_to_search.append(new_value)
            searched_values.append(new_value)

    del values_to_search[0]

    return search_for_centre(values_to_search, searched_values)

import os, sys
sys.setrecursionlimit(10000)
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().split()

lights = {}

for connection in input:
    source_light_id = connection.split('-')[0]
    if source_light_id not in lights:
        lights[source_light_id] = Light(source_light_id)
    source_light = lights[source_light_id]

    for target_light_id in connection.split('-')[1].split(','):
        if target_light_id not in lights:
            lights[target_light_id] = Light(target_light_id)
        target_light = lights[target_light_id]

        source_light.add_connection(target_light_id)
        target_light.add_connection(source_light_id)

corners = [l.id for l in lights.values() if len(l.connections) == 2]
print(corners)
print(search_for_centre(corners, corners.copy()))
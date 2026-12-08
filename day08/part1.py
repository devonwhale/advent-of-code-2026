import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

seed = input[0].split()[-1]
password_start = int(input[1].split()[-1])
password_length = int(input[2].split()[-1])

min_target_length = password_start + password_length

length_to_copy = 1
idx = 0

while len(seed) < min_target_length:
    characters_to_copy = seed[idx:idx+length_to_copy]
    seed = seed + characters_to_copy[::-1]
    idx += 1
    length_to_copy += 1

print(seed[password_start-1:password_start+password_length-1])


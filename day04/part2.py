import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

barcode = ''.join(input)

found_match = False
attempt = ''

for l in range(1, len(barcode)):
    if found_match:
        break
    attempt = barcode[:l]
    for idx, char in enumerate(list(attempt)):
        position = idx
        failed = False
        while position < len(barcode):
            if char == '?' and barcode[position] != '?':
                char = barcode[position]
            elif char != '?' and barcode[position] != '?' and char != barcode[position]:
                failed = True
                break
            position += len(attempt)
        if failed:
            break
    else:
        found_match = True
        break

print(len(attempt))
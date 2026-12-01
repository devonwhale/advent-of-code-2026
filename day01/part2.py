import os
input = open(os.path.join(os.path.dirname(__file__), "input.txt"), 'r').read().splitlines()

ids = [int(line) for line in input]

count = {}

for id in ids:
    if id not in count:
        count[id] = 0
    count[id] += 1

sorted_count = list(dict(sorted(count.items(), key=lambda item: item[1], reverse=True)).keys())
answer = sorted_count[-1] * sorted_count[-2] * sorted_count[-3]
print(answer)

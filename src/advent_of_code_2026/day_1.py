import pathlib
from collections import Counter
from math import prod

raw_ids = pathlib.Path("data/day-1.txt").read_text().splitlines()
# Simple way
print("Simple method with Counter")
print(prod([int(t[0]) for t in Counter(raw_ids).most_common(n=3)]))
print(prod([int(t[0]) for t in Counter(raw_ids).most_common()[-3:]]))

counts = {}
for i in raw_ids:
    i = int(i)
    if i not in counts:
        counts[i] = 0
    counts[i] += 1

### PART 1
print("By hand with builtins")
sortable_by_values = [(k, v) for k, v in counts.items()]
top_three_most_common = sorted(sortable_by_values, key=lambda t: t[1], reverse=True)[:3]
out = 1
for t in top_three_most_common:
    out *= t[0]
print(out)

### PART 2
top_three_most_common = sorted(sortable_by_values, key=lambda t: t[1])[:3]
out = 1
for t in top_three_most_common:
    out *= t[0]
print(out)

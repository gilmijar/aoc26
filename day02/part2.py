from collections import Counter
from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
reps = count()

seed = 'roygbv'
points = Counter(contents + 'r')
print(points)
L = len(seed)
dseed = seed * 2
dist = {}
for l in seed:
    pos = seed.index(l)
    dist[l] = Counter(
        {l2: (dseed.index(l2, pos) - pos) for l2 in seed if l != l2 and l2 in points}
        )
pp(dist)

total = 0
# given the latter I'm at, pick the one I am farthest from
# add the distance to total and multiply L by number of occurrences of that new letter
the_one = 'r'

while points:
    total += L * (points[the_one] - 1)
    target, distance = dist[the_one].most_common(1)[0]
    total += distance
    print(the_one, target, distance, points[the_one], points[the_one]*L-L, total)
    del points[the_one]
    the_one = target
total -= distance
print(total)
from collections import defaultdict
from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
rep = count()
lines = sorted(contents.splitlines())


connections = defaultdict(set)

for line in lines:
    n, _, rest = line.partition('-')
    node = int(n)
    links = [int(x) for x in rest.split(',')]
    for link in links:
        connections[node].add(link)
        connections[link].add(node)

# pp(connections)

fixed = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

for start in set(connections.keys()) - set(fixed.keys()):
    dist = {a: None for a in fixed}
    d = 0
    visited = set()
    active = {start}
    while not all(dist.values()):
        d += 1
        active = set.union(*[connections[n] for n in active])-visited
        for x, v in dist.items():
            if x in active and not v:
                dist[x] = d
        visited = set(active)
    # print("distances:", dist)

    diamonds = []
    for i, pos in fixed.items():
        x, y = pos
        d = dist[i]
        walls = (
            [(x - d + n, y - n) for n in range(d)] +
            [(x + n, y - d + n) for n in range(d)] +
            [(x + d - n, y + n) for n in range(d)] +
            [(x - n, y + d - n) for n in range(d)]
        )
        diamonds.append(set(walls))
    X = set.intersection(*diamonds)
    if len(X) == 1:
        print(start, X)
        fixed[start] = X.pop()
        break
for start in set(connections.keys()) - set(fixed.keys()):
    dist = {a: None for a in fixed}
    d = 0
    visited = set()
    active = {start}
    while not all(dist.values()):
        d += 1
        active = set.union(*[connections[n] for n in active])-visited
        for x, v in dist.items():
            if x in active and not v:
                dist[x] = d
        visited = set(active)
    # print("distances:", dist)

    diamonds = []
    for i, pos in fixed.items():
        x, y = pos
        d = dist[i]
        walls = (
            [(x - d + n, y - n) for n in range(d)] +
            [(x + n, y - d + n) for n in range(d)] +
            [(x + d - n, y + n) for n in range(d)] +
            [(x - n, y + d - n) for n in range(d)]
        )
        diamonds.append(set(walls))
    X = set.intersection(*diamonds)
    if len(X) == 1:
        print(start, X)
        break


start = 2026
dist = {a: None for a in fixed}
d = 0
visited = set()
active = {start}
while not all(dist.values()):
    d += 1
    active = set.union(*[connections[n] for n in active])-visited
    for x, v in dist.items():
        if x in active and not v:
            dist[x] = d
    visited = set(active)
# print("distances:", dist)

diamonds = []
for i, pos in fixed.items():
    x, y = pos
    d = dist[i]
    walls = (
        [(x - d + n, y - n) for n in range(d)] +
        [(x + n, y - d + n) for n in range(d)] +
        [(x + d - n, y + n) for n in range(d)] +
        [(x - n, y + d - n) for n in range(d)]
    )
    diamonds.append(set(walls))
X = set.intersection(*diamonds)
print(start, X)

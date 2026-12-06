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

# step1 find a corner
for node, links in connections.items():
    if len(links) == 2:
        corner = node
        break
# step2 follow the diagonal to the other
diagonal = [corner]
near_diagonal = set()
for _ in range(100000):
    prev = diagonal[-1]
    near_diagonal = connections[prev] - near_diagonal
    if not near_diagonal: break
    common_links = set.intersection(*[connections[x] for x in near_diagonal])
    nxt = common_links - {prev}
    diagonal.append(nxt.pop())
    next(rep)
print('reps:', next(rep))
pp(diagonal)
print(diagonal[len(diagonal)//2])
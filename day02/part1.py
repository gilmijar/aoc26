from pathlib import Path

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()

from itertools import count, cycle

c = count()

seed = 'oygbvr'
tape = cycle(seed)

distance = 0
for target in contents:
    while next(tape) != target:
        distance += 1
    distance += 1
    # print('->', next(c))
    
print(distance)
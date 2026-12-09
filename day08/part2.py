from collections import defaultdict
from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
# name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
lines = [l.partition(':')[2].strip() for l in contents.splitlines()]

seed = lines[0]
start = int(lines[1])
size = int(lines[2])

i = 0
while len(seed) < start*10+size:
    seed = seed + seed[i:2*i+1][::-1]
    print(seed)
    i+=1


for letter in set(seed):
    print(letter, end=' ')
    m=0
    for i, l in enumerate(seed):
        if l == letter:
            print(f'({i-m}) {i}', end=' ')
            m = i
    print('\n===================')
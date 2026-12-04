from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
reps = count()
lines = contents.splitlines()

W = H = len(lines)

trees = []
for row, line in enumerate(lines):
    for col, sym in enumerate(line):
        if sym == '#':
            trees.append((row, col))

squares = 0
for i, tree in enumerate(trees):
    for side in range(1, H-max(tree)+1):
        if (
            (tree[0], tree[1]+side) in trees and
            (tree[0]+side, tree[1]) in trees and
            (tree[0]+side, tree[1]+side) in trees
        ):
            print('y', tree, side)
            squares += 1
print(squares)
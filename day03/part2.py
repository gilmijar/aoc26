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
            trees.append(row + col * 1j)  
            # this trick stores row number in real part of the complex number,
            # and column number in imaginary part. 
            # This makes coordinate arithmetic shorter and sometimes easier
squares = 0
for i, top_left in enumerate(trees):
    for top_right in trees[i:]:
        side = top_right - top_left
        if side.imag < 1: continue
        if (top_left + side * -1j) in trees and (top_right + side * -1j) in trees:
            # to rotate a complex nuber 90 deg clockwise you multiply by -i (-1j in python terms)
            squares += 1
print('=' * 20)
print(squares)

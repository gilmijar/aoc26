from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
reps = count()

total = 0

code = contents.replace('\n', '').strip('?')
_max = len(code)
bag = {*code} - {'?'}
_min = len(bag)
firsts = [(code.index(b), b) for b in bag]
for jump in range(_min, _max):
    # now let's try to prove 
    # that this repetition period is NOT valid
    for i, bar in firsts:
        if bar == '?': continue
        if  not all(
            code[land] in (bar, '?') for land in range(i+jump, _max, jump)
            ): break # any discrepancy invalidates
    else:
        # if we didn't break - it means all colors match for this jump length
        total = jump
        break
else:
    total = _max

print(total)

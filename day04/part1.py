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

codes = [l.strip('?') for l in lines]
print_sizes = []
for code in codes:
    _max = len(code)
    if _max <= 1:
        print_sizes.append((code, 1))
        continue
    _min = len({*code} - {'?'})
    if _min == _max:
        print_sizes.append((code, _max))
        continue
    for jump in range(_min, _max):
        # now let's try to prove 
        # that this repetition period is NOT valid
        for i, bar in enumerate(code):
            if bar == '?': continue
            if  not all(
                code[land] in (bar, '?') for land in range(i+jump, _max, jump)
                ): break # any discrepancy invalidates
        else:
            # if we didn't break - it means all colors match for this jump length
            print_sizes.append((code, jump))
            break
    else:
        print_sizes.append((code, _max))
print(sum(x[1] for x in print_sizes))

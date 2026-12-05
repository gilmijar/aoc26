from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
# name = 'input' # sample.txt / input / input.txt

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
    for jump in range(_min, _max):
        # now let's try to prove 
        # that this repetition period is NOT valid
        for i, bar in enumerate(code):
            if bar == '?': continue
            if  not all(
                code[land] in (bar, '?') for land in range(i+jump, _max, jump)
                ): break # any discrepancy invalidates
        else:
            # if we didn;t break - it means all colors match for this jump length
            print_sizes.append((code, jump))
            break
    else:
        raise Exception('We should not have reached here')  # noqa: TRY002
    print(print_sizes[-1])

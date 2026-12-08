from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
rep = count()
lines = contents.splitlines()
seed = lines[0].partition(':')[2].strip()
start = int(lines[1].partition(':')[2].strip())
size = int(lines[2].partition(':')[2].strip())

bag = [*seed]
i = 0
while len(bag)  < (start + size):
    chunk = bag[i : 2*i+1]
    bag += chunk[::-1]
    i+=1
    if i%100==0:
        print(f"{i=}, {len(chunk)=}, {len(bag)=}")

print(''.join(bag[start-1:start+size-1]))
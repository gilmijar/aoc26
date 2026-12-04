from pathlib import Path

name = 'sample.txt'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read()
lines = contents.splitlines()
as_nums = [int(l) for l in lines]
counts = {}
for n in as_nums:
    counts[n] = counts.get(n, 0) + 1

result = 1
for _ in range(3):
    leader = max(counts.items(), key=lambda x: x[1],)
    print(leader)
    result *= leader[0]
    del counts[leader[0]]
print(result)

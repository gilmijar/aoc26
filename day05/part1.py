from functools import partial as pt
from itertools import count
from pathlib import Path
from pprint import pp

name = 'sample'
name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
reps = count()

commands = contents.split()

def dig(x, num):
    return num * 10 + x

def mult(x, num):
    return num * x

def div(x, num):
    return num // x

def _oct(num):
    return int(oct(num)[2:])

def subs(a, b, num):
    return int(str(num).replace(str(a), str(b)))

fmap = {
    '[9]':pt(dig, 9),
    '[5]':pt(dig, 5),
    '[6]':pt(dig, 6),
    '[7]':pt(dig, 7),
    '[*9]':pt(mult, 9),
    '[*6]':pt(mult, 6),
    '[0->9]':pt(subs, 0, 9),
    '[1->9]':pt(subs, 1, 9),
    '[oct]':_oct,
    '[bksp]':pt(div, 10),
    '[/2]': pt(div, 2)
}

numbers = {0}
for n in range(3):
    numbers = {fmap[x](y) for x in commands for y in numbers}

pp(sum(numbers))
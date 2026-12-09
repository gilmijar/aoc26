from itertools import count
from pathlib import Path
from pprint import pp
from typing import Any

name = 'sample'
# name = 'input' # sample.txt / input / input.txt

inputs = Path(__file__).parent / name
with open(inputs, 'r') as f:
    contents = f.read().strip()
rep = count()
lines = contents.splitlines()
jump = {
    'up':-1+0j,
    'down': 1+0j,
    'left': 0-1j,
    'right': 0+1j
}

cmap = {
    '-':'─',
    '.':'•',
    '#':'▓',
    '|':'│',
    'F':'┌',
    '7':'┐',
    'L':'└',
    'J':'┘'
}


def flatten_board(b:dict)->str:
    ll = len(b)//len(lines)
    ordered = sorted(b.items(), key=lambda x: (x[0].real, x[0].imag))
    with_breaks = [x[1]['piece'] + '\n' * 0**((i+1) % ll) for i, x in enumerate(ordered)]
    flat_board = ''.join(with_breaks)
    for k, v in cmap.items():
        flat_board = flat_board.replace(k, v)
    return flat_board

conns = {
    'up': '|LJ',
    'down': '|F7',
    'left': '-LF',
    'right': '-7J'
}

blocks = {
    'up': '#-LJ',
    'down': '#-F7',
    'left': '#|7J',
    'right': '#|FL'
}

board:dict[complex, dict[str, str | set[str]]] = {
    l+1j*c: {'piece':p, 'ports':{'up', 'down', 'left', 'right'} if p=='.' else set()}
    for l, line in enumerate(lines) for c, p in enumerate(line)
}

changes = -1
while changes:
    changes = 0
    for pos, location in board.items():
        for dir in ('up', 'down', 'left', 'right'):
            neigh = board.get(pos + jump[dir], {'piece': '#'})
            if neigh['piece'] in blocks[dir]: # type: ignore
                location['ports'].discard(dir) # type: ignore
                if len(location['ports']) == 2:
                    x = location['ports']
                    if x == {'up', 'down'}:
                        location['piece'] = '|'
                    elif x == {'left', 'right'}:
                        location['piece'] = '-'
                    elif x == {'up', 'left'}:
                        location['piece'] = 'J'
                    elif x == {'down', 'left'}:
                        location['piece'] = '7'
                    elif x == {'up', 'right'}:
                        location['piece'] = 'L'
                    elif x == {'down', 'right'}:
                        location['piece'] = 'F'
                    else:
                        raise ValueError('We require more port combinations!')
                    location['ports'] = set()
                    changes +=1
                    print(int(pos.real), int(pos.imag), location['piece'])
    print('rep', next(rep), 'changes', changes)    
print(flatten_board(board))
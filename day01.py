from collections import Counter
from math import prod
from pathlib import Path

def process(input: str, top: bool, how_many=3) -> int:
    p = Path(input)
    ids = []
    with p.open() as f:
        while s := f.readline():
            ids.append(int(s))
    c = Counter()
    for id in ids:
        c[id] += 1
    if top:
        targets = c.most_common(how_many)
    else:
        targets = c.most_common()[:-how_many-1:-1]
    result = prod(id for id, _freq in targets)
    return result

print(process('day01_testinput.txt', True)) # should be 186276
print(process('day01_input.txt', True))
print(process('day01_testinput.txt', False)) # should be 193050
print(process('day01_input.txt', False))
from collections import Counter
from pathlib import Path

SEQUENCE = 'roygbv'
TEST_INPUT = ['obbvb', 'roygbv', 'vbgyor', 'vvvvvv']
TEST_INPUT_2 = ['rybryb', 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']

def process(input: str) -> int:
    pos = 0
    dist = 0
    length = len(SEQUENCE)
    for instruction in input:
        new_pos = SEQUENCE.index(instruction)
        if new_pos == pos:
            dist += length
        elif new_pos < pos:
            dist = dist + length - (pos - new_pos)
        else:
            dist += (new_pos - pos)
        pos = new_pos
    return dist

def rearrange(input: str) -> str:
    counts = Counter({'r': 0, 'v': 0, 'b': 0, 'g': 0, 'y': 0, 'o': 0})
    for instruction in input:
        counts[instruction] += 1
    new_str = ''
    for inst in counts.elements():
        new_str += inst
    return new_str

for input in TEST_INPUT:
    print(process(input)) # should be 16, 11, 30, 35

p = Path('day02_input.txt')
with p.open() as f:
    day2_input = f.readline().strip()
    print(process(day2_input))

for input in TEST_INPUT_2:
    print(process(rearrange(input))) # should be 32, 33, 55, 103

print(process(rearrange(day2_input)))
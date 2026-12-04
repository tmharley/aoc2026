from pathlib import Path

COLORS = 'roygbv'

TEST_INPUT = [
    'rgbrgbrgbr',
    '?rv',
    'o??v???y',
    '??bg?v??',
    '??b?????',
    '???'
]

def upper_bound(barcode: str) -> int:
    return max(len(barcode.rstrip('?')), 1)

def lower_bound(barcode: str) -> int:
    return max(len(set(barcode) - set('?')), 1)

def process(barcode: str) -> int:
    upper = upper_bound(barcode)
    lower = lower_bound(barcode)
    for length in range(lower, upper + 1):
        subs = []
        for pos in range(0, len(barcode), length):
            subs.append(barcode[pos:pos+length])
        valid = True
        for pos in range(length):
            try:
                s = set(sub[pos] for sub in subs) - set('?')
            except IndexError:
                s = set(sub[pos] for sub in subs[:-1]) - set('?')
            if len(s) > 1:
                valid = False
                break
        if valid:
            return length
    raise RuntimeError(f'Failed to process {barcode}!')

def part_one(inputs: list) -> int:
    return sum(process(barcode) for barcode in inputs)

def part_two(input: str) -> int:
    barcode = input.replace('\n', '')
    return process(barcode)

print(part_one(TEST_INPUT)) # should be 16

p = Path('day04_input.txt')
day4_input = p.read_text()
print(part_one(day4_input.splitlines()))

pt = Path('day04_testinput.txt')
day4_testinput = pt.read_text()
print(part_two(day4_testinput)) # should be 16
print(part_two(day4_input))
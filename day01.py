from pathlib import Path

def process(input, top):
    p = Path(input)
    ids = []
    with p.open() as f:
        while s := f.readline():
            ids.append(int(s))
    dict = {}
    for id in ids:
        if id in dict:
            dict[id] = dict[id] + 1
        else:
            dict[id] = 1
    vk = zip(dict.values(), dict.keys())
    result = 1
    for i in sorted(vk, reverse=top)[0:3]:
        result *= i[1]
    print(result)

process('day01_testinput.txt', True) # should be 186276
process('day01_input.txt', True)
process('day01_testinput.txt', False) # should be 193050
process('day01_input.txt', False)
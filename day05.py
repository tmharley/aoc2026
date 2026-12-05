from pathlib import Path

TEST_INPUT = '[9] [*9] [/2] [1->9] [oct] [bksp]'

def press_button(button: str, input: int) -> int:
    if button == 'bksp':
        return input // 10
    elif button == 'oct':
        return int(oct(input)[2:])
    elif button.startswith('/'):
        return input // int(button[1:])
    elif button.startswith('*'):
        return input * int(button[1:])
    elif len(button) == 1: # it's a digit
        return input * 10 + int(button)
    else: # digit transform button
        return int(str(input).replace(button[0], button[-1]))

def build_buttons(input: str) -> list:
    result = []
    btns = input.split(' ')
    for btn in btns:
        result.append(btn[1:-1])
    return result

def part_one(input: str) -> int:
    buttons = build_buttons(input)
    can_reach = [set([0])]
    for i in range(3):
        can_reach.append(set())
        for num in can_reach[i]:
            for button in buttons:
                new_num = press_button(button, num)
                can_reach[i+1].add(new_num)
    return sum(can_reach[-1])

def part_two(input: str) -> int:
    buttons = build_buttons(input)
    can_reach = set([0])
    eval_set = set([0])
    while len(eval_set) > 0:
        new_eval_set = set()
        for num in eval_set:
            for button in buttons:
                new_num = press_button(button, num)
                if new_num < 10000 and new_num not in can_reach:
                    new_eval_set.add(new_num)
        can_reach = can_reach.union(new_eval_set)
        eval_set = new_eval_set
    return sum(can_reach)

p = Path('day05_input.txt')
with p.open() as f:
    REAL_INPUT = f.readline().strip()

print(part_one(TEST_INPUT)) # should be 4268
print(part_one(REAL_INPUT))

print(part_two(TEST_INPUT)) # should be 35332647
print(part_two(REAL_INPUT))
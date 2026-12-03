from pathlib import Path
from day03_testinput import TEST_INPUT, TEST_INPUT_2

def build_grid(input: str) -> list[list[bool]]:
    input_rows = input.splitlines()
    grid = []
    for ir in input_rows:
        row = []
        for char in ir.strip():
            row.append(char == '#')
        grid.append(row)
    return grid

def count_squares(grid: list, square_size: int, rotate=False) -> int:
    total = 0
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            possible_squares = build_squares(y, x, square_size, rotate)
            for ps in possible_squares:                
                try:
                    if grid[ps[0][0]][ps[0][1]] and grid[ps[1][0]][ps[1][1]] and grid[ps[2][0]][ps[2][1]] and grid[ps[3][0]][ps[3][1]]:
                        total += 1
                except IndexError:
                    pass # square goes beyond the grid, ignore it
    return total

def build_squares(y0: int, x0: int, square_size: int, rotate=False) -> list[list[tuple]]:
    squares = []
    # unrotated square:
    squares.append([(y0, x0), (y0 + square_size, x0), (y0, x0 + square_size), (y0 + square_size, x0 + square_size)])
    if not rotate:
        return squares
    for i in range(1, square_size):
        square = [
            (y0, x0),
            (y0 + i, x0 + square_size - i),
            (y0 + square_size, x0 + square_size - i*2),
            (y0 + square_size - i, x0 - i),
        ]
        valid = True
        for corner in square:
            if corner[0] < 0 or corner[1] < 0:
                valid = False
        if valid:
            squares.append(square)
    return squares

def process(input: str, allow_rotate=False) -> int:
    grid = build_grid(input)
    total = 0
    for i in range(1, len(grid)):
        total += count_squares(grid, i, allow_rotate)
    return total

for grid in TEST_INPUT:
    print(process(grid)) # should be 2, 1, 5, 30

p = Path('day03_input.txt')
day3_input = p.read_text()
print(process(day3_input))

for grid in TEST_INPUT_2:
    print(process(grid, True)) # should be 1, 6, 5, 196

print(process(day3_input, True))
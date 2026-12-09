TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        return [list(line.strip()) for line in file.readlines() if line.strip()]

def create_grid(grid):
    height = len(grid)
    changes = True
    while changes:
        changes = False
        for y, row in enumerate(grid):
            width = len(row)
            for x, char in enumerate(row):
                if char != '.':
                    continue

                forced = {'left': False, 'top': False, 'right': False, 'bottom': False} # forced connections eg if 7 is right right would be true
                possible = {'left': False, 'top': False, 'right': False, 'bottom': False} # same as forced but . also makes the dir true

                if x > 0:
                    if row[x - 1] in ['-', 'L', 'F']:
                        possible['left'] = True
                        forced['left'] = True
                    elif row[x - 1] == '.':
                        possible['left'] = True

                if x < width - 1:
                    if row[x + 1] in ['-', 'J', '7']:
                        possible['right'] = True
                        forced['right'] = True
                    elif row[x + 1] == '.':
                        possible['right'] = True

                if y > 0:
                    if grid[y - 1][x] in ['|', '7', 'F']:
                        possible['top'] = True
                        forced['top'] = True
                    elif grid[y - 1][x] == '.':
                        possible['top'] = True

                if y < height - 1:
                    if grid[y + 1][x] in ['|', 'L', 'J']:
                        possible['bottom'] = True
                        forced['bottom'] = True
                    elif grid[y + 1][x] == '.':
                        possible['bottom'] = True

                if sum(forced.values()) == 2:
                    dirs = forced # forced gets priorety
                elif sum(possible.values()) == 2:
                    dirs = possible
                else:
                    continue # without at least 2 wires coming in no connection possible

                changes = True
                if dirs['top'] and dirs['left']:
                    grid[y][x] = 'J'
                elif dirs['top'] and dirs['right']:
                    grid[y][x] = 'L'
                elif dirs['bottom'] and dirs['left']:
                    grid[y][x] = '7'
                elif dirs['bottom'] and dirs['right']:
                    grid[y][x] = 'F'
                elif dirs['left'] and dirs['right']:
                    grid[y][x] = '-'
                elif dirs['top'] and dirs['bottom']:
                    grid[y][x] = '|'
    return grid

def calc_time(grid):
    total = 0
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char in TIMES:
                factor = 1 + y + 1000 * x
                total += TIMES[char] * factor
    return total

def main():
    grid = read_file('inputs_day09.txt')
    grid = create_grid(grid)
    print(calc_time(grid))

if __name__ == '__main__':
    main()
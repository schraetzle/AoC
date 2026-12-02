PATTERN = 'roygbv'

def read_file(path):
    with open(path, 'r') as file:
        instructions = [char for char in file.readline()]
        return instructions

def get_next_idx(cur_idx, char):
    # returns the absolut idx for the next char in the repeting pattern
    for i in range(cur_idx + 1, cur_idx + len(PATTERN) + 1):
        if PATTERN[i % len(PATTERN)] == char:
            return i
    return # ERROR invalid char

def sort_instructions(instructions):
    ordered_pattern = ''
    next_idx = 0
    for char in PATTERN:
        ordered_pattern += PATTERN[next_idx]
        next_idx += 5
        next_idx = next_idx % len(PATTERN)
    return sorted(instructions, key=lambda x: ordered_pattern.index(x))

def main(path):
    instructions = read_file(path)
    sorted_instructions = sort_instructions(instructions)
    cur_idx = 0

    for instruction in sorted_instructions:
        cur_idx = get_next_idx(cur_idx, instruction)
    print(cur_idx)

if __name__ == '__main__':
    main('inputs_day02.txt')
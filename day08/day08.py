def read_file(path):
    with open(path, 'r') as file:
        line_parts = [part.strip() for line in file.readlines() for part in line.strip().split(':')]
        return line_parts[1], int(line_parts[3]), int(line_parts[5])

def do_step(n, cur_str):
    char_str = cur_str[n:2*n+1]
    rev_chars = char_str[::-1]
    return cur_str + rev_chars

def main(path):
    seed, start, length = read_file(path)
    start_idx = start - 1
    cur_str = seed
    n = 0
    while len(cur_str) < start_idx + length:
        cur_str = do_step(n, cur_str)
        n += 1
    print(cur_str[start_idx:start_idx + length])

if __name__ == '__main__':
    main('inputs_day08.txt')
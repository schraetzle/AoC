ALL_COLORS = 'roygbv'

def read_file(path, part):
    with open(path, 'r') as file:
        if part == 1:
            barcodes = [line.strip() for line in file.readlines()]
            return barcodes
        else:
            barcode = ''
            for line in file.readlines():
                barcode += line.strip()
            return barcode

def is_char_working(char, start_idx, step, barcode):
    idx = start_idx
    while idx < len(barcode):
        if not (barcode[idx] == char or barcode[idx] == '?'):
            return False
        idx += step
    return True

def search_pattern(barcode, target_lenght, remaining, pattern):
    if remaining == 0:
        return pattern

    pattern_idx = target_lenght - remaining
    for char in ALL_COLORS:
        if is_char_working(char, pattern_idx, target_lenght, barcode):
            pattern += char
            solution = search_pattern(barcode, target_lenght, remaining-1, pattern)
            if solution:
                return solution
            pattern = pattern[:-1]
    return None

def main(path, part):
    if part == 1:
        barcodes = read_file(path, part=1)
        len_instructions = 0
        for code in barcodes:
            lenght = 1
            solution = False
            while not solution:
                solution = search_pattern(code, lenght, lenght, '')
                if solution:
                    len_instructions += len(solution)
                    print(f'Die Lösung von {code} ist: {solution}')
                lenght += 1
        print(len_instructions)
    else:
        barcode = read_file(path, part=2)
        length = 0
        solved = False
        while not solved:
            length += 1
            working = True

            for pattern_idx in range(length):
                expected_char = None
                barcode_idx = pattern_idx

                while barcode_idx < len(barcode):
                    char = barcode[barcode_idx]
                    if char != '?':
                        if expected_char is None:
                            expected_char = char
                        elif char != expected_char:
                            working = False
                            break
                    barcode_idx += length
                if not working:
                    break
            if working:
                solved = True

        print(length)

if __name__ == '__main__':
    main('inputs_day04.txt', part=2)
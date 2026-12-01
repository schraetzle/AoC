def read_file(path):
    with open(path, mode='r') as file:
        lines = [int(line.strip()) for line in file.readlines()]
        return lines

def main(path):
    lines = read_file(path)

    id_amounts = {}
    for line in lines:
        if line in id_amounts.keys():
            id_amounts[line] += 1
        else:
            id_amounts[line] = 1

    id_amounts = dict(sorted(id_amounts.items(), key=lambda x: x[1], reverse=True))
    print(id_amounts)
    print()
    sorted_ids = list(id_amounts.keys())
    solution = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
    print(f'Die drei Häufigsten IDs sind {sorted_ids[0:3]}. Das Produkt aus diesen ist: {solution}.')

if __name__ == '__main__':
    main('inputs_day01.txt')
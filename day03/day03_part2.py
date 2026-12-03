def read_file(path):
    with open(path, 'r') as file:
        lines = file.readlines()

        points = []
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                if char != '#':
                    continue
                points.append((x, y))
        return points

def main(path):
    points = read_file(path)
    squares = set() # to avoid doubles

    for x1, y1 in points:
        for x2, y2 in points:
            dist_x = x2 - x1
            dist_y = y2 - y1
            if dist_x == 0 and dist_y == 0:
                continue

            p3 = (x2 - dist_y, y2 + dist_x)
            p4 = (x1 - dist_y, y1 + dist_x)

            if p3 in points and p4 in points:
                squares.add(tuple(sorted(((x1, y1), (x2, y2), p3, p4)))) # also to avoid doubles else the same square but with the points in a diffrent order would count as two.

    print(f'Es gibt insgesammt {len(squares)} Quadrate.')

if __name__ == '__main__':
    main('inputs_day03.txt')

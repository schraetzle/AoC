def read_file(path):
    with open(path, 'r') as file:
        lines = file.readlines()

        points = []
        for y, line in enumerate(lines):
            points_in_line = []
            for x, char in enumerate(line):
                if char != '#':
                    continue
                points_in_line.append(x)
            points.append(points_in_line)
        return points

def main(path):
    points = read_file(path)
    squares = []

    for i, row in enumerate(points):
        for x1 in row:
            for x2 in row:
                dist = x2 - x1
                if dist <= 0:
                    continue
                if i + dist >= len(points):
                    continue
                if x1 in points[i + dist] and x2 in points[i + dist]:
                    squares.append(((x1, i), (x2, i), (x1, i + dist), (x2, i + dist)))
                    
    print(f'Es gibt insgesammt {len(squares)} Quadrate.')

if __name__ == '__main__':
    main('inputs_day03.txt')

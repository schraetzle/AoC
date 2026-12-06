import sys, math

sys.setrecursionlimit(20_000)

def read_file(path):
    with open(path, 'r') as file:
        connections = {}
        amount_connections = {}
        for line in file.readlines():
            line = line.strip()
            split_line = line.split('-')
            key = int(split_line[0])
            values = [int(v) for v in split_line[1].split(',')]
            if key in connections.keys():
                for value in values:
                    if value not in connections[key]:
                        connections[key].append(value)
            else:
                connections[key] = values
            for value in values:
                if value in connections.keys():
                    if key not in connections[value]:
                        connections[value].append(key)
                else:
                    connections[value] = [key]

            if key in amount_connections.keys():
                amount_connections[key] += len(values)
            else:
                amount_connections[key] = len(values)
            for value in values:
                if value in amount_connections.keys():
                    amount_connections[value] += 1
                else:
                    amount_connections[value] = 1
    return connections, dict(sorted(amount_connections.items(), key=lambda x: x[1]))

def calc_dist_to_edge(start_light, connections, amount_connections, dist, already_seen):
    if dist > 21:
        return 30
    
    if amount_connections[start_light] < 4:
        return dist

    print(dist)

    best_dist = float('-inf')
    already_seen.add(start_light)
    for light in connections[start_light]:
        if not light in already_seen:
            cur_dist = calc_dist_to_edge(light, connections, amount_connections, dist+1, already_seen)
            if cur_dist > best_dist:
                best_dist = cur_dist
    already_seen.remove(start_light)
    return best_dist

def part_one(connections, amount_connections):
    scores = {k: 0 for k, v in dict(sorted(amount_connections.items(), key=lambda x: x[1])).items()}
    corners = list(scores.keys())[:4]
    for corner in corners:
        cur_numbers = {corner}
        already_seen = {corner}
        for _ in range(int(math.sqrt(len(connections.keys())))):
            new_numbers = set()
            for num in cur_numbers:
                scores[num] += len(cur_numbers)
                for neighbor in connections[num]:
                    if not neighbor in already_seen:
                        already_seen.add(num)
                        new_numbers.add(neighbor)
            cur_numbers = new_numbers
    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))

def update_scores(connections, start, scores, lenght, idx):
    cur_numbers = {start}
    already_seen = {start}
    for i in range(lenght * 2):
        new_numbers = set()
        for num in cur_numbers:
            scores[num][idx] += i
            for neighbor in connections[num]:
                if not neighbor in already_seen:
                    already_seen.add(neighbor)
                    new_numbers.add(neighbor)
        cur_numbers = new_numbers
    return scores

def create_grid(connections, amount_connections):
    scores = {k: [0, 0] for k, v in dict(sorted(amount_connections.items(), key=lambda x: x[1])).items()}
    corners = list(scores.keys())[:4]
    lenght = int(math.sqrt(len(connections.keys())))
    cur_corner = corners[0]

    # claculate dist to first corner
    scores = update_scores(connections, cur_corner, scores, lenght, idx=0)

    # find second corner
    for num, score in scores.items():
        if score[0] != lenght - 1:
            continue
        if amount_connections[num] > 2:
            continue
        cur_corner = num
        break

    # calculate dist to second corner
    scores = update_scores(connections, cur_corner, scores, lenght, idx=1)

    scores = dict(sorted(scores.items(), key=lambda x: sum(x[1])))
    rows = {row: [] for row in range(lenght)}
    for num, score in scores.items():
        row_idx = sum(score) // 2 - 1
        if 0 <= row_idx < lenght:
            rows[row_idx].append(num)
    for row in rows.keys():
        rows[row] = sorted(rows[row], key=lambda x: scores[x][0])
    return rows
    
def main(path):
    connections, amount_connections = read_file(path)
    grid = create_grid(connections, amount_connections)
    for row in grid.values():
        print(row)

if __name__ == '__main__':
    main('inputs_day06.txt')

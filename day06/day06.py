import sys, math

sys.setrecursionlimit(20_000)

def read_file(path):
    with open(path, 'r') as file:
        connections = {}
        amount_connections = {}
        for line in file.readlines():
            line = line.strip()
            if not line:
                continue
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
                        already_seen.add(neighbor)
                        new_numbers.add(neighbor)
            cur_numbers = new_numbers
    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))

def update_scores(connections, start, scores, lenght, idx):
    cur_numbers = {start}
    already_seen = {start}
    for i in range(lenght * 2):
        if not cur_numbers:
            break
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

    # calculate dist to first corner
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
    sorted_nums = [num for num, _ in sorted(scores.items(), key=lambda item: (sum(item[1]), item[1][0]))] # fist sorting rows: sum(item[1]) then row idx: item[1][0]
    rows = {}
    for row_idx in range(lenght):
        start = row_idx * lenght
        end = start + lenght
        rows[row_idx] = sorted_nums[start:end]
    return rows

def get_positions(rows):
    positions = {}
    for r_idx, row in rows.items():
        for c_idx, id in enumerate(row):
            positions[id] = (c_idx, r_idx)
    return positions

def flip_vertical(rows):
    ordered = [rows[r] for r in sorted(rows.keys(), reverse=True)]
    return {idx: row for idx, row in enumerate(ordered)}

def flip_horizontal(rows):
    return {r: list(reversed(rows[r])) for r in sorted(rows.keys())}

def rotate_cc(rows):
    lenght = len(rows.keys())
    rotated = {}
    for new_row_idx, col in enumerate(range(lenght - 1, -1, -1)):
        rotated[new_row_idx] = [rows[r][col] for r in rows.keys() if col < lenght]
    return rotated

def orient_and_find(rows, targets, target_id):
    possible_rows_oriantaions = []
    for do_flip in (False, True):
        if do_flip:
            new_rows = flip_vertical(rows)
        else:
            new_rows = {r: list(row) for r, row in rows.items()}
        for i in range(4):
            possible_rows_oriantaions.append(new_rows)
            new_rows = rotate_cc(new_rows)

    for grid in possible_rows_oriantaions:
        positions = get_positions(grid)

        cur_target_x, cur_target_y = positions[1]
        target_x, target_y = targets[1]
        offset_x, offset_y = target_x - cur_target_x, target_y - cur_target_y

        all_targets_matching = True
        for light_id, (expected_x, expected_y) in targets.items():
            cur_x, cur_y = positions[light_id]
            if (cur_x + offset_x, cur_y + offset_y) != (expected_x, expected_y):
                all_targets_matching = False
                break

        if all_targets_matching and target_id in positions:
            final_x, final_y = positions[target_id]
            return (final_x + offset_x, final_y + offset_y)

    return None

def main(path):
    connections, amount_connections = read_file(path)
    rows = create_grid(connections, amount_connections)

    targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    coords_2026 = orient_and_find(rows, targets, 2026)
    print("Koordinaten von 2026:", coords_2026)

if __name__ == '__main__':
    main('inputs_day06.txt')
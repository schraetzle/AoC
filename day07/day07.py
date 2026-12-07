def read_file(path):
    with open(path, 'r') as file:
        lines = file.readlines()
        locations = {}
        for line in lines:
            parts = [part.strip() for part in line.split(' ')]
            name = parts[0]
            if 'between' in parts:
                locations[name] = ('b', parts[3], parts[5])
            elif 'from' in parts:
                locations[name] = ('f', *[int(part) for part in parts[2].split(',')], parts[4])
            elif 'at' in parts:
                locations[name] = ('a', *[int(part) for part in parts[3].split(',')])
    return locations

def get_needed_points(locations, name):
    if locations[name][0] == 'b':
        return (locations.get(name)[1], locations.get(name)[2])
    elif locations.get(name)[0] == 'f':
        return (locations.get(name)[3],) # one element tuple so extend work
    else:
        return ()

def discard_unimportant_points(locations, start='SHOVEL'):
    needed = set()
    queue = [start]

    while queue:
        cur_point = queue.pop()
        if cur_point in needed:
            continue
        needed.add(cur_point)
        queue.extend(get_needed_points(locations, cur_point))

    needed_locations = {}
    for loc, dependency in locations.items():
        if loc in needed:
            needed_locations[loc] = dependency
    return needed_locations

def score_dependency(loc):
    # to order them
    if loc[0] == 'a':
        return 0
    if loc[0] == 'f':
        return 1
    if loc[0] == 'b':
        return 2

def generate_cords(locs_a, locs_f, locs_b):
    cords = {} # k: char, v: (x, y)
    for name, loc in locs_a.items():
        cords[name] = (loc[1], loc[2])

    missing_locs_f = locs_f.copy()
    missing_locs_b =locs_b.copy()
    while len(missing_locs_f) > 0 or len(missing_locs_b) > 0:
        for name, loc in list(missing_locs_f.items()): # create an copy so no RuntimeError accures
            if loc[3] in cords:
                cords[name] = (cords[loc[3]][0] + loc[1], cords[loc[3]][1] + loc[2])
                del missing_locs_f[name]

        missing_locs_b = locs_b.copy()
        for name, loc in list(missing_locs_b.items()):
            if loc[1] in cords and loc[2] in cords:
                cords[name] = ((cords[loc[1]][0] + cords[loc[2]][0]) // 2, (cords[loc[1]][1] + cords[loc[2]][1]) // 2)
                del missing_locs_b[name]
    return cords

def main(path):
    locs = read_file(path)
    locs = discard_unimportant_points(locs)

    locs_a = {k: v for k, v in locs.items() if score_dependency(v) == 0}
    locs_f = {k: v for k, v in locs.items() if score_dependency(v) == 1}
    locs_b = {k: v for k, v in locs.items() if score_dependency(v) == 2}

    cords = generate_cords(locs_a, locs_f, locs_b)
    print(cords['SHOVEL'])

if __name__ == '__name__':
    main('inputs_day07.txt')
def read_file(path):
    with open(path, 'r') as file:
        lines = file.readlines()
        regions = []
        regions_idx = 0
        for line in lines:
            if line == '\n':
                regions_idx += 1
                continue
            if regions_idx == len(regions):
                regions.append([line.strip()])
            else:
                regions[regions_idx].append(line.strip())
    return regions

def bfs_maze(maze):
    rows, cols = len(maze), len(maze[0])
    start = ()
    goal = ()
    for y in range(rows):
        for x in range(cols):
            if maze[y][x] == '@':
                start = (x, y)
            elif maze[y][x] == 'S':
                goal = (x, y)
    
    parent = {start: None}
    queue = [start]
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        x, y = queue.pop(0)
        if (x, y) == goal:
            path = []
            cur = goal
            while not cur is None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]

        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and maze[ny][nx] != '#' and not (nx, ny) in parent.keys():
                parent[(nx, ny)] = (x, y)
                queue.append((nx, ny))
    return None

def cut_maze(full_maze):
    width = len(full_maze[0])
    num_mazes = 0
    for row in full_maze:
        for char in row:
            if char == '@':
                num_mazes += 1

    parts = []
    part_width = (width - 1) // num_mazes + 1
    for maze_idx in range(num_mazes):
        start = maze_idx * (part_width - 1)
        stop = start + part_width
        sub_maze = []
        for row in full_maze:
            sub_maze.append(row[start:stop])
        parts.append(sub_maze)
    return parts

def main():
    regions = read_file('inputs_day10.txt')
    all_paths = []
    for region in regions:
        region_paths = []
        mazes = cut_maze(region)
        for maze in mazes:
            path = bfs_maze(maze)
            if path is not None:
                region_paths.append(path)
        all_paths.append(region_paths)

    total = 1
    for region_paths in all_paths:
        total *= sum(len(region_path) - 1 for region_path in region_paths) # start square doesn't count
    print(total)

if __name__ == '__main__':
    main()
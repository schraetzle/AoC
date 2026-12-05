import sys

sys.setrecursionlimit(20_000) # not verry proud

def read_file(path):
    with open(path, 'r') as file:
        buttons = [button[1:-1] for button in file.read().split(' ')]
        return buttons

def handle_button(time, button):
    time_str = str(time)
    if button.isdigit():
        time *= 10
        time += int(button)
    elif button[0] == '*':
        time *= int(button[1])
    elif button[0] == '/':
        time //= int(button[1])
    elif button == 'oct':
        time = int(format(time, 'o'))
    elif button == 'bksp':
        time //= 10
    else:
        time = int(time_str.replace(button[0], button[3]))
    return time

def search(time, buttons, all_times, depth):
    if depth == 0:
        return set()

    new_times = set()
    for button in buttons:
        new_time = handle_button(time, button)

        new_times.add(new_time)
        all_times.add(new_time)

        for item in search(new_time, buttons, all_times, depth-1):
            new_times.add(item)
    return new_times

def search_infinit(time, buttons, all_times):
    if time in all_times: # if you already have a time in all_times it makes no sense to search further
        return all_times

    all_times.add(time)

    for button in buttons:
        new_time = handle_button(time, button)
        if len(str(new_time)) > 4:
            continue
        search_infinit(new_time, buttons, all_times)

    return all_times

def main(path, part):
    buttons = read_file(path)
    time = 0
    if part == 1:
        all_times = search(time, buttons, part, set(), 3)
        print(all_times)
        print(sum(all_times))
    else:
        all_times = search_infinit(0, buttons, set())
        print(all_times)
        print(sum(all_times))

if __name__ == '__main__':
    main('inputs_day05.txt', part=2)
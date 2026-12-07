from pathlib import Path
from math import ceil
from collections import deque


def find_shortest_path(graph, start, end):
    dist = {start: [start]}
    q = deque([start])
    while len(q):
        at = q.popleft()
        for next in graph[at]:
            if next not in dist:
                dist[next] = [dist[at], next]
                q.append(next)
    
    remainder = dist.get(end)  # still in weird form

    # convert to flat list
    path = []
    while len(remainder) > 1:
        remainder, last = remainder[0], remainder[1]
        path.append(last)
    path.append(remainder[0])

    return list(reversed(path))


def solve_part1(input_filename):

    connections = {}
    with open(Path(__file__).parent / input_filename) as f:
        for line in f.readlines():
            start_id, connected_with = line.strip().split('-')
            start_id = int(start_id)
            connected = [int(c) for c in connected_with.split(',')]

            if start_id not in connections:
                connections[start_id] = set()

            for connection in connected:
                if connection not in connections:
                    connections[connection] = set()

                connections[start_id].add(connection)
                connections[connection].add(start_id)

    # print(connections)

    corners = set()
    sides = set()
    for id, cs in connections.items():
        if len(cs) == 2:
            corners.add(id)
        elif len(cs) == 3:
            sides.add(id)

    print('corners', corners)
    print(len(sides))


    bottom_left_corner = corners.pop()  # random assigned, can all be turned
    print('blc', bottom_left_corner)
    print('corners', corners)

    left_side = [bottom_left_corner]
    bottom_side = [bottom_left_corner]

    previous = bottom_left_corner
    next_up, next_right = connections[bottom_left_corner]  #random assigned
    left_side.append(next_up)
    bottom_side.append(next_right)

    while True:
        connected_side = (connections[next_up] & sides) - {previous}
        connected_corner = (connections[next_up] & corners) - {previous}
        if len(connected_side) == 1:
            previous = next_up
            next_up, = connected_side
            left_side.append(next_up)
        elif len(connected_corner) == 1:
            previous = next_up
            next_up, = connected_corner
            left_side.append(next_up)
            break

    while True:
        connected_side = (connections[next_right] & sides) - {previous}
        connected_corner = (connections[next_right] & corners) - {previous}
        if len(connected_side) == 1:
            previous = next_right
            next_right, = connected_side
            bottom_side.append(next_right)
        elif len(connected_corner) == 1:
            previous = next_right
            next_right, = connected_corner
            bottom_side.append(next_right)
            break

    bottom_right_corner = bottom_side[-1]

    right_side = [bottom_right_corner]

    previous = bottom_right_corner
    next_up, = connections[bottom_right_corner] - {bottom_side[-2]}  #random assigned
    right_side.append(next_up)

    while True:
        connected_side = (connections[next_up] & sides) - {previous}
        connected_corner = (connections[next_up] & corners) - {previous}
        if len(connected_side) == 1:
            previous = next_up
            next_up, = connected_side
            right_side.append(next_up)
        elif len(connected_corner) == 1:
            previous = next_up
            next_up, = connected_corner
            right_side.append(next_up)
            break

    middle_index = ceil(len(right_side) / 2) - 1
    start = left_side[middle_index]
    end = right_side[middle_index]
    path = find_shortest_path(connections, start, end)
    middle_index = ceil(len(path) / 2) - 1
    middle_id = path[middle_index]

    print("Answer:", middle_id)

def solve_part2(input_filename):

    # 4--9--2
    # |  |  |
    # 1--6--5
    # |  |  |
    # 3--8--7

    # 1 at 11,20
    # 2 at 10,22
    # 3 at 12,20

    print("Answer:")
    


# solve_part1('example.txt')
# solve_part1('input.txt')

# solve_part2('example.txt')
# solve_part2('input.txt')

from pathlib import Path


def solve_part1(input_filename):

    colors = ['r', 'o', 'y', 'g', 'b', 'v']

    distances = {}
    for i, color in enumerate(colors):
        distances[color] = {}
        for j, c in enumerate(colors):
            dist = (j-i) % 6
            if dist == 0:
                dist = 6
            distances[color][c] = dist    

    with open(Path(__file__).parent / input_filename) as f:
        text = f.read().strip()

    waypoint  = 'r'
    total_distance = 0
    for next_waypoint in text:
        dist = distances[waypoint][next_waypoint]
        total_distance += dist
        waypoint = next_waypoint

    print('Answer:', total_distance)



def solve_part2(input_filename):

    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    
    distances = {}
    for i, color in enumerate(colors):
        distances[color] = {}
        for j, c in enumerate(colors):
            dist = (j-i) % 6
            if dist == 0:
                dist = 6
            distances[color][c] = dist  

    with open(Path(__file__).parent / input_filename) as f:
        text = f.read().strip()

    waypoint_types = set(text)
    
    total_dist = 0
    waypoint  = 'r'

    while len(waypoint_types) > 0:
        
        if waypoint in waypoint_types:
            waypoint_types.remove(waypoint)

        # total distance for this specific color
        cnt = text.count(waypoint)
        if waypoint == 'r':  # starting condition
            total_dist += (cnt * 6)
        else:
            # subtract waypoint already traveled to and accounted for
            total_dist += ((cnt-1)*6)

        max_dist = 0
        next_waypoint = None
        for next_waypoint_candidate in  waypoint_types:
            if distances[waypoint][next_waypoint_candidate] > max_dist:
                max_dist = distances[waypoint][next_waypoint_candidate]
                next_waypoint = next_waypoint_candidate

        total_dist += max_dist

        waypoint = next_waypoint


    print('Answer:', total_dist)


# solve_part1('example.txt')
# solve_part1('input.txt')

# solve_part2('example.txt')
solve_part2('input.txt')

from pathlib import Path
import re


def solve_part1(input_filename):

    at_re = r'([A-Z]*) is at (\d*),(\d*)'
    between_re = r'([A-Z]*) is between ([A-Z]*) and ([A-Z]*)'
    from_re = r'([A-Z]*) is ([+\-\d]*),([+\-\d]*) from ([A-Z]*)'

    def solve(graph, node):
        if graph[node]['definition'] == 'at':
            return graph[node]['args']
        elif graph[node]['definition'] == 'between':
            a, b = graph[node]['args']
            a_x, a_y = solve(graph, a)
            b_x, b_y = solve(graph, b)
            return [int((a_x + b_x) / 2), int((a_y + b_y) / 2)]
        elif graph[node]['definition'] == 'from':
            a, dx, dy = graph[node]['args']
            a_x, a_y = solve(graph, a)
            return [a_x + dx, a_y + dy]
        else:
            raise ValueError

    graph = {}
    with open(Path(__file__).parent / input_filename) as f:
        for line in f.readlines():
            if 'is at' in line:
                end, x, y = re.findall(at_re, line)[0]
                graph[end] = {
                    'definition': 'at',
                    'args': [int(x), int(y)]
                }
            elif 'is between' in line:
                end, a, b = re.findall(between_re, line)[0]
                graph[end] = {
                    'definition': 'between',
                    'args': [a, b]
                }
            elif 'from' in line:
                end, x, y, a = re.findall(from_re, line)[0]
                graph[end] = {
                    'definition': 'from',
                    'args': [a, int(x), int(y)]
                }
            else:
                raise ValueError

    loc_shovel = solve(graph, 'SHOVEL')
    print(f"Answer: {loc_shovel[0]},{loc_shovel[1]}")


def solve_part2(input_filename):
    print(f"Answer:")
    


# solve_part1('example.txt')
solve_part1('input.txt')

# solve_part2('example.txt')
# ssolve_part2('input.txt')

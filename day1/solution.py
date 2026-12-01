from pathlib import Path


def solve_part1(input_filename):

    with open(Path(__file__).parent / input_filename) as f:
        counts = {}
        for line in f.readlines():
            val = int(line)
            if val not in counts:
                counts[val] = 0
            counts[val] = counts[val] + 1

        lst = [(val, count) for val, count in counts.items()]
        lst.sort(key=lambda x: x[1], reverse=True)
        sum = lst[0][0] * lst[1][0] * lst[2][0]
        print('Answer: ', sum)


def solve_part2(input_filename):

    with open(Path(__file__).parent / input_filename) as f:
        counts = {}
        for line in f.readlines():
            val = int(line)
            if val not in counts:
                counts[val] = 0
            counts[val] = counts[val] + 1

        lst = [(val, count) for val, count in counts.items()]
        lst.sort(key=lambda x: x[1])
        sum = lst[0][0] * lst[1][0] * lst[2][0]
        print('Answer: ', sum)



# solve_part1('example.txt')
# solve_part1('input.txt')

# solve_part2('example.txt')
solve_part2('input.txt')

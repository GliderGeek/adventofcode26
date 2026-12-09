from pathlib import Path


def solve_part1(input_filename):

    # Seed: abcde
    # Password start: 60
    # Password length: 8

    with open(Path(__file__).parent / input_filename) as f:
        lines = f.readlines()

    _, seed = lines[0].strip().split(': ')
    _, password_start = lines[1].strip().split(': ')
    _, password_length = lines[2].strip().split(': ')

    password_start = int(password_start)
    password_length = int(password_length)

    extended_seed = seed
    step = 1
    while len(extended_seed) < (password_start + password_length):
        extra_chars = extended_seed[step-1:step-1+step]
        extended_seed = extended_seed + extra_chars[::-1]
        step += 1

    password = extended_seed[password_start-1:(password_start-1+password_length)]
    print(f"Answer: ", password)


def solve_part2(input_filename):
    print(f"Answer:")
    

# solve_part1('example.txt')
solve_part1('input.txt')

# solve_part2('example.txt')
# ssolve_part2('input.txt')

from pathlib import Path
from copy import deepcopy

def solve_part1(input_filename):

    with open(Path(__file__).parent / input_filename) as f:

        required_instructions = 0
        for line in f.readlines():
            original_chars = list(line.strip())
            min_instructions = len(original_chars)

            for number_of_instructions in range(1, len(original_chars)+1):
                chars = deepcopy(original_chars)                
                valid = True
                for i, char in enumerate(chars):

                    if char == '?':
                        continue
                    else:

                        # check to the left
                        next_i = i
                        while next_i > 0:
                            if chars[next_i] == '?':
                                chars[next_i] = char
                            elif chars[next_i] != char:
                                valid = False
                                break
                            next_i = next_i - number_of_instructions

                        if not valid:
                            break

                        # check to the right
                        next_i = i
                        while next_i <= (len(chars) - 1):
                            if chars[next_i] == '?':
                                chars[next_i] = char
                            elif chars[next_i] != char:
                                valid = False
                                break
                            next_i = next_i + number_of_instructions

                        if not valid:
                            break

                if valid:
                    min_instructions = number_of_instructions
                    break

            required_instructions += min_instructions

    print("Answer:", required_instructions)


def solve_part2(input_filename):

    with open(Path(__file__).parent / input_filename) as f:

        original_chars = []
        for line in f.readlines():
            original_chars.extend(list(line.strip()))

        min_instructions = len(original_chars)

        for number_of_instructions in range(1, len(original_chars)+1):
            chars = deepcopy(original_chars)                
            valid = True
            for i, char in enumerate(chars):

                if char == '?':
                    continue
                else:

                    # check to the left
                    next_i = i
                    while next_i > 0:
                        if chars[next_i] == '?':
                            chars[next_i] = char
                        elif chars[next_i] != char:
                            valid = False
                            break
                        next_i = next_i - number_of_instructions

                    if not valid:
                        break

                    # check to the right
                    next_i = i
                    while next_i <= (len(chars) - 1):
                        if chars[next_i] == '?':
                            chars[next_i] = char
                        elif chars[next_i] != char:
                            valid = False
                            break
                        next_i = next_i + number_of_instructions

                    if not valid:
                        break

            if valid:
                min_instructions = number_of_instructions
                break

        min_instructions

    print("Answer:", min_instructions)
    


# solve_part1('example.txt')
solve_part1('input.txt')

# solve_part2('example.txt')
solve_part2('input.txt')

from pathlib import Path


def append(start: int, A: int) -> int:
    if start == 0:
        return A
    else:
        return int(str(start) + str(A))


def multiply(start: int, A: int) -> int:
    return start * A


def divide(start: int, A: int) -> int:
    return start // A


def replace(start: int, A: int, B: int) -> int:
    return int(str(start).replace(str(A), str(B)))

def oct(start: int) -> int:
    number = start
    quotient, remainder = divmod(number, 8)
    digits = [remainder]
    while quotient > 0:
        number = quotient
        quotient, remainder = divmod(number, 8)
        digits.append(remainder)

    full_number = ''
    for digit in reversed(digits):
        full_number = full_number + str(digit)

    return int(full_number)


def bksp(start: int) -> int:
    if len(str(start)) == 1:
        return 0
    else:
        return int(str(start)[:-1])


def solve_part1(input_filename):

    with open(Path(__file__).parent / input_filename) as f:
        line = f.read().strip()

    numbers = {0}

    buttons = []
    for button_str in line.split(' '):
        if button_str == '[oct]':
            buttons.append((oct, []))
        elif button_str == '[bksp]':
            buttons.append((bksp, []))
        elif '/' in button_str:
            args = [int(button_str[2:-1])]
            buttons.append((divide, args))
        elif '*' in button_str:
            args = [int(button_str[2:-1])]
            buttons.append((multiply, args))
        elif '->' in button_str:
            before, after = button_str.split('->')
            before = int(before[1::])  # string leading '['
            after = int(after[:-1])
            args = [before, after]
            buttons.append((replace, args))
        else:  # normal number
            args = [int(button_str[1:-1])]
            buttons.append((append, args))

    # 1st press
    for func, args in buttons:
        numbers.add(func(0, *args))

    # 2nd press
    numbers_2nd_press = set()
    for number in numbers:
        for func, args in buttons:
                res = func(number, *args)
                numbers_2nd_press.add(res)

    numbers = numbers | numbers_2nd_press

    # 3rd press
    numbers_3rd_press = set()
    for number in numbers_2nd_press:
        for func, args in buttons:
                res = func(number, *args)
                numbers_3rd_press.add(res)

    numbers = numbers | numbers_3rd_press

    total = sum(val for val in numbers)
        
    print("Answer:", total)


def solve_part2(input_filename):

    with open(Path(__file__).parent / input_filename) as f:
        line = f.read().strip()
    
    numbers = {0}

    buttons = []
    for button_str in line.split(' '):
        if button_str == '[oct]':
            buttons.append((oct, []))
        elif button_str == '[bksp]':
            buttons.append((bksp, []))
        elif '/' in button_str:
            args = [int(button_str[2:-1])]
            buttons.append((divide, args))
        elif '*' in button_str:
            args = [int(button_str[2:-1])]
            buttons.append((multiply, args))
        elif '->' in button_str:
            before, after = button_str.split('->')
            before = int(before[1::])  # string leading '['
            after = int(after[:-1])
            args = [before, after]
            buttons.append((replace, args))
        else:  # normal number
            args = [int(button_str[1:-1])]
            buttons.append((append, args))

    presses = 1
    while True:

        numbers_press = {0}
        for number in numbers:
            for func, args in buttons:
                res = func(number, *args)
                if len(str(res)) > 4:
                    continue
                numbers_press.add(res)

        new_numbers = numbers_press - numbers
        numbers = numbers | numbers_press
        presses += 1

        if len(new_numbers) == 0:
            break

    total = sum(val for val in numbers)
        
    print("Answer:", total)
    


# solve_part1('example.txt')
solve_part1('input.txt')

# solve_part2('example.txt')
solve_part2('input.txt')

from pathlib import Path
from itertools import combinations

def solve_part1(input_filename):

    trees = []
    with open(Path(__file__).parent / input_filename) as f:
        for line in f.readlines():
            tree_line = [True if char == '#' else False for char in line.strip()]
            trees.append(tree_line)

    # assuming rectangular
    number_of_rows = len(trees)
    number_of_cols = len(trees[0])

    squares_found = 0
    for i in range(number_of_rows-1):
        for j in range(number_of_cols-1):

            if not trees[i][j]:
                continue

            # we walk horizontally until we find another tree, 
            # then test if other corners are trees too

            for j_2 in range(j+1, number_of_cols):
                if not trees[i][j_2]:
                    continue

                # we are on the second corner of a square (top right)
                size = j_2 - j

                # test left-bottom corner and right bottom corner
                if i + size + 1 > number_of_rows:
                    continue  # does not fit vertically
                if trees[i+size][j] and trees[i+size][j+size]:
                    squares_found += 1
    
    print("Answer:", squares_found)


def solve_part2(input_filename):
    trees_matrix = []
    tree_positions = []  # list of tuples (i,j)

    with open(Path(__file__).parent / input_filename) as f:
        for i, line in enumerate(f.readlines()):
            tree_line = []
            for j, char in enumerate(line.strip()):
                if char == '#':
                    tree_line.append(True)
                    tree_positions.append((i,j))
                else:
                    tree_line.append(False)
            trees_matrix.append(tree_line)

    trees_matrix_rows = len(trees_matrix)
    trees_matrix_cols = len(trees_matrix[0])  # assuming rectangular

    squares = []
    for combination in combinations(tree_positions, 2):

        corner1, corner2 = combination

        vec1 = (corner2[0] - corner1[0], corner2[1] - corner1[1])

        # direction 1: (x, y) -> (-y, x)
        vec2 = (-vec1[1], vec1[0])
        corner3 = (corner2[0]+vec2[0], corner2[1]+vec2[1])
        corner3_is_tree = False
        if 0 <= corner3[0] < trees_matrix_rows and 0 <= corner3[1] < trees_matrix_cols:
            try:
                corner3_is_tree = trees_matrix[corner3[0]][corner3[1]]
            except IndexError:
                pass

        vec3 = (-vec2[1], vec2[0])
        corner4 = (corner3[0]+vec3[0], corner3[1]+vec3[1])
        corner4_is_tree = False
        if 0 <= corner4[0] < trees_matrix_rows and 0 <= corner4[1] < trees_matrix_cols:
            try:
                corner4_is_tree = trees_matrix[corner4[0]][corner4[1]]
            except IndexError:
                pass

        if corner3_is_tree and corner4_is_tree:
            new = True
            for square in squares:
                if corner1 in square and corner2 in square and corner3 in square and corner4 in square:
                    new = False
                    break

            if new:
                # print('found square!')
                # print(corner1, corner2, corner3, corner4)
                squares.append([corner1, corner2, corner3, corner4])

        # direction 2: (x, y) -> (y, -x)
        vec2 = (vec1[1], -vec1[0])
        corner3 = (corner2[0]+vec2[0], corner2[1]+vec2[1])
        corner3_is_tree = False
        if 0 <= corner3[0] < trees_matrix_rows and 0 <= corner3[1] < trees_matrix_cols:
            try:
                corner3_is_tree = trees_matrix[corner3[0]][corner3[1]]
            except IndexError:
                pass


        vec3 = (vec2[1], -vec2[0])
        corner4 = (corner3[0]+vec3[0], corner3[1]+vec3[1])
        corner4_is_tree = False
        if 0 <= corner4[0] < trees_matrix_rows and 0 <= corner4[1] < trees_matrix_cols:
            try:
                corner4_is_tree = trees_matrix[corner4[0]][corner4[1]]
            except IndexError:
                pass

        if corner3_is_tree and corner4_is_tree:

            new = True
            for square in squares:
                if corner1 in square and corner2 in square and corner3 in square and corner4 in square:
                    new = False
                    break

            if new:
                # print('found square!')
                # print(corner1, corner2, corner3, corner4)
                squares.append([corner1, corner2, corner3, corner4])
           
    print("Antwoord:", len(squares))

    # assuming 
    


# solve_part1('example.txt')
# solve_part1('input.txt')

# solve_part2('example.txt')
solve_part2('input.txt')

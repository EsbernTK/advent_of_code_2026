


def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def dummy_inputs_1():
    inputs= [
"""#.###
.##.#
##.##
.#.#.
.##.#""",
        """#..#
.##.
.##.
#..#""",
        """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
        """#.#.#
.....
#.#.#
.....
#.#.#""",
        """#####
#####
#####
#####
#####"""
    ]

    inputs = [input_str.splitlines() for input_str in inputs]
    inputs = [[line.strip() for line in input_list] for input_list in inputs]
    inputs = [convert_input_to_binary(input_list) for input_list in inputs]
    return inputs

def dummy_outputs_1():
    return [1,2,2,5,30]

def dummy_inputs_2():
    inputs= [
""".#...
....#
.....
#....
...#.""",
    """..#..
.....
#...#
.....
..#..""",
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
    """#.###
.##.#
##.##
.#.#.
.##.#""",
    """#######
#######
#######
#######
#######
#######
#######"""
    ]

    inputs = [input_str.splitlines() for input_str in inputs]
    inputs = [[line.strip() for line in input_list] for input_list in inputs]
    inputs = [convert_input_to_binary(input_list) for input_list in inputs]
    return inputs

def dummy_outputs_2():
    return [1, 1, 6, 5, 196]

def convert_input_to_binary(input_list):
    return [[True if char == "#" else False for char in line] for line in input_list]

def count_tree_squares_1(binary_map):
    square_count = 0
    for n in range(0, len(binary_map)):
        for i in range(0, len(binary_map[n])):
            if binary_map[n][i]:
                for j in range(i+1, len(binary_map[n])):
                    if binary_map[n][j]:
                        d = j - i
                        if n + d < len(binary_map) and binary_map[n + d][i] and binary_map[n + d][j]:
                            square_count += 1
    return square_count


def count_tree_squares_2(binary_map):
    square_count = 0
    for n in range(0, len(binary_map)):
        for i in range(0, len(binary_map[n])):
            if binary_map[n][i]:
                for j in range(i+1, len(binary_map[n])):
                    for m in range(n, len(binary_map)):
                        if binary_map[m][j]:
                            dij = j - i
                            dnm = m - n
                            if m + dij < len(binary_map) and i-dnm >= 0 and binary_map[n + dij][i-dnm] and binary_map[m + dij][j - dnm]:
                                square_count += 1
    return square_count


def main_1():

    for input_list, expected_output in zip(dummy_inputs_1(), dummy_outputs_1()):
        binary_map = input_list
        square_count = count_tree_squares_1(binary_map)
        assert square_count == expected_output, f"Expected {expected_output}, but got {square_count}"


    input_list = read_input("input.txt")
    binary_map = convert_input_to_binary(input_list)
    square_count = count_tree_squares_1(binary_map)
    print(f"Number of tree squares: {square_count}")


def main_2():

    for input_list, expected_output in zip(dummy_inputs_2(), dummy_outputs_2()):
        binary_map = input_list
        square_count = count_tree_squares_2(binary_map)
        assert square_count == expected_output, f"Expected {expected_output}, but got {square_count}"


    input_list = read_input("input.txt")
    binary_map = convert_input_to_binary(input_list)
    square_count = count_tree_squares_2(binary_map)
    print(f"Number of tree squares: {square_count}")

if __name__ == "__main__":
    main_1()
    main_2()
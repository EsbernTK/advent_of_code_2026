


def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def dummy_inputs():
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


def dummy_outputs():
    return [1,2,2,5,30]

def convert_input_to_binary(input_list):
    return [[True if char == "#" else False for char in line] for line in input_list]

def count_tree_squares(binary_map):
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


def main_1():

    for input_list, expected_output in zip(dummy_inputs(), dummy_outputs()):
        binary_map = input_list
        square_count = count_tree_squares(binary_map)
        assert square_count == expected_output, f"Expected {expected_output}, but got {square_count}"


    input_list = read_input("input.txt")
    binary_map = convert_input_to_binary(input_list)
    square_count = count_tree_squares(binary_map)
    print(f"Number of tree squares: {square_count}")


if __name__ == "__main__":
    main_1()
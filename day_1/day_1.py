import operator
import numpy as np

def dummy_input():
    return [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def read_input(file_path):
    with open(file_path, 'r') as file:
        return [int(line.strip()) for line in file.readlines()]

def process_input(input_list):
    unique_dict = {}
    for number in input_list:
        if number not in unique_dict:
            unique_dict[number] = 1
        else:
            unique_dict[number] += 1
    key_list = list(unique_dict.keys())
    number_list = list(unique_dict.values())

    argsorted_numbers = np.argsort(number_list)[::-1]

    number_list = np.array(number_list)[argsorted_numbers]
    key_list = np.array(key_list)[argsorted_numbers]

    return key_list, number_list, unique_dict

def calculate_output(key_list):
    return key_list[0] * key_list[1] * key_list[2]

def main_1():
    input_list = dummy_input()
    key_list, number_list, unique_list = process_input(input_list)
    print(unique_list)
    print(number_list)
    print(key_list)

    true_output = 186276
    output = calculate_output(key_list)
    print(output)

    assert true_output == output


    input_list = read_input("input_1.txt")
    key_list, number_list, unique_list = process_input(input_list)

    print(unique_list)
    print(number_list)
    print(key_list)

    output = calculate_output(key_list)
    print(output)

def main_2():
    input_list = dummy_input()
    key_list, number_list, unique_list = process_input(input_list)

    true_output = 193050
    output = calculate_output(list(reversed(key_list)))

    assert true_output == output

    input_list = read_input("input_1.txt")
    key_list, number_list, unique_list = process_input(input_list)
    print(unique_list)
    print(number_list)
    print(key_list)
    output = calculate_output(list(reversed(key_list)))
    print(output)

if __name__ == "__main__":
    main_1()
    main_2()

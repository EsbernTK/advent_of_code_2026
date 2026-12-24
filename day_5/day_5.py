from functools import partial

def app_1(string, val, *args):
    if string == "0":
        return str(val)
    return string + str(val)

def mul_1(string, val, *args):
    int_string = int(string)
    int_val = int(val)
    return str(int_val * int_string)

def div(string, val, *args):
    int_string = int(string)
    int_val = int(val)
    return str(int_string // int_val)

def replace(string, val1, val2, *args):
    return string.replace(val1, val2)

def octal_1(string, *args):
    #Convert string to octal representation
    int_string = int(string)
    return oct(int_string)[2:]

def bksp(string, *args):
    #Remove last character from string
    if len(string) == 1:
        return "0"
    return string[:-1]


def app_2(string, val, *args):
    if string == "0":
        return str(val)
    if len(string) >= 4:
        return string[:4]
    return string + str(val)

def mul_2(string, val, *args):
    int_string = int(string)
    int_val = int(val)
    out = str(int_val * int_string)
    if len(out) > 4:
        return string
    return out

def octal_2(string, *args):
    int_string = int(string)
    out = oct(int_string)[2:]
    if len(out) > 4:
        return string
    return out

def parse_input_to_function_1(input_str):
    if input_str.startswith("[") and input_str.endswith("]"):
        content = input_str[1:-1]
        if content.isdigit():
            return partial(app_1, val=content)
        elif content.startswith("*") and content[1:].isdigit():
            return partial(mul_1, val=content[1:])
        elif content.startswith("/") and content[1:].isdigit():
            return partial(div, val=content[1:])
        elif "->" in content:
            val1, val2 = content.split("->")
            return partial(replace, val1=val1, val2=val2)
        elif content == "oct":
            return octal_1
        elif content == "bksp":
            return bksp
    raise ValueError(f"Invalid input format: {input_str}")

def parse_inputs_to_functions_1(input_str_list):
    return [parse_input_to_function_1(input_str) for input_str in input_str_list]


def parse_input_to_function_2(input_str):
    if input_str.startswith("[") and input_str.endswith("]"):
        content = input_str[1:-1]
        if content.isdigit():
            return partial(app_2, val=content)
        elif content.startswith("*") and content[1:].isdigit():
            return partial(mul_2, val=content[1:])
        elif content.startswith("/") and content[1:].isdigit():
            return partial(div, val=content[1:])
        elif "->" in content:
            val1, val2 = content.split("->")
            return partial(replace, val1=val1, val2=val2)
        elif content == "oct":
            return octal_2
        elif content == "bksp":
            return bksp
    raise ValueError(f"Invalid input format: {input_str}")

def parse_inputs_to_functions_2(input_str_list):
    return [parse_input_to_function_2(input_str) for input_str in input_str_list]

def dummy_inputs_1():
    inputs = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    return inputs

def dummy_outputs_1():
    return 4268

def process_inputs_1(input_functions):
    results = set()
    for i in range(len(input_functions)):
        f1 = input_functions[i]
        results.add(int(f1("0")))
        for j in range(len(input_functions)):
            f2 = input_functions[j]
            results.add(int(f2(f1("0"))))
            for k in range(len(input_functions)):
                f3 = input_functions[k]
                result = int(f3(f2(f1("0"))))
                results.add(result)
    return results, sum(results)

def read_input(file_path):
    with open(file_path, 'r') as file:
        line = file.read()
        return line.strip().split(" ")


def process_inputs_2(input_functions):
    results = set([0])
    last_results = results
    while True:
        new_results = set()
        for result in last_results:
            for f in input_functions:
                new_results.add(int(f(str(result))))
        if new_results == results:
            break
        last_results = new_results
        results = results.union(new_results)
    return results, sum(results)

def main_1():
    inputs = dummy_inputs_1()
    expected_output = dummy_outputs_1()
    input_functions = parse_inputs_to_functions_1(inputs)
    results, total_sum = process_inputs_1(input_functions)
    print(f"Results: {results}")
    print(f"Sum of dummy results: {total_sum}")
    assert total_sum == expected_output, f"Expected {expected_output}, but got {total_sum}"


    inputs = read_input("input.txt")
    input_functions = parse_inputs_to_functions_1(inputs)
    results, total_sum = process_inputs_1(input_functions)
    print(f"Results: {results}")
    print(f"Sum of results: {total_sum}")



def main_2():
    inputs = dummy_inputs_1()
    expected_output = 35332647
    input_functions = parse_inputs_to_functions_2(inputs)
    results, total_sum = process_inputs_2(input_functions)
    print(f"Results: {results}")
    print(f"Sum of dummy results: {total_sum}")
    assert total_sum == expected_output, f"Expected {expected_output}, but got {total_sum}"


    inputs = read_input("input.txt")
    input_functions = parse_inputs_to_functions_2(inputs)
    results, total_sum = process_inputs_2(input_functions)
    print(f"Results: {results}")
    print(f"Sum of results: {total_sum}")


if __name__ == '__main__':
    main_1()
    main_2()

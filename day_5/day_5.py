from functools import partial

def app(string, val, *args):
    if string == "0":
        return str(val)
    return string + str(val)

def mul(string, val, *args):
    int_string = int(string)
    int_val = int(val)
    return str(int_val * int_string)

def div(string, val, *args):
    int_string = int(string)
    int_val = int(val)
    return str(int_string // int_val)

def replace(string, val1, val2, *args):
    return string.replace(val1, val2)

def octal(string, *args):
    #Convert string to octal representation
    int_string = int(string)
    return oct(int_string)[2:]

def bksp(string, *args):
    #Remove last character from string
    if len(string) == 1:
        return "0"
    return string[:-1]

def parse_input_to_function(input_str):
    if input_str.startswith("[") and input_str.endswith("]"):
        content = input_str[1:-1]
        if content.isdigit():
            return partial(app, val=content)
        elif content.startswith("*") and content[1:].isdigit():
            return partial(mul, val=content[1:])
        elif content.startswith("/") and content[1:].isdigit():
            return partial(div, val=content[1:])
        elif "->" in content:
            val1, val2 = content.split("->")
            return partial(replace, val1=val1, val2=val2)
        elif content == "oct":
            return octal
        elif content == "bksp":
            return bksp
    raise ValueError(f"Invalid input format: {input_str}")

def parse_inputs_to_functions(input_str_list):
    return [parse_input_to_function(input_str) for input_str in input_str_list]

def dummy_inputs_1():
    inputs = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    return inputs

def dummy_outputs_1():
    return 4268

def process_inputs(input_functions):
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


def main_1():
    inputs = dummy_inputs_1()
    expected_output = dummy_outputs_1()
    input_functions = parse_inputs_to_functions(inputs)
    results, total_sum = process_inputs(input_functions)
    print(f"Results: {results}")
    print(f"Sum of dummy results: {total_sum}")
    assert total_sum == expected_output, f"Expected {expected_output}, but got {total_sum}"


    inputs = read_input("input.txt")
    input_functions = parse_inputs_to_functions(inputs)
    results, total_sum = process_inputs(input_functions)
    print(f"Results: {results}")
    print(f"Sum of results: {total_sum}")


if __name__ == '__main__':
    main_1()

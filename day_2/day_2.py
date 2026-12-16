
order = "roygbv"

def dummy_input():
    return "obbvb"

def read_input():
    with open("input.txt", "r") as file:
        return file.read().strip()

def make_graph():
    graph = dict()
    for ind,letter in enumerate(order):
        graph[letter] = dict()
        for ind2, letter2 in enumerate(order):
            graph[letter][letter2] = (ind2-ind-1) % len(order) + 1
    return graph

def process_input(input_list):
    graph = make_graph()
    distance = 0
    for ind,place in enumerate(input_list[:-1]):
        cur_letter = input_list[ind]
        next_letter = input_list[ind+1]
        distance += graph[cur_letter][next_letter]
    return distance

def main():
    graph = make_graph()

    input_string = "r" + dummy_input()
    output = process_input(input_string)
    true_output = 16
    print(output)
    assert output == true_output

    input_string = "r" + read_input()
    output = process_input(input_string)
    print(output)


if __name__ == "__main__":
    main()

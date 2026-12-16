from math import dist

order = "roygbv"

def dummy_input():
    return "obbvb"

def dummy_inputs_2():
    return ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
def dummy_outputs_2():
    return [32, 33, 55, 103]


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


def process_input_2(input_list):
    graph = make_graph()
    counted_graph = dict( {k: 0 for k in order})
    for letter in input_list:
        counted_graph[letter] += 1
    for key in list(counted_graph.keys()):
        if counted_graph[key] == 0:
            del counted_graph[key]
    cur_node = "r"
    distance = 0
    while len(counted_graph.keys()) > 0:
        distance += (counted_graph[cur_node]-1) * graph[cur_node][cur_node]
        del counted_graph[cur_node]
        #Here we get the maximum node left in the counted graph based on the distances in the base graph
        max_dist = 0
        next_node = cur_node
        for temp_node in counted_graph.keys():
            if graph[cur_node][temp_node] > max_dist:
                max_dist = graph[cur_node][temp_node]
                next_node = temp_node
        distance += max_dist
        cur_node = next_node
    return distance

def main_1():
    graph = make_graph()

    input_string = "r" + dummy_input()
    output = process_input(input_string)
    true_output = 16
    print(output)
    assert output == true_output

    input_string = "r" + read_input()
    output = process_input(input_string)
    print(output)

def main_2():
    for input_string, true_output in zip(dummy_inputs_2(), dummy_outputs_2()):
        input_string = "r" + input_string
        output = process_input_2(input_string)
        #print(output)
        assert output == true_output

    input_string = "r" + read_input()
    output = process_input_2(input_string)
    print(output)



if __name__ == "__main__":
    main_1()
    main_2()

from typing import Optional


def dummy_inputs_1():
    inputs = ["A is at 10606,13707",
"B is +17,-161 from A",
"C is -91,+60 from D",
"E is at 10379,13888",
"G is +0,-0 from H",
"SHOVEL is between F and C",
"F is at 9960,13817",
"D is between E and B"]
    return inputs

def dummy_output():
    return 10185, 13797


class Node:
    def __init__(self, name, position, relative_to: 'Node' =None):
        self.name = name
        self.relative_to = relative_to
        self.relative_position = None
        self.position = None
        if relative_to is not None:
            self.relative_position = position
        else:
            self.position = position

    def __repr__(self):
        return f"Node({self.name}, position={self.position}, relative_to={self.relative_to.name if self.relative_to else None}, relative_position={self.relative_position})"

    def resolve_relative_position(self):
        if self.relative_to is not None:
            if isinstance(self.relative_to, Node) and self.relative_position is not None:
                self.relative_to.resolve_relative_position()
                self.position = (self.relative_to.position[0] + self.relative_position[0],
                                 self.relative_to.position[1] + self.relative_position[1])
            elif isinstance(self.relative_to, tuple):
                assert len(self.relative_to) == 2
                rel_1, rel_2 = self.relative_to
                rel_1.resolve_relative_position()
                rel_2.resolve_relative_position()
                self.position = ((rel_1.position[0] + rel_2.position[0]) // 2, (rel_1.position[1] + rel_2.position[1]) // 2)
            else:
                raise ValueError("relative_to must be a Node or a tuple of two Nodes")

class Graph(dict):

    def get(self, key: str, default: Optional[Node] = None, /) -> Node | None:
        node = super().get(key, None)
        if node is None:
            if default is not None:
                node = default
            else:
                node = Node(key, None)
            self[key] = node
        return node


def parse_input_to_nodes(input_list):
    nodes = Graph()
    for line in input_list:
        if "is at" in line:
            name, pos_str = line.split(" is at ")
            x_str, y_str = pos_str.split(",")
            position = (int(x_str), int(y_str))
            node = nodes.get(name.strip())
            node.position = position
            nodes[name.strip()] = node
        elif "is between" in line:
            name, rel_str = line.split(" is between ")
            rel_1_name, rel_2_name = rel_str.split(" and ")
            rel_1_node = nodes.get(rel_1_name.strip())
            rel_2_node = nodes.get(rel_2_name.strip())
            node = nodes.get(name.strip(), Node(name.strip(), None, relative_to=(rel_1_node, rel_2_node)))
            node.relative_to = (rel_1_node, rel_2_node)
            nodes[name.strip()] = node
        elif "is" in line and "from" in line:
            name, rel_str = line.split(" is ")
            offset_str, rel_name = rel_str.split(" from ")
            x_offset_str, y_offset_str = offset_str.split(",")
            relative_to_node = nodes.get(rel_name.strip(), Node(rel_name.strip(), None))
            relative_position = (int(x_offset_str), int(y_offset_str))
            node = nodes.get(name.strip(), Node(name.strip(), relative_position, relative_to=relative_to_node))
            node.relative_to = relative_to_node
            node.relative_position = relative_position
            nodes[name.strip()] = node

        else:
            raise ValueError(f"Invalid input format: {line}")
    return nodes


def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def main_1():
    inputs = dummy_inputs_1()
    expected_output = dummy_output()

    nodes = parse_input_to_nodes(inputs)
    shovel_node = nodes["SHOVEL"]
    shovel_node.resolve_relative_position()
    result = shovel_node.position
    assert result == expected_output, f"Test case failed: expected {expected_output}, got {result}"
    print(f"Test case passed: expected {expected_output}, got {result}")


    inputs = read_input("input.txt")
    nodes = parse_input_to_nodes(inputs)
    shovel_node = nodes["SHOVEL"]
    shovel_node.resolve_relative_position()
    result = shovel_node.position
    print(f"Result for input.txt: {result}")

if __name__ == "__main__":
    main_1()
from typing import Optional, List, Tuple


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
    def __init__(self, name, position: Optional[Tuple[int, int]]=None, relative_to: Optional[List['Node']] =None, relative_positions: Optional[List[Tuple[int, int]]] = None, between: Optional[List[Tuple['Node', 'Node']]] = None):
        self.name = name
        self.relative_to: List['Node'] = relative_to or []
        self.relative_positions: List[Tuple[int, int]] = relative_positions or []
        self.position = position
        self.between: List[Tuple['Node', 'Node']] = between or []
        self.neighbors = set()
        self.between_ends: List[Tuple['Node', 'Node']] = []

    def get_graph(self, graph: Optional['Graph'] = None) -> 'Graph':
        if graph is None:
            graph = Graph()
        graph[self.name] = self
        for relative_node in self.relative_to:
            if relative_node.name not in graph:
                relative_node.get_graph(graph)
        for between_nodes in self.between:
            for node in between_nodes:
                if node.name not in graph:
                    node.get_graph(graph)
        for neighbor in self.neighbors:
            if neighbor.name not in graph:
                neighbor.get_graph(graph)
        return graph

    def append_relative_to(self, node: 'Node', relative_position: Tuple[int, int]):
        #if node in self.relative_to:
        #    raise ValueError(f"Node {self.name} already has a relative_to node {node.name}.")
        if node == self:
            return
        elif node in self.relative_to:
            return
        self.relative_to.append(node)
        self.relative_positions.append(relative_position)
        self.add_neighbor(node)
        if self not in node.relative_to:
            node.append_relative_to(self, (-relative_position[0], -relative_position[1]))

    def check_in_between_list(self, node_1: 'Node', node_2: 'Node'):
        for between_pair in self.between:
            if (between_pair[0] == node_1 and between_pair[1] == node_2) or (between_pair[0] == node_2 and between_pair[1] == node_1):
                return True
        return False

    def append_between(self, node_1: 'Node', node_2: 'Node'):
        if self.check_in_between_list(node_1, node_2):
            return
        self.between.append((node_1, node_2))
        self.add_neighbor(node_1)
        self.add_neighbor(node_2)
        node_1.add_neighbor(node_2)
        node_1.add_between_ends(self, node_2)
        node_2.add_between_ends(self, node_1)

    def add_between_ends(self, between_node: 'Node', other_end: 'Node'):
        self.between_ends.append((between_node, other_end))
        self.add_neighbor(between_node)
        self.add_neighbor(other_end)

    def add_neighbor(self, node: 'Node'):
        #if node not in self.relative_to and not any(node in pair for pair in self.between):
        #    print(f"Warning: Node {self.name} adding neighbor {node.name} which is not in relative_to or between.")
        if node == self:
            return
        self.neighbors.add(node)
        node.neighbors.add(self)

    def merge_with(self, other: 'Node'):
        if self == other:
            return
        # Merge relative_to and relative_positions
        for rel_node, rel_pos in zip(other.relative_to, other.relative_positions):
            if rel_node not in self.relative_to:
                self.append_relative_to(rel_node, rel_pos)
        # Merge between
        for between_pair in other.between:
            if between_pair not in self.between:
                self.append_between(between_pair[0], between_pair[1])
        # Merge neighbors
        for neighbor in other.neighbors:
            if neighbor != self and neighbor not in self.neighbors:
                self.add_neighbor(neighbor)
        # Merge positions if one is None
        if self.position is None and other.position is not None:
            self.position = other.position

    def connect_to_relative_neighbors(self):
        for relative_neighbor, relative_position in zip(self.relative_to, self.relative_positions):
            for relative_neighbors_neighbor, relative_neighbors_position in zip(relative_neighbor.relative_to, relative_neighbor.relative_positions):
                if relative_neighbors_neighbor == self:
                    continue
                if relative_neighbors_neighbor in self.relative_to:
                    continue
                inferred_position = (relative_neighbors_position[0] + relative_position[0],
                                     relative_neighbors_position[1] + relative_position[1])
                self.append_relative_to(relative_neighbors_neighbor, inferred_position)
                if inferred_position == (0, 0):
                    for between in relative_neighbors_neighbor.between:
                        if self in between:
                            continue
                        self.append_between(between[0], between[1])
                    for neighbour in  relative_neighbors_neighbor.neighbors:
                        self.add_neighbor(neighbour)
                    for between in self.between:
                        if relative_neighbors_neighbor in between:
                            continue
                        relative_neighbors_neighbor.append_between(between[0], between[1])
                    for neighbour in self.neighbors:
                        relative_neighbors_neighbor.add_neighbor(neighbour)

    def connect_to_between_neighbors(self):
        #We now have the between ends list, which tells us what the middle and end nodes are.
        #We want to use this to see if a middle node or end node are listed, because then its two connected nodes must be identical and we can merge them.
        for i in range(len(self.between_ends)):
            for j in range(i+1, len(self.between_ends)):
                between_node_i, other_end_i = self.between_ends[i]
                between_node_j, other_end_j = self.between_ends[j]
                if between_node_i == between_node_j:
                    #We have a match, so we can merge the two other ends.
                    other_end_i.merge_with(other_end_j)
                if other_end_i == other_end_j:
                    #We have a match, so we can merge the two between nodes.
                    between_node_i.merge_with(between_node_j)


    def __repr__(self):
        return f"Node({self.name}, position={self.position}, relative_to={[n.name for n in self.relative_to]}, relative_positions={self.relative_positions}, neighbors={[n.name for n in self.neighbors]}, between={[ (n1.name, n2.name) for n1, n2 in self.between]})"


    def try_resolve_position(self):
        if self.position is not None:
            return True
        for between in self.between:
            node_1, node_2 = between
            if node_1.position is not None and node_2.position is not None:
                self.position = ((node_1.position[0] + node_2.position[0]) // 2, (node_1.position[1] + node_2.position[1]) // 2)
                return True
        for relative_to, relative_position in zip(self.relative_to, self.relative_positions):
            if relative_to.position is not None:
                self.position = (relative_to.position[0] + relative_position[0],
                                 relative_to.position[1] + relative_position[1])
                return True
        for neighbor in self.neighbors:
            if neighbor.position is not None:
                if self in neighbor.relative_to and neighbor.relative_positions:
                    index = neighbor.relative_to.index(self)
                    relative_position = neighbor.relative_positions[index]
                    self.position = (neighbor.position[0] - relative_position[0],
                                     neighbor.position[1] - relative_position[1])
                    return True
                for between in neighbor.between:
                    node_1, node_2 = between
                    if node_1 == self or node_2 == self:
                        other_node = node_2 if node_1 == self else node_1
                        if other_node.position is not None:
                            dir = (other_node.position[0] - neighbor.position[0], other_node.position[1] - neighbor.position[1])
                            self.position = (neighbor.position[0] - dir[0], neighbor.position[1] - dir[1])
                            return True

        return False


    def resolve_relative_position(self, came_from:set=None):
        if came_from is None:
            came_from = set()
        came_from.add(self)
        it = 0
        while self.position is None and it < 10:
            it += 1

            for between in self.between:
                node_1, node_2 = between
                if node_1 not in came_from:
                    node_1.resolve_relative_position(came_from=came_from)
                if node_2 not in came_from:
                    node_2.resolve_relative_position(came_from=came_from)
                if node_1.position is not None and node_2.position is not None:
                    self.position = ((node_1.position[0] + node_2.position[0]) // 2, (node_1.position[1] + node_2.position[1]) // 2)
                    break
            for relative_to, relative_position in zip(self.relative_to, self.relative_positions):
                if relative_to is not None and relative_position is not None:
                    if relative_to not in came_from:
                        relative_to.resolve_relative_position(came_from=came_from)
                    if relative_to.position is not None:
                        self.position = (relative_to.position[0] + relative_position[0],
                                         relative_to.position[1] + relative_position[1])

            if self.position is None:
                all_neighbors_resolved = True
                for neighbor in self.neighbors:
                    if neighbor not in came_from:
                        all_neighbors_resolved = False
                        neighbor.resolve_relative_position(came_from=came_from)
                        if neighbor.position is not None and self in neighbor.relative_to and neighbor.relative_positions:
                            index = neighbor.relative_to.index(self)
                            relative_position = neighbor.relative_positions[index]
                            self.position = (neighbor.position[0] - relative_position[0],
                                             neighbor.position[1] - relative_position[1])
                            break
                #if all_neighbors_resolved and self.position is None:
                #    raise ValueError(f"Cannot resolve position for node {self.name}. No valid neighbors to infer position from.")



class Graph(dict):

    def get(self, key: str, default: Optional[Node] = None, /) -> Node:
        node = super().get(key, None)
        if node is None:
            if default is not None:
                node = default
            else:
                node = Node(key)
            self[key] = node
        return node

    def densify_graph(self):
        for _ in self.values():
            for node in self.values():
                node.connect_to_relative_neighbors()
                node.connect_to_between_neighbors()

    def resolve_all_positions(self):
        #for _ in self.values():
        #    for node in self.values():
        #        has_position = node.try_resolve_position()

        candidates = []
        for node in self.values():
            if node.position is not None:
                for neighbor in node.neighbors:
                    if neighbor.position is None and neighbor not in candidates:
                        candidates.append(neighbor)
        cur_len = len(candidates)*10
        while candidates and cur_len > -1:
            node = candidates.pop(0)
            has_position = node.try_resolve_position()
            if has_position:
                for neighbor in node.neighbors:
                    if neighbor.position is None and neighbor not in candidates:
                        candidates.append(neighbor)
                cur_len = len(candidates)*10
            else:
                candidates.append(node)  # Re-add the node to the end of the list for another attempt
                cur_len -= 1
        return candidates

    def add_position_node(self, name, position):
        node = self.get(name, Node(name, position))
        node.position = position
        return node

    def add_between_node(self, name, node_1: str, node_2: str):
        node_1 = self.get(node_1)
        node_2 = self.get(node_2)
        node = self.get(name)
        node.append_between(node_1, node_2)
        return node

    def add_relative_node(self, name, relative_to: str, relative_position: tuple[int, int]):
        relative_to_node = self.get(relative_to)
        node = self.get(name)
        node.append_relative_to(relative_to_node, relative_position)
        return node

def parse_input_to_nodes(input_list):
    nodes = Graph()
    for line in input_list:
        if "is at" in line:
            name, pos_str = line.split(" is at ")
            x_str, y_str = pos_str.split(",")
            position = (int(x_str), int(y_str))
            node = nodes.add_position_node(name, position)
        elif "is between" in line:
            name, rel_str = line.split(" is between ")
            name = name.strip()
            rel_1_name, rel_2_name = rel_str.split(" and ")
            rel_1_name = rel_1_name.strip()
            rel_2_name = rel_2_name.strip()
            node = nodes.add_between_node(name, rel_1_name, rel_2_name)
        elif "is" in line and "from" in line:
            name, rel_str = line.split(" is ")
            name = name.strip()
            offset_str, rel_name = rel_str.split(" from ")
            rel_name = rel_name.strip()
            x_offset_str, y_offset_str = offset_str.split(",")
            relative_position = (int(x_offset_str), int(y_offset_str))
            node = nodes.add_relative_node(name, rel_name, relative_position)

        else:
            raise ValueError(f"Invalid input format: {line}")
    return nodes


def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]


def draw_graph(nodes: Graph):
    import matplotlib.pyplot as plt
    min_x = min(node.position[0] for node in nodes.values() if node.position is not None)
    max_x = max(node.position[0] for node in nodes.values() if node.position is not None)
    min_y = min(node.position[1] for node in nodes.values() if node.position is not None)
    max_y = max(node.position[1] for node in nodes.values() if node.position is not None)

    grid_width = max_x - min_x + 1
    grid_height = max_y - min_y + 1

    plt.figure(figsize=(grid_width / 100, grid_height / 100))
    for node in nodes.values():
        if node.position is not None:
            x, y = node.position
            plt.scatter(x/100, y/100, label=node.name)
    plt.legend()
    plt.show()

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
    nodes.densify_graph()
    #shovel_node = nodes["SHOVEL"]
    #shovel_node.resolve_relative_position()
    #result = shovel_node.position
    #print(f"Result for input.txt: {result}")

    X = nodes["X"]
    nodes.resolve_all_positions()

    x_graph = X.get_graph()
    #X.resolve_relative_position()
    print(f"Position of X: {X.position}")
    draw_graph(nodes)

if __name__ == "__main__":
    main_1()
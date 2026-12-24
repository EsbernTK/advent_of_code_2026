


class Node:
    def __init__(self, value):
        self.value = value
        self.neighbors = set()

    def __add__(self, other):
        self.neighbors.add(other)
        return self

    def add_neighbors(self, neighbors):
        self.neighbors.update(neighbors)

    def __int__(self):
        return int(self.value)

    def __repr__(self):
        return f"Node({self.value}, neighbors={[n.value for n in self.neighbors]})"

class Graph(dict):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    def add_node(self, node):
        if node.value not in self.keys():
            self[node.value] = node
    def get_node(self, value):
        node = self.get(int(value), Node(value))
        self.add_node(node)
        return node

    def get_corner_nodes(self):
        corner_nodes = []
        for node in self.values():
            if len(node.neighbors) == 2:
                corner_nodes.append(node)
        return corner_nodes


    def get_grid(self):
        corners = self.get_corner_nodes()
        if len(corners) != 4:
            raise ValueError("Graph does not have exactly 4 corner nodes.")

        corner0 = corners[0]
        edges = []
        for corner in corners[1:]:
            edges.append(self.get_edge_path(corner0, corner))
        edge_lens = [len(edge) for edge in edges]
        diagonal_edge = edge_lens.index(max(edge_lens))
        diagonal_corner = corners[diagonal_edge + 1]
        edges.pop(diagonal_edge)
        for corner in corners[1:]:
            if corner != diagonal_corner:
                edges.append(self.get_edge_path(corner, diagonal_corner))

        visited = set()
        for edge in edges:
            for node in edge:
                visited.add(node)
        grid = [[None for _ in range(len(edges[0]))] for _ in range(len(edges[1]))]
        grid[0] = edges[0]
        for i in range(len(edges[1])):
            grid[i][0] = edges[1][i]
        grid[-1] = edges[2]
        for i in range(len(edges[3])):
            grid[i][-1] = edges[3][i]

        for i in range(0, len(grid) - 1):
            for j in range(1, len(grid[i]) - 1):
                node = grid[i][j]
                for neighbor in node.neighbors:
                    if neighbor not in visited:
                        grid[i + 1][j] = neighbor
                        visited.add(neighbor)
                        break

        return grid

    def get_edge_path(self, start_node, end_node):
        visited = set()
        queue = [(start_node, [start_node])]
        while queue:
            current_node, path = queue.pop(0)
            if current_node == end_node:
                return path
            visited.add(current_node)
            if len(current_node.neighbors) > 3:
                continue
            for neighbor in current_node.neighbors:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
        return None


    def get_middle_node(self):
        grid = self.get_grid()
        middle_row = len(grid) // 2
        middle_col = len(grid[0]) // 2
        return grid[middle_row][middle_col]





def make_graph(input_lines):
    graph = Graph()
    for line in input_lines:
        node, neighbors_str = line.split("-")
        node = graph.get_node(int(node))
        neighbors = [graph.get_node(int(n)) for n in neighbors_str.split(",")]
        node.add_neighbors(neighbors)
        for neighbor in neighbors:
            neighbor.add_neighbors([node])

    return graph


def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]


def dummy_inputs_1():
    return ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]

def dummy_outputs_1():
    return 6

def main_1():
    inputs = dummy_inputs_1()
    graph = make_graph(inputs)
    middle_node = graph.get_middle_node()
    assert int(middle_node) == dummy_outputs_1(), f"Expected {dummy_outputs_1()}, but got {int(middle_node)}"

    inputs = read_input("input.txt")
    graph = make_graph(inputs)
    middle_node = graph.get_middle_node()
    print(f"Middle node value: {int(middle_node)}")

if __name__ == '__main__':
    main_1()
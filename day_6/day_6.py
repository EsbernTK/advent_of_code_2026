


class Node:
    def __init__(self, value):
        self.value = value
        self.neighbors = set()
        self.x, self.y = None, None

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
        if hasattr(self, "__grid"):
            return self.__grid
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

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                node = grid[i][j]
                if node is None:
                    raise ValueError(f"Grid is not fully populated at position ({i}, {j}).")
                node.x, node.y = j, i
        self.__grid = grid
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
        #print_grid(grid)
        middle_row = len(grid) // 2
        middle_col = len(grid[0]) // 2
        return grid[middle_row][middle_col]


    def orient_grid_correctly(self, ids, correct_positions):
        grid = self.get_grid()
        AB, AC, BC = solve_orientation(correct_positions)

        nodes = [self.get_node(id) for id in ids]

        #Rotate the grid 90 degrees
        grid = rotate_grid_90_degrees(grid)
        grid = rotate_grid_90_degrees(grid)

        node_positions = [(node.x, node.y) for node in nodes]
        xy_offset = (correct_positions[0][0] - node_positions[0][0], correct_positions[0][1] - node_positions[0][1])
        grid = offset_grid(grid, xy_offset[0], xy_offset[1])
        node_positions = [(node.x, node.y) for node in nodes]
        cur_AB, cur_AC, cur_BC = solve_orientation(node_positions)





def transpose_grid(grid):
    for i in range(len(grid)):
        for j in range(i + 1, len(grid[i])):
            grid[i][j], grid[j][i] = grid[j][i], grid[i][j]
            grid[i][j].x, grid[i][j].y = j, i
            grid[j][i].x, grid[j][i].y = i, j
    return grid

def rotate_grid_90_degrees(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            grid[i][j].x, grid[i][j].y = j, len(grid) - i - 1
    grid[:] = [[grid[len(grid) - j - 1][i] for j in range(len(grid))] for i in range(len(grid[0]))]
    return grid

def offset_grid(grid, x_offset, y_offset):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            grid[i][j].x += x_offset
            grid[i][j].y += y_offset
    return grid

def solve_orientation(vertex_positions):
    a,b,c = vertex_positions
    # Calculate the vectors AB and AC
    AB = (b[0] - a[0], b[1] - a[1])
    AC = (c[0] - a[0], c[1] - a[1])
    BC = (c[0] - b[0], c[1] - b[1])

    return AB, AC, BC



def print_grid(grid):
    for row in grid:
        print("-".join(str(node.value) for node in row))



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

def main_2():
    inputs = read_input("input.txt")
    graph = make_graph(inputs)
    ids = [1,2,3]
    correct_positions = [(47,30), (29,59), (56,35)]
    graph.orient_grid_correctly(ids, correct_positions)

    #Get the xy position of node 2026
    node_2026 = graph.get_node(2026)
    print(f"Node 2026 position: ({node_2026.x}, {node_2026.y})")

if __name__ == '__main__':
    main_1()
    main_2()
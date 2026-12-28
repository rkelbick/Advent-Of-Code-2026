import math

# read data into a graph represented as an adjacency list
# key = node, values= connected nodes
def read_connections(file_path: str) -> dict[int, set[int]]:
    data: list[str] = []
    with open(file_path) as file:
        data = file.read().splitlines()

    connections: dict[int, set[int]] = {}
    for line in data:
        dash_index = line.find('-')
        key: int = int(line[:dash_index])
        values: set[int] = set({})
        for val in line[dash_index+1:].split(','):
            values.add(int(val))

        if key in connections:
            connections[key] |= values
        else:
            connections.update({key: values})

        # reciprically add connections
        for value in values:
            if value in connections:
                connections[value] |= set({key})
            else:
                connections.update({value: set({key})})
    return connections

"""
def remove_from_graph(graph: dict[int, set[int]], point: int):
    graph.pop(point)
    # remove light on the perimeter and edges to them
    keys = list(graph.keys())
    for light in keys:
        graph[light] -= set({point})


def contains_duplicates(grid: list[list[int]]) -> bool:
    values: set[int] = set()
    for row in grid:
        for num in row:
            if num in values:
                return True
            else:
                values.add(num)
    return False

"""

def create_grid(conns: dict[int, set[int]]) -> list[list[int]]:
    connections = conns.copy()
    side_len: int = int(math.sqrt(len(connections)))
    grid: list[list[int]] = [[-1 for i in range(side_len)] for i in range(side_len)] # default initialized to all -1
    # choose a random corner for the top left corner and fill in its edges
    # after this a 2x2 sqaure in the top left of the grid is filled in
    for light, edges in connections.items():
        if len(edges) == 2:
            grid[0][0] = light
            sides = list(edges)
            grid[1][0] = sides[0]
            grid[0][1] = sides[1]
            grid[1][1] = next(iter( (connections[grid[1][0]] & connections[grid[0][1]]) - set({grid[0][0]}) ))
            break

    # fill in lights in grid with i being the side length of the filled-in square
    for i in range(2, side_len):
        # find values on the edge of the grid
        grid[i][0] = next(iter( connections[grid[i-1][0]] - set({grid[i-2][0], grid[i-1][1]}) ))
        grid[0][i] = next(iter( connections[grid[0][i-1]] - set({grid[0][i-2], grid[1][i-1]}) ))

        # fill in rest of row and col
        for j in range(1, i):
            grid[i][j] = next(iter( (connections[grid[i][j-1]] & connections[grid[i-1][j]]) - set({grid[i-1][j-1]}) ))
            grid[j][i] = next(iter( (connections[grid[j][i-1]] & connections[grid[j-1][i]]) - set({grid[j-1][i-1]}) ))
        grid[i][i] = next(iter( (connections[grid[i][i-1]] & connections[grid[i-1][i]]) - set({grid[i-1][i-1]}) ))

    return grid

# returns the location of the num as (row, col)
# returns (-1, -1) if the num is not in the grid
def find_location(grid: list[list[int]], num: int) -> tuple[int, int]:
    for r, row in enumerate(grid):
        for c, light in enumerate(row):
            if num == light:
                return (r, c)
    raise ValueError
# executable
# ans greater than 1377
grid: list[list[int]] = create_grid(read_connections("data/data.txt"))
print(f"1: {find_location(grid, 1)}, 2: {find_location(grid, 2)}, 3: {find_location(grid, 3)}")

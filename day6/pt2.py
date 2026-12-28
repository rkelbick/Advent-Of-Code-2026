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

def create_grid(conns: dict[int, set[int]]) -> list[list[int]]:
    connections = conns.copy()
    side_len: int = int(math.sqrt(len(connections)))
    grid: list[list[int]] = [[-1]*side_len]*side_len # default initialized to all -1
    i: int = 0
    while len(connections) > 1:
        # find lights on the corners and sides
        corners: list[int] = []
        sides: list[int] = []
        for light, edges in connections.items():
            if len(edges) == 3:
                sides.append(light)
            elif len(edges) == 2:
                corners.append(light)

        # arbitrarily choose a corner and place its 2 edges
        grid[i][i] = corners[0]
        temp = list(connections[grid[i][i]])
        grid[i][i+1] = temp[0]
        grid[i+1][i] = temp[1]

        # fill out perimeter
        j: int = 1
        while i+j < side_len:
            grid[i+j][i+j] = next(iter(connections[grid[i][i+j]] & connections[grid[i+j][i]]))
            grid[i+j+1][i+j] = next(iter(connections[grid[i+j][i]] - connections[grid[i+j][i+j]]))
            j += 1




        # remove lights on the perimeter and edges to them
        perim_lights: set[int] = set(sides).union(set(corners))
        keys = list(connections.keys())
        for light in keys:
            if light in perim_lights:
                connections.pop(light)
            else:
                connections[light] -= perim_lights

        # place center light
        i += 1
    return grid

# executable
# ans greater than 1377
connections: dict[int, set[int]] = read_connections("data/test.txt")
print(create_grid(connections))

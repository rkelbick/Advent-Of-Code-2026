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

# finds light at the center of the grid
def find_center(conns: dict[int, set[int]]) -> int:
    connections = conns.copy()
    while len(connections) > 1:
        # find lights on the perimeter
        perim_lights = set({})
        for light, edges in connections.items():
            if len(edges) < 4:
                perim_lights.add(light)

        # remove light on the perimeter and edges to them
        keys = list(connections.keys())
        for light in keys:
            if light in perim_lights:
                connections.pop(light)
            else:
                connections[light] -= perim_lights

    # last light is the center light
    lights = list(connections.keys())
    return lights[0]

# executable
# ans greater than 1377
connections: dict[int, set[int]] = read_connections("data/data.txt")
print(find_center(connections))

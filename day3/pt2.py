# reads grid from file and returns the grid as a 2D list
def read_grid(filename: str) -> list:
    grid = []
    temp_grid = []
    file = open(filename, 'r')
    temp_grid = file.read().split('\n')
    file.close()
    temp_grid.pop(len(temp_grid)-1) # get rid of trailing new line
    for str in temp_grid:
        grid.append(list(str))
    return grid

grid = read_grid("data/data.txt")
num_squares: int = 0

def is_tree(grid: list, loc: list) -> bool:
    return grid[loc[0]][loc[1]] == '#'

def is_valid_loc(grid: list, loc: list) -> bool:
    return loc[0] < len(grid) and loc[1] < len(grid[loc[0]])\
    and loc[0] >= 0 and loc[1] >= 0

# counts rotated squares with (r, c) as the top left corner (top left if a non-rotated square)
def count_rotated_squares(grid: list, r: int, c: int, side_len: int) -> int:
    dist_down = 0 # height diff between top right corner and top left corner
    dist_right = side_len # length diff between top right corner and top left corner
    count: int = 0

    # check until rotated 90 deg CW
    while (dist_right > 0):
        right: list = [r+dist_down, c+dist_right]
        left: list = [r+dist_right, c-dist_down]
        bottom: list = [left[0]+dist_down, left[1]+dist_right]

        # check if valid coordinate set and if square
        if is_valid_loc(grid, right) and is_valid_loc(grid, left) and is_valid_loc(grid, bottom) \
        and is_tree(grid, right) and is_tree(grid, left) and is_tree(grid, bottom):
            count+=1

        # rotate coordinates
        dist_down+=1
        dist_right-=1
    return count

# counts all squares in grid with (c, r) as the top point (top right if on same row)
def count_squares_from(grid: list, r: int, c: int) -> int:
    count = 0
    # count to maximum possible side length
    for i in range(1, 2*(len(grid))):
        count += count_rotated_squares(grid, r, c, i)
    return count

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

# count squares in grid by counting squares from every '#'
grid = read_grid("data/data.txt")
num_squares: int = 0
for row in range(len(grid)-1):
    for col in range(len(grid[row])-1):
        if is_tree(grid, [row, col]):
            num_squares += count_squares_from(grid, row, col)

print(num_squares)

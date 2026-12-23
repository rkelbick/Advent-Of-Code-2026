def is_tree(grid: list, loc: list) -> bool:
    return grid[loc[0]][loc[1]] == '#'

def is_valid_loc(grid: list, loc: list) -> bool:
    return loc[0] < len(grid) and loc[1] < len(grid[loc[0]])

# grid[r+side_len][c] == '#' and grid[r][c+side_len] == '#' and grid[r+side_len][c+side_len] == '#'
def check_if_perfect_square(grid: list, r: int, c: int, side_len: int) -> bool:
    return is_tree(grid, [r+side_len, c]) and is_tree(grid, [r, c+side_len]) and is_tree(grid, [r+side_len, c+side_len])

def count_rotated_squares(grid: list, r: int, c: int, side_len: int) -> int:
    top: list = [r, c]
    right: list = [r+1, c+side_len+1]
    left: list = [r+side_len-1, c+1]
    bottom: list = [r+side_len, c+side_len-1]
    count: int = 0

    # check until rotated 90 deg CW
    while (left[0] > top[0] and left[1] < top[1]):
        # check if valid coordinate set
        if not is_valid_loc(grid, right) or not is_valid_loc(grid, left) or not is_valid_loc(grid, bottom):
            continue

        # check if is a rotated square
        if is_tree(grid, right) and is_tree(grid, left) and is_tree(grid, bottom):
            count+=1

        # rotate coordinates
        right[0]+=1 # down
        right[1]+=1 # right
        left[0]-=1 # up
        left[1]+=1 # right
        bottom[0]+=1 # down
        bottom[1]-=1 # left
    return count

# counts all squares in grid with (c, r) as the top point (top right if on same row)
def count_squares_from(grid: list, r: int, c: int) -> int:
    count = 0
    # count from corner to maximum possible side length
    for i in range(1, min(len(grid)-r, len(grid[r])-c)):
        count += check_if_perfect_square(grid, r, c, i)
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
grid = read_grid("data/test.txt")
num_squares: int = 0
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == '#':
            num_squares += count_squares_from(grid, row, col)

print(num_squares)

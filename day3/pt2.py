def is_tree(grid: list, loc: tuple) -> bool:
    return grid[loc[0]][loc[1]] == '#'

# grid[r+side_len][c] == '#' and grid[r][c+side_len] == '#' and grid[r+side_len][c+side_len] == '#'
def check_if_perfect_square(grid: list, r: int, c: int, side_len: int) -> bool:
    return is_tree(grid, (r+side_len, c)) and is_tree(grid, (r, c+side_len)) and is_tree(grid, (r+side_len, c+side_len))


def count_rotated_squares(grid: list, r: int, c: int, side_len: int) -> int:
    original_top_left = [r, c]
    top_left: list = original_top_left
    top_right: list = [r, c+side_len]
    bottom_left: list = [r+side_len, c]
    bottom_right: list = [r+side_len, c+side_len]

    # check until rotated 90 deg CW
    while (top_right != (r, c)):
        # rotate coordinates
        top_left[0]-=1
        top_left[1]+=1
        top_right[0]+=1
        top_right[1]+=1
        bottom_left[0]-=1
        bottom_left[1]-=1
        bottom_right[0]+=1
        bottom_right[1]-=1

        # shift so top is in original spot






# counts all squares in grid with (c, r) as the top point (top right if on same row)
def count_squares_from(grid: list, r: int, c: int) -> int:
    count = 0
    # count from corner to maximum possible side length
    for i in range(1, min(len(grid)-r, len(grid[r])-c)):
        # non-rotated squares
        count += check_if_perfect_square(grid, r, c, i)
    return count

"""
        # not-rotated diamonds with top and bottom corner in same column
        if r+(2*i) < len(grid) and grid[r+i][c-i] == '#' and grid[r+i][c+i] == '#' and grid[r+(2*i)][c] == '#':
            count += 1
"""
        # rotate square in increments until 90 deg CCW
        # row = r+i+1
        # col = c+i-1
        # while (row < len(grid) and col )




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

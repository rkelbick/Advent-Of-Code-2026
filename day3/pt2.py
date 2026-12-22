# counts all squares in grid with (c, r) as the top point (top right if on same row)
def count_squares_from(grid: list, r: int, c: int) -> int:
    count = 0
    for i in range(1, min(len(grid)-r, len(grid[r])-c)):
        # non-rotated squares
        if grid[r+i][c] == '#' and grid[r][c+i] == '#' and grid[r+i][c+i] == '#':
            count+=1

        # not-rotated diamonds
        if r+(2*i) < len(grid) and grid[r+i][c-i] == '#' and grid[r+i][c+i] == '#' and grid[r+(2*i)][c] == '#':
            count += 1

        # slanted diamonds (bottom 1 to the left of top)
        # top and bottom can be offset by more than one*******
        # if r+(2*i) < len(grid) and grid[r+i][c-i] == '#' and grid[r+i][c+i] == '#' and grid[r+(2*i)][c] == '#':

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

grid = read_grid("data/test.txt")
num_squares: int = 0
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == '#':
            num_squares += count_squares_from(grid, row, col)

print(num_squares)

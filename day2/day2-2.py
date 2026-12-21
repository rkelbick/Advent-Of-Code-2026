from enum import IntEnum

# roygbv
class Colors(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5
    NUM_COLORS = 6

def color_dist(curr_color: int, next_color: int) -> int:
    dist = next_color - curr_color
    if dist < 0:
        dist += Colors.NUM_COLORS
    return dist

# hashmap to store counts of colors
counts:dict = {}

file = open("data/day2-2.txt", 'r')

# count number of each color and store in counts
for c in file.read().strip():
    match c:
        case 'r':
            counts[Colors.RED] = counts.get(Colors.RED, 0)+1
        case 'o':
            counts[Colors.ORANGE] = counts.get(Colors.ORANGE, 0)+1
        case 'y':
            counts[Colors.YELLOW] = counts.get(Colors.YELLOW, 0)+1
        case 'g':
            counts[Colors.GREEN] = counts.get(Colors.GREEN, 0)+1
        case 'b':
            counts[Colors.BLUE] = counts.get(Colors.BLUE, 0)+1
        case 'v':
            counts[Colors.VIOLET] = counts.get(Colors.VIOLET, 0)+1

file.close()

# list of colors not-yet used
available_colors: list = []
for color in counts.keys():
    available_colors.append(color)

# start on RED (handle RED case outside of loop)
prev_color = Colors.RED
max_dist: int = counts[prev_color]*Colors.NUM_COLORS
if Colors.RED in available_colors:
    available_colors.pop(available_colors.index(prev_color))

while len(available_colors) > 0:
    # find the next color
    next_color = Colors((prev_color+Colors.NUM_COLORS-1) % Colors.NUM_COLORS)

    # handle if next_color is not available
    while next_color not in available_colors:
        if next_color is Colors.RED:
            next_color = Colors.VIOLET
        else:
            next_color-=1

    # add distance to max_dist
    max_dist += color_dist(prev_color, next_color) + (counts[next_color]-1)*Colors.NUM_COLORS

    # update prev_color
    prev_color = next_color
    available_colors.pop(available_colors.index(prev_color))

print(max_dist)

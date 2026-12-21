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

# total distance traveled
total_dist = 0

# starting position
prev_pos = Colors.RED

file = open("data/day2-1.txt", 'r')
for c in file.read().strip():

    # find color of next waypoint
    next_pos = Colors.NUM_COLORS
    match c:
        case 'r':
            next_pos = Colors.RED
        case 'o':
            next_pos = Colors.ORANGE
        case 'y':
            next_pos = Colors.YELLOW
        case 'g':
            next_pos = Colors.GREEN
        case 'b':
            next_pos = Colors.BLUE
        case 'v':
            next_pos = Colors.VIOLET

    # compute distance to next waypoint
    dist = next_pos - prev_pos
    if dist <=0:
        dist += Colors.NUM_COLORS

    # add distance to total distance
    total_dist += dist

    # update prev_pos
    prev_pos = next_pos

file.close()

print(total_dist)

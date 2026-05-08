# Lab 8 - Min Max Algorithm
# Changed Variables

import math

def game(level, pos, turn, values, depth):

    # Base Case
    if level == depth:
        return values[pos]

    # Max Player
    if turn:
        return max(
            game(level + 1, pos * 2, False, values, depth),
            game(level + 1, pos * 2 + 1, False, values, depth)
        )

    # Min Player
    else:
        return min(
            game(level + 1, pos * 2, True, values, depth),
            game(level + 1, pos * 2 + 1, True, values, depth)
        )

# Data
values = [4, 7, 2, 9, 5, 1, 8, 6]

# Depth
depth = math.log(len(values), 2)

# Result
answer = game(0, 0, True, values, depth)

print("Best Value:", answer)
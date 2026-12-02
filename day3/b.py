import sys

with open(sys.argv[1]) as f:
    moves = f.read().strip()

step = {"^": (0, 1), "v": (0, -1), ">": (1, 0), "<": (-1, 0)}
santa = robosanta = (0, 0)
visited = {(0, 0)}
for turn, move in enumerate(moves):
    x, y = santa if turn % 2 == 0 else robosanta
    dx, dy = step[move]
    x, y = x + dx, y + dy
    visited.add((x, y))
    if turn % 2 == 0:
        santa = (x, y)
    else:
        robosanta = (x, y)
print(len(visited))

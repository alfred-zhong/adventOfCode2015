import sys

with open(sys.argv[1]) as f:
    moves = f.read().strip()

step = {"^": (0, 1), "v": (0, -1), ">": (1, 0), "<": (-1, 0)}
x = y = 0
visited = {(x, y)}
for move in moves:
    dx, dy = step[move]
    x, y = x + dx, y + dy
    visited.add((x, y))
print(len(visited))

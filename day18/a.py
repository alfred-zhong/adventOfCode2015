import sys

with open(sys.argv[1]) as f:
    grid = [[c == "#" for c in line.strip()] for line in f if line.strip()]

size = len(grid)
steps = int(sys.argv[2]) if len(sys.argv) > 2 else 100


def neighbors(grid, x, y):
    return sum(
        grid[y + dy][x + dx]
        for dy in (-1, 0, 1)
        for dx in (-1, 0, 1)
        if (dx or dy) and 0 <= y + dy < size and 0 <= x + dx < size
    )


for _ in range(steps):
    new = [[False] * size for _ in range(size)]
    for y in range(size):
        for x in range(size):
            around = neighbors(grid, x, y)
            new[y][x] = around == 3 or (grid[y][x] and around == 2)
    grid = new

print(sum(sum(row) for row in grid))

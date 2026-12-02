import sys

with open(sys.argv[1]) as f:
    instructions = f.read().strip().splitlines()

grid = [[False] * 1000 for _ in range(1000)]

for line in instructions:
    words = line.split()
    if words[0] == "toggle":
        action = "toggle"
        x1, y1 = map(int, words[1].split(","))
        x2, y2 = map(int, words[3].split(","))
    else:
        action = f"{words[0]} {words[1]}"
        x1, y1 = map(int, words[2].split(","))
        x2, y2 = map(int, words[4].split(","))

    for y in range(y1, y2 + 1):
        row = grid[y]
        for x in range(x1, x2 + 1):
            if action == "toggle":
                row[x] = not row[x]
            elif action == "turn on":
                row[x] = True
            else:
                row[x] = False

print(sum(sum(row) for row in grid))

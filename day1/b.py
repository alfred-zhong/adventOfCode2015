import sys

with open(sys.argv[1]) as f:
    instructions = f.read().strip()

floor = 0
for position, step in enumerate(instructions, start=1):
    floor += 1 if step == "(" else -1
    if floor == -1:
        print(position)
        break

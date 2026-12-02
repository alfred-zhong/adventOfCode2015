import sys

with open(sys.argv[1]) as f:
    boxes = [list(map(int, line.split("x"))) for line in f]

paper = 0
for l, w, h in boxes:
    sides = sorted((l * w, w * h, h * l))
    paper += 2 * sum(sides) + sides[0]
print(paper)

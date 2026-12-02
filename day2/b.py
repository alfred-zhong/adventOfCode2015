import sys

with open(sys.argv[1]) as f:
    boxes = [list(map(int, line.split("x"))) for line in f]

ribbon = 0
for l, w, h in boxes:
    a, b, _ = sorted((l, w, h))
    ribbon += 2 * (a + b) + l * w * h
print(ribbon)

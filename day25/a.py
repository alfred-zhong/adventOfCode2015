import sys

with open(sys.argv[1]) as f:
    text = f.read()

import re

row, column = map(int, re.findall(r"\d+", text)[:2]) if "row" in text else (0, 0)
if not row:
    row, column = map(int, sys.argv[2:4])

index = (row + column - 2) * (row + column - 1) // 2 + column

code = 20151125
for _ in range(index - 1):
    code = code * 252533 % 33554393
print(code)

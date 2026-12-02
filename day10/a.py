import itertools
import sys

with open(sys.argv[1]) as f:
    digits = f.read().strip()

for _ in range(40):
    digits = "".join(
        f"{len(list(run))}{digit}" for digit, run in itertools.groupby(digits)
    )
print(len(digits))

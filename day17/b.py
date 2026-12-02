import sys
from itertools import combinations

with open(sys.argv[1]) as f:
    containers = list(map(int, f.read().split()))

target = int(sys.argv[2]) if len(sys.argv) > 2 else 150

for size in range(1, len(containers) + 1):
    ways = sum(
        1 for combo in combinations(containers, size) if sum(combo) == target
    )
    if ways:
        print(ways)
        break

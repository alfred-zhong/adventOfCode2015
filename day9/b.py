import itertools
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

distances = {}
places = set()
for line in lines:
    left, dist = line.split(" = ")
    a, b = left.split(" to ")
    distances[a, b] = distances[b, a] = int(dist)
    places |= {a, b}

best = max(
    sum(distances[route[i], route[i + 1]] for i in range(len(route) - 1))
    for route in itertools.permutations(places)
)
print(best)

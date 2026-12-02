import itertools
import re
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

ingredients = [
    list(map(int, re.findall(r"-?\d+", line))) for line in lines
]

best = 0
for split in itertools.product(range(101), repeat=len(ingredients) - 1):
    if sum(split) > 100:
        continue
    spoons = split + (100 - sum(split),)
    calories = sum(
        spoons[i] * ingredient[4] for i, ingredient in enumerate(ingredients)
    )
    if calories != 500:
        continue
    score = 1
    for property_index in range(4):
        total = sum(
            spoons[i] * ingredient[property_index]
            for i, ingredient in enumerate(ingredients)
        )
        score *= max(0, total)
    best = max(best, score)
print(best)

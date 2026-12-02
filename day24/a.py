import itertools
import sys
from functools import lru_cache

with open(sys.argv[1]) as f:
    weights = [int(w) for w in f.read().split()]

groups = int(sys.argv[2]) if len(sys.argv) > 2 else 3
target = sum(weights) // groups


@lru_cache(maxsize=None)
def can_split(items, k):
    items = list(items)
    if k == 1:
        return sum(items) == target

    def search(start, remaining, chosen):
        if remaining == 0:
            rest = [w for i, w in enumerate(items) if i not in chosen]
            return can_split(tuple(sorted(rest, reverse=True)), k - 1)
        if start >= len(items):
            return False
        for i in range(start, len(items)):
            if items[i] > remaining:
                continue
            chosen.add(i)
            if search(i + 1, remaining - items[i], chosen):
                return True
            chosen.discard(i)
        return False

    return search(0, target, set())


for size in range(1, len(weights) + 1):
    candidates = []
    for combo in itertools.combinations(weights, size):
        if sum(combo) == target:
            quantum = 1
            for w in combo:
                quantum *= w
            candidates.append((quantum, combo))
    candidates.sort()

    for quantum, combo in candidates:
        rest = list(weights)
        for w in combo:
            rest.remove(w)
        if can_split(tuple(sorted(rest, reverse=True)), groups - 1):
            print(quantum)
            sys.exit(0)

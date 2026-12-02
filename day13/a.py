import itertools
import re
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

happiness = {}
people = set()
for line in lines:
    m = re.match(
        r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.", line
    )
    who, sign, amount, other = m.groups()
    happiness[who, other] = int(amount) * (1 if sign == "gain" else -1)
    people |= {who, other}


def score(seating):
    return sum(
        happiness[person, seating[(i + 1) % len(seating)]]
        + happiness[seating[(i + 1) % len(seating)], person]
        for i, person in enumerate(seating)
    )


first, *rest = people
print(max(score((first,) + perm) for perm in itertools.permutations(rest)))

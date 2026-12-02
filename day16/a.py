import re
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

target = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

for line in lines:
    number, rest = line.split(": ", 1)
    facts = dict(
        (name, int(value))
        for name, value in re.findall(r"(\w+): (\d+)", rest)
    )
    if all(target[name] == value for name, value in facts.items()):
        print(number.split()[1])
        break

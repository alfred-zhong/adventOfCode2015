import random
import sys

with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f if line.strip()]

molecule = lines[-1]
rules = [tuple(line.split(" => "))[::-1] for line in lines[:-1]]
rules.sort(key=lambda rule: -len(rule[0]))

rng = random.Random(2015)
while True:
    current, steps = molecule, 0
    while current != "e":
        matches = []
        for target, source in rules:
            start = 0
            while True:
                index = current.find(target, start)
                if index == -1:
                    break
                matches.append((index, target, source))
                start = index + 1
        if not matches:
            break
        index, target, source = rng.choice(matches)
        current = current[:index] + source + current[index + len(target):]
        steps += 1
    if current == "e":
        print(steps)
        break

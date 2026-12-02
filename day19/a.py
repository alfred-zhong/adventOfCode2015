import sys

with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f if line.strip()]

replacements = []
molecule = lines[-1]
for line in lines[:-1]:
    source, target = line.split(" => ")
    replacements.append((source, target))

results = set()
for source, target in replacements:
    start = 0
    while True:
        index = molecule.find(source, start)
        if index == -1:
            break
        results.add(molecule[:index] + target + molecule[index + len(source):])
        start = index + 1

print(len(results))

import sys
from functools import cache

with open(sys.argv[1]) as f:
    instructions = f.read().strip().splitlines()

circuit = {}
for line in instructions:
    source, target = line.split(" -> ")
    circuit[target] = source.split()


@cache
def signal(wire):
    if wire.isdigit():
        return int(wire)
    parts = circuit[wire]
    if len(parts) == 1:
        return signal(parts[0])
    if len(parts) == 2:
        return ~signal(parts[1]) & 0xFFFF
    left, op, right = parts
    if op == "AND":
        return signal(left) & signal(right)
    if op == "OR":
        return signal(left) | signal(right)
    if op == "LSHIFT":
        return (signal(left) << int(right)) & 0xFFFF
    return signal(left) >> int(right)


first = signal("a")
signal.cache_clear()
circuit["b"] = [str(first)]
print(signal("a"))

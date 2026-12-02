import json
import sys

with open(sys.argv[1]) as f:
    document = json.load(f)


def total(value):
    if isinstance(value, int):
        return value
    if isinstance(value, list):
        return sum(total(item) for item in value)
    if isinstance(value, dict):
        return sum(total(item) for item in value.values())
    return 0


print(total(document))

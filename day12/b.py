import json
import sys

with open(sys.argv[1]) as f:
    documents = [json.loads(line) for line in f if line.strip()]


def total(value):
    if isinstance(value, int):
        return value
    if isinstance(value, list):
        return sum(total(item) for item in value)
    if isinstance(value, dict):
        if "red" in value.values():
            return 0
        return sum(total(item) for item in value.values())
    return 0


print(sum(total(document) for document in documents))

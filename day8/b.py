import json
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

code = sum(len(line) for line in lines)
encoded = sum(len(json.dumps(line)) for line in lines)
print(encoded - code)

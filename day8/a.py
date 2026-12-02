import ast
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

code = sum(len(line) for line in lines)
memory = sum(len(ast.literal_eval(line)) for line in lines)
print(code - memory)

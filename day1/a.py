import sys

with open(sys.argv[1]) as f:
    instructions = f.read().strip()

print(instructions.count("(") - instructions.count(")"))

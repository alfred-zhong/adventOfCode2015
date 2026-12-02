import sys

register = sys.argv[2] if len(sys.argv) > 2 else "b"

with open(sys.argv[1]) as f:
    program = [line.strip().replace(",", "").split() for line in f if line.strip()]

registers = {"a": 0, "b": 0}
pointer = 0
while pointer < len(program):
    instruction = program[pointer]
    op = instruction[0]
    if op == "hlf":
        registers[instruction[1]] //= 2
    elif op == "tpl":
        registers[instruction[1]] *= 3
    elif op == "inc":
        registers[instruction[1]] += 1
    elif op == "jmp":
        pointer += int(instruction[1])
        continue
    elif op == "jie":
        if registers[instruction[1]] % 2 == 0:
            pointer += int(instruction[2])
            continue
    elif op == "jio":
        if registers[instruction[1]] == 1:
            pointer += int(instruction[2])
            continue
    pointer += 1

print(registers[register])

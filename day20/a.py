import sys

target = int(open(sys.argv[1]).read().strip())

limit = target // 10 + 1
presents = [0] * (limit + 1)
for elf in range(1, limit + 1):
    for house in range(elf, limit + 1, elf):
        presents[house] += 10 * elf

print(next(house for house, total in enumerate(presents) if total >= target))

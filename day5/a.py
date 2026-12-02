import re
import sys

with open(sys.argv[1]) as f:
    strings = f.read().split()


def is_nice(s):
    if len(re.findall(r"[aeiou]", s)) < 3:
        return False
    if not re.search(r"(.)\1", s):
        return False
    return not re.search(r"ab|cd|pq|xy", s)


print(sum(is_nice(s) for s in strings))

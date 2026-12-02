import re
import sys

with open(sys.argv[1]) as f:
    strings = f.read().split()


def is_nice(s):
    if not re.search(r"(..).*\1", s):
        return False
    return bool(re.search(r"(.).\1", s))


print(sum(is_nice(s) for s in strings))

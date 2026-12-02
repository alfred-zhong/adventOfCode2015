import hashlib
import itertools
import sys

with open(sys.argv[1]) as f:
    key = f.read().strip()

for n in itertools.count(1):
    if hashlib.md5(f"{key}{n}".encode()).hexdigest().startswith("000000"):
        print(n)
        break

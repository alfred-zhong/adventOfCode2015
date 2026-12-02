import re
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

reindeer = []
for line in lines:
    m = re.match(
        r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\.",
        line,
    )
    name, speed, fly, rest = m.groups()
    reindeer.append((int(speed), int(fly), int(rest)))

print(
    max(
        speed * (fly * (2503 // (fly + rest)) + min(fly, 2503 % (fly + rest)))
        for speed, fly, rest in reindeer
    )
)

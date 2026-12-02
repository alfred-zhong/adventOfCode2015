import re
import sys

with open(sys.argv[1]) as f:
    lines = f.read().strip().splitlines()

seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 2503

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
        speed * (fly * (seconds // (fly + rest)) + min(fly, seconds % (fly + rest)))
        for speed, fly, rest in reindeer
    )
)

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

seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 2503

distance = [0] * len(reindeer)
points = [0] * len(reindeer)
for second in range(seconds):
    for i, (speed, fly, rest) in enumerate(reindeer):
        if second % (fly + rest) < fly:
            distance[i] += speed
    leader = max(distance)
    for i, d in enumerate(distance):
        if d == leader:
            points[i] += 1

print(max(points))

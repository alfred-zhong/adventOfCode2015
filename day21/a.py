import itertools
import sys

with open(sys.argv[1]) as f:
    boss = dict(line.strip().split(": ") for line in f if line.strip())
boss = {k: int(v) for k, v in boss.items()}

weapons = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
armor = [(0, 0, 0), (13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
rings = [
    (0, 0, 0),
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3),
]


def wins(weapon, armour, ring_pair):
    cost = weapon[0] + armour[0] + ring_pair[0][0] + ring_pair[1][0]
    damage = weapon[1] + armour[1] + ring_pair[0][1] + ring_pair[1][1]
    defence = weapon[2] + armour[2] + ring_pair[0][2] + ring_pair[1][2]
    boss_hp = boss["Hit Points"]
    player_hp = 100
    while True:
        boss_hp -= max(1, damage - boss["Armor"])
        if boss_hp <= 0:
            return cost, True
        player_hp -= max(1, boss["Damage"] - defence)
        if player_hp <= 0:
            return cost, False


best = None
for w, a in itertools.product(weapons, armor):
    for r1, r2 in itertools.combinations_with_replacement(range(len(rings)), 2):
        if r1 == r2 and r1 != 0:
            continue
        cost, won = wins(w, a, (rings[r1], rings[r2]))
        if won and (best is None or cost < best):
            best = cost
print(best)

import heapq
import sys

with open(sys.argv[1]) as f:
    boss = dict(line.strip().split(": ") for line in f if line.strip())
boss_hp = int(boss["Hit Points"])
boss_damage = int(boss["Damage"])

SPELLS = [
    ("magic missile", 53),
    ("drain", 73),
    ("shield", 113),
    ("poison", 173),
    ("recharge", 229),
]


def solve(hard):
    start = (50, 500, boss_hp, 0, 0, 0)
    best = {start: 0}
    queue = [(0, start)]
    answer = None

    while queue:
        spent, state = heapq.heappop(queue)
        if answer is not None and spent >= answer:
            break
        hp, mana, hp_boss, shield, poison, recharge = state
        if best.get(state, 10**9) < spent:
            continue

        if hard:
            hp -= 1
            if hp <= 0:
                continue
        if poison:
            hp_boss -= 3
            if hp_boss <= 0:
                answer = spent if answer is None else min(answer, spent)
                continue
        if recharge:
            mana += 101
        shield, poison, recharge = max(0, shield - 1), max(0, poison - 1), max(0, recharge - 1)

        for name, cost in SPELLS:
            if cost > mana:
                continue
            if (name == "shield" and shield) or (name == "poison" and poison) or (name == "recharge" and recharge):
                continue

            next_mana, next_hp, next_boss_hp = mana - cost, hp, hp_boss
            next_shield, next_poison, next_recharge = shield, poison, recharge
            if name == "magic missile":
                next_boss_hp -= 4
            elif name == "drain":
                next_boss_hp -= 2
                next_hp += 2
            elif name == "shield":
                next_shield = 6
            elif name == "poison":
                next_poison = 6
            else:
                next_recharge = 5

            total = spent + cost
            if next_boss_hp <= 0:
                answer = total if answer is None else min(answer, total)
                continue

            if next_poison:
                next_boss_hp -= 3
                if next_boss_hp <= 0:
                    answer = total if answer is None else min(answer, total)
                    continue
            if next_recharge:
                next_mana += 101
            armor = 7 if next_shield else 0
            next_hp -= max(1, boss_damage - armor)
            if next_hp <= 0:
                continue
            state_after = (
                next_hp,
                next_mana,
                next_boss_hp,
                max(0, next_shield - 1),
                max(0, next_poison - 1),
                max(0, next_recharge - 1),
            )
            if total < best.get(state_after, 10**9):
                best[state_after] = total
                heapq.heappush(queue, (total, state_after))

    return answer


print(solve(hard=False))

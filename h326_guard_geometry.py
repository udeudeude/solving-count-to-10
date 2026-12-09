"""H326: pointwise forced-play-safe pair certificate across STANDARD 4/5/6.

Exactly one current target copy has been publicly spent; two remain.
One publicly nominated seat may claim its target. Any *other* seat may
claim only with both surviving copies. All other seats abstain. If every
active seat has at least two cards, abstention is always physically
possible: a singleton target holder must have a different card.

This guarantees <=1 target play on that round for EVERY private allocation.
Uniform-slot rates are a mathematical null, not the policy-conditioned prior.
"""
from itertools import combinations
from math import comb

SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}


def action_target(copies, hand_size, owner, seat):
    if not 0 <= copies <= 2 or not 0 <= seat:
        raise ValueError("invalid target allocation")
    if copies > hand_size:
        raise ValueError("impossible private rank multiplicity")
    if copies and (seat == owner or copies == 2):
        return True
    assert copies == 0 or hand_size >= 2
    return False


def enumerate_stage(sizes, owner):
    if len(sizes) not in SIZES or min(sizes) < 2 or not 0 <= owner < len(sizes):
        raise ValueError("all active seat hands must contain >=2 cards")
    slots = [seat for seat, qty in enumerate(sizes) for _ in range(qty)]
    baseline = certified = rescued = collisions = total = 0
    for a, b in combinations(range(len(slots)), 2):
        holders = (slots[a], slots[b])
        copies = [holders.count(s) for s in range(len(sizes))]
        ordinary = int(copies[owner] > 0)
        claimants = [s for s, c in enumerate(copies)
                     if action_target(c, sizes[s], owner, s)]
        total += 1
        baseline += ordinary
        certified += int(len(claimants) == 1)
        rescued += int(not ordinary and len(claimants) == 1)
        collisions += int(len(claimants) > 1)
        assert len(claimants) <= 1
    n = len(slots)
    independent = (comb(n, 2) - comb(n - sizes[owner], 2)
                   + sum(comb(sizes[s], 2)
                         for s in range(len(sizes)) if s != owner))
    assert certified == independent and collisions == 0
    return baseline, certified, rescued, collisions, total


def verify():
    rows = []
    for players, initial in SIZES.items():
        # A target copy can only have been spent after an actual prior round.
        # Stop before any active hand drops below 2 cards.
        for previous_rounds in range(1, min(initial) - 1):
            sizes = tuple(s - previous_rounds for s in initial)
            for owner in range(players):
                row = (players, previous_rounds, owner,
                       *enumerate_stage(sizes, owner))
                rows.append(row)
    assert next(row for row in rows if row[:3] == (4, 1, 0))[3:] == (154, 205, 51, 0, 325)
    assert next(row for row in rows if row[:3] == (5, 1, 0))[3:] == (110, 150, 40, 0, 300)
    assert next(row for row in rows if row[:3] == (6, 1, 0))[3:] == (86, 116, 30, 0, 276)
    assert next(row for row in rows if row[:3] == (6, 2, 0))[3:] == (48, 63, 15, 0, 153)
    assert len(rows) == 58
    return rows


if __name__ == "__main__":
    for row in verify():
        print("H326_EXACT", *row, flush=True)

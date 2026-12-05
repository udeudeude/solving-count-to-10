"""Slow, independent literal-physical-copy audit of conditional ceilings.

All individual remaining card copies are identified by integer positions.
Enumerates choose-two labeled allocations seat by seat; uses a new two-round
scorer and no weighted-binomial recursion or other terminal-scorer imports.
Only outside audit, never a playing policy.
"""
from collections import Counter
from itertools import combinations, product
from indistinguishable_terminal_worlds import WITNESSES


def literal_audit(players):
    focal = WITNESSES[players][0][0]
    pool = [v for h in WITNESSES[players][0][1:] for v in h]
    stats = Counter()
    pairs = [focal]

    def win(bits):
        counts = [0] * 11
        for seat in range(players):
            counts[pairs[seat][bits[seat]]] += 1
        target = 3
        while target <= 10 and counts[target] == 1:
            target += 1
        if target > 10:
            return True
        counts = [0] * 11
        for seat in range(players):
            counts[pairs[seat][1-bits[seat]]] += 1
        while target <= 10 and counts[target] == 1:
            target += 1
        return target > 10

    def visit(remaining):
        if not remaining:
            possible = {bits[0] for bits in
                        product((0, 1), repeat=players) if win(bits)}
            key = ("none" if not possible else "both" if len(possible) == 2
                   else "only_" + str(next(iter(possible))))
            stats[key] += 1
            return
        for a, b in combinations(remaining, 2):
            pairs.append((pool[a], pool[b]))
            visit(tuple(x for x in remaining if x != a and x != b))
            pairs.pop()

    visit(tuple(range(len(pool))))
    return dict(stats)


if __name__ == "__main__":
    expected = {
        5: {"only_0": 432, "only_1": 432, "both": 144, "none": 1512},
        6: {"only_0": 25920, "only_1": 25920,
            "both": 32400, "none": 29160},
    }
    for n in (5, 6):
        found = literal_audit(n)
        assert found == expected[n], (n, found)
        print("INDEPENDENT_LITERAL_COPIES", n, found, "PASS", flush=True)

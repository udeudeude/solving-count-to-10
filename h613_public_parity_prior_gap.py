"""H613: exact source-conditioned parity value under RANDOM exposed copy prior.

Restricted original physical one-shot slot model, not original champion policy
posterior, not real-game win rate. All FOUR/FIVE/SIX ranks equally tripled.
"""
import json
from itertools import combinations
from math import comb


def capacities(n, source):
    if n not in (4, 5, 6) or not 0 <= source < n:
        raise ValueError("only primary original STANDARD players")
    slots = [8, 8, 7, 7] if n == 4 else [30 // n] * n
    slots[source] -= 1
    assert sum(slots) == 29
    return slots


def theoretical_score(slots, mask):
    a = sum(x for seat, x in enumerate(slots) if mask >> seat & 1)
    within = sum(comb(x, 2) for x in slots)
    return a * (29 - a) + within


def h609_parity(n, target):
    # Actual H609 public parity phase at penultimate, for target 1..10.
    return sum((1 << seat) for seat in range(n)
               if (seat + target + {4: 5, 5: 4, 6: 3}[n]) % 2 == 0)


def exact(n, source, target):
    if not 1 <= target <= 10:
        raise ValueError("original physical rank")
    slots = capacities(n, source)
    scores = [theoretical_score(slots, mask) for mask in range(1 << n)]
    best = max(scores)
    mask = h609_parity(n, target)
    observed = scores[mask]
    return dict(players=n, source=source, target=target, baseline=observed,
                maximum=best, gap=best-observed, denominator=comb(29, 2),
                strictly_positive_gap=best>observed,
                model="one UNIFORMLY EXPOSED physical original copy; two remaining random slots; private two-copy certificate; no policy conditioning")


def all_values():
    data = {str(n): [exact(n, source, target)
                     for source in range(n) for target in (1, 2)]
            for n in (4, 5, 6)}
    assert all(x["gap"] == 0 for x in data["4"] + data["6"])
    assert [(x["source"], x["gap"]) for x in data["5"] if x["target"] == 1] == [
        (0, 0), (1, 6), (2, 0), (3, 6), (4, 0)]
    for n in data:
        assert all(x["denominator"] == 406 for x in data[n])
    return data


if __name__ == "__main__":
    print("H613_COMPLETE " + json.dumps(all_values(), sort_keys=True), flush=True)

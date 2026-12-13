"""Outcome-gated proof attack: adversarially synthesize H579-certificate stress deals.

OFFLINE full-information research ONLY; not a playable player strategy.
Novel test: optimize the NUMBER of admissible full-game Hall-compliant
chronological partitions for the first few balanced representative allocations.
This targets mandatory filler constraints, unlike H565's universally
non-obstructing counting-only bound. No inference of deal impossibility
from failure of a finite prefix of representative assignments.

Reproduce:
  python campaign_adversarial_backbone.py --players 5 --seed 20579056682 --steps 4000
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import exp
from random import Random
import json


FIVE_STRESS_WITNESS = (
    (1, 5, 5, 6, 9, 10),
    (3, 4, 8, 9, 10, 10),
    (1, 2, 4, 4, 7, 7),
    (1, 5, 6, 6, 8, 9),
    (2, 2, 3, 3, 7, 8),
)


def physical(hands):
    n = len(hands)
    sizes = (8, 8, 7, 7) if n == 4 else (6,) * 5
    return n in (4, 5) and tuple(map(len, hands)) == sizes and (
        Counter(v for h in hands for v in h)
        == Counter({v: 3 for v in range(1, 11)}))


@lru_cache(None)
def cut_timetables(n):
    return tuple(tuple(sum(c < rank for c in cs) for rank in range(1, 11))
                 for cs in combinations(range(1, 10), 10 - n))


def representatives(hands, max_reps=4):
    """Independently enumerate deterministic balanced rank-to-seat owners."""
    n = len(hands)
    assert physical(hands)
    available = [tuple(p for p, h in enumerate(hands) if v in h)
                 for v in range(1, 11)]
    order = sorted(range(10), key=lambda r: (len(available[r]), r))
    low = [len(h)//3 for h in hands]
    high = [(len(h)+2)//3 for h in hands]
    assigned = [-1]*10
    counts = [0]*n
    emitted = 0

    def dfs(i):
        nonlocal emitted
        if emitted >= max_reps:
            return
        if i == 10:
            if all(low[p] <= counts[p] <= high[p] for p in range(n)):
                emitted += 1
                yield tuple(assigned)
            return
        r = order[i]
        for p in available[r]:
            if counts[p] >= high[p]:
                continue
            counts[p] += 1
            assigned[r] = p
            if all(counts[j] + (9-i) >= low[j] for j in range(n)):
                yield from dfs(i+1)
            counts[p] -= 1

    yield from dfs(0)


def admissible_independently(hands, owners, times):
    """Necessary/sufficient within the H579 reserved-counting-event family."""
    occupied = [set() for _ in hands]
    for r, p in enumerate(owners):
        t = times[r]
        if t in occupied[p]:
            return False
        occupied[p].add(t)
    for p, hand in enumerate(hands):
        remainder = Counter(hand)
        for r, owner in enumerate(owners, 1):
            if p == owner:
                remainder[r] -= 1
        if any(c < 0 for c in remainder.values()):
            raise AssertionError("representative not actually held")
        forbidden = {times[r-1] for r in remainder.elements()}
        if len(forbidden) == 1 and next(iter(forbidden)) not in occupied[p]:
            return False
    return True


def first_cut_counts(hands, k=3):
    counts = []
    for owner in representatives(hands, k):
        counts.append(sum(admissible_independently(hands, owner, tt)
                          for tt in cut_timetables(len(hands))))
    return counts + [126]*(k-len(counts))



def full_certificate_count(hands):
    """Count ALL balanced-representative/cut certificates, not a biased prefix."""
    return sum(admissible_independently(hands, owner, tt)
               for owner in representatives(hands, 1000000)
               for tt in cut_timetables(len(hands)))



def first_success_index(hands, cap=200):
    for i, owner in enumerate(representatives(hands, cap), 1):
        if any(admissible_independently(hands, owner, tt)
               for tt in cut_timetables(len(hands))):
            return i
    return None


def objective(v):
    # Weight first 3 failures lexicographically. This is a heuristic, NOT
    # a certificate of impossibility after exhausting k representatives.
    assert len(v) == 3
    return 10000*v[0] + 100*v[1] + v[2]


def original_deal(n, seed):
    deck = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::n] for i in range(n)]


def stress_search(n=5, seed=20579056682, steps=4000):
    rng = Random(seed+3112)
    hands = original_deal(n, seed)
    old = first_cut_counts(hands)
    best = (objective(old), tuple(old),
            tuple(tuple(sorted(h)) for h in hands), 0)
    for i in range(steps):
        p, q = rng.sample(range(n), 2)
        u, v = rng.randrange(len(hands[p])), rng.randrange(len(hands[q]))
        if hands[p][u] == hands[q][v]:
            continue
        hands[p][u], hands[q][v] = hands[q][v], hands[p][u]
        new = first_cut_counts(hands)
        energy = objective(new)
        if energy < best[0]:
            best = (energy, tuple(new),
                    tuple(tuple(sorted(h)) for h in hands), i)
            if energy == 0:
                break
        temperature = 900 if i % 3000 < 1500 else 1800
        if energy <= objective(old) or rng.random() < exp(min(0, (objective(old)-energy)/temperature)):
            old = new
        else:
            hands[p][u], hands[q][v] = hands[q][v], hands[p][u]
    assert physical(best[2])
    return {"players": n, "seed": seed, "steps_requested": steps,
            "best_cut_energy": best[0], "first_three_valid_cut_counts": best[1],
            "deal": best[2], "discovery_step_zero_based": best[3],
            "first_h579_certifying_representative_index": first_success_index(best[2])}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--players", type=int, choices=(4,5), default=5)
    p.add_argument("--seed", type=int, default=20579056682)
    p.add_argument("--steps", type=int, default=4000)
    args = p.parse_args()
    print("CAMPAIGN_BACKBONE " + json.dumps(
        stress_search(args.players, args.seed, args.steps), sort_keys=True))

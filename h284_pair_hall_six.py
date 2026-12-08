"""H284: exhaustive FIVE-ROUND SIX-player rank-pair calendar, research oracle only.

Uses the original 30-card six-player hands and NO mixed-integer programming.
This is NOT a playable no-communication policy: it sees all six hands.
"""
from collections import Counter
from math import prod
from random import Random
import argparse
import json

PAIRS = tuple((2*j + 1, 2*j + 2) for j in range(5))
SEED_BLOCKS = {"uniform_a": 2026840000, "uniform_b": 2026940000,
               "cluster_a": 2026850000, "cluster_b": 2026950000}


def original_six(hands):
    if len(hands) != 6 or any(len(hand) != 5 for hand in hands):
        raise ValueError("must have SIX active players with five cards each")
    if Counter(v for hand in hands for v in hand) != Counter({v: 3 for v in range(1, 11)}):
        raise ValueError("must be an original three-of-each-rank deck")


def fill_remainder(hands, reps):
    """Independent per-seat augmenting-path matching, given appointed ranks.

    reps[j]=(seat with target 2j+1, seat with target 2j+2). Remaining
    cards of pair j are forbidden in column j; no other slot is forbidden.
    """
    orders = [[None] * 5 for _ in range(6)]
    rest = [list(hand) for hand in hands]
    for j, ((odd, even), (a, b)) in enumerate(zip(PAIRS, reps)):
        if a == b or odd not in rest[a] or even not in rest[b]:
            return None
        orders[a][j] = odd
        orders[b][j] = even
        rest[a].remove(odd)
        rest[b].remove(even)
    for seat in range(6):
        available = [j for j in range(5) if orders[seat][j] is None]
        if len(available) != len(rest[seat]):
            raise AssertionError("incorrect seat capacity")
        assigned = {}

        def augment(i, seen):
            for j in available:
                if j == (rest[seat][i] - 1) // 2 or j in seen:
                    continue
                seen.add(j)
                if j not in assigned or augment(assigned[j], seen):
                    assigned[j] = i
                    return True
            return False

        for i in range(len(rest[seat])):
            if not augment(i, set()):
                return None
        for j, i in assigned.items():
            orders[seat][j] = rest[seat][i]
    result = tuple(tuple(row) for row in orders)
    assert all(Counter(row) == Counter(hand) for row, hand in zip(result, hands))
    for j, (odd, even) in enumerate(PAIRS):
        col = Counter(row[j] for row in result)
        assert col[odd] == 1 and col[even] == 1
    return result


def solve_exact(hands):
    """Exhaustive representative search with an exact Hall obstruction test.

    Up to (3*3)^5=59049 leaves. If None, fixed-pair infeasibility is
    mathematically certified, not a timeout. No universal conjecture implied.
    """
    original_six(hands)
    counts = [[sum((v-1)//2 == j for v in hand) for j in range(5)]
              for hand in hands]
    options = []
    for odd, even in PAIRS:
        opts = [(a, b) for a, hand in enumerate(hands) if odd in hand
                for b, other in enumerate(hands) if b != a and even in other]
        if not opts:
            return None, {"tested": 0, "possible": 0, "no_distinct_seats": (odd, even)}
        options.append(opts)
    reps = [None] * 5
    hits = [0] * 6
    chosen = [[False] * 5 for _ in range(6)]
    tested = 0

    def recurse(j):
        nonlocal tested
        if j == 5:
            tested += 1
            # HALL LEMMA: a seat's residual matching fails iff
            # ALL residual cards forbid the SAME still-unfilled slot.
            for seat in range(6):
                remaining = 5 - hits[seat]
                if remaining and any(not chosen[seat][k] and counts[seat][k] == remaining
                                     for k in range(5)):
                    return False
            return True
        for a, b in options[j]:
            reps[j] = (a, b)
            hits[a] += 1
            hits[b] += 1
            chosen[a][j] = True
            chosen[b][j] = True
            success = recurse(j + 1)
            hits[a] -= 1
            hits[b] -= 1
            chosen[a][j] = False
            chosen[b][j] = False
            if success:
                return True
        return False

    found = recurse(0)
    if not found:
        return None, {"tested": tested, "possible": prod(map(len, options))}
    order = fill_remainder(hands, reps)
    assert order is not None, "Hall check agreed but independent matching disagreed"
    return order, {"tested": tested, "possible": prod(map(len, options)),
                   "representatives": tuple(reps)}


def scenario(mode, seed):
    rng = Random(seed)
    ranks = list(range(1, 11))
    if mode.startswith("uniform"):
        deck = [r for r in ranks for _ in range(3)]
        rng.shuffle(deck)
        return [deck[i::6] for i in range(6)]
    if mode.startswith("cluster"):
        rng.shuffle(ranks)
        deck = [r for rank in ranks for r in (rank, rank, rank)]
        k = rng.randrange(30)
        deck = deck[k:] + deck[:k]
        return [deck[5*i:5*i+5] for i in range(6)]
    raise ValueError(mode)


def cohort(mode, n):
    if mode not in SEED_BLOCKS or not 1 <= n <= 50000:
        raise ValueError("only H284 frozen original SIX research blocks")
    counts = Counter()
    first_failure = None
    first_nontrivial = None
    for i in range(n):
        seed = SEED_BLOCKS[mode] + i
        hands = scenario(mode, seed)
        order, stats = solve_exact(hands)
        counts["deals"] += 1
        counts["leaves_tested"] += stats["tested"]
        if order is None:
            counts["infeasible"] += 1
            if first_failure is None:
                first_failure = {"seed": seed, "hands": hands, "search": stats}
        else:
            counts["winnable_pair"] += 1
            if stats["tested"] > 1:
                counts["needs_representative_search"] += 1
                if first_nontrivial is None:
                    first_nontrivial = {"seed": seed, "hands": hands,
                                        "orders": order, "search": stats}
    report = {"type": "H284_OFFLINE_EXACT_NOT_PLAYABLE", "players": 6,
              "mode": mode, "start": SEED_BLOCKS[mode], "n": n,
              "counts": dict(counts), "first_infeasible": first_failure,
              "first_nontrivial": first_nontrivial}
    print("H284_RESULT " + json.dumps(report, sort_keys=True), flush=True)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=SEED_BLOCKS)
    parser.add_argument("n", type=int)
    args = parser.parse_args()
    cohort(args.mode, args.n)

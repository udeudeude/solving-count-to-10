"""H566: five-player rank-pair factorization and exact staircase obstruction probability.

Full-hand mathematical oracle, NOT a legal private-hand playing protocol.
Standard library only. One card per seat for exactly six rows.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

ADJACENT_PAIRS = tuple((2*g+1, 2*g+2) for g in range(5))
# At zero-indexed row t = 1..4 a rigid staircase must count ranks
# 2*t and 2*t+1. A six-card seat containing only these two ranks
# must count both (impossible). One containing only the other two ranks
# 2*t-1 and 2*t+2 has no allowed card to play in that row.
SEAM_OBSTRUCTIONS = tuple(
    (kind, t, frozenset(pair))
    for t in range(1, 5)
    for kind, pair in (
        ("mandatory_collide", (2*t, 2*t+1)),
        ("no_legal_card", (2*t-1, 2*t+2)),
    )
)


def validate_deal(hands):
    if len(hands) != 5 or any(len(h) != 6 for h in hands):
        raise ValueError("five-player original STANDARD requires five 6-card hands")
    if Counter(x for h in hands for x in h) != Counter({r: 3 for r in range(1, 11)}):
        raise ValueError("original deck must contain three of each rank")


def pair_rows(hands):
    """Always construct six rainbow rows with one card from each adjacent pair.

    Player and rank-pair vertices form a 6-regular bipartite multigraph.
    Every regular bipartite graph has a perfect matching. Remove one
    matching for each row; the residual graph stays regular.
    """
    validate_deal(hands)
    remaining = [Counter(h) for h in hands]
    rows = []
    for _ in range(6):
        matched_group = [-1] * 5

        def augment(player, seen):
            for g, (low, high) in enumerate(ADJACENT_PAIRS):
                if g in seen or not (remaining[player][low] or remaining[player][high]):
                    continue
                seen.add(g)
                owner = matched_group[g]
                if owner < 0 or augment(owner, seen):
                    matched_group[g] = player
                    return True
            return False

        for seat in range(5):
            if not augment(seat, set()):
                raise AssertionError("a regular bipartite graph always matches")
        chosen = [None] * 5
        for group, seat in enumerate(matched_group):
            low, high = ADJACENT_PAIRS[group]
            rank = low if remaining[seat][low] else high
            assert remaining[seat][rank] > 0
            remaining[seat][rank] -= 1
            chosen[seat] = rank
        assert sorted((r - 1)//2 for r in chosen) == list(range(5))
        assert len(set(chosen)) == 5
        rows.append(tuple(chosen))
    assert all(not +h for h in remaining)
    return tuple(rows)


def best_row_order(rows):
    """Optimal chronology of a FIXED six-row, pair-balanced partition."""
    if len(rows) != 6 or any(len(row) != 5 or len(set(row)) != 5 for row in rows):
        raise ValueError("requires six five-seat rainbow rows")
    best = [-1] * 64
    parent = [None] * 64
    best[0] = 1
    for mask in range(64):
        if best[mask] < 0:
            continue
        for index, row in enumerate(rows):
            if mask & (1 << index):
                continue
            target = best[mask]
            values = set(row)
            while target <= 10 and target in values:
                target += 1
            new_mask = mask | (1 << index)
            if target > best[new_mask]:
                best[new_mask] = target
                parent[new_mask] = (mask, index)
    order = []
    mask = 63
    while mask:
        previous, index = parent[mask]
        order.append(index)
        mask = previous
    order.reverse()
    return best[63], tuple(rows[i] for i in order)


def forbidden_monopoly_witnesses(hands):
    """Exact sufficient certificates refuting rigid staircase for a given deal."""
    validate_deal(hands)
    witnesses = []
    for seat, hand in enumerate(hands):
        if sorted(Counter(hand).values()) != [3, 3]:
            continue
        support = frozenset(hand)
        for kind, t, ranks in SEAM_OBSTRUCTIONS:
            if support == ranks:
                witnesses.append((seat, kind, t, tuple(sorted(ranks))))
    return witnesses


def count_disjoint_seam_sets():
    """Enumerate disjoint selections among the eight forbidden pair-events."""
    edges = [pair for _, _, pair in SEAM_OBSTRUCTIONS]
    counts = Counter()
    for k in range(5):
        for subset in combinations(edges, k):
            used = set()
            disjoint = True
            for pair in subset:
                if used.intersection(pair):
                    disjoint = False
                    break
                used.update(pair)
            if disjoint:
                counts[k] += 1
    return tuple(counts[k] for k in range(5))


def exact_bad_staircase_probability():
    """EXACT probability of at least one of the eight proven failure motifs.

    For any fixed k disjoint six-card rank-pair bundles, the probability
    that each occupies a separate entire seat is:
    (5)_k / product_{j=0}^{k-1} C(30-6j,6).
    Incompatible bundles sharing a rank cannot both monopolize a seat.
    """
    coefficients = count_disjoint_seam_sets()
    total = Fraction(0)
    for k in range(1, 5):
        probability = Fraction(1)
        for j in range(k):
            probability *= Fraction(5-j, comb(30-6*j, 6))
        total += (-1)**(k+1) * coefficients[k] * probability
    return total


def original_sample(games=10000, seed=20601233000):
    """Descriptive UNRESTRICTED order optimization of one fixed pair coloring."""
    from random import Random
    rng = Random(seed)
    wins = obstructions = 0
    for _ in range(games):
        deck = [r for r in range(1, 11) for _ in range(3)]
        rng.shuffle(deck)
        hands = [deck[i::5] for i in range(5)]
        rows = pair_rows(hands)
        target, _ = best_row_order(rows)
        wins += (target == 11)
        obstructions += bool(forbidden_monopoly_witnesses(hands))
    return {"games": games, "wins_after_fixed_row_reorder": wins,
            "rigid_staircase_forbidden_motifs": obstructions}


if __name__ == "__main__":
    import json
    assert count_disjoint_seam_sets() == (1, 8, 22, 24, 9)
    p = exact_bad_staircase_probability()
    print("H566_EXACT", p, "fraction", float(p), "one per", round(1 / float(p), 2))
    print("H566_PAIR_COLOR_SAMPLE", json.dumps(original_sample(), sort_keys=True))

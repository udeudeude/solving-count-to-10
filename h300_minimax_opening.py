"""H300: exact minimax rank-one opening for original STANDARD FOUR/FIVE/SIX.

A PUBLIC predeal lottery appoints k seats, independently of the private deal.
A holder of two or three rank-one cards plays 1; a singleton does so only
when appointed. All other players play a card other than 1.
This proves a first-round guarantee, NOT complete-game success.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb

SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
K = {4: 1, 5: 1, 6: 2}


def appointed_sets(players):
    return tuple(combinations(range(players), K[players]))


def choose_first_move(hand, seat, appointed):
    """Private action using own hand and the publicly agreed predeal roles."""
    count = hand.count(1)
    if count >= 2 or (count == 1 and seat in appointed):
        return 1
    alternatives = [v for v in hand if v != 1]
    if not alternatives:
        raise AssertionError("Original STANDARD initial hand must have filler")
    return max(alternatives)


def opening_claims(copies, appointed):
    return sum(c >= 2 or (c == 1 and seat in appointed)
               for seat, c in enumerate(copies))


def exact_robust(players):
    """Enumerate EVERY feasible original ownership vector, not random deals."""
    if players not in K:
        raise ValueError("4/5/6 STANDARD only")
    positions = appointed_sets(players)
    categories = {}
    for copies in product(range(4), repeat=players):
        if sum(copies) != 3:
            continue
        weight = 1
        for size, c in zip(SIZES[players], copies):
            weight *= comb(size, c)
        if not weight:
            continue
        claims = [opening_claims(copies, owners) for owners in positions]
        unique = Fraction(claims.count(1), len(positions))
        collision = Fraction(sum(v > 1 for v in claims), len(positions))
        cat = tuple(sorted((x for x in copies if x), reverse=True))
        categories.setdefault(cat, set()).add(unique)
        if unique + collision > 1:
            raise AssertionError("Invalid opening probability")
    if any(len(values) != 1 for values in categories.values()):
        raise AssertionError("Ownership-type symmetry broken")
    lower = min(next(iter(values)) for values in categories.values())
    # Upper bound: H282's indistinguishable full-deal family with three
    # isolated rank-one holders, under a uniform adversarial holder triple.
    upper = max(Fraction(m * comb(players - m, 2), comb(players, 3))
                for m in range(players + 1) if players - m >= 2)
    if lower != upper:
        raise AssertionError((players, lower, upper))
    return lower, upper, {str(cat): next(iter(values))
                          for cat, values in categories.items()}


def exact_uniform_deck(players):
    """Expected successes and collisions across all 4060 original slot triples."""
    owners = appointed_sets(players)
    unique = collision = 0
    for slots in combinations(range(30), 3):
        copies = [sum(slot % players == seat for slot in slots)
                  for seat in range(players)]
        claims = [opening_claims(copies, roles) for roles in owners]
        unique += Fraction(claims.count(1), len(owners))
        collision += Fraction(sum(x > 1 for x in claims), len(owners))
    return unique, collision


def verify():
    expected_min = {4: Fraction(3, 4), 5: Fraction(3, 5), 6: Fraction(3, 5)}
    expected_unique = {4: Fraction(6181, 2), 5: Fraction(2836), 6: Fraction(2560)}
    expected_collisions = {4: Fraction(1099, 2), 5: Fraction(360), 6: Fraction(1000)}
    out = {}
    for n in K:
        lo, hi, kinds = exact_robust(n)
        u, c = exact_uniform_deck(n)
        assert (lo, hi, u, c) == (
            expected_min[n], expected_min[n],
            expected_unique[n], expected_collisions[n]), (n, lo, hi, u, c)
        out[n] = {"predeal_role_sets": len(appointed_sets(n)),
                  "worst_deal_success": str(lo),
                  "upper_bound_from_indistinguishable_family": str(hi),
                  "uniform_deck_unique_mass_over_4060": str(u),
                  "uniform_deck_collision_mass_over_4060": str(c),
                  "ownership_type_success": {k: str(v) for k, v in kinds.items()}}
    return out


if __name__ == "__main__":
    import json
    print("H300_EXACT " + json.dumps(verify(), sort_keys=True))

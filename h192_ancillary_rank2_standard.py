"""H192: exact ancillary-second-rank and correlated-private-signal certificate.

Scope: ORIGINAL physical 30-card deck (three of each rank), FOUR/FIVE/SIX
STANDARD one-card first-round rank-one claims. This is *not* full-game value.
A charter bit (seat, number of own 1s, number of own 2s) cannot inspect
opponents' cards. All computations are integer weighted physical allocations.
"""
from functools import lru_cache
from itertools import combinations
from math import comb


def sizes(players):
    if players not in (4, 5, 6):
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    return tuple(30 // players + (seat < 30 % players)
                 for seat in range(players))


@lru_cache(None)
def partitions(total, players):
    if players == 1:
        return ((total,),)
    return tuple((k,) + rest for k in range(total + 1)
                 for rest in partitions(total - k, players - 1))


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@lru_cache(None)
def weighted_worlds(players):
    """Each allocation represents C(30,3)*C(27,3) equally likely labelled slots.

    The 3 rank-one positions are chosen first; the 3 rank-two positions are
    then chosen from the remaining 27. All other ranks are exchangeable.
    """
    cap = sizes(players)
    out = []
    for ones in partitions(3, players):
        for twos in partitions(3, players):
            if any(ones[i] + twos[i] > cap[i] for i in range(players)):
                continue
            weight = 1
            for i in range(players):
                weight *= choose(cap[i], ones[i])
                weight *= choose(cap[i] - ones[i], twos[i])
            out.append((ones, twos, weight))
    assert sum(w for _one, _two, w in out) == comb(30, 3) * comb(27, 3)
    return tuple(out)


def first_rank_charter(players):
    """Known H186 count-only optimum within its designated-seat restriction.

    Rank-one multiplicity >=2 always claims; exactly one claims at designated
    seats only. This is a local first-round singleton baseline, NOT a champion.
    """
    leaders = {4: (0,), 5: (0,), 6: (0, 1)}[players]
    return {(seat, copies, second): bool(copies >= 2 or
            (copies == 1 and seat in leaders))
            for seat in range(players)
            for copies in (1, 2, 3) for second in range(4)}


def singleton_mass(worlds, charter):
    return sum(weight for ones, twos, weight in worlds
               if sum(bool(charter[seat, copies, twos[seat]])
                      for seat, copies in enumerate(ones) if copies) == 1)


def rank_two_ancillarity(players):
    """Exact proof check: conditional own number of 2s carries ZERO
    information about the others' rank-one ownership given own ones count.

    Verify weighted conditional sums for EVERY rank-one occupancy vector,
    every seat and every possible rank-two private count.
    """
    cap = sizes(players)
    worlds = weighted_worlds(players)
    examined = 0
    for ones in partitions(3, players):
        rank_one_weight = 1
        for seat in range(players):
            rank_one_weight *= choose(cap[seat], ones[seat])
        if not rank_one_weight:
            continue
        for seat in range(players):
            private_nonones = cap[seat] - ones[seat]
            for d in range(4):
                observed = sum(w for one, two, w in worlds
                               if one == ones and two[seat] == d)
                predicted = (rank_one_weight *
                             choose(private_nonones, d) *
                             choose(27 - private_nonones, 3 - d))
                assert observed == predicted, (players, ones, seat, d)
                examined += 1
    return examined


def deviation_certificate(players):
    """Exhaustive one- and two-BIT deviations from H186 count charter.

    Covers all individually contingent rank-two thresholds for own
    rank-one count 1 or 2, and all unordered pairs of such changes.
    This does NOT optimize a joint change of several entries nor prove the
    globally optimal two-rank charter.
    """
    w = weighted_worlds(players)
    base = first_rank_charter(players)
    baseline = singleton_mass(w, base)
    keys = [(seat, copies, d)
            for seat in range(players)
            for copies in (1, 2) for d in range(4)]
    def altered(selected):
        rule = base.copy()
        for key in selected:
            rule[key] = not rule[key]
        return singleton_mass(w, rule) - baseline
    singles = [altered((key,)) for key in keys]
    doubles = [altered(pair) for pair in combinations(keys, 2)]
    return {
        "players": players, "world_count": len(w),
        "denominator": comb(30, 3) * comb(27, 3),
        "baseline_mass": baseline,
        "single_count": len(singles), "single_positive": sum(x > 0 for x in singles),
        "single_equal": sum(x == 0 for x in singles),
        "single_max_delta": max(singles),
        "pair_count": len(doubles), "pair_positive": sum(x > 0 for x in doubles),
        "pair_equal": sum(x == 0 for x in doubles),
        "pair_max_delta": max(doubles),
        "ancillarity_checks": rank_two_ancillarity(players)
    }


def unilateral_full_table_certificate(players):
    """Exhaust all 256 possible conditional (own 1-count, own 2-count)
    action-table assignments for EACH single seat while the others retain
    H186. Thus unlike the one-bit check this certifies a whole unilateral
    policy change cannot increase first-round singleton probability.

    A holder of all three ones must claim: no other seat can have rank one.
    That action is pointwise dominant, and is therefore not a free bit.
    """
    worlds = weighted_worlds(players)
    baseline = first_rank_charter(players)
    old = singleton_mass(worlds, baseline)
    positive = neutral = 0
    best = -old
    for seat in range(players):
        keys = [(seat, count, twos)
                for count in (1, 2) for twos in range(4)]
        for mask in range(256):
            candidate = baseline.copy()
            for bit, key in enumerate(keys):
                if mask & (1 << bit):
                    candidate[key] = not candidate[key]
            difference = singleton_mass(worlds, candidate) - old
            positive += difference > 0
            neutral += difference == 0
            best = max(best, difference)
    return {"players": players, "total": 256 * players,
            "positive": positive, "neutral": neutral,
            "best_delta": best}


if __name__ == "__main__":
    for players in (4, 5, 6):
        print("H192_EXACT", deviation_certificate(players), flush=True)
        print("H192_UNILATERAL", unilateral_full_table_certificate(players), flush=True)

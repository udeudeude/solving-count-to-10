"""H352: exact original 30-card physical geometry for first three ranks.

Four/five/six STANDARD, initial capacities (8,8,7,7), (6,)*5, (5,)*6.
Each seat has its own original hand and preagreed singleton nominees;
private >=2-of-3 ownership certifies permission to play the rank.
Prioritise ranks 1, 2, 3, otherwise a genuine own-card >=4 filler.
No opponent's hidden hand or postdeal discussion is used by a player.

Mathematical only: exactly first simultaneous round, NOT complete-game wins.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb

CAPACITIES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
DENOMINATOR = comb(30, 3) * comb(27, 3) * comb(24, 3)
BEST_CHARTS = {
    4: ((2,), (0, 2)),
    5: ((2,), (2, 3)),
    6: ((2,), (2, 3)),
}


def compositions3(n):
    """Unordered occupancy allocations of three identical rank copies."""
    for i, j, k in combinations_with_replacement(range(n), 3):
        output = [0] * n
        output[i] += 1
        output[j] += 1
        output[k] += 1
        yield tuple(output)


def weighted_worlds(capacities):
    """Exact integer-weighted disjoint slots for rank1, then 2, then 3."""
    comps = tuple(compositions3(len(capacities)))
    for a in comps:
        rem_a = tuple(k - v for k, v in zip(capacities, a))
        if min(rem_a) < 0:
            continue
        wa = 1
        for k, v in zip(capacities, a):
            wa *= comb(k, v)
        for b in comps:
            rem_b = tuple(k - v for k, v in zip(rem_a, b))
            if min(rem_b) < 0:
                continue
            wab = wa
            for k, v in zip(rem_a, b):
                wab *= comb(k, v)
            for c in comps:
                rem_c = tuple(k - v for k, v in zip(rem_b, c))
                if min(rem_c) < 0:
                    continue
                w = wab
                for k, v in zip(rem_b, c):
                    w *= comb(k, v)
                yield a, b, c, rem_c, w


def abstract_choice(a, b, c, high, seat, one, two, three):
    """Return 1/2/3 or symbolic high=4 from a single private seat state."""
    if a >= 2 or (a and seat == one):
        return 1
    if b >= 2 or (b and seat == two):
        return 2
    if c >= 2 or (c and seat in three):
        return 3
    if high:
        return 4
    # With >=5 original cards from only 3 low ranks, one rank MUST repeat.
    # Thus at least one private >=2-copy certificate above must have fired.
    raise AssertionError("pigeonhole contradiction; impossible starting hand")


def first_card(hand, seat, players, three, one=0, two=1):
    """Executable original-deck first-card charter (own hand only)."""
    if players not in CAPACITIES or not 0 <= seat < players:
        raise ValueError("FOUR/FIVE/SIX original STANDARD seat required")
    if len(hand) != CAPACITIES[players][seat]:
        raise ValueError("initial original-hand size required")
    if not three or len(set(three)) != len(three) or any(
            not 0 <= p < players for p in three):
        raise ValueError("nonempty distinct rank-three nominees required")
    a, b, c = (hand.count(rank) for rank in (1, 2, 3))
    choice = abstract_choice(a, b, c, len(hand) - a - b - c,
                             seat, one, two, three)
    if choice == 4:
        return min(v for v in hand if v >= 4)
    assert choice in hand
    return choice


def census(players, one=0, two=1):
    """Enumerate EVERY physical placement of ranks 1,2,3, not random deals."""
    if players not in CAPACITIES or not 0 <= one < players or not 0 <= two < players:
        raise ValueError("unknown original player variant or nominee")
    capacities = CAPACITIES[players]
    charts = [(j,) for j in range(players)] + list(combinations(range(players), 2))
    stats = {ch: defaultdict(int) for ch in charts}
    mass, worlds = 0, 0
    for a, b, c, rem, w in weighted_worlds(capacities):
        mass += w
        worlds += 1
        no_high = any(v == 0 for v in rem)
        for chart in charts:
            selections = [abstract_choice(a[p], b[p], c[p], rem[p],
                                          p, one, two, chart)
                          for p in range(players)]
            counts = [selections.count(k) for k in (1, 2, 3)]
            s = stats[chart]
            s["all3"] += w * (counts == [1, 1, 1])
            s["first2"] += w * (counts[0] == 1 and counts[1] == 1)
            s["rank1"] += w * (counts[0] == 1)
            s["rank2_double"] += w * (counts[1] == 2)
            s["rank3_double"] += w * (counts[2] == 2)
            s["rank3_triple"] += w * (counts[2] == 3)
            s["no_high_filler"] += w * no_high
    assert mass == DENOMINATOR, (players, mass, DENOMINATOR)
    ordered = sorted(((ch, dict(s)) for ch, s in stats.items()),
                     key=lambda item: (-item[1]["all3"], item[0]))
    return worlds, ordered


def summary():
    output = {}
    for players in CAPACITIES:
        worlds, rows = census(players)
        best_one, best_two = BEST_CHARTS[players]
        lookup = dict(rows)
        assert best_one == next(ch for ch, s in rows if len(ch) == 1)
        assert best_two == next(ch for ch, s in rows if len(ch) == 2)
        output[players] = {
            "worlds": worlds, "physical_weight": DENOMINATOR,
            "best_single": {"nominees": list(best_one), **lookup[best_one]},
            "best_pair": {"nominees": list(best_two), **lookup[best_two]},
            "collocated": {"nominees": [1], **lookup[(1,)]},
        }
    return output


if __name__ == "__main__":
    import json
    print("H352_EXACT " + json.dumps(summary(), sort_keys=True), flush=True)

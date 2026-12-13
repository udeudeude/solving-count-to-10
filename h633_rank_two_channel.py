"""H633: exact rank-one claimant information about still-relevant rank TWO.

Four/five/six STANDARD on original 30 physical card slots. Enumerate both
rank1 and rank2 distributions: C(30,3) C(27,3) physical arrangements.
The observation is ONLY the public set of rank-one claimant seat identities.
"""
import json
from collections import Counter
from itertools import combinations
from math import comb, log2, prod

SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
CASES = ((4, 1), (4, 2), (5, 1), (6, 3))
PHYSICAL = comb(30, 3)*comb(27, 3)


def compositions(total, capacity):
    """Enumerate assignments of exactly total physical copies to seats."""
    if len(capacity) == 1:
        if total <= capacity[0]:
            yield (total,)
    else:
        for n in range(min(total, capacity[0]) + 1):
            for rest in compositions(total-n, capacity[1:]):
                yield (n,) + rest


def direct_weighted_profiles(sizes):
    """Original physical multivariate hypergeometric seat enumeration."""
    out = Counter()
    for one in compositions(3, sizes):
        w1 = prod(comb(h, m) for h, m in zip(sizes, one))
        for two in compositions(3, tuple(h-m for h, m in zip(sizes, one))):
            out[one, two] += w1*prod(
                comb(h-a, b) for h, a, b in zip(sizes, one, two))
    assert sum(out.values()) == PHYSICAL
    return out


def slot_checked_profiles(sizes):
    """Independent 4,060 labeled rank-one slot triples, then rank-two slots.

    The rank-one calculation does NOT reuse direct_weighted_profiles.
    """
    slots = [seat for seat, h in enumerate(sizes) for _ in range(h)]
    assert len(slots) == 30
    ones = Counter(tuple(sum(slots[k] == seat for k in triple)
                         for seat in range(len(sizes)))
                   for triple in combinations(range(30), 3))
    assert sum(ones.values()) == 4060
    out = Counter()
    for one, weight in ones.items():
        remaining = tuple(h-a for h, a in zip(sizes, one))
        for two in compositions(3, remaining):
            out[one, two] += weight*prod(
                comb(h, b) for h, b in zip(remaining, two))
    assert sum(out.values()) == PHYSICAL
    return out


def entropy(counter):
    n = sum(counter.values())
    if not n:
        return 0.
    return -sum((v/n)*log2(v/n) for v in counter.values() if v)


def claimant(one, nominees):
    """Private >=2-copy certificate or predeal public single-copy nomination."""
    return tuple(seat for seat, copies in enumerate(one)
                 if copies >= 2 or (copies == 1 and seat in nominees))


def information(profiles, nominees, success_only=False):
    """I(Y; opponents' rank-two seat-copy counts | own rank1,rank2 counts).

    Y = public claimant seat set; for rank ONE the information is
    H(Y | own rank1,rank2 count), since Y is a deterministic encoding of
    the complete rank-one ownership. Other private ranks add no constraint
    on rank1/rank2 placement given the own counts, by physical exchangeability.
    """
    seats = len(next(iter(profiles))[0])
    counters = [[Counter() for _ in range(4)] for _ in range(seats)]
    mass = unique = spent = 0
    for (one, two), weight in profiles.items():
        y = claimant(one, nominees)
        if success_only and len(y) != 1:
            continue
        mass += weight
        unique += weight*(len(y) == 1)
        spent += weight*len(y)
        for seat in range(seats):
            local = (one[seat], two[seat])
            other = two[:seat] + two[seat+1:]
            h, hy, hz, hyz = counters[seat]
            h[local] += weight
            hy[local, y] += weight
            hz[local, other] += weight
            hyz[local, y, other] += weight
    assert mass > 0
    scores = []
    for h, hy, hz, hyz in counters:
        rank1 = entropy(hy) - entropy(h)
        rank2 = entropy(hy) + entropy(hz) - entropy(hyz) - entropy(h)
        assert -1e-9 <= rank2 <= rank1 + 1e-9, (rank1, rank2)
        scores.append((rank1, rank2))
    return dict(physical_mass=mass, rank1_unique=unique, cards_spent=spent,
                mean_rank1_info=sum(x for x, y in scores)/seats,
                mean_rank2_info=sum(y for x, y in scores)/seats,
                rank1_info_per_seat=[x for x, y in scores],
                rank2_info_per_seat=[y for x, y in scores])


def analyze():
    rows = []
    for players, added in CASES:
        sizes = SIZES[players]
        profiles = direct_weighted_profiles(sizes)
        assert profiles == slot_checked_profiles(sizes)
        old = information(profiles, (0,))
        new = information(profiles, (0, added))
        old_success = information(profiles, (0,), True)
        new_success = information(profiles, (0, added), True)
        assert old["physical_mass"] == new["physical_mass"] == PHYSICAL
        assert old_success["physical_mass"] == old["rank1_unique"]
        assert new_success["physical_mass"] == new["rank1_unique"]
        # No information is given to the added nominee by its own private act.
        assert abs(new["rank1_info_per_seat"][added] -
                   old["rank1_info_per_seat"][added]) < 1e-9
        assert abs(new["rank2_info_per_seat"][added] -
                   old["rank2_info_per_seat"][added]) < 1e-9
        rows.append(dict(players=players, seat_sizes=sizes,
             additional_nominee=added, old=old, new=new,
             old_given_unique=old_success, new_given_unique=new_success,
             change_rank1_info_bits=new["mean_rank1_info"] -
                                    old["mean_rank1_info"],
             change_rank2_info_bits=new["mean_rank2_info"] -
                                    old["mean_rank2_info"],
             change_rank2_info_given_unique_bits=
                 new_success["mean_rank2_info"] -
                 old_success["mean_rank2_info"],
             additional_rank1_cards_per_deal=
                 (new["cards_spent"] - old["cards_spent"])/PHYSICAL))
    long, short = rows[0], rows[1]
    assert long["players"] == short["players"] == 4
    # Relative to adding a LONG seat, adding a SHORT seat is locally better
    # on immediate success, rank-two information and rank-one conservation.
    assert short["new"]["rank1_unique"] > long["new"]["rank1_unique"]
    assert short["new"]["cards_spent"] < long["new"]["cards_spent"]
    assert short["new"]["mean_rank2_info"] > long["new"]["mean_rank2_info"]
    assert short["new"]["mean_rank1_info"] > long["new"]["mean_rank1_info"]
    return dict(study="H633", original_deck=True, players=(4, 5, 6),
                physical_rank1_rank2_placements=PHYSICAL,
                independent_slot_and_weighted_enumeration_agree=True,
                cases=rows, caveat=(
                    "Claimant subset only; NOT full attributable row or game; "
                    "rank2 INITIAL owners not surviving stock; conditioning on "
                    "success selects different deals; no game win claims."))


if __name__ == "__main__":
    print("H633_EXACT " + json.dumps(analyze(), sort_keys=True))

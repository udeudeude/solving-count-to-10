"""Independent self-contained H363 first-row skeptical audit.

Does NOT import any strategy/policy/planner from the research repository.
All six initial five-card hands are sampled from the ORIGINAL thirty physical
cards. Exact seat hand marginal is multivariate hypergeometric C(30,5).
This is OPENING ONLY, not any full-game win estimate.
"""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, prod
from random import Random
import json

MODES = ("00", "01", "10", "11")
NOMINEES = ((0,), (1,), (2,3), (4,))
STARTS = (18181000000, 18182000000)
N = 10000


def independent_action(hand, seat, mode):
    counts = Counter(hand)
    for rank, allowed in enumerate(NOMINEES, start=1):
        if counts[rank] >= 2 or (counts[rank] and seat in allowed):
            return rank
    if mode[0] == "1" and (counts[5] >= 2 or (counts[5] and seat == 5)):
        return 5
    high = [v for v in hand if v >= (6 if mode[0] == "1" else 5)]
    assert high, (hand, seat, mode)
    return min(high, key=(lambda v: ((v-5-seat) % 6, v))
               if mode[1] == "0"
               else (lambda v: ((v-6-seat) % 5, v)))


def exact_private_hand_census():
    denom = comb(30,5)
    pairs = (("00","01"), ("00","10"), ("10","11"),
             ("01","11"), ("00","11"))
    changes = Counter()
    selected5 = Counter()
    mass_per_seat = [0] * 6
    handtypes = 0
    for hand in combinations_with_replacement(range(1, 11), 5):
        cc = Counter(hand)
        if max(cc.values()) > 3:
            continue
        handtypes += 1
        mass = prod(comb(3, cc[v]) for v in range(1, 11))
        for seat in range(6):
            a = {m: independent_action(hand, seat, m) for m in MODES}
            assert len({v if v <= 4 else 0 for v in a.values()}) == 1
            # New exact theorem: BOTH protected modes choose same ranks 1..5
            # pointwise, even though they can differ among high ranks6..10.
            assert (a["10"] if a["10"]<=5 else 0) == (
                a["11"] if a["11"]<=5 else 0)
            for pair in pairs:
                changes[pair] += mass * (a[pair[0]] != a[pair[1]])
            for mode in MODES:
                selected5[mode] += mass * (a[mode] == 5)
            mass_per_seat[seat] += mass
    assert mass_per_seat == [denom]*6
    assert changes[("00","01")] == 254616
    assert changes[("00","10")] == 75393
    assert changes[("10","11")] == 145875
    assert changes[("01","11")] == 112593
    assert changes[("00","11")] == 221268
    return {"denominator_each_original_seat":denom, "private_multisets":handtypes,
            "expected_changed_seats_numerators":
            {a+"_to_"+b:v for (a,b),v in sorted(changes.items())},
            "expected_rank5_seats_numerators":dict(sorted(selected5.items()))}


def sampled_original_shuffles(start, games=N):
    stats = Counter()
    paired = Counter()
    first_witness = {}
    for i in range(games):
        seed = start+i
        deck = [rank for rank in range(1,11) for _ in range(3)]
        Random(seed).shuffle(deck)
        hands = [deck[seat::6] for seat in range(6)]
        choices = {mode:tuple(independent_action(hand, seat, mode)
                              for seat,hand in enumerate(hands))
                   for mode in MODES}
        targets={}
        for mode,row in choices.items():
            cc=Counter(row)
            target=1
            while target<=10 and cc[target]==1:
                target+=1
            targets[mode]=target
            stats[mode+"_through4"] += int(target>=5)
            stats[mode+"_through5"] += int(target>=6)
            stats[mode+"_rank5_triple"] += int(cc[5]==3)
            stats[mode+"_rank5_plays"] += cc[5]
            if cc[5]==3:
                first_witness.setdefault(mode+"_triple5",seed)
        assert len({targets[m]>=5 for m in MODES})==1
        assert (targets["10"]>=6)==(targets["11"]>=6)
        assert Counter(choices["10"])[5] <= 2
        assert Counter(choices["11"])[5] <= 2
        for a,b in (("00","01"),("00","10"),("01","11"),("10","11")):
            paired[a+"_to_"+b+"_through5_rescue"] += int(
                targets[b]>=6 and targets[a]<6)
            paired[a+"_to_"+b+"_through5_regression"] += int(
                targets[a]>=6 and targets[b]<6)
    return {"start":start, "original_physical_deals":games,
            "stats":dict(sorted(stats.items())),
            "paired":dict(sorted(paired.items())),
            "first_witnesses":first_witness}


def run():
    result={"scope":"OPENING only: not complete game wins",
            "exact_marginals":exact_private_hand_census(),
            "shuffled_original": [sampled_original_shuffles(s) for s in STARTS]}
    print("H363_INDEPENDENT_OPENING " + json.dumps(result,sort_keys=True),
          flush=True)
    return result


if __name__ == "__main__":
    run()

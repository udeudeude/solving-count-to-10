"""Exhaustive, independent rank-multiset audit of H223 doomed last-copy plays.

Run: python h223_exact_veto_audit.py
No third-party modules. Exhaustive over rank multisets, a superset of all
physically possible original-deck simultaneous plays; no hidden cards fed to
any policy.
"""
from collections import Counter
from itertools import combinations_with_replacement


def advance(target, plays):
    frequency = Counter(plays)
    while target <= 10 and frequency[target] == 1:
        target += 1
    return target


def check():
    checked_distance = checked_monopoly = sharp = 0
    for active in (4, 5, 6):
        for target in range(1, 11):
            for y in range(target+1, 11):
                # Since y is the SOLE surviving copy, other seats cannot
                # play it; any other multiset is an overapproximation of
                # real possible physical hands.
                ranks = [v for v in range(1, 11) if v != y]
                for others in combinations_with_replacement(ranks, active-1):
                    result = advance(target, (y,)+others)
                    if y-target+1 > active:
                        assert result <= y, (
                            "capacity counterexample", active,target,y,others,result)
                        checked_distance += 1
                    for k in range(target,y):
                        # This absence is forced whenever the actor holds
                        # every remaining physical copy of k.
                        if k not in others:
                            assert result <= y, (
                                "monopoly counterexample",active,target,y,k,others,result)
                            checked_monopoly += 1
                if y-target+1 == active:
                    others = tuple(range(target,y))
                    assert len(others) == active-1
                    assert advance(target,(y,)+others) == y+1
                    sharp += 1
    assert (checked_distance,checked_monopoly,sharp)==(23760,204930,18)
    print("H223_EXHAUSTIVE",
          "distance_instances",checked_distance,
          "private_monopoly_instances",checked_monopoly,
          "sharp_threshold_witnesses",sharp,flush=True)


if __name__ == "__main__":
    check()

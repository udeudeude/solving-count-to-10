"""H515 exact public priority-coalition rank singleton theorem.

Original FOUR/FIVE/SIX STANDARD dealer, exactly three physical cards per
rank, uniform 30 choose 3 locations. Any preagreed subset S of seat indices
plays target whenever holding it, everybody else refuses target. This is
legal, deterministic, no hidden-hand communication, and optimally chooses
S to maximize the FIRST isolated target singleton probability. Coalition
selection occurs before deal. Not full-game victory evidence.
"""
from itertools import combinations
from math import comb
from collections import Counter

TOTAL=comb(30,3)


def sizes(n):
    if n not in (4,5,6):
        raise ValueError("original 4/5/6")
    return tuple(len(range(i,30,n)) for i in range(n))


def exact_one_count(n,coalition):
    """Closed-form inclusion-exclusion for exactly ONE occupied selected seat."""
    hand=sizes(n)
    subset=tuple(sorted(set(coalition)))
    if not subset or any(s<0 or s>=n for s in subset):
        raise ValueError("coalition nonempty and valid")
    selected=sum(hand[i] for i in subset)
    no_selected=comb(30-selected,3) if 30-selected>=3 else 0
    # One selected seat i has at least one of rank, all other selected
    # seats none: C(30-selected+hand[i],3)-C(30-selected,3).
    return sum(comb(30-selected+hand[i],3)-no_selected for i in subset)


def by_physical_position(n,coalition):
    """Entirely separate original physical 4060 triple brute force."""
    active=set(coalition)
    score=0
    for positions in combinations(range(30),3):
        owners={slot%n for slot in positions}
        score+=len(owners & active)==1
    return score


def optimal_public_coalition(n):
    from h513_private_contention_thinning import closed_form_best
    results=[]
    for k in range(1,n+1):
        for subset in combinations(range(n),k):
            value=exact_one_count(n,subset)
            assert value==by_physical_position(n,subset)
            results.append((value,subset))
    value,subset=max(results,key=lambda r:(r[0],tuple(-s for s in r[1])))
    controls=closed_form_best(n)
    assert value<=TOTAL
    return {"players":n,"hand_sizes":sizes(n),
            "coalitions_exhausted":len(results),"position_triples":TOTAL,
            "best_seats":subset,"best_count":value,"best_probability":value/TOTAL,
            "best_fixed_coalition_size":len(subset),
            "private_independent_H513_optimum":controls["optimal_singleton_probability"],
            "advantage_over_H513":value/TOTAL-controls["optimal_singleton_probability"],
            "full_game_wins_not_tested":True}


if __name__=="__main__":
    for n in (4,5,6):
        print("H515_EXACT_PUBLIC_COALITION",optimal_public_coalition(n),flush=True)

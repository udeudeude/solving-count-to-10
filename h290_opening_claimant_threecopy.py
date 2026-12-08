"""H290: exact first-round original-deck three-copy claimant geometry.

This is a PROVED LOCAL opening result, NOT a complete-game win claim.
A public predeal appointed subset of seats plays rank 1 iff it holds rank 1.
All other seats play a non-1 rank (always available in a 5+ card opening).
Equal-risk shared/private randomness over rank1-presence-only decisions
cannot improve on the best deterministic subset: the payoff is multiaffine
in each individual's probability to nominate rank 1.
"""
from fractions import Fraction
from itertools import combinations
from math import comb

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
DEN=comb(30,3)

def subsets(n):
    return tuple(c for k in range(1,n+1)
                 for c in combinations(range(n),k))

def exact_counts(n,appointed):
    caps=SIZES[n]
    a=frozenset(appointed)
    if not a or not a.issubset(range(n)):
        raise ValueError("nonempty legitimate public claimant subset only")
    K=sum(caps[i] for i in a)
    silent=comb(30-K,3) if 30-K>=3 else 0
    once=sum(comb(30-K+caps[i],3)-silent for i in a)
    collision=DEN-once-silent
    assert 0<=silent<=DEN and 0<=once<=DEN and collision>=0
    return once,collision,silent

def exhaustive_slots(n,appointed):
    # Independently enumerate which THREE of the original 30 labeled
    # card positions contain rank 1. Original game.deal interleaves
    # positions by index modulo player count.
    a=frozenset(appointed)
    count=[0,0,0]
    for triples in combinations(range(30),3):
        selected=sum(any(slot % n==seat for slot in triples)
                     for seat in a)
        count[min(2,selected)]+=1
    return count[1],count[2],count[0]

def optimal_for_penalty(n,penalty):
    """Exact rational maximum P(one)-penalty*P(collision); silent is zero."""
    if penalty<0:raise ValueError("collision penalty must be nonnegative")
    candidates=[(exact_counts(n,a)[0] - penalty*exact_counts(n,a)[1],a)
                for a in subsets(n)]
    best=max(v for v,_ in candidates)
    return best,tuple(a for v,a in candidates if v==best)

def phase_diagram():
    # Two sets give the entire upper envelope for nonnegative penalty.
    return {
        4:{"always":(0,),"score":Fraction(2520,DEN)},
        5:{"lower_penalty":(0,1),"higher_penalty":(0,),
           "switch":Fraction(95,207)},
        6:{"lower_penalty":(0,1),"higher_penalty":(0,),
           "switch":Fraction(14,15)},
    }

def verify():
    for n in SIZES:
        for appointed in subsets(n):
            assert exact_counts(n,appointed)==exhaustive_slots(n,appointed)
    for n in SIZES:
        for penalty in (Fraction(0),Fraction(1,4),Fraction(1,2),
                        Fraction(1),Fraction(2),Fraction(10)):
            score,owners=optimal_for_penalty(n,penalty)
            assert owners
            assert all(exact_counts(n,a)[0]-penalty*exact_counts(n,a)[1]==score
                       for a in owners)
    # Exact phase transitions and every other set's dominance.
    a=phase_diagram()
    for n in (5,6):
        m=a[n]["switch"]
        _,at=optimal_for_penalty(n,m)
        assert (0,) in at and (0,1) in at
        _,below=optimal_for_penalty(n,m-Fraction(1,1000))
        _,above=optimal_for_penalty(n,m+Fraction(1,1000))
        assert all(len(x)==2 for x in below)
        assert all(len(x)==1 for x in above)
    for penalty in (Fraction(0),Fraction(1),Fraction(100)):
        _,owners=optimal_for_penalty(4,penalty)
        assert all(len(x)==1 and SIZES[4][x[0]]==8 for x in owners)
    return {
        n:{"best_no_penalty":str(optimal_for_penalty(n,Fraction(0))[1]),
           "maximum_unique_count":max(exact_counts(n,a)[0] for a in subsets(n)),
           "denominator":DEN}
        for n in SIZES
    }

if __name__=="__main__":
    import json
    print("H290_EXACT "+json.dumps(verify(),sort_keys=True))

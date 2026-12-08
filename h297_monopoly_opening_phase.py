"""H297: exact three-copy opening with public appointments and private monopoly certificates.

This is a LOCAL first-round result for original 4/5/6 STANDARD, not a full
game win guarantee. Players holding all three rank-1 copies self-claim;
otherwise only publicly appointed holders claim 1. All other seats have a
non-1 discard because opening hand sizes are at least five.
"""
from fractions import Fraction
from itertools import combinations
from math import comb

CAPACITIES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
DENOMINATOR = comb(30,3)

def subsets(n):
    return (a for k in range(n+1) for a in combinations(range(n),k))

def predicted(players, nominees):
    """Exact (unique,collision,silent) physical slot placement counts."""
    sizes=CAPACITIES[players]
    A=frozenset(nominees)
    if not A.issubset(range(players)):
        raise ValueError("invalid public nominees")
    K=sum(sizes[s] for s in A)
    z=comb(30-K,3) if 30-K>=3 else 0
    u=sum(comb(30-K+sizes[s],3)-z for s in A)
    c=DENOMINATOR-z-u
    # Exactly one holder of ALL rank-1 copies is a public-nominee
    # independent success, even when that holder is outside A.
    bonus=sum(comb(size,3) for s,size in enumerate(sizes) if s not in A)
    u+=bonus
    z-=bonus
    assert min(u,c,z)>=0 and u+c+z==DENOMINATOR
    return u,c,z

def independent_slots(players, nominees):
    """Separate brute force of 4060 original physical rank-1 locations."""
    A=frozenset(nominees)
    total=[0,0,0]
    for locations in combinations(range(30),3):
        counts=tuple(sum(slot%players==seat for slot in locations)
                     for seat in range(players))
        active=sum(bool(count) and (seat in A or count==3)
                   for seat,count in enumerate(counts))
        total[min(active,2)]+=1
    return total[1],total[2],total[0]

def optimal(players, penalty):
    if penalty<0: raise ValueError("negative penalty")
    rows=[(u-penalty*c, A)
          for A in subsets(players)
          for u,c,_ in (predicted(players,A),)]
    score=max(value for value,_ in rows)
    return score,tuple(A for value,A in rows if value==score)

def verify():
    compared=0
    for n in CAPACITIES:
        for A in subsets(n):
            assert predicted(n,A)==independent_slots(n,A)
            compared+=DENOMINATOR
    assert compared==454720 # 112 sets, INCLUDING the empty certificate-only set
    for n, breakpoint, single, double in (
        (4,None,2646,2422),
        (5,Fraction(10,23),2116,2476),
        (6,Fraction(11,12),1810,2360)):
        assert predicted(n,(0,))[0:2]==(single,0)
        assert predicted(n,(0,1))[0]==double
        if breakpoint is None:
            for lam in (0,Fraction(1,10),1,2,10):
                assert all(len(A)==1 and CAPACITIES[n][A[0]]==8
                           for A in optimal(n,lam)[1])
        else:
            for lam in (0,breakpoint-Fraction(1,1000)):
                assert all(len(A)==2 for A in optimal(n,lam)[1])
            ties=optimal(n,breakpoint)[1]
            assert any(len(A)==1 for A in ties) and any(len(A)==2 for A in ties)
            for lam in (breakpoint+Fraction(1,1000),1,2,10):
                assert all(len(A)==1 for A in optimal(n,lam)[1])
    # Rigorous ALL-LAMBDA upper-envelope proof, not just a sampled grid.
    # Every candidate score is affine in lambda, so two endpoint checks
    # establish dominance on [0,switch]. Beyond switch, the winning single
    # claimant has slope 0 and all competing collision counts are >=0.
    for n in CAPACITIES:
        one=predicted(n,(0,))
        if n==4:
            assert one[1]==0
            assert all(predicted(n,A)[0]<=one[0] for A in subsets(n))
            continue
        threshold={5:Fraction(10,23),6:Fraction(11,12)}[n]
        two=predicted(n,(0,1))
        assert one[1]==0 and two[1]>0
        assert one[0]-threshold*one[1]==two[0]-threshold*two[1]
        assert all(
            predicted(n,A)[0]<=two[0] and
            predicted(n,A)[0]-threshold*predicted(n,A)[1]
                <=one[0]-threshold*one[1]
            for A in subsets(n)
        )
    return {n:{"single":predicted(n,(0,)),
               "two":predicted(n,(0,1)),
               "zero":predicted(n,())} for n in CAPACITIES}

if __name__=="__main__":
    import json
    print("H297_EXACT "+json.dumps(verify(),sort_keys=True))

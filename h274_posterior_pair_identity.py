"""H274: exact arbitrary-posterior two-target backup marginal identity.

Accepts abstract nonnegative integer weights over unordered pairs of
seat holders. No independence, equal seat capacities, or uniformity is
assumed. Pure exact probability arithmetic, not a live card strategy.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement


def scores(players, weighted_worlds, first, second, fatal_penalty=0):
    """Return exact normalized unique/collision and marginal score.

    weighted_worlds maps sorted (seat,seat) pairs to integer mass.
    """
    if not 4 <= players <= 6 or not 0 <= first < players or not 0 <= second < players or first==second:
        raise ValueError("distinct valid 4/5/6 claimants required")
    if fatal_penalty < 0:
        raise ValueError("negative collision penalty")
    mass=sum(weighted_worlds.values())
    if mass<=0:
        raise ValueError("nonempty positive posterior mass required")
    m=pi=pj=c=one=two=coll=0
    for w,weight in weighted_worlds.items():
        if weight<0 or len(w)!=2 or w!=tuple(sorted(w)) or not all(0<=x<players for x in w):
            raise ValueError("invalid hidden target-holder pair/weight")
        copies=Counter(w)
        singleton_i=int(copies[first]==1)
        singleton_j=int(copies[second]==1)
        monopoly=int(w[0]==w[1])
        single_unique=int(monopoly or singleton_i)
        pair_claims=sum(int(copies[s]>0) if s in (first,second)
                        else int(copies[s]==2) for s in range(players))
        m+=weight*monopoly
        pi+=weight*singleton_i
        pj+=weight*singleton_j
        c+=weight*int(singleton_i and singleton_j)
        one+=weight*single_unique
        two+=weight*int(pair_claims==1)
        coll+=weight*int(pair_claims==2)
    assert one==m+pi
    assert two==m+pi+pj-2*c
    assert coll==c
    base=Fraction(one,mass)
    pair=Fraction(two,mass)
    collision=Fraction(coll,mass)
    improvement=pair-base-fatal_penalty*collision
    algebra=Fraction(pj-(2+fatal_penalty)*c,mass)
    assert improvement==algebra
    return {"single_unique":base,"pair_unique":pair,
            "pair_collision":collision,"increment":improvement,
            "backup_singleton":Fraction(pj,mass),
            "joint_singletons":Fraction(c,mass),
            "monopoly":Fraction(m,mass)}


if __name__=="__main__":
    worlds={(0,1):4,(1,2):3,(0,2):1,(1,1):2}
    for candidate in (1,2):
        print("H274_EXAMPLE",candidate,scores(5,worlds,0,candidate))

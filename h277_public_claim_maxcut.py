"""H277 exact weighted MAX-CUT equivalence for local target-claim ownership.

This is a one-round theorem with exactly two surviving target-rank copies.
A privately double-copy holding outsider claims by numerical monopoly
certificate, so all monopoly holdings succeed independently of public owner
selection. Split pair holders claim iff their seats are publicly authorized.
Do NOT interpret local optimality as full-game win probability.
"""
from fractions import Fraction
from itertools import combinations
from math import comb


def slot_worlds(capacities):
    """Policy-blind physical two-target placements on remaining card slots."""
    if len(capacities) not in (4,5,6) or any(c<1 for c in capacities):
        raise ValueError("FOUR/FIVE/SIX positive residual slot counts only")
    n=len(capacities)
    worlds={(i,i):comb(capacities[i],2) for i in range(n)}
    worlds.update({(i,j):capacities[i]*capacities[j]
                   for i in range(n) for j in range(i+1,n)})
    return {k:v for k,v in worlds.items() if v}


def local_score(worlds, owners, penalty=0):
    """Counts mass of unique target plays minus lambda*collisions.

    worlds is an UNNORMALIZED posterior or physical slot-placement measure,
    not an actual opponent hand. Return a precise Fraction.
    """
    lam=Fraction(penalty)
    if lam<0:
        raise ValueError("collision penalty must be nonnegative")
    selected=set(owners)
    count=0
    if not worlds:
        raise ValueError("nonempty posterior needed")
    for (a,b),w in worlds.items():
        if w<0 or a<0 or b<a or not isinstance(w,int):
            raise ValueError("nonnegative integer weighted holder worlds")
        if a==b:  # both copies known privately to this single player
            count+=w
        elif (a in selected)!=(b in selected):
            count+=w
        elif a in selected and b in selected:
            count-=lam*w
    return Fraction(count)


def graph_cut_score(worlds, owners, penalty=0):
    """Equivalent independent graph formula, verified by skeptical tests."""
    lam=Fraction(penalty)
    selected=set(owners)
    if lam<0:
        raise ValueError("negative penalty")
    monopoly=sum(w for (a,b),w in worlds.items() if a==b)
    cut=sum(w for (a,b),w in worlds.items()
            if a!=b and ((a in selected)!=(b in selected)))
    internal=sum(w for (a,b),w in worlds.items()
                 if a!=b and a in selected and b in selected)
    return Fraction(monopoly+cut)-lam*internal


def optimize(worlds, players, penalty=0):
    """For 4..6 seats, exact global enumeration uses at most 64 subsets."""
    if players not in (4,5,6):
        raise ValueError("primary STANDARD player counts only")
    possible=tuple(range(players))
    scored=[]
    for size in range(players+1):
        for owners in combinations(possible,size):
            scored.append((local_score(worlds,owners,penalty),owners))
    best=max(score for score,_ in scored)
    # Fixed tie-breaker favors fewer claimants, then lexicographic seats.
    choice=min((owners for score,owners in scored if score==best),
               key=lambda pair:(len(pair),pair))
    return {"owners":choice,"score":best,
            "maximizers":tuple(owners for score,owners in scored if score==best)}


def second_difference(worlds, owners, a, b, penalty=0):
    """Exactly -(2+lambda)*weight of split holder edge (a,b)."""
    selected=set(owners)
    if a==b or a in selected or b in selected:
        raise ValueError("distinct new claimants must not already be selected")
    return (local_score(worlds,selected|{a,b},penalty)
            -local_score(worlds,selected|{a},penalty)
            -local_score(worlds,selected|{b},penalty)
            +local_score(worlds,selected,penalty))


if __name__=="__main__":
    for capacities in ((3,3,2,2),(3,)*5,(3,)*6):
        worlds=slot_worlds(capacities)
        for lam in (Fraction(0),Fraction(1,2),Fraction(1),
                    Fraction(2),Fraction(3)):
            best=optimize(worlds,len(capacities),lam)
            print("H277_EXACT",len(capacities),str(lam),
                  best["owners"],str(best["score"]),
                  len(best["maximizers"]),flush=True)

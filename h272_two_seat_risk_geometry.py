"""H272 exact two-copy local safety/liveness calculations.

Uniform residual slot pairs only. NOT a strategy posterior or win rate.
Independent enumeration for every FOUR/FIVE/SIX owner subset.
"""
from itertools import combinations
from fractions import Fraction
from math import comb

CAPS={4:(3,3,2,2),5:(3,)*5,6:(3,)*6}


def geometry(players, authorized, private_double=True):
    caps=CAPS[players]
    elected=frozenset(authorized)
    if not elected or any(s not in range(players) for s in elected):
        raise ValueError("nonempty valid elected set required")
    slots=[seat for seat,n in enumerate(caps) for _ in range(n)]
    counts={"unique":0,"collision":0,"silent":0}
    for a,b in combinations(range(len(slots)),2):
        copy=[0]*players
        copy[slots[a]]+=1
        copy[slots[b]]+=1
        claims=sum((v>0) if s in elected else (private_double and v==2)
                   for s,v in enumerate(copy))
        counts[{0:"silent",1:"unique"}.get(claims,"collision")]+=1
    N=sum(caps)
    A=sum(caps[s] for s in elected)
    expect_unique=A*(N-A)+sum(comb(caps[s],2) for s in elected)
    if private_double:
        expect_unique+=sum(comb(caps[s],2) for s in range(players) if s not in elected)
    expect_collision=sum(caps[s]*caps[t] for s,t in combinations(sorted(elected),2))
    total=comb(N,2)
    assert counts["unique"]==expect_unique
    assert counts["collision"]==expect_collision
    assert sum(counts.values())==total
    return {"players":players,"authorized":tuple(sorted(elected)),
            "private_double":private_double,"counts":counts,"total":total,
            "unique":Fraction(counts["unique"],total),
            "collision":Fraction(counts["collision"],total),
            "silent":Fraction(counts["silent"],total)}


def nondominated(players, private_double=True):
    options=[geometry(players,pair,private_double)
             for k in range(1,players+1)
             for pair in combinations(range(players),k)]
    return [x for x in options if not any(
        (y["unique"]>=x["unique"] and y["collision"]<=x["collision"])
        and (y["unique"]>x["unique"] or y["collision"]<x["collision"])
        for y in options)]


if __name__=="__main__":
    for players,elected in ((4,(0,2)),(5,(0,1)),(6,(0,1))):
        print("H272_GEOMETRY",geometry(players,elected))
        print("H272_FRONTIER",[(x["authorized"],str(x["unique"]),str(x["collision"]))
                               for x in nondominated(players)])

"""H271: exact local limits of collision-free double-target rank ownership.

Two target cards remain, uniform across residual slots. These are policy-blind
geometric probabilities, NOT posterior or full-game win-rate estimates.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

CAPACITIES = {4:(3,3,2,2), 5:(3,)*5, 6:(3,)*6}
OWNER = {4:3, 5:0, 6:0}


def exact_ceiling(players, owner=None):
    caps = CAPACITIES[players]
    owner = OWNER[players] if owner is None else owner
    if owner not in range(players): raise ValueError("owner outside game")
    slots = [s for s,cap in enumerate(caps) for _ in range(cap)]
    counts = Counter()
    for i,j in combinations(range(len(slots)),2):
        a,b=slots[i],slots[j]
        if a==owner or b==owner: counts["owner_holds"]+=1
        elif a==b: counts["nonowner_private_double"]+=1
        else: counts["vacant_split"]+=1
    total=comb(len(slots),2)
    same=sum(comb(cap,2) for s,cap in enumerate(caps) if s!=owner)
    expected={"owner_holds":total-comb(len(slots)-caps[owner],2),
              "nonowner_private_double":same,
              "vacant_split":comb(len(slots)-caps[owner],2)-same}
    assert dict(counts)==expected
    return {"players":players,"owner":owner,"total":total,"counts":dict(counts),
            "owner_coverage":Fraction(counts["owner_holds"],total),
            "private_certificate_gain":Fraction(same,total),
            "maximum_coverage":Fraction(counts["owner_holds"]+same,total),
            "uncovered_vacant_split":Fraction(counts["vacant_split"],total),
            "vacancy_rescue_fraction":Fraction(same,same+counts["vacant_split"])}


def singleton_indistinguishability(players,owner=None):
    """A singleton nonowner cannot always claim safely without public exclusion.

    Same own rank count in worlds A and B; second target belongs to owner
    in A (causing collision if claimed), but to a different nonowner in B.
    This is LOCAL, and does not exclude public histories proving owner absence.
    """
    caps=CAPACITIES[players]
    owner=OWNER[players] if owner is None else owner
    witness=[]
    for claimant in range(players):
        if claimant==owner: continue
        other=next(s for s in range(players) if s not in (claimant,owner))
        a=[0]*players
        b=[0]*players
        a[claimant]=b[claimant]=1
        a[owner]=1
        b[other]=1
        assert all(v<=cap for v,cap in zip(a,caps))
        assert all(v<=cap for v,cap in zip(b,caps))
        witness.append((claimant,tuple(a),tuple(b)))
    return witness


if __name__=="__main__":
    for n in CAPACITIES:
        print(exact_ceiling(n),singleton_indistinguishability(n))

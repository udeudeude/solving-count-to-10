"""H630 exact paired difference when ADDING a second rank-one public nominee.

This is a NEW joint-deal overlap identity for the ALREADY KNOWN H345
first-row rank-one charter, NOT a new H345 marginal optimum.
One physical card per active seat; every >=2 rank-one holder claims;
one-copy holder claims iff nominated; original 30-card triple deck.
"""
from collections import Counter
from itertools import combinations,product
from math import comb,prod
import json

CAP={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
SECOND={4:1,5:1,6:3}
DEN=comb(30,3)
EXPECTED={
    4:dict(both=1652,only_one=1456,only_two=392,neither=560),
    5:dict(both=1828,only_one=1008,only_two=648,neither=576),
    6:dict(both=1810,only_one=750,only_two=750,neither=750),
}

def nominate(counts,nominees):
    return sum(m>=2 or (m==1 and seat in nominees)
               for seat,m in enumerate(counts))==1

def direct_slots(n):
    slots=[seat for seat,cap in enumerate(CAP[n]) for _ in range(cap)]
    assert len(slots)==30
    result=Counter()
    witnesses={}
    for subset in combinations(range(30),3):
        ownership=Counter(slots[i] for i in subset)
        counts=tuple(ownership[i] for i in range(n))
        one=nominate(counts,{0})
        two=nominate(counts,{0,SECOND[n]})
        k=("both" if one and two else "only_one" if one else
           "only_two" if two else "neither")
        result[k]+=1
        witnesses.setdefault(k,counts)
    return dict(result),witnesses

def occupancy_weighted(n):
    result=Counter()
    for counts in product(range(4),repeat=n):
        if sum(counts)!=3:continue
        weight=prod(comb(h,k) for h,k in zip(CAP[n],counts))
        if not weight:continue
        one=nominate(counts,{0})
        two=nominate(counts,{0,SECOND[n]})
        key=("both" if one and two else "only_one" if one else
             "only_two" if two else "neither")
        result[key]+=weight
    return dict(result)

def closed_form(n):
    """New pointwise first-difference exact theorem."""
    sizes=CAP[n]
    j=SECOND[n]
    spectators=[i for i in range(n) if i not in (0,j)]
    second_only=sizes[j]*sum(sizes[a]*sizes[b]
                             for a,b in combinations(spectators,2))
    all_switch=sizes[j]*comb(30-sizes[j],2)
    return dict(only_two=second_only,
                only_one=all_switch-second_only,
                total_switched=all_switch)

def study(n):
    direct,witnesses=direct_slots(n)
    weighted=occupancy_weighted(n)
    identity=closed_form(n)
    assert direct==weighted==EXPECTED[n],(n,direct,weighted)
    assert sum(direct.values())==DEN
    assert direct["only_one"]==identity["only_one"]
    assert direct["only_two"]==identity["only_two"]
    assert direct["only_one"]+direct["only_two"]==identity["total_switched"]
    return dict(players=n,capacities=CAP[n],denominator=DEN,
                singleton_nominee_one=0,
                extra_singleton_nominee=SECOND[n],
                paired=direct,
                one_nominee_unique=direct["both"]+direct["only_one"],
                two_nominee_unique=direct["both"]+direct["only_two"],
                exactly_one_rank1_in_extra_seat=identity["total_switched"],
                exact_switch_probability=identity["total_switched"]/DEN,
                witnesses=witnesses,
                independent_original_slot_and_multiset_methods_agree=True,
                scope="first-row rank1 ONLY; no altered full-game victories")
if __name__=="__main__":
    for n in (4,5,6):
        print("H630_EXACT",json.dumps(study(n),sort_keys=True),flush=True)

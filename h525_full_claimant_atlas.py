"""H525 complete disjoint public first-three-rank nominee geometry.

Exhaust ALL publicly preassigned disjoint NONEMPTY three-rank claimant charts
on the original 30-card STANDARD 4/5/6 deck. Opening occupancy theorem only,
not complete-game winning rates and not an original-play legality guarantee
when someone lacks any rank >=4 filler.
"""
import json
from collections import Counter,defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb,factorial

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}

@lru_cache(None)
def compositions(total,n):
    if n==1:
        return ((total,),)
    return tuple((x,)+tail for x in range(total+1)
                 for tail in compositions(total-x,n-1))

def check(sizes,groups):
    n=len(sizes)
    if n not in SIZES or tuple(sizes)!=SIZES[n] or len(groups)!=3:
        raise ValueError("only original STANDARD 4/5/6 dealer")
    flat=[s for g in groups for s in g]
    if not all(groups) or sorted(flat)!=list(range(n)):
        raise ValueError("three disjoint nonempty groups must partition seats")

def exact_dp(sizes,groups):
    """Independent sequential physical slot hypergeometric enumeration."""
    check(sizes,groups)
    n=len(sizes)
    states={tuple(sizes):1}
    for group in groups:
        new=defaultdict(int)
        for rem,weight in states.items():
            for triple in compositions(3,n):
                if sum(triple[s]>0 for s in group)!=1:
                    continue
                if any(triple[s]>rem[s] for s in range(n)):
                    continue
                slots=1
                for s in range(n):
                    slots*=comb(rem[s],triple[s])
                dest=tuple(rem[s]-triple[s] for s in range(n))
                new[dest]+=weight*slots
        states=new
    return Fraction(sum(states.values()),comb(30,3)*comb(27,3)*comb(24,3))

def exact_labelled(sizes,groups):
    """Second algorithm: multinomials for three labeled rank triplets.

    Remaining rank4..10 physical cards are all distinct; full labeled
    partitions of the remaining 21 positions supply independent weights.
    """
    check(sizes,groups)
    n=len(sizes)
    cases=[]
    for group in groups:
        current=[]
        for a in compositions(3,n):
            if sum(a[s]>0 for s in group)!=1:
                continue
            den=1
            for v in a: den*=factorial(v)
            current.append((a,factorial(3)//den))
        cases.append(current)
    fav=0
    for a,wa in cases[0]:
        for b,wb in cases[1]:
            for c,wc in cases[2]:
                remaining=tuple(sizes[s]-a[s]-b[s]-c[s] for s in range(n))
                if min(remaining)<0:
                    continue
                den=1
                for v in remaining:den*=factorial(v)
                fav+=wa*wb*wc*(factorial(21)//den)
    total_den=1
    for h in sizes:total_den*=factorial(h)
    return Fraction(fav,factorial(30)//total_den)

def groups_from_labels(labels):
    return tuple(tuple(i for i,v in enumerate(labels) if v==r)
                 for r in range(3))

def representative(n,composition):
    assert sum(composition)==n and min(composition)>0
    labels=tuple(i for i,sz in enumerate(composition) for _ in range(sz))
    return groups_from_labels(labels)

def complete_atlas():
    out={}
    for n,sizes in SIZES.items():
        shape={}
        if n==4:
            atlas={}
            for labels in product(range(3),repeat=n):
                if set(labels)!={0,1,2}:continue
                g=groups_from_labels(labels)
                p=exact_dp(sizes,g)
                atlas[str(g)]=p
                key=tuple(len(a) for a in g)
                shape.setdefault(str(key),set()).add(p)
            assert len(atlas)==36
            assert max(atlas.values())==Fraction(1918342,8254125)
            assert min(atlas.values())==Fraction(13150193,71535750)
            assert sum(p==max(atlas.values()) for p in atlas.values())==6
            # ALL 36 public charts tested, not just a fixed role-size template.
            out[n]={"all_charts":len(atlas),"global_optimum":max(atlas.values()),
                    "global_worst":min(atlas.values()),
                    "optimal_seat_charts":6}
        else:
            for a in range(1,n-1):
                for b in range(1,n-a):
                    c=n-a-b
                    g=representative(n,(a,b,c))
                    p=exact_dp(sizes,g)
                    shape[str((a,b,c))]={p}
            num=3**n-3*(2**n)+3
            # Full seat-assignment enumeration reduces to these shape classes
            # because original FIVE/SIX seat capacities are identical.
            best=max(next(iter(v)) for v in shape.values())
            worst=min(next(iter(v)) for v in shape.values())
            out[n]={"all_charts_by_equal_seat_symmetry":num,
                    "group_size_classes":len(shape),
                    "global_optimum":best,"global_worst":worst}
        out[n]["shape_values"]={
            k:sorted(str(x) for x in vals) for k,vals in shape.items()}
    assert out[5]["global_optimum"]==Fraction(26882957,150225075)
    assert out[6]["global_optimum"]==Fraction(14735,78039)
    return out

def report():
    atlas=complete_atlas()
    return {str(n):{
        k: str(v) if isinstance(v,Fraction) else v
        for k,v in atlas[n].items()} for n in (4,5,6)}

if __name__=="__main__":
    print("H525_COMPLETE_ATLAS "+json.dumps(report(),sort_keys=True))

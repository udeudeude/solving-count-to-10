"""H527: exact four-rank public claimant occupancy, original STANDARD 4/5/6.
Restricted opening-only theorem, not a complete-game success probability.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product, combinations
from math import comb, factorial

SIZES = {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}

@lru_cache(None)
def rank_allocations(n):
    def rec(left,k):
        if k==1:
            yield (left,)
        else:
            for x in range(left+1):
                for rest in rec(left-x,k-1):
                    yield (x,)+rest
    return tuple(rec(3,n))

def validate(sizes,groups):
    n=len(sizes)
    if n not in SIZES or tuple(sizes)!=SIZES[n]:
        raise ValueError("only original STANDARD four/five/six")
    if len(groups)!=4 or not all(groups):
        raise ValueError("four nonempty public groups required")
    if sorted(s for g in groups for s in g)!=list(range(n)):
        raise ValueError("groups must partition seats")

def hypergeometric(sizes,groups):
    """Physical-slot count, conditional multivariate hypergeometric stages."""
    validate(sizes,groups)
    n=len(sizes)
    states={tuple(sizes):1}
    for group in groups:
        new=defaultdict(int)
        for remaining,ways in states.items():
            for a in rank_allocations(n):
                if sum(a[s]>0 for s in group)!=1:continue
                if any(a[s]>remaining[s] for s in range(n)):continue
                w=ways
                for s in range(n):w*=comb(remaining[s],a[s])
                dst=tuple(remaining[s]-a[s] for s in range(n))
                new[dst]+=w
        states=new
    return Fraction(sum(states.values()),comb(30,3)*comb(27,3)*comb(24,3)*comb(21,3))

def labelled(sizes,groups):
    """Independent labeled-card factorial count, no physical-slot odds."""
    validate(sizes,groups)
    n=len(sizes)
    states={tuple(sizes):1}
    for group in groups:
        new=defaultdict(int)
        for remaining,ways in states.items():
            for a in rank_allocations(n):
                if sum(a[s]>0 for s in group)!=1:continue
                if any(a[s]>remaining[s] for s in range(n)):continue
                den=1
                for x in a:den*=factorial(x)
                w=ways*(factorial(3)//den)
                dst=tuple(remaining[s]-a[s] for s in range(n))
                new[dst]+=w
        states=new
    favourable=0
    for remaining,ways in states.items():
        den=1
        for x in remaining:den*=factorial(x)
        favourable+=ways*(factorial(18)//den)
    total_den=1
    for x in sizes:total_den*=factorial(x)
    return Fraction(favourable,factorial(30)//total_den)

def from_labels(labels):
    return tuple(tuple(i for i,v in enumerate(labels) if v==j) for j in range(4))

def compositions(n,parts):
    if parts==1:
        if n>0:yield (n,)
    else:
        for x in range(1,n-parts+2):
            for tail in compositions(n-x,parts-1):
                yield (x,)+tail

def representative(shape):
    return from_labels(tuple(i for i,k in enumerate(shape) for _ in range(k)))

def exact_forced_filler(n):
    """Original-deal probability anyone lacks a rank >=5.
    No three seats can simultaneously own only the 12 ranks1..4 cards.
    """
    sizes=SIZES[n]
    p=sum((Fraction(comb(12,h),comb(30,h)) for h in sizes),Fraction())
    for i,j in combinations(range(n),2):
        a,b=sizes[i],sizes[j]
        if a+b<=12:
            p-=Fraction(comb(12,a)*comb(12-a,b),comb(30,a)*comb(30-a,b))
    return p

def atlas():
    result={}
    for n,sizes in SIZES.items():
        if n==4:
            charts=[from_labels(labels) for labels in product(range(4),repeat=n)
                    if set(labels)==set(range(4))]
            assert len(charts)==24
        else:
            charts=[representative(shape) for shape in compositions(n,4)]
            assert len(charts)==comb(n-1,3)
        vals=[(g,hypergeometric(sizes,g)) for g in charts]
        for g,p in vals:assert p==labelled(sizes,g),(n,g,p)
        best=max(p for _,p in vals)
        result[n]={"charts_or_shape_classes":len(charts),
                   "total_labeled_charts":4**n-4*3**n+6*2**n-4,
                   "best":best,"worst":min(p for _,p in vals),
                   "best_groups":[g for g,p in vals if p==best],
                   "forced_low_only_probability":exact_forced_filler(n)}
    return result

if __name__=="__main__":
    for n,row in atlas().items():
        print("H527_EXACT",n,{k:str(v) for k,v in row.items()})

"""H299 exact original 4/5/6 STANDARD rank-one multiplicity protocol phase diagram.

Players decide whether to claim rank 1 based on private OWN count of ones:
zero -> never; one/two -> independently fixed seat-specific public bits;
three -> always (collision-free). Other card ranks do not affect these bits.
Local first-turn U-lambda*C; NOT an entire-game winning guarantee.
"""
from itertools import product
from math import comb
from fractions import Fraction
from functools import lru_cache

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
DEN=comb(30,3)

@lru_cache(None)
def weighted_allocations(n):
    capacities=SIZES[n]
    rows=[]
    for copies in product(range(4),repeat=n):
        if sum(copies)!=3:continue
        mass=1
        for size,k in zip(capacities,copies):
            mass*=comb(size,k)
        if mass: rows.append((copies,mass))
    assert sum(w for _,w in rows)==DEN
    return tuple(rows)

def score(n,singletons,doubles):
    """Exact original physical (unique,collision,silent) numerators."""
    if (singletons<0 or doubles<0 or singletons>=1<<n
        or doubles>=1<<n):
        raise ValueError("invalid one-/two-copy appointment mask")
    u=c=0
    for copies,mass in weighted_allocations(n):
        claimants=sum(bool(k) and (k==3 or
                     (k==1 and singletons>>s&1) or
                     (k==2 and doubles>>s&1))
                     for s,k in enumerate(copies))
        if claimants==1:u+=mass
        elif claimants>=2:c+=mass
    return u,c,DEN-u-c

@lru_cache(None)
def score_types(n):
    # Exhaust ALL 2**(2*n) private numerical multiplicity strategies,
    # keeping a representative of every distinct (U,C) score.
    result={}
    for s in range(1<<n):
        for d in range(1<<n):
            result.setdefault(score(n,s,d),(s,d))
    assert len(result)>0
    return result

def optimum(n,penalty):
    if penalty<0:raise ValueError("negative collision penalty")
    rows=score_types(n)
    best=max(u-penalty*c for u,c,_ in rows)
    return best,tuple((u,c,m) for (u,c,_),m in rows.items()
                     if u-penalty*c==best)

def envelope():
    # Each row (interval-left-end, U, C, (singleton-bitmask, double-bitmask))
    return {
        4:((Fraction(0),3108,560,(1,15)),
           (Fraction(3,4),2940,336,(1,13)),
           (Fraction(7,8),2646,0,(1,1))),
        5:((Fraction(0),2836,360,(1,31)),
           (Fraction(2),2116,0,(1,1))),
        6:((Fraction(0),2560,250,(1,63)),
           (Fraction(3),1810,0,(1,1)))
    }

def verify():
    comparisons=0
    for n,segments in envelope().items():
        strategies=score_types(n)
        comparisons+=1<<(2*n)
        # All scores are affine in collision penalty. Compare every strategy
        # at EVERY exact switch; two endpoint comparisons imply dominance
        # throughout each interval, not just at sampled penalty values.
        for index,(lam,u,c,masks) in enumerate(segments):
            assert score(n,*masks)[:2]==(u,c)
            assert optimum(n,lam)[0]==u-lam*c
            assert all(U-lam*C<=u-lam*c for U,C,_ in strategies)
            if index:
                _prev,oldU,oldC,_m=segments[index-1]
                assert oldU-lam*oldC==u-lam*c
        assert segments[-1][2]==0
        # Beyond the last breakpoint, the zero-collision winner with slope
        # zero cannot be overtaken by a line with nonpositive slope.
        assert optimum(n,Fraction(1000))[0]==segments[-1][1]
    assert comparisons==5376
    # Independent consistency with the pre-existing H186 unrestricted
    # count-only local unique-claim optimum at collision penalty zero.
    assert {n:optimum(n,Fraction(0))[0] for n in SIZES}=={
        4:3108,5:2836,6:2560}
    return {n:{"policies":1<<(2*n),"distinct_physical_scores":len(score_types(n)),
               "phase":[[str(lam),u,c,list(mask)] for lam,u,c,mask in envelope()[n]]}
            for n in SIZES}

if __name__=="__main__":
    import json
    print("H299_EXACT "+json.dumps(verify(),sort_keys=True))

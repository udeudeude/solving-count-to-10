"""H554 independent exact rank-four rank-stock / public-information zonotope.

Independently weighted physical rank multisets, one-seat marginal only.
All 4/5/6 original STANDARD seat sizes. No winner or joint-posterior claim.
"""
from math import comb, log2
from collections import defaultdict
from functools import lru_cache

BASE={4:(1,6,0,6),5:(1,1,2,4,6),6:(1,1,2,2,4,4)}
RISK={4:5,5:3,6:7}
BEST={4:5,5:31,6:15}

@lru_cache(None)
def compositions(n,k=10):
    if k==0:
        return ((),) if n==0 else ()
    return tuple((v,)+t for v in range(min(3,n)+1)
                 for t in compositions(n-v,k-1))

def pick(counts,roles):
    for v in range(1,5):
        if roles & (1<<(v-1)) and counts[v-1]:
            return v
    high=[v for v in range(5,11) if counts[v-1]]
    if high:
        doubled=[v for v in high if counts[v-1]>=2]
        return max(doubled if doubled else high)
    return min(v for v,c in enumerate(counts,1) if c)

def entropy(vals):
    total=sum(vals)
    return -sum(x/total*log2(x/total) for x in vals if x) if total else 0.

@lru_cache(None)
def stats(n,seat,bit):
    assert n in BASE and 0<=seat<n and bit in (0,1)
    size=(8 if seat<2 else 7) if n==4 else 30//n
    roles=BASE[n][seat] | (bit<<3)
    joint=defaultdict(int)
    out=defaultdict(int)
    retained=total=0
    for counts in compositions(size):
        weight=1
        for c in counts:
            weight*=comb(3,c)
        action=pick(counts,roles)
        remains=int(counts[3]>int(action==4))
        joint[action,remains]+=weight
        out[action]+=weight
        retained+=weight*remains
        total+=weight
    assert total==comb(30,size)
    prior=entropy((retained,total-retained))
    conditional=sum(out[a]/total*entropy((joint[a,0],joint[a,1])) for a in out)
    return (retained/total,prior-conditional,conditional,prior)

def point(n,mask):
    values=[stats(n,s,int(bool(mask&(1<<s)))) for s in range(n)]
    return tuple(sum(a[k] for a in values)/n for k in range(4))

def atlas():
    report={}
    for n in (4,5,6):
        points={mask:point(n,mask) for mask in range(1<<n)}
        risk=RISK[n]
        dominated=[m for m in points if m!=risk
                   and points[m][0]>=points[risk][0]-1e-12
                   and points[m][1]>=points[risk][1]-1e-12
                   and (points[m][0]>points[risk][0]+1e-12
                        or points[m][1]>points[risk][1]+1e-12)]
        effects={s:tuple(stats(n,s,1)[k]-stats(n,s,0)[k] for k in (0,1))
                 for s in range(n)}
        for mask,values in points.items():
            for k in (0,1):
                affine=points[0][k]+sum(effects[s][k]/n
                                        for s in range(n) if mask>>s&1)
                assert abs(affine-values[k])<1e-12
        report[str(n)]={
            "masks":1<<n,"risk_mask":risk,"throughput_mask":BEST[n],
            "risk_retention":points[risk][0],
            "risk_mutual_information_bits":points[risk][1],
            "risk_dominated_by":dominated,
            "four_dominator_11":points[11][:2] if n==4 else None,
            "seat_bit_effects":effects,
            "distinct_coordinate_points":len({
                tuple(round(z,12) for z in v[:2]) for v in points.values()}),
            "affine_identity_verified_all_masks":True}
    return report

if __name__=="__main__":
    import json
    print("H554_EXACT "+json.dumps(atlas(),sort_keys=True))

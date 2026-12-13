"""H635: exact selection-conditioned pooled future-rank information.

Follow H634 but select only deals in which the specified rank-one nomination
charter yields exactly ONE rank-one claimant in the opening. This conditions
on DIFFERENT event sets for different charters: no causal sign interpretation.
"""
from collections import Counter
from math import comb,prod
import json
from h634_future_block_channel import SIZES,CASES,compositions,claimant,entropy

SUCCESS={(4,1):(3108,2044),(4,2):(3108,2121),
         (5,1):(2836,2476),(6,3):(2560,2560)}

def conditioned(sizes,k,nominees):
    tables=[[Counter() for _ in range(4)] for _ in sizes]
    mass=0
    for a in compositions(3,sizes):
        y=claimant(a,nominees)
        if len(y)!=1:continue
        rest=tuple(s-x for s,x in zip(sizes,a))
        wa=prod(comb(s,x) for s,x in zip(sizes,a))
        for b in compositions(3*k,rest):
            w=wa*prod(comb(r,x) for r,x in zip(rest,b))
            mass+=w
            for i in range(len(sizes)):
                own=(a[i],b[i])
                h,hy,hb,hby=tables[i]
                h[own]+=w;hy[own,y]+=w;hb[a[i],b]+=w;hby[a[i],b,y]+=w
    values=[entropy(hy)+entropy(hb)-entropy(hby)-entropy(h)
            for h,hy,hb,hby in tables]
    assert all(x>=-1e-8 for x in values)
    return {"mass":mass,"mean_bits":sum(values)/len(values),
            "per_receiver":values}

def pointwise_selection(sizes,extra):
    # Exact H630 pointwise identity: a changed Y changes singleton success.
    cases=Counter()
    for a in compositions(3,sizes):
        first=claimant(a,(0,))
        second=claimant(a,(0,extra))
        mass=prod(comb(s,x) for s,x in zip(sizes,a))
        if a[extra]==1:
            assert first!=second
            assert (len(first)==1)!=(len(second)==1)
        else:
            assert first==second
        if len(first)==len(second)==1:assert first==second
        cases[(len(first)==1,len(second)==1)]+=mass
    assert sum(cases.values())==4060
    return {"both":cases[True,True],"old_only":cases[True,False],
            "new_only":cases[False,True],"neither":cases[False,False]}

def analyze():
    result=[]
    for n,j in CASES:
        curve=[]
        for k in range(1,10):
            old=conditioned(SIZES[n],k,(0,))
            new=conditioned(SIZES[n],k,(0,j))
            assert old["mass"]==SUCCESS[n,j][0]*comb(27,3*k)
            assert new["mass"]==SUCCESS[n,j][1]*comb(27,3*k)
            curve.append({"k":k,"old":old["mean_bits"],
                          "new":new["mean_bits"],
                          "difference":new["mean_bits"]-old["mean_bits"],
                          "old_mass":old["mass"],"new_mass":new["mass"]})
        if n in (5,6):
            assert all(x["difference"]<0 for x in curve[:-1])
            assert curve[-1]["difference"]>0
        else:
            assert all(x["difference"]>0 for x in curve)
        result.append({"players":n,"extra_nominee":j,"curve":curve,
                       "paired_rank_one":pointwise_selection(SIZES[n],j)})
    return {"study":"H635","cases":result,
            "caveat":"Comparing different success-selected physical-deal populations: sign inversion is SELECTION, not a same-deal causal communication improvement/loss; actual played filler and game victories not modeled."}

if __name__=="__main__":print("H635_EXACT "+json.dumps(analyze(),sort_keys=True))

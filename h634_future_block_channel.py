"""H634 exact conditional information about a BLOCK of k future ranks.

Rank1 claimant-seat set Y, rank1 a_i, and aggregate ownership B_i of
k designated future ranks (3k physical cards). The other ranks are pooled,
not treated as independent. Each profile weight is the exact original physical
C(s_i,a_i)*C(s_i-a_i,B_i). One vs two publicly nominated singleton seats.
"""
from collections import Counter
from math import comb, log2, prod
import json

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
CASES=((4,1),(4,2),(5,1),(6,3))

def compositions(total, cap):
    if len(cap)==1:
        if 0<=total<=cap[0]:
            yield (total,)
    else:
        for v in range(max(0,total-sum(cap[1:])),min(cap[0],total)+1):
            for rest in compositions(total-v,cap[1:]):
                yield (v,)+rest

def entropy(c):
    total=sum(c.values())
    return -sum((v/total)*log2(v/total) for v in c.values() if v)

def claimant(a, nominees):
    return tuple(i for i,x in enumerate(a) if x>=2 or (x==1 and i in nominees))

def measure(sizes,k,nominees):
    counters=[[Counter() for _ in range(4)] for _ in sizes]
    exact_mass=0
    rows=0
    for a in compositions(3,sizes):
        remaining=tuple(s-x for s,x in zip(sizes,a))
        w_a=prod(comb(s,x) for s,x in zip(sizes,a))
        y=claimant(a,nominees)
        for b in compositions(3*k,remaining):
            weight=w_a*prod(comb(m,v) for m,v in zip(remaining,b))
            rows+=1
            exact_mass+=weight
            for i in range(len(sizes)):
                own=(a[i],b[i])
                h,hy,hb,hby=counters[i]
                h[own]+=weight
                hy[own,y]+=weight
                hb[a[i],b]+=weight
                hby[a[i],b,y]+=weight
    expected=comb(30,3)*comb(27,3*k)
    assert exact_mass==expected,(k,len(sizes),exact_mass,expected)
    v=[]
    for h,hy,hb,hby in counters:
        val=entropy(hy)+entropy(hb)-entropy(hby)-entropy(h)
        assert -1e-8<=val<=entropy(hy)-entropy(h)+1e-8,(k,val)
        v.append(max(0,val))
    return {"k":k,"mass":exact_mass,"profiles":rows,"bits_per_receiver":v,
            "mean_bits":sum(v)/len(v)}

def analyze():
    cases=[]
    for n,second in CASES:
        sizes=SIZES[n]
        values=[]
        for k in range(1,10):
            old=measure(sizes,k,(0,))
            new=measure(sizes,k,(0,second))
            values.append({"k":k,"old":old["mean_bits"],
                           "new":new["mean_bits"],
                           "increment":new["mean_bits"]-old["mean_bits"],
                           "profiles":old["profiles"],"mass":old["mass"],
                           "extra_nominee_private_increment":
                              new["bits_per_receiver"][second]-old["bits_per_receiver"][second]})
        assert abs(values[0]["increment"]-{
            (4,1):0.0007439135527429475,
            (4,2):0.001151949848933187,
            (5,1):0.001664034116952353,
            (6,3):0.00258786353937819,
        }[(n,second)])<1e-8
        assert abs(values[-1]["increment"]-{
            (4,1):0.169216,
            (4,2):0.227040,
            (5,1):0.339051,
            (6,3):0.455916176547958,
        }[(n,second)])<2e-6
        assert all(abs(v["extra_nominee_private_increment"])<1e-8 for v in values)
        cases.append({"players":n,"second_nominee":second,"curve":values})
    return {"study":"H634", "cases":cases,
            "caveat":"Only rank-one claim set as public observation; pooled future-rank owner COUNTS, not identities or surviving cards, not full row, not game wins."}

if __name__=="__main__":
    print("H634_EXACT "+json.dumps(analyze(),sort_keys=True))

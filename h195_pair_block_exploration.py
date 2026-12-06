"""H195 exploratory multiple-seat joint search over legal private rank signals.

Unlike H193's PROVED global optimum for changing any two seats from H186,
this is a RANDOM-RESTART PAIR-BLOCK COORDINATE ASCENT experiment permitting
three or more players to depart from H186. A local optimum is NOT proof.
No live opponent cards or public-game victory optimization is involved.
"""
from itertools import combinations
from random import Random
from h193_pair_signal import worlds,exact,claim,bit

def pair_best(n,i,j,masks):
    """Optimal simultaneous complete 8-bit action-table change at seats i,j."""
    A=[0]*8;B=[0]*8;Q=[[0]*8 for _ in range(8)]
    for c,d,w in worlds(n):
        t=bit(c[i],d[i]);u=bit(c[j],d[j])
        bb=[]
        for k in range(n):
            z=claim(n,k,c[k]);v=bit(c[k],d[k])
            if v is not None and masks[k]>>v&1:z=not z
            bb.append(int(z))
        bi,bj=bb[i],bb[j]
        others=sum(bb)-bi-bj
        def score(a,b):return int(others+a+b==1)
        z=score(bi,bj)
        aa=score(1-bi,bj) if t is not None else z
        b=score(bi,1-bj) if u is not None else z
        both=score(1-bi,1-bj) if t is not None and u is not None else z
        if t is not None:A[t]+=w*(aa-z)
        if u is not None:B[u]+=w*(b-z)
        if t is not None and u is not None:Q[t][u]+=w*(both-aa-b+z)
    gainbest=0
    candidate=(0,0)
    for a in range(256):
        active=[t for t in range(8) if a>>t&1]
        value=sum(A[t] for t in active)
        b=0
        for u in range(8):
            coeff=B[u]+sum(Q[t][u] for t in active)
            if coeff>0:value+=coeff;b|=1<<u
        if value>gainbest:
            gainbest=value;candidate=(a,b)
    return gainbest,candidate

def ascend(n,masks,passes=4):
    """Cycle exact pair-block improvements; may converge to local, not global."""
    masks=list(masks)
    for _ in range(passes):
        gain=0
        for i,j in combinations(range(n),2):
            delta,(a,b)=pair_best(n,i,j,masks)
            if delta:
                old=exact(n,dict(enumerate(masks)))
                masks[i]^=a;masks[j]^=b
                now=exact(n,dict(enumerate(masks)))
                assert now-old==delta,(n,i,j,delta,now-old)
                gain+=delta
        if not gain:break
    return exact(n,dict(enumerate(masks))),tuple(masks)

def cohort(restarts=40):
    if not 1<=restarts<=200:raise ValueError("frozen limited exploratory restarts only")
    results=[]
    for n in (4,5,6):
        rng=Random(195000+n)
        base=exact(n,{})
        champion=(base,(0,)*n)
        scores=[]
        for _ in range(restarts):
            initial=tuple(rng.randrange(256) for _ in range(n))
            value,mask=ascend(n,initial,4)
            scores.append(value)
            if value>champion[0]:champion=(value,mask)
        result={"players":n,"restarts":restarts,"baseline_mass":base,
                "best_mass":champion[0],"minimum_mass":min(scores),
                "baseline_recovered":sum(x==base for x in scores),
                "inferior_final":sum(x<base for x in scores)}
        print("H195_EXPLORATORY",result,flush=True)
        results.append(result)
    return results

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--restarts",type=int,default=40)
    arg=parser.parse_args()
    cohort(arg.restarts)

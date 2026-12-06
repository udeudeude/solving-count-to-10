"""H193: globally optimize TWO collaborating seats' full rank-two-contingent
rank-one claimant codebooks, leaving all other seats on H186.

Only a player's own rank-one and rank-two multiplicities enter actions.
This is an exact FIRST-ROUND SINGLETON objective, NOT complete-game success.
"""
from itertools import combinations
from functools import lru_cache
from math import comb

CAP={4:(8,8,7,7),5:(6,8,0),6:(5,)*6}
# The FIVE tuple above is overwritten deliberately to the legal equal deal.
CAP[5]=(6,)*5
LEAD={4:(0,),5:(0,),6:(0,1)}

def parts(s,n):
    if n==1:
        yield (s,)
    else:
        for k in range(s+1):
            for t in parts(s-k,n-1):
                yield (k,)+t

@lru_cache(None)
def worlds(n):
    if n not in CAP:raise ValueError("FOUR/FIVE/SIX STANDARD only")
    out=[]
    for c in parts(3,n):
        for d in parts(3,n):
            if any(c[k]+d[k]>CAP[n][k] for k in range(n)):continue
            weight=1
            for k in range(n):
                weight*=comb(CAP[n][k],c[k])*comb(CAP[n][k]-c[k],d[k])
            out.append((c,d,weight))
    assert sum(w for _,_,w in out)==comb(30,3)*comb(27,3)
    return tuple(out)

def claim(n,seat,c):
    return c>=2 or c==1 and seat in LEAD[n]

def bit(c,d):
    return 4*(c-1)+d if c in (1,2) else None

def exact(n,changes):
    """Independent direct weighted enumeration of any seat-codebook masks."""
    val=0
    for c,d,w in worlds(n):
        z=0
        for k in range(n):
            b=claim(n,k,c[k])
            t=bit(c[k],d[k])
            if t is not None and changes.get(k,0)>>t&1:b=not b
            z+=b
        if z==1:val+=w
    return val

def pair_opt(n,i,j):
    """All 2^8 x 2^8 codebook pairs optimized without approximations.

    Multilinearity: fixing seat i's complete 8-bit table makes each of
    seat j's 8 contingent bits independent. For each of 256 i masks,
    choose all positive j marginal improvements. Works because each world
    depends on at most one type bit at each seat.
    """
    if not(0<=i<j<n):raise ValueError("two distinct ordered active seats")
    A=[0]*8;B=[0]*8;Q=[[0]*8 for _ in range(8)]
    def f(o,bi,bj):return int(o+bi+bj==1)
    for c,d,w in worlds(n):
        t=bit(c[i],d[i]);u=bit(c[j],d[j])
        bi=int(claim(n,i,c[i]));bj=int(claim(n,j,c[j]))
        o=sum(claim(n,k,c[k]) for k in range(n) if k not in (i,j))
        v=f(o,bi,bj)
        a=f(o,1-bi,bj) if t is not None else v
        b=f(o,bi,1-bj) if u is not None else v
        z=f(o,1-bi,1-bj) if t is not None and u is not None else v
        if t is not None:A[t]+=w*(a-v)
        if u is not None:B[u]+=w*(b-v)
        if t is not None and u is not None:Q[t][u]+=w*(z-a-b+v)
    best=(-10**30,None,None)
    ties=0
    for mask in range(256):
        active=[t for t in range(8) if mask>>t&1]
        gain=sum(A[t] for t in active)
        other=0
        for u in range(8):
            v=B[u]+sum(Q[t][u] for t in active)
            if v>0:other|=1<<u;gain+=v
        if gain>best[0]:
            best=(gain,mask,other);ties=1
        elif gain==best[0]:ties+=1
    return best,ties

def report():
    out=[]
    for n in (4,5,6):
        base=exact(n,{})
        pair_results=[]
        for i,j in combinations(range(n),2):
            (gain,a,b),ties=pair_opt(n,i,j)
            assert exact(n,{i:a,j:b})-base==gain
            pair_results.append((i,j,gain,a,b,ties))
        result={"players":n,"worlds":len(worlds(n)),
                "base_mass":base,"denom":comb(30,3)*comb(27,3),
                "pair_count":len(pair_results),
                "positive_pairs":sum(g>0 for _,_,g,_,_,_ in pair_results),
                "maximum_gain":max(g for _,_,g,_,_,_ in pair_results),
                "pairs":pair_results}
        print("H193_PAIR",result,flush=True)
        out.append(result)
    return out

if __name__=="__main__":report()

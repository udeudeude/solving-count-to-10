"""H296: independently check exact one-nominee + private-monopoly identity.

It is conditional on *every non-nominated target holder having a legal
non-target discard*. This holds in STANDARD round two for FOUR/FIVE/SIX
since remaining hand capacity >=4 and each rank exists at most three times.
It need NOT hold near the end of the game.
"""
from itertools import product
from math import comb

def compositions(m,n):
    if n==1:
        yield (m,)
        return
    for a in range(m+1):
        for rest in compositions(m-a,n-1):
            yield (a,)+rest

def certificate_score(worlds,nominee,remaining):
    """Exact unnormalized mass of unique target, by physical joint plays."""
    hits=collisions=0
    for counts,weight in worlds:
        if sum(counts)!=remaining:
            raise ValueError('world must specify all remaining copies')
        plays=[s for s,c in enumerate(counts) if c>0 and
               (c==remaining or s==nominee)]
        hits+=weight*(len(plays)==1)
        collisions+=weight*(len(plays)>1)
    return hits,collisions

def closed_form(worlds,nominee,remaining):
    monopoly=sum(w for cs,w in worlds if max(cs)==remaining)
    split=sum(w for cs,w in worlds if 0<cs[nominee]<remaining)
    return monopoly+split

def exhaustive_identity():
    audits=0
    for n in (4,5,6):
        for m in (1,2,3):
            # Each nonzero world gets an independently assigned positive
            # deterministic integer weight, creating arbitrary posteriors.
            states=list(compositions(m,n))
            rows=[(cs, 1+((sum((i+1)*c for i,c in enumerate(cs))
                             +n+7*m)**3)%37) for cs in states]
            for seat in range(n):
                hits,coll=certificate_score(rows,seat,m)
                assert coll==0
                assert hits==closed_form(rows,seat,m)
                audits+=1
    a=(2,0,0)
    b=(0,1,1)
    counterexample=[(a,3),(b,2)]   # 60% monop A, 40% split B/C
    rawA=sum(w for cs,w in counterexample if cs[0])
    rawB=sum(w for cs,w in counterexample if cs[1])
    targetA=certificate_score(counterexample,0,2)
    targetB=certificate_score(counterexample,1,2)
    assert (rawA,rawB)==(3,2)
    assert targetA==(3,0) and targetB==(5,0)
    return {'exact_identity_checks':audits,
            'counterexample_weights':{'monopoly_A':3,'split_BC':2},
            'raw_holder_masses':{'A':rawA,'B':rawB},
            'unique_target_nominee_A':targetA[0],
            'unique_target_nominee_B':targetB[0]}

if __name__=='__main__':
    import json
    print('H296_CERTIFICATE_THEOREM '+json.dumps(exhaustive_identity(),
                                               sort_keys=True))

"""Opening-only omniscient ceiling comparison, six-player STANDARD.

This is a diagnostic, NOT a playable policy. After a legally played,
publicly attributable three-round opening, the external oracle inspects
all residual hands and enumerates up to 2**6 fourth-round profiles. Every
fifth-round card is compulsory. No private-hand information is exposed to
BookSix or RebalancedSix. Both are evaluated on identical physical deals.

Registered independently of the public four-responder development data:
two disjoint 20,000-deal cohorts at 101900000 and 102000000.
"""
from math import sqrt
from random import Random
import sys

from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal,play
from rebalanced_six import RebalancedSix
from sparse_rescue_oracle import minimum_edits

COHORTS=(101900000,102000000)
N=20000

def paired(a,b):
    assert len(a)==len(b)>1
    n=len(a)
    rescued=sum(x and not y for x,y in zip(a,b))
    lost=sum(y and not x for x,y in zip(a,b))
    d=(rescued-lost)/n
    variance=((rescued+lost)/n-d*d)*n/(n-1)
    return (rescued,lost,round(100*d,5),
            round(196*sqrt(max(0,variance)/n),5))

def outcome(hands,base, audit=False):
    win,hist=play(hands,base,Random(0),trace=True,cards_per_turn=1)
    if audit:
        assert (independent_replay(hands,hist)>10)==win
        assert all(len(moves)==6 for _,moves,_ in hist)
    if len(hist)<=3:
        assert win
        return 1,1,1,0
    prefix=hist[:3]
    m=minimum_edits(hands,base,prefix,6)
    assert (m==0)==bool(win)
    oracle=int(m<=6)
    assert oracle>=win
    return int(win),oracle,0,m

def cohort(start,n=N,audit=30):
    assert start in COHORTS and n>1
    policies={"original":BookSix(),"rebalanced":RebalancedSix()}
    data={k:{"baseline":bytearray(n),"oracle":bytearray(n),
             "early":0,"min_edit":[0]*8} for k in policies}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        for key,base in policies.items():
            actual,possible,early,k=outcome(hands,base,i<audit)
            data[key]["baseline"][i]=actual
            data[key]["oracle"][i]=possible
            data[key]["early"]+=early
            data[key]["min_edit"][k]+=1
    for key,r in data.items():
        print("OPENING_ORACLE",start,n,key,
              "actual",sum(r["baseline"]),"omniscient",sum(r["oracle"]),
              "early",r["early"],"need_edits",r["min_edit"],flush=True)
    for goal in ("baseline","oracle"):
        new=data["rebalanced"][goal]
        old=data["original"][goal]
        r,l,d,h=paired(new,old)
        print("OPENING_ORACLE_PAIRED",start,n,goal,
              "new",sum(new),"old",sum(old),
              "rescued",r,"regressed",l,"diff_pp",d,
              "95half_pp",h,
              "rescue_seed",next((start+i for i,(a,b) in enumerate(zip(new,old))
                                  if a and not b),None),
              "regression_seed",next((start+i for i,(a,b) in enumerate(zip(new,old))
                                      if b and not a),None),flush=True)
    return data

if __name__=="__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else COHORTS[0],
           int(sys.argv[2]) if len(sys.argv)>2 else 200)

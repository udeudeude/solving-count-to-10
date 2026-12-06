"""H198: frozen independent SIX H196-vs-H126 real-game holdouts.

Developmental H196 outcomes and fixed source code are frozen before the new
physical seeds. Each acting seat receives only its own hand and public plays.
"""
import argparse
from collections import Counter
from math import comb
from random import Random

from game import deal,play
from standard_champions import pre_h191_standard
from h196_bidirectional_six import H196BidirectionalSix
from final_round_reservation import independent_replay


SEEDS = (1050600000, 1051600000)
COUNT = 6000


def paired_exact(rescues, regressions):
    n = rescues+regressions
    if n == 0:
        return 1.0
    left = min(rescues,regressions)
    return min(1.0,2*sum(comb(n,i) for i in range(left+1))/2**n)


def verify_observed(hands,history,won):
    assert (independent_replay(hands,history)>10) == won
    shown=Counter()
    for roundnum,(_before,moves,_after) in enumerate(history):
        expected=tuple(p for p,hand in enumerate(hands) if len(hand)>roundnum)
        assert tuple(seat for seat,_ in moves)==expected
        shown.update(value for _,value in moves)
    assert all(shown[v]<=3 for v in range(1,11))


def cohort(start,count=COUNT,audit=20):
    if start not in SEEDS or count != COUNT:
        raise ValueError("H198 frozen untouched independent 6000-deal cohorts")
    if not 0 <= audit <= count:
        raise ValueError("invalid skeptical replay limit")
    old=pre_h191_standard(6)
    proposal=H196BidirectionalSix()
    wins=Counter()
    rescues=regressions=identical=changed=0
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        a,ha=play(physical,old,Random(seed+10000000),
                  trace=True,cards_per_turn=1)
        b,hb=play(physical,proposal,Random(seed+10000000),
                  trace=True,cards_per_turn=1)
        assert ha[:3]==hb[:3],seed
        wins["h126"]+=a
        wins["h196"]+=b
        identical+=int(ha==hb)
        changed+=int(ha!=hb)
        if b and not a:
            rescues+=1
            witnesses.setdefault("rescue",seed)
        if a and not b:
            regressions+=1
            witnesses.setdefault("regression",seed)
        if ha!=hb and not (a!=b):
            witnesses.setdefault("changed_trace_same_result",seed)
        if i<audit or ha!=hb:
            verify_observed(physical,ha,a)
            verify_observed(physical,hb,b)
        if (i+1)%500==0:
            print("H198_PROGRESS",start,i+1,dict(wins),flush=True)
    diff=(wins["h196"]-wins["h126"])/count
    var=(rescues+regressions)/count-diff*diff
    from math import sqrt
    half=100*1.96*sqrt(max(0,var)*count/(count-1)/count)
    print("H198_COMPLETE",start,count,"wins",dict(wins),
          "rescues",rescues,"regressions",regressions,
          "delta_pp",round(100*diff,8),
          "half95_pp",round(half,8),
          "paired_p",paired_exact(rescues,regressions),
          "same_traces",identical,"changed_traces",changed,
          "witnesses",witnesses,flush=True)
    return wins,rescues,regressions

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("start",type=int,choices=SEEDS)
    cli.add_argument("count",type=int,choices=[COUNT])
    cli.add_argument("--audit",type=int,default=20)
    a=cli.parse_args()
    cohort(a.start,a.count,a.audit)

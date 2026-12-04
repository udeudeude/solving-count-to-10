"""Rao-Blackwellized FIVE-player fifth responder expected-win diagnostic.

Each public four-round opening H and ACTUAL FIFTH SEAT'S OWN pair are
sampled from a new deal. Integrate over *all* other legal hidden pairs via
the exact prior. This produces an unbiased lower-variance estimator of
the population gain of FifthFive over FourthFive, with no actual opposing
hands accessible inside a playable policy. These are exploratory samples,
not the reserved actual-game confirmation seeds.
"""
from collections import Counter
from math import sqrt
from random import Random
import sys

from game import deal, play
from five_exact import five_champion
from fourth_five import FourthFive
from fifth_five import FifthFive, fifth_seat, fifth_scores
from final_round_reservation import independent_replay


def expected_cohort(start, count=240, audit=8):
    old,new=FourthFive(),FifthFive()
    values=[]
    strict=0
    witnesses=[]
    for k in range(count):
        seed=start+k
        hands=deal(5,Random(seed))
        _,hist=play(hands,five_champion(),trace=True,cards_per_turn=1)
        if k<audit:
            x,xhist=play(hands,old,trace=True,cards_per_turn=1)
            y,yhist=play(hands,new,trace=True,cards_per_turn=1)
            assert xhist[:4]==yhist[:4]
            assert (independent_replay(hands,xhist)>10)==x
            assert (independent_replay(hands,yhist)>10)==y
        if len(hist)<=4 and hist[-1][2]>10:
            values.append(0.0)
            continue
        if len(hist)<4:
            raise AssertionError("premature nonterminal ending")
        h=hist[:4]
        target=h[-1][2]
        fifth=fifth_seat(target)
        pair=list(hands[fifth])
        for _,moves,_ in h:
            for p,v in moves:
                if p==fifth:
                    pair.remove(v)
        assert len(pair)==2
        pair=tuple(sorted(pair))
        if pair[0]==pair[1] or any(
            sum(v==n for _,moves,_ in h for _,v in moves)==3
            for n in range(target,11)):
            values.append(0.0)
            continue
        former=old(pair,target,h,fifth,Random(0))
        chosen=new(pair,target,h,fifth,Random(0))
        if former==chosen:
            values.append(0.0)
            continue
        w0,w1,total=fifth_scores(pair,target,h,fifth)
        scores={pair[0]:w0,pair[1]:w1}
        gain=(scores[chosen]-scores[former])/total
        if gain<=0:
            raise AssertionError(("strict public policy change not beneficial",seed))
        values.append(gain)
        strict+=1
        if len(witnesses)<3:
            witnesses.append((seed,target,fifth,pair,former,chosen,
                              scores[chosen]-scores[former],total))
    n=len(values)
    assert n==count and n>1
    mean=sum(values)/n
    var=sum((v-mean)**2 for v in values)/(n-1)
    print("FIFTH_EXPECTATION",start,n,"strict_private_changes",strict,
          "expected_gain_pp",round(100*mean,6),
          "approx_95_half_pp",round(196*sqrt(var/n),6),
          "positive_witnesses",witnesses,flush=True)
    return values


if __name__=="__main__":
    expected_cohort(int(sys.argv[1]) if len(sys.argv)>1 else 102500000,
                    int(sys.argv[2]) if len(sys.argv)>2 else 240)

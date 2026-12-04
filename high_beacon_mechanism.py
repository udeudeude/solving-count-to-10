"""Matched-hand mechanism study for the economical SIX beacon codewords.

Postdeal hidden hands are used ONLY by the offline diagnostic to label
initial conditions. None of the live HighBeaconSix policies sees another
player's hand. This study separates differences in who qualifies to
signal from consequences of using a different high card WHEN BOTH
signal variants qualify on the exact same physical deal.
"""
from collections import defaultdict
from random import Random
from math import sqrt
import sys

from high_beacon_six import HighBeaconSix, REBALANCED
from game import deal, play
from final_round_reservation import independent_replay


def effect(rescue, regression, n):
    if n <= 1:
        return (None, None)
    delta = (rescue - regression) / n
    variance = ((rescue + regression)/n - delta*delta)*n/(n-1)
    return round(100*delta, 5), round(196*sqrt(max(0,variance)/n),5)


def cohort(start, n, audit=40):
    policies={s:HighBeaconSix(s) for s in (7,8,9,10)}
    cells=defaultdict(lambda: [0,0,0,0,0,None,None])
    # Per-cell structure: n, s wins, 10 wins, rescues, regressions,
    # rescue seed, regression seed.
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        p0=tuple(hands[0])
        ordinary=REBALANCED(p0,1,(),0,Random(0))
        gate=lambda s: ordinary==1 and p0.count(1)==1 and s in p0
        g10=gate(10)
        results={}
        first={}
        for s,policy in policies.items():
            if i<audit:
                won,hist=play(hands,policy,Random(seed+10_000_000),
                              cards_per_turn=1,trace=True)
                assert (independent_replay(hands,hist)>10)==won
                first[s]=hist[0]
            else:
                won=play(hands,policy,Random(seed+10_000_000),
                         cards_per_turn=1)
            results[s]=bool(won)
        for s in (7,8,9):
            gs=gate(s)
            if i<audit and gs and g10:
                # Both send a physically unreachable high card. All
                # other players are exactly unchanged in round one.
                assert first[s][1][0] == (0,s)
                assert first[10][1][0] == (0,10)
                assert first[s][1][1:] == first[10][1][1:]
                assert first[s][2] == first[10][2]
            cell=cells[(s,int(gs),int(g10))]
            cell[0]+=1
            cell[1]+=int(results[s])
            cell[2]+=int(results[10])
            rescue=bool(results[s] and not results[10])
            regress=bool(results[10] and not results[s])
            cell[3]+=int(rescue)
            cell[4]+=int(regress)
            if rescue and cell[5] is None:
                cell[5]=seed
            if regress and cell[6] is None:
                cell[6]=seed
    for s in (7,8,9):
        for gs,g10 in ((0,0),(1,0),(0,1),(1,1)):
            count,a,b,r,l,rescue,regress=cells[(s,gs,g10)]
            print("HIGH_BEACON_CONDITION",start,n,"s",s,
                  "s_gate",gs,"ten_gate",g10,"count",count,
                  "s_wins",a,"ten_wins",b,"rescues",r,"regressions",l,
                  "paired_pp_half",effect(r,l,count),
                  "rescue_seed",rescue,"regression_seed",regress,flush=True)
    return cells


if __name__=="__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 213600000,
           int(sys.argv[2]) if len(sys.argv)>2 else 4000,
           int(sys.argv[3]) if len(sys.argv)>3 else 50)

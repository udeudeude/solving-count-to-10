"""H207 preregistered confirmatory SIX true-victory test.

Two untouched n2000 original-physical-deal matched cohorts; champion H196
versus BOTH frozen H205 whole-opening-corrected alternatives. No promotion
on exploratory H205 seeds or rank-one ownership prediction alone.
"""
from collections import Counter
from random import Random
from math import comb
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from h205_coherent_passive_six import H205CoherentPassiveSix, opening
from standard_champions import champion_standard


SEEDS=(1225600000,1226600000)
COUNT=2000
AUDIT=10
NAMES=("champion","trained","highest")


def exact_paired_p(rescues, regressions):
    n=rescues+regressions
    if n==0:return 1.0
    return min(1.0,2*sum(comb(n,k) for k in
                         range(min(rescues,regressions)+1))/2**n)


def cohort(start,count=COUNT,audit=AUDIT):
    if start not in SEEDS or count<2 or not 0<=audit<=count:
        raise ValueError("H207 frozen independent cohorts only")
    arms={
        "champion":champion_standard(6),
        "trained":H205CoherentPassiveSix("trained"),
        "highest":H205CoherentPassiveSix("highest"),
    }
    outcomes={name:bytearray(count) for name in NAMES}
    diagnostics=Counter()
    witness={}
    for i in range(count):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        traces={}
        for name,rule in arms.items():
            won,hist=play(hands,rule,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            outcomes[name][i]=int(won)
            traces[name]=hist
            if i<audit or i%257==0:
                assert (independent_replay(hands,hist)>10)==won,(seed,name)
                assert all(tuple(seat for seat,_v in moves)==tuple(range(6))
                           for _t,moves,_a in hist),(seed,name)
            if name!="champion" and (i<audit or i%257==0):
                target,public,residual=opening_only(hands,6,opening(name))
                assert hist[:len(public)]==public,(seed,name)
                feasible=omniscient_two_rounds(target,residual)
                assert not won or feasible,(seed,name)
        diagnostics["changed_trained_vs_champion"]+=(
            traces["trained"][:3]!=traces["champion"][:3])
        diagnostics["changed_highest_vs_trained"]+=(
            traces["highest"][:3]!=traces["trained"][:3])
        for name in ("trained","highest"):
            if outcomes[name][i] and not outcomes["champion"][i]:
                witness.setdefault(name+"_rescued_champion",seed)
            if outcomes["champion"][i] and not outcomes[name][i]:
                witness.setdefault(name+"_lost_to_champion",seed)
        if (i+1)%250==0:
            print("H207_PROGRESS",start,i+1,
                  {key:sum(v[:i+1]) for key,v in outcomes.items()},flush=True)
    print("H207_COMPLETE",start,count,
          "wins",{key:sum(v) for key,v in outcomes.items()},
          "diagnostics",dict(diagnostics),
          "witnesses",witness,flush=True)
    for name in ("trained","highest"):
        r=sum(a and not b for a,b in
              zip(outcomes[name],outcomes["champion"]))
        l=sum(b and not a for a,b in
              zip(outcomes[name],outcomes["champion"]))
        print("H207_PAIRED",start,name,"versus_h196",
              "rescues",r,"regressions",l,
              "delta_pp",100*(r-l)/count,
              "exact_p",exact_paired_p(r,l),flush=True)
    return outcomes


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=SEEDS)
    parser.add_argument("--count",type=int,default=COUNT)
    parser.add_argument("--audit",type=int,default=AUDIT)
    args=parser.parse_args()
    cohort(args.start,args.count,args.audit)

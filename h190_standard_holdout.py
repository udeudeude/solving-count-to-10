"""H190: untouched FOUR and FIVE actual-game champion promotion holdouts.

Frozen H189 FOUR / H188 FIVE challengers vs independently verified H154/H156.
Each actual decision receives ONLY own cards, target, attributed public history,
seat and deterministic rng. No physical-future oracle is consulted by players.
"""
import argparse
from collections import Counter
from math import comb,sqrt
from random import Random

from game import deal,play
from h188_count_five import H188CountFive
from h189_count_four import H189CountFour
from standard_champions import pre_h191_standard
from final_round_reservation import independent_replay


def exact_paired_two_sided(rescues,regressions):
    """Exact McNemar randomization p via equal-probability discordant signs."""
    if min(rescues,regressions)<0:
        raise ValueError("negative paired cell")
    n=rescues+regressions
    if n==0:return 1.0
    return min(1.0,2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n)


def challenger(players):
    if players==4:return H189CountFour("count_rotate_certificate",2)
    if players==5:return H188CountFive("count_rotate_certificate",5000,2)
    raise ValueError("H190 precommitted FOUR/FIVE only")


def cohort(players,start,n,audit=8):
    if players not in (4,5) or n<2 or not 0<=audit<=n:
        raise ValueError("invalid FOUR/FIVE original physical confirmation")
    arm={"champion":pre_h191_standard(players),
         "challenger":challenger(players)}
    outcome={name:bytearray(n) for name in arm}
    sample={}
    for i in range(n):
        seed=start+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==(
            (8,8,7,7) if players==4 else (6,6,6,6,6))
        for name,policy in arm.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            outcome[name][i]=int(won)
            if i<audit:
                assert (independent_replay(physical,trace)>10)==won
                assert all(tuple(seat for seat,_v in moves)==
                           tuple(p for p in range(players)
                                 if len(physical[p])>rnd)
                           for rnd,(_before,moves,_after) in enumerate(trace))
            if won and not outcome["champion"][i] and name=="challenger":
                sample.setdefault("rescue",seed)
            if name=="challenger" and outcome["champion"][i] and not won:
                sample.setdefault("regression",seed)
        if (i+1)%500==0:
            print("H190_PROGRESS",players,start,i+1,
                  {k:sum(v[:i+1]) for k,v in outcome.items()},flush=True)
    rescue=sum(x and not y for x,y in zip(outcome["challenger"],outcome["champion"]))
    loss=sum(y and not x for x,y in zip(outcome["challenger"],outcome["champion"]))
    assert rescue-loss==sum(outcome["challenger"])-sum(outcome["champion"])
    delta=100*(rescue-loss)/n
    half95=196*sqrt((rescue+loss)/n-(rescue-loss)**2/n**2)/sqrt(n)
    p=exact_paired_two_sided(rescue,loss)
    print("H190_COMPLETE",players,start,n,
          "actual_wins",{k:sum(v) for k,v in outcome.items()},
          "rescues",rescue,"regressions",loss,
          "delta_pp",round(delta,6),"half95_pp",round(half95,6),
          "paired_exact_p",round(p,12),"witnesses",sample,flush=True)
    return (rescue,loss),outcome


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('players',type=int,choices=(4,5))
    a.add_argument('start',type=int)
    a.add_argument('count',type=int)
    a.add_argument('--audit',type=int,default=8)
    x=a.parse_args()
    cohort(x.players,x.start,x.count,x.audit)

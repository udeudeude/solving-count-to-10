"""H218: independent untouched FIVE STANDARD real-win H216 confirmation.

Frozen against completed H216 developmental games. H188/H216 original source
and properly conditioned initial physical-deal Bayesian policies unmodified.
"""
from collections import Counter
from math import sqrt
from random import Random
import argparse

from game import deal,play
from final_round_reservation import independent_replay
from h188_count_five import H188CountFive
from h216_five_portfolio import H216FivePortfolio
from h202_zero_claim_rescue_standard import paired_p

SEEDS=(1361500000,1362500000)
COUNT=4000


def cohort(start, count=COUNT, audit=10):
    if start not in SEEDS or not 2<=count<=COUNT or not 0<=audit<=count:
        raise ValueError("H218 ONLY frozen two untouched FIVE holdout blocks")
    policies={"H188":H188CountFive(),"H216":H216FivePortfolio()}
    outcomes={name:bytearray(count) for name in policies}
    changed=0
    witnesses={}
    for k in range(count):
        seed=start+k
        physical=deal(5,Random(seed))
        if tuple(map(len,physical))!=(6,)*5:
            raise AssertionError("not original FIVE 6/6/6/6/6 deal")
        traces={}
        for name,policy in policies.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                            cards_per_turn=1,trace=True)
            traces[name]=trace
            outcomes[name][k]=int(won)
            if (independent_replay(physical,trace)>10)!=won:
                raise AssertionError(("independent replay mismatch",seed,name))
            for _t,moves,_after in trace:
                if tuple(p for p,_v in moves)!=(0,1,2,3,4):
                    raise AssertionError(("not one attributable card per seat",seed))
        if traces["H188"][:4]!=traces["H216"][:4]:
            raise AssertionError(("changed frozen public opening",seed))
        changed+=int(traces["H188"]!=traces["H216"])
        if outcomes["H216"][k] and not outcomes["H188"][k]:
            witnesses.setdefault("H216_rescue",seed)
        if outcomes["H188"][k] and not outcomes["H216"][k]:
            witnesses.setdefault("H216_regression",seed)
        if (k+1)%500==0:
            print("H218_PROGRESS",start,k+1,
                  {name:sum(x) for name,x in outcomes.items()},flush=True)
    rescued=sum(int(b and not a) for a,b in zip(
        outcomes["H188"],outcomes["H216"]))
    regressed=sum(int(a and not b) for a,b in zip(
        outcomes["H188"],outcomes["H216"]))
    delta=(rescued-regressed)/count
    variance=((rescued+regressed)/count-delta*delta)/count
    half95=1.96*sqrt(max(0.0,variance))
    print("H218_COMPLETE",start,count,"actual_victories",
          {name:sum(x) for name,x in outcomes.items()},
          "H216_rescues",rescued,"H216_regressions",regressed,
          "delta_percentage_points",100*delta,
          "approx_matched_95_CI_pp",(100*(delta-half95),100*(delta+half95)),
          "exact_paired_p",paired_p(rescued,regressed),
          "changed_full_histories",changed,"witnesses",witnesses,flush=True)
    return outcomes


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",type=int,nargs="?",default=COUNT)
    x=p.parse_args()
    cohort(x.start,x.count)

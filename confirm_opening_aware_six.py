"""Frozen independent paired confirmation of opening-conditioned two-seat plan.

Frozen source and nomination rules were committed at
6fa929926d75e3b5d8a234f4536240448855f2f2, before these holdout seeds
were inspected. Two disjoint 6000-deal confirmation cohorts must pass.
No selection or retuning is permitted after viewing them.
"""
from random import Random
import sys
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix
from exact_expectation import ExactExpectationDecision
from joint_six import JointSix
from opening_aware_joint_six import OpeningAwareJointSix, paired
from game import deal, play
from final_round_reservation import independent_replay

SIZES = {101300000:6000, 101400000:6000}

def verify(start,n):
    if SIZES.get(start)!=n:
        raise ValueError("only frozen 6000-deal holdouts permitted")
    base=RebalancedSix()
    policies={
      "book_joint":JointSix(),
      "new_opening_single":ExactExpectationDecision(base,"target"),
      "new_opening_joint":OpeningAwareJointSix(base),
    }
    results={key:bytearray(n) for key in policies}
    first={}
    for k in range(n):
        seed=start+k
        hands=deal(6,Random(seed))
        opening=None
        for key,policy in policies.items():
            if k<80:
                won,history=play(hands,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                assert (independent_replay(hands,history)>10)==won
                assert all(len(moves)==6 for _,moves,_ in history)
                if key=="new_opening_single":opening=history[:3]
                if key=="new_opening_joint":
                    assert opening==history[:3]
            else:
                won=play(hands,policy,Random(seed+10000000),
                         cards_per_turn=1)
            results[key][k]=won
        for old in ("book_joint","new_opening_single"):
            new=results["new_opening_joint"][k]
            before=results[old][k]
            if new!=before:
                first.setdefault((old,bool(new)),seed)
        if (k+1)%1500==0:
            print("CHECKPOINT",start,k+1,
                  {x:sum(y[:k+1]) for x,y in results.items()},flush=True)
    print("FROZEN_OPENING_AWARE_COHORT",start,n,
          {key:sum(value) for key,value in results.items()},flush=True)
    for old in ("book_joint","new_opening_single"):
        print("FROZEN_OPENING_AWARE_PAIRED",start,"new_opening_joint",old,
              "rescues_regressions_gain_pp_half_pp",
              paired(results["new_opening_joint"],results[old]),
              "rescue_seed",first.get((old,True)),
              "regression_seed",first.get((old,False)),flush=True)
    return results

if __name__=="__main__":
    verify(int(sys.argv[1]),int(sys.argv[2]))

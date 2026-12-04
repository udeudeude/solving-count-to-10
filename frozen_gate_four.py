"""Frozen independent FOUR STANDARD holdout for a priori >=1-target gate.

The public-count-gated candidate was specified after the independent
12,000-deal mechanical strata audit (which suggested harmful zero-target-
copy wagers for FOUR), before opening this untouched 60,000-deal holdout.

Primary comparison: exact gate-aware decoder + gate on counts 1,2 versus
established PrefetchAwareFour, same starting physical deals. Conservative
decoder is a causal inverse-inference ablation, not a second champion
chosen after seeing holdouts. All policies see ONLY own hand and public
history. Never select a better arm post hoc from these holdout outcomes.
"""
from random import Random
import sys

from game import deal,play
from prefetch_aware_standard import candidate,paired
from gate_aware_rank_four import policy
from selective_prefetch_standard import arms
from final_round_reservation import independent_replay


def cohort(start,n,audit=250):
    strategies={
        "incumbent":candidate(4),
        "conservative_atleast1":arms(4)["atleast1"],
        "gate_aware_atleast1":policy("atleast1"),
    }
    outcomes={name:bytearray(n) for name in strategies}
    first={}
    for i in range(n):
        seed=start+i
        hands=deal(4,Random(seed))
        for name,choice in strategies.items():
            if i<audit:
                won,history=play(hands,choice,Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                assert (independent_replay(hands,history)>10)==won
                remaining=[list(h) for h in hands]
                for rnd,(_target,moves,_after) in enumerate(history):
                    assert [p for p,_ in moves]==[
                        p for p,h in enumerate(remaining) if h]
                    for p,v in moves:remaining[p].remove(v)
                    absences=choice.base.baseline.public_absences(history[:rnd+1])
                    for p,h in enumerate(remaining):
                        assert not (set(h)&absences[p]),(
                            start,i,name,rnd,p,h,absences[p])
            else:
                won=play(hands,choice,Random(seed+10_000_000),
                         cards_per_turn=1)
            outcomes[name][i]=int(won)
            if name!="incumbent" and outcomes[name][i]!=outcomes["incumbent"][i]:
                first.setdefault((name,"rescue" if won else "regression"),seed)
    base=outcomes["incumbent"]
    print("FROZEN_GATE_FOUR",start,n,
          "incumbent",sum(base),flush=True)
    for name in ("conservative_atleast1","gate_aware_atleast1"):
        arm=outcomes[name]
        print("FROZEN_GATE_ARM",name,"wins",sum(arm),
              "paired_against_incumbent",paired(arm,base),
              "first_rescue",first.get((name,"rescue")),
              "first_regression",first.get((name,"regression")),flush=True)
    print("DECODER_ABLATION",
          paired(outcomes["gate_aware_atleast1"],
                 outcomes["conservative_atleast1"]),flush=True)
    return outcomes


if __name__=="__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 367400000,
           int(sys.argv[2]) if len(sys.argv)>2 else 30000)

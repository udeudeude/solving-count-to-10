"""Session 42: test target multiplicity as a decentralized rescue signal.

Hypothesis: a seat holding >=2 copies of the current target might profitably
override its rotating/codebook assignment, especially after a public stall.
A duplicate pair does NOT certify a monopoly: a third physical copy can
still collide. This study deliberately includes counterintuitive early
overrides and negative controls. Only private own hand and public history
are used; no hand reveal or discussion after dealing.

Development (unfrozen, selection permitted): 113000000+100000*n, 2400 deals.
Prospective HOLDOUT seeds are reserved but not yet executed:
  114000000+100000*n and 115000000+100000*n, 10000 each.
Any actual holdout must be committed before inspection and only justified
by a nontrivial development improvement. Never use frozen prior-study seeds.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal, play
from public_inference import PublicInference
from five_exact import five_champion
from evolved_codebook import BookSix
from reverse_clock import reverse_four
from plurality_rescue import PluralityRescue
from final_round_reservation import independent_replay
from search_multiplayer_protocols import paired
import sys

TRAIN_N=2400

def simple(n):
    if n==4:
        return reverse_four("all")
    if n==5:
        return five_champion()
    if n==6:
        return BookSix()
    raise ValueError("4/5/6 STANDARD only")

@dataclass(frozen=True)
class DoubleTarget:
    base: object
    earliest: int=0
    gate: str="always"

    def __post_init__(self):
        if self.earliest not in (0,2,3,4):
            raise ValueError("invalid earliest round")
        if self.gate not in ("always","stalled"):
            raise ValueError("invalid gate")

    def __call__(self, hand, target, history, player, rng):
        old=self.base(hand,target,history,player,rng)
        if len(history)<self.earliest or hand.count(target)<2:
            return old
        if self.gate=="stalled" and (
             not history or history[-1][0]!=target or history[-1][2]!=target):
            return old
        return target

def variants(n):
    base=simple(n)
    return {"simple":base,
            **{f"double_{gate}_r{r}":DoubleTarget(base,r,gate)
               for gate in ("always","stalled") for r in (0,2,3,4)},
            **({"plurality_4":PluralityRescue()} if n==4 else {})}

def paired_report(n,start,count,policies):
    out={k:bytearray(count) for k in policies}
    witness={}
    effect_count={k:0 for k in policies if k!="simple"}
    for i in range(count):
        seed=start+i
        hands=deal(n,Random(seed))
        baseline=policies["simple"]
        for name,policy in policies.items():
            if i<20:
                w,h=play(hands,policy,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
                assert independent_replay(hands,h)>10 if w else independent_replay(hands,h)<=10
                for _before,moves,_after in h:
                    assert len({p for p,_ in moves})==len(moves)
                if n==4:
                    assert sorted(map(len,hands))==[7,7,8,8]
            else:
                w=play(hands,policy,Random(seed+10000000),cards_per_turn=1)
            out[name][i]=w
        for name in effect_count:
            if out[name][i]!=out["simple"][i]:
                witness.setdefault((name,"rescue" if out[name][i] else "regression"),seed)
    print("DOUBLE_TARGET",n,"development",start,count,
          "simple_wins",sum(out["simple"]),flush=True)
    for name,x in sorted(out.items()):
        if name=="simple":continue
        resc,reg,diff,half=paired(x,out["simple"])
        print("  ",name,"wins",sum(x),"rescues",resc,"regressions",reg,
              "gain_pp",round(100*diff,5),"95_half_pp",round(100*half,5),
              "rescue_seed",witness.get((name,"rescue")),
              "regression_seed",witness.get((name,"regression")),flush=True)
    best=max((k for k in out if k!="simple" and k!="plurality_4"),
             key=lambda k:(sum(out[k])-sum(out["simple"]),k))
    print("BEST_DEVELOPMENT",n,best,
          "paired_win_delta",sum(out[best])-sum(out["simple"]),flush=True)
    # Strict predeclared holdout gate: at least 1.5 pp gain on TRAINING
    # for FIVE/SIX (36 wins) or > 2 pp on FOUR (48 wins).
    threshold=48 if n==4 else 36
    print("ELIGIBLE_FOR_UNTOUCHED_HOLDOUT",n,
          sum(out[best])-sum(out["simple"])>=threshold,flush=True)
    return out

if __name__=="__main__":
    for n in (4,5,6):
        paired_report(n,113000000+100000*n,TRAIN_N,variants(n))

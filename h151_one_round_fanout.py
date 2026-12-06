"""H151: one-round-only target sponsor detour ablation, exact physical ceiling.

Unlike H148's whole-opening detour, this protocol alters exactly one
prespecified danger round and then returns to the frozen opening convention.
All live choices take ONLY acting own hand/public history and player seat.
Full hidden hands are used ONLY by the OFFLINE evaluator's exact feasibility
solver, never to determine a live choice.

Research note: changed public history means the original Bayesian endgame
may not be used, even though other early turns use the historical opening.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal,play
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from h139_coherent_collision_standard import CoherentCollisionStandard
from h148_target_fanout_standard import detour
from h150_fanout_prefix_ceiling import opening_only,fatal_public_rank
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import pre_h160_standard

# First public rank exhaustion concentrated at FOUR r3-r5, FIVE r2-r3,
# SIX r1-r2 in H136/H137. Register these windows BEFORE opening outcomes.
ROUNDS={4:(2,3,4),5:(1,2),6:(0,1)}
MODES=("pair_relay","triple_relay")


@dataclass(frozen=True)
class OneRoundTargetFanout:
    players:int
    selected_round:int
    mode:str

    def __post_init__(self):
        if (self.players not in ROUNDS or
                self.selected_round not in ROUNDS[self.players] or
                self.mode not in MODES):
            raise ValueError("predeclared one-round FOUR/FIVE/SIX protocols only")

    def __call__(self,hand,target,history,seat,rng):
        original=CoherentCollisionStandard(
            self.players,"last" if self.players==5 else "untouched")(
                hand,target,history,seat,rng)
        if len(history)!=self.selected_round:
            return original
        return detour(hand,target,history,seat,original,
                      self.players,self.mode)


def names(players):
    return tuple(f"{mode}_round_{r+1}"
                 for mode in MODES for r in ROUNDS[players])


def arms(players):
    if players not in ROUNDS:
        raise ValueError("primary player counts only")
    items={"baseline":CoherentCollisionStandard(
        players,"last" if players==5 else "untouched")}
    items.update({
        f"{mode}_round_{r+1}":OneRoundTargetFanout(players,r,mode)
        for mode in MODES for r in ROUNDS[players]})
    return items


def cohort(players,start,n,audit=8):
    if players not in ROUNDS or n<2 or not 0<=audit<=n:
        raise ValueError("valid development cohort required")
    strategies=arms(players)
    totals={k:bytearray(n) for k in strategies}
    dead=Counter()
    other=Counter()
    witness={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        records={}
        for key,policy in strategies.items():
            target,history,residual=opening_only(hands,players,policy)
            feasible=omniscient_two_rounds(target,residual)
            doomed=fatal_public_rank(target,history)
            assert not doomed or not feasible
            totals[key][i]=feasible
            dead[key]+=int(doomed)
            other[key+"_early_win"]+=int(target>10)
            records[key]=(history,target)
            if i<audit:
                won,full=play(hands,policy,Random(seed+10000000),
                               cards_per_turn=1,trace=True)
                assert full[:len(history)]==history
                assert (independent_replay(hands,full)>10)==won
                assert not won or feasible
                if key=="baseline":
                    champion_won,champion_trace=play(
                        hands,pre_h160_standard(players),
                        Random(seed+10000000),cards_per_turn=1,trace=True)
                    assert champion_trace[:len(history)]==history
                    assert (independent_replay(hands,champion_trace)>10)==champion_won
        for name in names(players):
            if records[name][0]!=records["baseline"][0]:
                other[name+"_changed_opening"]+=1
                witness.setdefault(name+"_changed",seed)
            if totals[name][i] and not totals["baseline"][i]:
                witness.setdefault(name+"_gained_feasible",seed)
            if totals["baseline"][i] and not totals[name][i]:
                witness.setdefault(name+"_lost_feasible",seed)
        if (i+1)%500==0:
            print("H151_PROGRESS",players,start,i+1,
                  {k:sum(v[:i+1]) for k,v in totals.items()},flush=True)
    print("H151_PHYSICAL",players,start,n,"feasible",
          {k:sum(v) for k,v in totals.items()},"public_death",
          dict(dead),"other",dict(other),"witnesses",witness,flush=True)
    for name in names(players):
        r,l,d,h=paired(totals[name],totals["baseline"])
        print("H151_PAIRED",players,start,n,name,
              "feasible_rescued",r,"feasible_destroyed",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return totals


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)

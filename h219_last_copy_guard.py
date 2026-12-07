"""H219: resource-locked silence, a public/own-hand-only opening intervention.

SCREENING experiment ONLY: physical possibility after an altered opening.
Do not interpret the H219 min-card terminal as a competing real champion or
recycle an incumbent posterior conditioned on the wrong opening.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h189_count_four import H189CountFour
from h188_count_five import H188CountFive
from h196_bidirectional_six import H196BidirectionalSix
from h202_zero_claim_rescue_standard import paired_p

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
MODES=("obsolete_only","resource_reroute")
STARTS={4:(1391400000,1392400000),
        5:(1391500000,1392500000),
        6:(1391600000,1392600000)}
COUNT=500


@lru_cache(maxsize=3)
def frozen_opening(players):
    """Freeze champion openings when this experiment is registered."""
    if players==4:
        return H189CountFour("count_rotate_certificate",2)
    if players==5:
        return H188CountFive("count_rotate_certificate",5000,2)
    if players==6:
        return H196BidirectionalSix()
    raise ValueError("H219 tests only FOUR/FIVE/SIX STANDARD")


def guard_selection(hand,target,history,intended,mode):
    """Veto a future rank's PUBLICLY certified sole surviving copy if safe.

    Only own hand, public attributed moves, target, and frozen intended
    decision are accessed. No other player's hidden cards. In particular,
    a needed CURRENT target is never vetoed.
    """
    if mode not in MODES or intended not in hand:
        raise ValueError("mode and physical intended action required")
    spent=Counter(value for _t,moves,_after in history
                  for _seat,value in moves)
    if intended<=target or spent[intended]!=2:
        return intended
    alternatives=[v for v in sorted(set(hand)) if v!=intended]
    if mode=="obsolete_only":
        alternatives=[v for v in alternatives if v<target]
    else:
        alternatives=[v for v in alternatives
                      if v<target or spent[v]<2]
    if not alternatives:
        return intended
    # Prefer already obsolete cards; then ranks with the most publicly
    # remaining copies, then high rank to avoid spending near frontier.
    return min(alternatives,key=lambda v:(v>=target,spent[v],-v))


@dataclass(frozen=True)
class LastCopyGuard:
    players:int
    mode:str
    def __post_init__(self):
        if self.players not in SIZES or self.mode not in MODES:
            raise ValueError("original FOUR/FIVE/SIX and registered mode only")
    def __call__(self,hand,target,history,seat,rng):
        if len(history)>=CUT[self.players]:
            # Not a valid altered-opening Bayesian continuation. Retain
            # source-engine legal play for limited skeptical replay only.
            return min(hand)
        intended=frozen_opening(self.players)(hand,target,history,seat,rng)
        return guard_selection(hand,target,history,intended,self.mode)


def physical_opening(players,hands,policy):
    target,trace,left=opening_only(hands,players,policy)
    feasible=bool(omniscient_two_rounds(target,left))
    dead=bool(fatal_public_rank(target,trace))
    if dead and feasible:
        raise AssertionError("extinct needed rank cannot be physically feasible")
    for r,(_before,moves,_after) in enumerate(trace):
        if tuple(seat for seat,_value in moves)!=tuple(range(players)):
            raise AssertionError(("nonattributable or inactive card",players,r))
    return int(feasible),int(dead),trace


def cohort(players,start,count=COUNT):
    if players not in STARTS or start not in STARTS[players] or not 2<=count<=COUNT:
        raise ValueError("only frozen 4/5/6 original physical blocks")
    arms={"frozen_champion":frozen_opening(players)}
    arms.update({m:LastCopyGuard(players,m) for m in MODES})
    outcomes={n:bytearray(count) for n in arms}
    extinct=Counter()
    changed=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        physical=deal(players,Random(seed))
        if tuple(map(len,physical))!=SIZES[players]:
            raise AssertionError("nonoriginal physical deal")
        traces={}
        for name,policy in arms.items():
            possible,dead,trace=physical_opening(players,physical,policy)
            outcomes[name][k]=possible
            extinct[name]+=dead
            traces[name]=trace
        for mode in MODES:
            if traces[mode]!=traces["frozen_champion"]:
                changed[mode]+=1
                witnesses.setdefault(mode+"_changed",seed)
            if outcomes[mode][k] and not outcomes["frozen_champion"][k]:
                witnesses.setdefault(mode+"_rescued",seed)
            if outcomes["frozen_champion"][k] and not outcomes[mode][k]:
                witnesses.setdefault(mode+"_lost",seed)
        if (k+1)%100==0:
            print("H219_PROGRESS",players,start,k+1,
                  {name:sum(outcomes[name]) for name in arms},flush=True)
    print("H219_COMPLETE",players,start,count,
          "physically_feasible",{name:sum(x) for name,x in outcomes.items()},
          "public_rank_extinction",dict(extinct),
          "changed_openings",dict(changed),"witnesses",witnesses,flush=True)
    for mode in MODES:
        r=sum(int(a and not b) for a,b in zip(outcomes[mode],outcomes["frozen_champion"]))
        lost=sum(int(b and not a) for a,b in zip(outcomes[mode],outcomes["frozen_champion"]))
        print("H219_PAIRED",players,start,mode,"rescues",r,"regressions",lost,
              "delta_pp",100*(r-lost)/count,"exact_p",paired_p(r,lost),flush=True)
    return outcomes


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",nargs="?",type=int,default=COUNT)
    a=p.parse_args()
    cohort(a.players,a.start,a.count)

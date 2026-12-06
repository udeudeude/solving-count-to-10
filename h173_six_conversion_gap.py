"""H173: physically matched conversion decomposition for H172 SIX strategies.

A purely OFFLINE, original-physical two-round feasibility auditor. This never
supplies hidden information to a player. H172's actual games were completed
BEFORE this diagnosis was registered; reuse of those cohorts is DESCRIPTIVE,
not new untouched independent evidence.
"""
import argparse
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only,fatal_public_rank
from h172_selfconsistent_six import H172Reference
from standard_champions import champion_standard
from last_copy_shield_standard import paired

def cohort(start,n,audit=6):
    if n<2 or not 0<=audit<=n:raise ValueError("n>=2 with audit bound")
    arms={"champion":champion_standard(6),
          "learned":H172Reference("learned"),
          "far":H172Reference("far")}
    feasible={name:bytearray(n) for name in arms}
    stats=Counter(); witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        for name,policy in arms.items():
            state=opening_only(hands,6,policy)
            good=omniscient_two_rounds(state[0],state[2])
            dead=fatal_public_rank(state[0],state[1])
            assert not dead or not good
            feasible[name][i]=good
            stats[name+"_public_fatal"]+=int(dead)
            stats[name+"_already_won"]+=int(state[0]>10)
            if i<audit:
                # Original engine independent rule and all attributed actions.
                legal=policy
                # Champion may be run full game under its own correct posterior.
                won,trace=play(hands,legal,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert trace[:len(state[1])]==state[1]
                assert (independent_replay(hands,trace)>10)==won
                assert not won or good
        for name in ("learned","far"):
            if feasible[name][i] and not feasible["champion"][i]:
                witnesses.setdefault(name+"_rescue",seed)
            if feasible["champion"][i] and not feasible[name][i]:
                witnesses.setdefault(name+"_regression",seed)
    print("H173_CEILING",start,n,"feasible",
          {name:sum(x) for name,x in feasible.items()},
          "counts",dict(stats),"witnesses",witnesses,flush=True)
    for name in ("learned","far"):
        r,l,d,h=paired(feasible[name],feasible["champion"])
        print("H173_PAIRED",start,n,name,"rescues",r,"losses",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return feasible

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=6)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)

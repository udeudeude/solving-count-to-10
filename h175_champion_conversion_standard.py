"""H175: matched mechanism of the last confirmed STANDARD champion improvements.

Replay the last *successful* independent-holdout promotion for FOUR and FIVE,
and the previous SIX comparator for H126. Separate gains in physically
winnable openings from gains in decentralized completion of those openings.
This is an EXPLANATORY new physical cohort, not a new strategy promotion.
No actual policy observes other hands. Retrospective omniscient last-two
round feasibility is computed solely outside game.play.
"""
import argparse
from collections import Counter
from math import sqrt
from random import Random
from game import deal,play
from standard_champions import (
    champion_standard,pre_h154_four,pre_h156_five,pre_h126_six)
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

PREVIOUS={4:pre_h154_four,5:pre_h156_five,6:pre_h126_six}

def pairing(a,b):
    if len(a)!=len(b) or len(a)<2:
        raise ValueError("paired study needs equal lengths of at least 2")
    wins=sum(x and not y for x,y in zip(a,b))
    losses=sum(y and not x for x,y in zip(a,b))
    n=len(a)
    net=wins-losses
    half=196*sqrt(max(0,(wins+losses)/n-(net/n)**2)/n)
    return {"rescues":wins,"regressions":losses,
            "net":net,"delta_pp":round(100*net/n,5),
            "half95_pp":round(half,5)}

def cohort(players,start,n,audit=6):
    if players not in PREVIOUS or n<2 or not 0<=audit<=n:
        raise ValueError("only FOUR/FIVE/SIX standard, n>=2, valid audit")
    policies={"previous":PREVIOUS[players](),
              "champion":champion_standard(players)}
    wins={name:bytearray(n) for name in policies}
    feasible={name:bytearray(n) for name in policies}
    counts=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        for name,policy in policies.items():
            won,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            state=opening_only(hands,players,policy)
            assert trace[:len(state[1])]==state[1]
            good=omniscient_two_rounds(state[0],state[2])
            fatal=fatal_public_rank(state[0],state[1])
            assert not fatal or not good
            assert not won or good
            wins[name][i]=int(won)
            feasible[name][i]=int(good)
            counts[name+"_fatal"]+=int(fatal)
            counts[name+"_unconverted"]+=int(good and not won)
            counts[name+"_early"]+=int(state[0]>10)
            if i<audit:
                assert (independent_replay(hands,trace)>10)==won
                for round_id,(_t,moves,_after) in enumerate(trace):
                    seats=tuple(s for s,h in enumerate(hands) if len(h)>round_id)
                    assert tuple(s for s,_v in moves)==seats
        if wins["champion"][i] and not wins["previous"][i]:
            witnesses.setdefault("actual_rescue",seed)
        if wins["previous"][i] and not wins["champion"][i]:
            witnesses.setdefault("actual_regression",seed)
        if feasible["champion"][i] and not feasible["previous"][i]:
            witnesses.setdefault("physical_rescue",seed)
        if feasible["previous"][i] and not feasible["champion"][i]:
            witnesses.setdefault("physical_regression",seed)
        if (i+1)%100==0:
            print("H175_PROGRESS",players,start,i+1,flush=True)
    dw=sum(wins["champion"])-sum(wins["previous"])
    df=sum(feasible["champion"])-sum(feasible["previous"])
    du=counts["champion_unconverted"]-counts["previous_unconverted"]
    assert dw==df-du
    data={"wins":{name:sum(values) for name,values in wins.items()},
          "feasible":{name:sum(values) for name,values in feasible.items()},
          "unconverted":{name:counts[name+"_unconverted"]
                         for name in policies},
          "decomposition":{"actual_net":dw,
                           "physical_net":df,
                           "unconverted_net":du},
          "actual_paired":pairing(wins["champion"],wins["previous"]),
          "physical_paired":pairing(feasible["champion"],feasible["previous"]),
          "counts":dict(counts),"witnesses":witnesses}
    if players==6:
        # H126's first three rounds must be identically H116's.
        assert feasible["champion"]==feasible["previous"]
    print("H175_COMPLETE",players,start,n,data,flush=True)
    return data

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=6)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)

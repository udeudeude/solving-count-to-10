"""H150: matched physical opening ceiling for H148 target speaker experiments.

Offline oracle is deliberately omniscient and NEVER used by an acting seat.
Every opening action uses only own hand, public attributable past and seat.
Two final rounds feasibility is exhaustively checked on ACTUAL remaining hands
solely in the external evaluator to quantify physical irrecoverable damage.
"""
import argparse
from collections import Counter
from random import Random

from game import deal,play
from h134_prefix_ceiling_standard import CUT,advance,omniscient_two_rounds
from h139_coherent_collision_standard import CoherentCollisionStandard
from h148_target_fanout_standard import TargetFanout,MODES
from standard_champions import champion_standard, pre_h154_four, pre_h156_five
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def opening_only(hands,players,policy):
    if players not in CUT:
        raise ValueError("4/5/6 STANDARD only")
    residual=[list(h) for h in hands]
    target=1
    history=[]
    for round_index in range(CUT[players]):
        if target>10:
            break
        choices=[]
        for seat,hand in enumerate(residual):
            if not hand:
                continue
            action=policy(tuple(hand),target,tuple(history),seat,Random(0))
            if not isinstance(action,int) or action not in hand:
                raise AssertionError(("nonphysical opening action",seat,action))
            choices.append((seat,action))
        assert len(choices)==players
        for seat,value in choices:
            residual[seat].remove(value)
        after=advance(target,(v for _p,v in choices))
        history.append((target,tuple(choices),after))
        target=after
    return target,tuple(history),tuple(tuple(h) for h in residual)


def fatal_public_rank(target,history):
    if target>10:
        return False
    spent=Counter(v for _t,moves,_a in history for _p,v in moves)
    return any(spent[v]==3 for v in range(target,11))


def cohort(players,start,n,audit=8):
    if players not in CUT or n<2 or not 0<=audit<=n:
        raise ValueError("4/5/6, n>=2, valid audit bound")
    opening_base=CoherentCollisionStandard(
        players,"last" if players==5 else "untouched")
    arms={"champion_opening":opening_base}
    arms.update({m:TargetFanout(players,m) for m in MODES})
    result={name:bytearray(n) for name in arms}
    counts=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        summaries={}
        for name,policy in arms.items():
            target,history,residual=opening_only(hands,players,policy)
            feasible=omniscient_two_rounds(target,residual)
            dead=fatal_public_rank(target,history)
            assert not dead or not feasible
            result[name][i]=feasible
            summaries[name]=(target,history,feasible)
            counts[name+"_public_dead"]+=int(dead)
            counts[name+"_feasible"]+=int(feasible)
            counts[name+"_won_by_cutoff"]+=int(target>10)
            counts[name+"_nonpublic_impossible"]+=int(not feasible and not dead)
            if i<audit:
                # Independently replay same opening with ORIGINAL SOURCE GAME.
                won,trace=play(hands,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert (independent_replay(hands,trace)>10)==won
                assert trace[:len(history)]==history
                assert not won or feasible
        assert tuple(map(len,hands))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        if i<audit:
            _actual,champ_trace=play(hands,(pre_h154_four() if players==4 else
                                      pre_h156_five() if players==5 else
                                      champion_standard(6)),
                                     Random(seed+10000000),trace=True,
                                     cards_per_turn=1)
            assert champ_trace[:len(summaries["champion_opening"][1])]==(
                summaries["champion_opening"][1])
        for mode in MODES:
            if summaries[mode][1]!=summaries["champion_opening"][1]:
                counts[mode+"_opening_changed"]+=1
                witnesses.setdefault(mode+"_change",seed)
            if result[mode][i] and not result["champion_opening"][i]:
                witnesses.setdefault(mode+"_extra_feasible",seed)
            if result["champion_opening"][i] and not result[mode][i]:
                witnesses.setdefault(mode+"_destroyed_feasible",seed)
        if (i+1)%500==0:
            print("H150_PROGRESS",players,start,i+1,
                  {name:sum(x[:i+1]) for name,x in result.items()},
                  flush=True)
    print("H150_ORACLE",players,start,n,
          "physically_feasible",{name:sum(x) for name,x in result.items()},
          "counts",dict(counts),"witnesses",witnesses,flush=True)
    for mode in MODES:
        r,l,d,h=paired(result[mode],result["champion_opening"])
        print("H150_PAIRED_PHYSICAL_CEILING",players,start,n,mode,
              "new_feasible",r,"destroyed_feasible",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)

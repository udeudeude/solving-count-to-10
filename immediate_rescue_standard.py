"""H101 offline FULL-INFORMATION auditor: immediately decisive or delayed.

Does not define a playable policy. Uses physical hands only AFTER the source
champion's game; no hidden-hand information enters any actual card decision.
"""
from collections import Counter
from random import Random
import argparse
from game import deal,play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from terminal_cut_balance_standard import CUT_ROUNDS,advance,state_from_prefix
from rescuer_set_geometry_standard import all_single_rescuers
from last_opening_rescue_standard import evaluate_replacement

def partition_witnesses(pre,target,old,support):
    immediate,delayed={},{}
    for seat,alternatives in support.items():
        for value in alternatives:
            trial=list(old);trial[seat]=value
            if not evaluate_replacement(pre,target,trial):
                raise AssertionError("H98 supposedly winning witness is not winning")
            (immediate if advance(target,trial)>10 else delayed).setdefault(
                seat,[]).append(value)
    return ({p:tuple(v) for p,v in immediate.items()},
            {p:tuple(v) for p,v in delayed.items()})

def cohort(players,start,n,audit=12):
    if players not in (4,5,6) or n<2:
        raise ValueError("4/5/6 STANDARD one-card only")
    policy=champion_standard(players)
    cut=CUT_ROUNDS[players]
    counts=Counter();first={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        won,hist=play(hands,policy,Random(seed+10_000_000),
                      cards_per_turn=1,trace=True)
        counts["deals"]+=1
        counts["wins"]+=int(won)
        if i<audit:
            assert (independent_replay(hands,hist)>10)==won
            for r,(_t,moves,_a) in enumerate(hist):
                assert tuple(p for p,_v in moves)==tuple(
                    p for p,h in enumerate(hands) if len(h)>r)
        if won:continue
        pre,target=state_from_prefix(hands,hist[:cut-1])
        old=tuple(v for _,v in hist[cut-1][1])
        assert len(old)==players and target==hist[cut-1][0]
        if evaluate_replacement(pre,target,old):
            counts["old_omnisciently_salvageable"]+=1
            continue
        support=all_single_rescuers(pre,target,old)
        if not support:
            counts["no_one_seat_rescue"]+=1
            continue
        counts["one_seat_rescue"]+=1
        immediate,delayed=partition_witnesses(pre,target,old,support)
        counts["immediate_deals"]+=bool(immediate)
        counts["delayed_only_deals"]+=not bool(immediate)
        counts["immediate_substitutions"]+=sum(map(len,immediate.values()))
        counts["delayed_substitutions"]+=sum(map(len,delayed.values()))
        counts["immediate_rescuing_seats"]+=len(immediate)
        counts["delayed_rescuing_seats"]+=len(delayed)
        counts["both_types_deals"]+=bool(immediate and delayed)
        if immediate:first.setdefault("immediate",(seed,target,old,immediate))
        if delayed:first.setdefault("delayed",(seed,target,old,delayed))
        if i<audit:
            for group in (immediate,delayed):
                for seat,values in group.items():
                    for v in values:
                        trial=list(old);trial[seat]=v
                        assert evaluate_replacement(pre,target,trial)
                        assert (advance(target,trial)>10)==(group is immediate)
    assert counts["deals"]==(counts["wins"]+
        counts["old_omnisciently_salvageable"]+
        counts["no_one_seat_rescue"]+counts["one_seat_rescue"])
    assert counts["one_seat_rescue"]==(counts["immediate_deals"]+
                                        counts["delayed_only_deals"])
    print("H101_IMMEDIATE_RESCUE",players,start,n,"counts",dict(counts),
          "witnesses",first,flush=True)
    return counts,first

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",type=int)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.players,a.start,a.n,a.audit)

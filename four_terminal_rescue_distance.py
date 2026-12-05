"""Four-player STANDARD residual rescue distance under current DualLateFour.

OFFLINE only: after six simultaneous rounds, remaining hand sizes are 2,2,1,1.
Only seats 0/1 can change their seventh-round card value; the other two must
play their final card. Enumerate all four possible long-seat profiles and
measure the fewest changed values needed to rescue each missed oracle victory.
"""
from collections import Counter
from random import Random
import argparse

from game import deal,play
from dual_late_four import DualLateFour
from late_four_specialist import reference_four
from late_four_oracle_gap import terminal_world, omniscient_terminal_possible
from final_round_reservation import independent_replay


def four_distance(initial, prefix, actual_seventh):
    hands,target=terminal_world(initial,prefix)
    if len(actual_seventh)!=4 or any(
            actual_seventh[p] not in hands[p] for p in range(4)):
        raise ValueError("invalid actual seventh-round values")
    winners=omniscient_terminal_possible(initial,prefix)
    if not winners:
        return None,()
    scored=[]
    for i,j in winners:
        diffs=tuple(p for p, index in ((0,i),(1,j))
                    if hands[p][index]!=actual_seventh[p])
        scored.append(diffs)
    d=min(len(s) for s in scored)
    return d,tuple(s for s in scored if len(s)==d)


def cohort(start,n,audit=20):
    if n<2: raise ValueError("two or more physical deals required")
    champion=DualLateFour(reference_four(),1)
    counts=Counter()
    first={}
    seats=Counter()
    for seed in range(start,start+n):
        initial=deal(4,Random(seed))
        win,h=play(initial,champion,Random(seed+10_000_000),
                   trace=True,cards_per_turn=1)
        if seed-start<audit:
            assert (independent_replay(initial,h)>10)==win,seed
            assert all(tuple(p for p,_ in moves)==(
                tuple(range(4)) if idx<7 else (0,1))
                for idx,(_,moves,_) in enumerate(h))
        counts["deals"]+=1
        counts["champion_win"]+=win
        if len(h)<=6:
            assert win
            counts["early_win"]+=1
            continue
        if h[5][2]>10:
            assert win
            counts["early_win"]+=1
            continue
        seventh=tuple(v for _,v in h[6][1])
        d,best=four_distance(initial,h[:6],seventh)
        if d is None:
            assert not win
            counts["irrevocable"]+=1
        elif win:
            assert d==0
            counts["oracle_champion_win"]+=1
        else:
            assert d in (1,2)
            counts["missed_min_"+str(d)]+=1
            first.setdefault(d,seed)
            for s in set(x[0] for x in best if len(x)==1):
                seats[s]+=1
    print("FOUR_RESCUE_DISTANCE",start,n,
          "counts",dict(counts),"first",first,
          "one_flip_possible_seats",dict(seats),flush=True)
    return counts


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=20)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)

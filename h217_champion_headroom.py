"""H217: original-game champion-matched physical headroom, all primary counts.

The full-information exact feasibility oracle is OFFLINE ONLY. It never
selects any actual card. Each champion sees strictly own hand plus public
attributed history, while the evaluator reconstructs the true remaining
physical hands AFTER recording legal play.
"""
import argparse
from collections import Counter
from math import sqrt
from random import Random

from game import deal,play
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from h150_fanout_prefix_ceiling import fatal_public_rank
from final_round_reservation import independent_replay
from standard_champions import pre_h218_five,pre_h222_four
from h196_bidirectional_six import H196BidirectionalSix

def h217_frozen_policy(players):
    """Historical H217 policies; never silently change after champion promotion.

    In particular, the H217 FIVE cohort measured frozen H188, not H216.
    """
    if players==4:
        return pre_h222_four()
    if players==5:
        return pre_h218_five()
    if players==6:
        return H196BidirectionalSix()
    raise ValueError("H217 historic 4/5/6 frozen only")

SEEDS = {
    4:(1351400000,1352400000),
    5:(1351500000,1352500000),
    6:(1351600000,1352600000),
}
COUNT=1000
SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}


def audited_deal(players, seed):
    """(won,physically_feasible,public_dead,trace); uses original play."""
    if players not in CUT:
        raise ValueError("H217 only FOUR/FIVE/SIX STANDARD")
    physical=deal(players,Random(seed))
    if tuple(map(len,physical)) != SIZES[players]:
        raise AssertionError("non-original 30-card dealing")
    won,trace=play(physical,h217_frozen_policy(players),
                   Random(seed+10000000),trace=True,cards_per_turn=1)
    if (independent_replay(physical,trace)>10)!=won:
        raise AssertionError("source independent replay disagrees")
    for round_number,(_before,moves,_after) in enumerate(trace):
        expected=tuple(seat for seat,h in enumerate(physical)
                       if len(h)>round_number)
        if tuple(seat for seat,_value in moves)!=expected:
            raise AssertionError(("not all active seats played one card",
                                  players, seed, round_number))
    prefix=trace[:CUT[players]]
    if len(prefix)<CUT[players]:
        if not won:
            raise AssertionError("game ended before two-round cut, unwon")
        return 1,1,False,trace
    remaining=[list(hand) for hand in physical]
    for _before,moves,_after in prefix:
        for seat,value in moves:
            remaining[seat].remove(value)
    target=prefix[-1][2]
    if target>10:
        feasible=True
    else:
        if players==4 and tuple(map(len,remaining))!=(2,2,1,1):
            raise AssertionError("FOUR terminal 2/2/1/1 sizing broken")
        if any(len(hand)>2 for hand in remaining):
            raise AssertionError("not two terminal cards per active player")
        feasible=bool(omniscient_two_rounds(target,tuple(tuple(h) for h in remaining)))
    fatal=fatal_public_rank(target,prefix)
    if won and not feasible:
        raise AssertionError(("a real win cannot exceed omniscient feasibility",
                              players,seed))
    if fatal and feasible:
        raise AssertionError("spending an entire needed rank cannot be won")
    return int(won),int(feasible),bool(fatal),trace


def cohort(players,start,count=COUNT):
    if players not in SEEDS or start not in SEEDS[players] or not 2<=count<=COUNT:
        raise ValueError("only prospectively frozen FOUR/FIVE/SIX blocks")
    stats=Counter()
    witness={}
    for k in range(count):
        seed=start+k
        won,possible,dead,trace=audited_deal(players,seed)
        stats["deals"]+=1
        stats["actual_wins"]+=won
        stats["feasible_after_champion_opening"]+=possible
        stats["recoverable_terminal_loss"]+=int(possible and not won)
        stats["irrecoverable_opening_loss"]+=int(not possible)
        stats["public_needed_rank_extinct"]+=int(dead)
        stats["no_public_extinction_but_impossible"]+=int(not possible and not dead)
        witness.setdefault("physical_win" if won else
                           "recoverable" if possible else
                           "opening_irrevocable",seed)
        if dead:
            witness.setdefault("extinction",seed)
        if not possible and not dead:
            witness.setdefault("nonextinction_impossibility",seed)
        if (k+1)%250==0:
            print("H217_PROGRESS",players,start,k+1,dict(stats),flush=True)
    if stats["actual_wins"]+stats["recoverable_terminal_loss"]!=(
            stats["feasible_after_champion_opening"]):
        raise AssertionError("win/feasibility partition")
    if (stats["feasible_after_champion_opening"]+
        stats["irrecoverable_opening_loss"])!=count:
        raise AssertionError("total physical partition")
    # Standalone exploratory Bernoulli normal interval, not a superiority test.
    ci={}
    for key in ("actual_wins","feasible_after_champion_opening",
                "recoverable_terminal_loss","irrecoverable_opening_loss"):
        p=stats[key]/count
        hw=1.96*sqrt(p*(1-p)/count)
        ci[key]=(round(100*p,4),round(100*hw,4))
    print("H217_COMPLETE",players,start,count,"counts",dict(stats),
          "percent_and_approx_95_halfwidth",ci,"witnesses",witness,
          flush=True)
    return stats


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int,nargs="?",default=COUNT)
    a=p.parse_args()
    cohort(a.players,a.start,a.count)

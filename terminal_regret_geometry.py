"""Exact fixed-opening endgame rescue-distance atlas, FIVE/SIX STANDARD.

This module is an OFFLINE omniscient diagnostic, not a playable policy.
For each deal, hold the champions' first four/five rounds fixed, enumerate
every legal two-round terminal profile, and ask: how many distinct seats
would have to change their penultimate public card to rescue a loss?

A minimum change-distance of k is a rigorous *lower bound* on the number
of coordinated departures from that particular champion's actual action
profile, not a bound on a new policy with different early plays.

The same oracle is independently verified against the original source engine
in test_terminal_ceiling_standard and test_terminal_regret_geometry.
"""
from collections import Counter
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from terminal_ceiling_standard import (
    opening_length, physical_two_card_state, winning_terminal_profiles)
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from conditioned_spare_six import ConditionedSpareSix, spare_seats


def rescue_geometry(residual, target, actual):
    """Enumerate all 2**players choices; report MINIMAL changed-value seats.

    Physical duplicate indices are distinct for the oracle, but selecting a
    duplicate value is not a different playable action. Hamming distance is
    measured in chosen VALUES, never in arbitrary physical-card labels.
    """
    players = len(residual)
    if len(actual)!=players or any(actual[p] not in residual[p]
                                  for p in range(players)):
        raise ValueError("actual simultaneous actions must be legal")
    winners=winning_terminal_profiles(residual,target)
    if not winners:
        return None, (), 0
    scored=[]
    for bits in winners:
        changed=tuple(p for p in range(players)
                      if residual[p][bits[p]] != actual[p])
        scored.append((len(changed),changed))
    minimum=min(d for d,_ in scored)
    best=tuple(changed for d,changed in scored if d==minimum)
    return minimum,best,len(winners)


def cohort(players,start,count,audit=15):
    if players not in (5,6) or count<2:
        raise ValueError("only FIVE/SIX with paired reproducible games")
    base=actual_shield(players)
    champion=(ConditionedFifth(base) if players==5
              else ConditionedSpareSix(base,"high"))
    cutoff=opening_length(players)
    counts=Counter()
    target_bins=Counter()
    min_witnesses={}
    one_seat_eligible=Counter()
    by_roles=Counter()
    for seed in range(start,start+count):
        physical=deal(players,Random(seed))
        won,trace=play(physical,champion,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
        if seed-start<audit:
            assert (independent_replay(physical,trace)>10)==won,(players,seed)
            assert all(tuple(p for p,_ in moves)==tuple(range(players))
                       for _,moves,_ in trace)
        counts["deals"]+=1
        counts["champion_win"]+=won
        if len(trace)<=cutoff:
            assert won
            counts["early_win"]+=1
            continue
        residual,target=physical_two_card_state(physical,trace[:cutoff])
        actual=tuple(v for _p,v in trace[cutoff][1])
        dist,best,num_winners=rescue_geometry(residual,target,actual)
        if dist is None:
            assert not won,("oracle declares actual victory impossible",seed)
            counts["irrevocable"]+=1
            target_bins[(target,"irreversible")]+=1
            continue
        counts["oracle_salvageable"]+=1
        target_bins[(target,"salvageable")]+=1
        if won:
            assert dist==0,("successful champion must be oracle minimum",seed)
            counts["winner_min_zero"]+=1
            continue
        assert 1<=dist<=players
        counts["missed_oracle_win"]+=1
        counts["minimum_flips_"+str(dist)]+=1
        counts["winning_profiles_"+str(num_winners)]+=1
        target_bins[(target,"minimum_flips_"+str(dist))]+=1
        min_witnesses.setdefault(dist,seed)
        if dist==1:
            seats=set(s[0] for s in best)
            for p in seats:
                one_seat_eligible[p]+=1
            if players==5:
                specialist=__import__("fifth_five").fifth_seat(target)
                by_roles["fifth_rescuable"]+= specialist in seats
                by_roles["other_rescuable"]+= any(p!=specialist for p in seats)
            else:
                lo,hi=spare_seats(trace[:cutoff])
                by_roles["spare_high_rescuable"]+=hi in seats
                by_roles["spare_low_rescuable"]+=lo in seats
                by_roles["nonspare_rescuable"]+=any(p not in (lo,hi)
                                                     for p in seats)
    assert counts["deals"] == counts["early_win"]+counts["irrevocable"]+(
        counts["oracle_salvageable"])
    assert counts["oracle_salvageable"] == (
        counts["winner_min_zero"]+counts["missed_oracle_win"])
    assert counts["champion_win"]==counts["early_win"]+counts["winner_min_zero"]
    print("TERMINAL_RESCUE_DISTANCE",players,start,count,
          "counts",dict(counts),
          "minimum_witnesses",min_witnesses,
          "single_flip_possible_seats",dict(one_seat_eligible),
          "specialist_coverage",dict(by_roles),
          "by_target",{str(k):v for k,v in sorted(target_bins.items())},
          flush=True)
    return counts,one_seat_eligible,by_roles


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=15)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)

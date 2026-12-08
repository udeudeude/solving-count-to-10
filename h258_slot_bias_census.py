"""H258: AFTER-THE-GAME physical allocation audit of H257's terminal election.

This script reuses frozen H257 matched ORIGINAL deal seeds ONLY to diagnose
mechanisms, not to select/train/promote a strategy. No hidden cards enter
either champion or H257 live policy. Physical residual hands are inspected
strictly offline after baseline completion and independently replayed.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h256_terminal_ten_public_lottery import CUT, check_original
from h257_terminal_two_tens import (
    CAPACITY, STARTS, GAMES, H257LastTwoTens, all_public_subsets, public_subset)


def unconditioned_slot_lottery(players, chosen_size=None):
    """Exact uniform physical placement expectation, NOT real public posterior."""
    if players not in CAPACITY:
        raise ValueError("only 4,5,6")
    caps = CAPACITY[players]
    slots = [(s, i) for s, c in enumerate(caps) for i in range(c)]
    if chosen_size is None:
        subsets = all_public_subsets(players)
    else:
        eligible = (0,1) if players==4 else tuple(range(players))
        subsets = tuple(combinations(eligible,chosen_size))
    total, wins, classes = 0, 0, Counter()
    for pair in combinations(slots, 2):
        allocation = Counter(s for s,_ in pair)
        physical = tuple(allocation[s] for s in range(players))
        classes[classify_allocation(players, physical)] += 1
        for chosen in subsets:
            now = sum(
                copies == 2 or (copies == 1 and (caps[s] == 1 or s in chosen))
                for s,copies in enumerate(physical)
            )
            wins += (now == 1)
            total += 1
    return {"physical_pairs": comb(len(slots),2),
            "draws": len(subsets),
            "probability": Fraction(wins,total),
            "physical_class_counts": dict(sorted(classes.items()))}


def classify_allocation(players, m):
    if len(m) != players or sum(m) != 2 or any(m[s] > CAPACITY[players][s] for s in range(players)):
        raise ValueError("not a legal two-ten terminal allocation")
    if any(x == 2 for x in m):
        return "double_holder"
    if players > 4:
        return "two_singletons"
    if m[2] == m[3] == 1:
        return "both_short_forced"
    if m[0] == m[1] == 1:
        return "both_long"
    return "mixed_long_short"


def terminal_residual_hands(initial_hands, attributable_prefix):
    """OFFLINE only: subtract each public card from its physical owner."""
    hands = [list(h) for h in initial_hands]
    for before, moves, after in attributable_prefix:
        for seat, v in moves:
            hands[seat].remove(v)
    return hands


def census(players, start, games):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES[players]:
        raise ValueError("unregistered diagnostic seed block")
    n = Counter()
    first_seeds = {}
    for j in range(games):
        seed = start+j
        hands=deal(players,Random(seed))
        control, history=play(hands,champion_standard(players),
                              Random(seed+10_000_000),trace=True,cards_per_turn=1)
        check_original(players,hands,history,control)
        cut = CUT[players]
        trigger=(len(history)>cut and history[cut][0]==10
                 and sum(v==10 for _,moves,_ in history[:cut] for _,v in moves)==1)
        n["games"] += 1
        n["champion_wins"] += int(control)
        n["trigger_games"] += int(trigger)
        if not trigger:
            continue
        left=terminal_residual_hands(hands,history[:cut])
        if tuple(map(len,left))!=CAPACITY[players]:
            raise AssertionError("physical unequal/equal endgame lengths")
        counts=tuple(h.count(10) for h in left)
        kind=classify_allocation(players,counts)
        chosen=public_subset(players,seed+8_200_000_000)
        number_played_now=sum(
            q==2 or (q==1 and (CAPACITY[players][s]==1 or s in chosen))
            for s,q in enumerate(counts))
        predicted=(number_played_now==1)
        challenger, other=play(hands,H257LastTwoTens(players,chosen),
                                Random(seed+10_000_000),trace=True,cards_per_turn=1)
        check_original(players,hands,other,challenger)
        if history[:cut]!=other[:cut] or challenger != predicted:
            raise AssertionError("independent H257 terminal physical geometry disagrees")
        n[kind+"_triggers"]+=1
        n[kind+"_champion_wins"]+=int(control)
        n[kind+"_challenger_wins"]+=int(challenger)
        n[kind+"_rescues"]+=int(challenger and not control)
        n[kind+"_regressions"]+=int(control and not challenger)
        n["challenger_trigger_wins"]+=int(challenger)
        n["champion_trigger_wins"]+=int(control)
        n["rescues"]+=int(challenger and not control)
        n["regressions"]+=int(control and not challenger)
        first_seeds.setdefault(kind,seed)
        if challenger and not control:
            first_seeds.setdefault("rescue",seed)
        if control and not challenger:
            first_seeds.setdefault("regression",seed)
    out={"players":players,"start":start,"games":games,
         "counts":dict(sorted(n.items())),
         "witnesses":first_seeds,
         "unconditioned_reference":str(unconditioned_slot_lottery(players)["probability"])}
    print("H258_COMPLETE",json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("games",type=int)
    a=ap.parse_args()
    census(a.players,a.start,a.games)
